"""Director's-book gate for one episode: everything about staging comes from Blender. Plain Python, no Blender.

  python -B previs_gate.py EPISODE sheets|coverage|scenes|cameras|states|motion|renders|animatic|all
  python -B previs_gate.py EPISODE tool-plan    create a pending full3d checklist without overwriting
  python -B previs_gate.py EPISODE draft        writes 05_previs/shot_states_draft.csv from the Blender exports
  python -B previs_gate.py EPISODE inspect      all checks, then prints the token the owner's approval must carry
  python -B previs_gate.py EPISODE approval     all checks + 05_previs/previs_approval.json matches the token

Reads the *.export.json files written by blender_export.py. Exit 0 PASS, 1 FAIL, 2 bad input.
It cannot see whether a picture is good; it proves that every shot of the master list has a 3D scene, a camera,
start and end positions read from Blender, a motion plan that agrees with them, layout renders, and the two
model-neutral guide videos (preview and depth) with a named shot size and camera move.
"""
import csv, hashlib, json, re, subprocess, sys, os
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKER = HERE.parents[1] / "cinatech-06-image" / "scripts" / "check_continuity.py"
SHOT = re.compile(r"^SC\d{2}-SH\d{3}$")
FIELDS = ("state", "pose", "holding")


class Bad(Exception):
    pass



def blender_mode(root):
    """Owner's choice for the episode: 'full3d' (finished 3D render of every shot, the reference video for the video
    model) or 'layout' (simple layout and guides only, e.g. some cartoons). None when not chosen yet."""
    f = root / "05_previs" / "blender_mode.json"
    if not f.is_file():
        return None
    m = json.loads(f.read_text(encoding="utf-8")).get("mode")
    return m if m in ("full3d", "layout") else None

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def table(p):
    if not p.is_file():
        raise Bad(f"missing {p.name}")
    with p.open(encoding="utf-8-sig", newline="") as f:
        rows = [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
    if not rows:
        raise Bad(f"empty {p.name}")
    return rows


def png_size(p):
    with open(p, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise Bad(f"not a PNG: {p.name}")
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def master(root):
    d = root / "shots"
    out = {}
    for n in sorted(os.listdir(d)) if d.is_dir() else []:
        f = d / n / "shot.json"
        if f.is_file():
            out[n] = json.loads(f.read_text(encoding="utf-8-sig"))
    if not out:
        raise Bad("no shots/<SHOT_ID>/shot.json: the locked shot list of cinatech-01-development comes first")
    return out


def exports(root):
    out = []
    for f in sorted((root / "05_previs" / "layout").glob("*.export.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        d["_file"] = f
        out.append(d)
    if not out:
        raise Bad("no 05_previs/layout/*.export.json: build each location in Blender and run blender_export.py")
    return out


def by_shot(root, probs):
    m, ex, idx = master(root), exports(root), {}
    for d in ex:
        for s in d["shots"]:
            if s["shot"] in idx:
                probs.append(f"{s['shot']}: staged in two Blender files ({idx[s['shot']][0]['location']}, {d['location']})")
            idx[s["shot"]] = (d, s)
    for n in m:
        if n not in idx:
            probs.append(f"{n}: no Blender scene and camera (every shot needs one, simple shots and close-ups too)")
    for n in idx:
        if n not in m:
            probs.append(f"{n}: staged in Blender but not in the locked shot list")
    return m, ex, idx


TOOLS = ("SAM2", "TripoSR", "Unlimited-SVG", "Kimodo", "Blender", "VACE")
TOOL_FIELDS = ("shot", "tool", "status", "evidence", "note")


def tool_plan(root):
    if blender_mode(root) != "full3d":
        return ["tool-plan requires full3d"]
    shots = master(root)
    path = root / "05_previs" / "shot_tools.csv"
    if path.exists():
        return ["shot_tools.csv exists: preserve decisions and add missing rows manually"]
    with path.open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(TOOL_FIELDS)
        for shot in shots:
            for tool in TOOLS:
                writer.writerow([shot, tool, "pending", "", ""])
    print("Template only. Complete the evidence before review.")
    return []


def tool_review(root, shots, idx):
    path = root / "05_previs" / "shot_tools.csv"
    if not path.is_file():
        return ["full3d: run previs_gate.py EPISODE tool-plan and document each shot"], []
    expected = {(n, t) for n in shots for t in TOOLS}
    errors, files = [], {path}
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f)
        if next(rows, []) != list(TOOL_FIELDS):
            return ["invalid shot_tools.csv header"], []
        for row in rows:
            if len(row) != len(TOOL_FIELDS):
                errors.append(f"shot_tools.csv line {rows.line_num}: expected five columns")
                continue
            n, tool, status, evidence, note = (v.strip() for v in row)
            label = f"{n}/{tool}"
            if (n, tool) not in expected:
                errors.append(label + ": duplicate or unknown")
                continue
            expected.remove((n, tool))
            allowed = {"used", "reused", "na"}
            if tool == "Blender":
                allowed = {"used"}
            elif tool == "VACE":
                allowed = {"planned", "na"}
            if status not in allowed or not note or note.lower() in {"-", "todo", "pending", "n/a"}:
                errors.append(label + ": record status and concrete use or reason")
                continue
            if status == "na":
                if evidence:
                    errors.append(label + ": na cannot claim output")
                continue
            p = (root / evidence).resolve()
            if (not evidence or Path(evidence).is_absolute() or not p.is_relative_to(root.resolve())
                    or not p.is_file() or not p.stat().st_size or p == path.resolve()):
                errors.append(label + ": missing or invalid evidence")
                continue
            if tool == "Blender":
                if n not in idx or p != (root / idx[n][0]["blend"]).resolve() or p.suffix.lower() != ".blend":
                    errors.append(label + ": expected this shot's exported Blender file")
            else:
                files.add(p)
    errors.extend(f"{n}/{t}: missing row" for n, t in sorted(expected))
    return errors, sorted(files)





def c_scenes(root):
    probs = []
    m, ex, idx = by_shot(root, probs)
    for d in ex:
        b = root / d["blend"]
        if not b.is_file():
            probs.append(f"{d['location']}: {d['blend']} is missing")
        elif sha(b) != d["blend_sha256"]:
            probs.append(f"{d['location']}: the .blend changed after the export; run blender_export.py again")
        if d["unit_system"] != "METRIC" or abs(d["scale_length"] - 1) > 1e-6:
            probs.append(f"{d['location']}: scene units must be metric at scale 1 (real size)")
        if not d["marks"]:
            probs.append(f"{d['location']}: no MARK.<name> empties")
    if len({tuple(d["fps"]) for d in ex}) > 1 or len({tuple(d["resolution"]) for d in ex}) > 1:
        probs.append("locations disagree on frame rate or resolution")
    for n, (d, s) in idx.items():
        tb = (m.get(n) or {}).get("timebase") or {}
        if tb.get("fps_num") and tb["fps_num"] * d["fps"][1] != d["fps"][0] * tb.get("fps_den", 1):
            probs.append(f"{n}: Blender frame rate {d['fps']} differs from shot.json")
    if blender_mode(root) == "full3d":
        probs.extend(tool_review(root, m, idx)[0])
    return probs


def c_cameras(root):
    probs = []
    m, ex, idx = by_shot(root, probs)
    for n, (d, s) in idx.items():
        if not s["camera"] or min(s["lens"]) <= 0:
            probs.append(f"{n}: camera or lens missing")
        length = s["frame_end"] - s["frame_start"] + 1
        want = (m.get(n) or {}).get("target_frames")
        if want and want != length:
            probs.append(f"{n}: {length} frames in Blender, {want} in the shot list")
    return probs + [x for x in c_camplan(root) if x not in probs]  # tick 05.02 includes the camera plan


def state_rows(root):
    rows = table(root / "05_previs" / "shot_states.csv")
    need = {"scene", "shot", "order", "moment", "entity", "state", "mark", "pose", "holding", "action", "path"}
    if need - set(rows[0]):
        raise Bad("shot_states.csv needs columns " + ",".join(sorted(need)))
    return {(r["shot"], r["moment"].lower(), r["entity"]): r for r in rows}, rows


def c_states(root):
    probs = []
    m, ex, idx = by_shot(root, probs)
    st, rows = state_rows(root)
    for n, (d, s) in idx.items():
        for e, both in s["entities"].items():
            for moment in ("start", "end"):
                b, r = both[moment], st.get((n, moment, e))
                if not b["mark"]:
                    probs.append(f"{n} {moment} {e}: stands {b['mark_distance']} m from the nearest mark in Blender; "
                                 f"add a MARK there or move it onto one")
                if r is None:
                    probs.append(f"{n} {moment} {e}: no row in shot_states.csv (write mark offscreen if it is not there)")
                    continue
                if r["mark"] != b["mark"]:
                    probs.append(f"{n} {moment} {e}: table says mark {r['mark']!r}, Blender says {b['mark']!r}")
    for (n, moment, e), r in st.items():
        if n in idx and e not in idx[n][1]["entities"]:
            probs.append(f"{n} {e}: in the table but not an object with ct_entity in that Blender scene")
    q = subprocess.run([sys.executable, "-B", str(CHECKER), "states", str(root / "05_previs" / "shot_states.csv")],
                       capture_output=True, encoding="utf-8", errors="replace", env=dict(os.environ, PYTHONUTF8="1"))
    probs += [x for x in q.stdout.splitlines() if x.startswith(("FAIL", "WARN", "bad"))]
    if q.returncode and not probs:
        probs.append("check_continuity.py failed: " + (q.stdout + q.stderr).strip()[-300:])
    return probs


def moves(n, s, st):
    """What really changes in this shot, from Blender and the table."""
    out = []
    if s["camera_moves"]:
        out.append("camera")
    for e, both in s["entities"].items():
        a, b = both["start"], both["end"]
        if (a["mark"], a["x"], a["y"], a["z"]) != (b["mark"], b["x"], b["y"], b["z"]):
            out.append(e + " moves")
        ra, rb = st.get((n, "start", e)), st.get((n, "end", e))
        if ra and rb and (any(ra[k] != rb[k] for k in FIELDS) or rb["path"] or rb["action"]):
            out.append(e + " acts")
    return out


def c_motion(root):
    probs = []
    m, ex, idx = by_shot(root, probs)
    st, _ = state_rows(root)
    plan = {}
    for r in table(root / "05_previs" / "motion_plan.csv"):
        plan.setdefault(r["shot"], []).append(r)
    for n, (d, s) in idx.items():
        clips = plan.get(n)
        if not clips:
            probs.append(f"{n}: no clip in motion_plan.csv")
            continue
        why = moves(n, s, st)
        ok = any(c["mode"] == "motion" and len(c["frames"].split("|")) >= 3 for c in clips)
        if why and not ok:
            probs.append(f"{n}: declared hold, but {', '.join(sorted(set(why)))}; it needs mode motion with the "
                         f"middle moments drawn (at least 3 frames)")
    for n in plan:
        if n not in idx:
            probs.append(f"{n}: in motion_plan.csv but not staged in Blender")
    return probs


def frames_of(f):
    import shutil
    if not shutil.which("ffprobe"):
        return None
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
                        "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    t = q.stdout.strip().split(",")[0]
    return int(t) if t.isdigit() else -1


def coverage(root, boards=True):
    """Require explicit casting for every locked shot, including empty frames."""
    from PIL import Image
    shots = master(root)
    manifest = root / "03_assets/scene_sheets.json"
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise Bad(f"scene_sheets.json: duplicate key {key}")
            obj[key] = value
        return obj
    data = json.loads(manifest.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    sheets, cast = data["sheets"], data["shots"]
    if not isinstance(sheets, dict) or not isinstance(cast, dict):
        raise Bad("scene_sheets.json: expected objects sheets and shots")
    errors, files = [], {manifest}
    def picture(path, owner, board=False):
        path = path.resolve()
        if root not in path.parents or not path.is_file():
            errors.append(f"{owner}: missing or external image {path.name}")
            return
        if not board and (root / "05_previs/board") in path.parents:
            errors.append(f"{owner}: cannot use a storyboard panel as a sheet")
            return
        if path in files:
            return
        try:
            with Image.open(path) as im:
                if (board and im.format != "PNG") or min(im.size) < 2:
                    raise ValueError("expected a real storyboard PNG or character sheet")
                im.load()
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            errors.append(f"{owner}: unreadable image {path.name}: {exc}")
            return
        files.add(path)
    for folder in (root / "shots").iterdir():
        if folder.is_dir() and SHOT.fullmatch(folder.name) and folder.name not in shots:
            errors.append(f"{folder.name}: missing shot.json")
    for n in sorted(set(cast) - set(shots)):
        errors.append(f"{n}: unknown shot in scene_sheets.json")
    visible = {}
    if boards:
        for layout in exports(root):
            for shot in layout["shots"]:
                visible.setdefault(shot["shot"], set()).update(
                    e for e, poses in shot["entities"].items()
                    if any(poses[m]["in_frame"] for m in ("start", "end")))
    for n, meta in shots.items():
        if not SHOT.fullmatch(n):
            raise Bad(f"invalid shot ID: {n}")
        if boards:
            frames = sorted((root / "05_previs/board").glob(n + "_?*.png"))
            if not frames:
                errors.append(f"{n}: missing storyboard 05_previs/board/{n}_*.png")
            for frame in frames:
                picture(frame, n, True)
        row = cast.get(n)
        if not isinstance(row, dict):
            errors.append(f"{n}: missing cast in scene_sheets.json")
            continue
        people, props = row.get("characters"), row.get("props", [])
        if any(not isinstance(ids, list) or
               any(not isinstance(x, str) or not x.strip() or x != x.strip() for x in ids)
               or len(set(ids)) != len(ids) for ids in (people, props)):
            errors.append(f"{n}: expected distinct character and prop IDs")
            continue
        if not people and not (isinstance(row.get("empty_reason"), str) and row["empty_reason"].strip()):
            errors.append(f"{n}: explain why no character appears (empty_reason)")
        if set(props) & (set(sheets) | set(people)):
            errors.append(f"{n}: a character cannot be classified as a prop")
        if "character_ids" in meta and set(meta["character_ids"]) != set(people):
            errors.append(f"{n}: cast differs from shot.json character_ids")
        if boards:
            if n not in visible:
                errors.append(f"{n}: missing Blender shot")
            for item in sorted(visible.get(n, set()) - set(people) - set(props)):
                errors.append(f"{n}: visible Blender entity missing from cast or props: {item}")
        for person in people:
            path = sheets.get(person)
            if not isinstance(path, str) or not path.strip() or Path(path).is_absolute():
                errors.append(f"{n}: missing relative sheet path for {person}")
            else:
                picture(root / path, f"{n} {person}")
    return errors, sorted(files)


def c_renders(root):
    probs = []
    m, ex, idx = by_shot(root, probs)
    probs.extend(coverage(root)[0])
    for n, (d, s) in idx.items():
        for moment in ("start", "end"):
            r = s["renders"].get(moment)
            f = root / r["file"] if r else None
            if not r or not f.is_file():
                probs.append(f"{n} {moment}: no Blender render from this shot's camera (run blender_export.py --render)")
                continue
            if sha(f) != r["sha256"]:
                probs.append(f"{n} {moment}: render changed after the export")
            w, h = png_size(f)
            if w < 480 or abs(w * d["resolution"][1] - h * d["resolution"][0]) > max(w, h):
                probs.append(f"{n} {moment}: render {w}x{h} is too small or not the film's aspect ratio {d['resolution']}")
        length = s["frame_end"] - s["frame_start"] + 1
        for kind in ("preview", "depth"):
            g = s.get("guides", {}).get(kind)
            f = root / g["file"] if g else None
            if not g or not f.is_file():
                probs.append(f"{n}: no Blender {kind} guide video (run blender_export.py --render --guides)")
            elif sha(f) != g["sha256"]:
                probs.append(f"{n}: {kind} guide changed after the export")
            elif frames_of(f) not in (None, length):
                probs.append(f"{n}: {kind} guide has {frames_of(f)} frames, the shot has {length}")
        # owner's rule 2026-12-21: when the owner chose "full3d" for this episode (05_previs/blender_mode.json), every
        # shot has a finished 3D render (GPU) as its reference video and 5 ordered stills. "layout" needs only the guides.
        mode = blender_mode(root)
        if mode is None:
            probs.append(f"{n}: the owner has not chosen the Blender mode (05_previs/blender_mode.json: full3d or layout)")
            continue
        if mode != "full3d":
            if not s.get("subject") or not all(s.get("shot_size", ["", ""])):
                probs.append(f"{n}: no character or object is in frame at the start or the end, so the shot size is unknown")
            continue
        r3 = s.get("ref3d") or {}
        v3 = r3.get("video")
        if not v3 or not (root / v3["file"]).is_file():
            probs.append(f"{n}: no finished 3D reference video (run blender_export.py --render --guides --full3d)")
        elif sha(root / v3["file"]) != v3["sha256"]:
            probs.append(f"{n}: 3D reference video changed after the export")
        elif frames_of(root / v3["file"]) not in (None, length):
            probs.append(f"{n}: 3D reference video has {frames_of(root / v3['file'])} frames, the shot has {length}")
        st = r3.get("stills") or []
        if [x.get("order") for x in st] != [1, 2, 3, 4, 5] or not all((root / x["file"]).is_file() for x in st):
            probs.append(f"{n}: the five ordered 3D stills _ref3d_01 .. _05 are missing or out of order")
        if r3.get("engine") == "BLENDER_WORKBENCH":
            probs.append(f"{n}: the 3D reference was rendered with Workbench (grey); render it with Cycles or EEVEE")
        if not s.get("subject") or not all(s.get("shot_size", ["", ""])):
            probs.append(f"{n}: no character or object is in frame at the start or the end, so the shot size is unknown")
    return probs


SIZES = ("extreme long shot", "long shot", "full shot", "medium shot", "medium close-up", "close-up",
         "extreme close-up")
ANGLES = ("eye level", "high", "low", "overhead", "worm's-eye")
MOVES = ("static", "push in", "pull back", "truck", "crane", "pan/tilt", "zoom in", "zoom out")


def c_camplan(root):
    """The director's camera plan of every shot (05_previs/camera_plan.csv, written from the decoupage) against the
    camera actually built in Blender: shot size, angle, dutch, move, and the 180-degree line between shots."""
    probs = []
    m, ex, idx = by_shot(root, probs)
    f = root / "05_previs" / "camera_plan.csv"
    if not f.is_file():
        return probs + ["no 05_previs/camera_plan.csv (shot, shot_size, angle, move, axis, cross_line, note): "
                        "write the director's camera plan of every shot from the decoupage first"]
    plan = {r.get("shot", ""): r for r in table(f)}
    last_side = {}
    for n in sorted(idx):
        d, s = idx[n]
        r = plan.get(n)
        if not r:
            probs.append(f"{n}: no row in camera_plan.csv")
            continue
        size, ang, mv = r.get("shot_size", "").lower(), r.get("angle", "").lower(), r.get("move", "").lower()
        if size not in SIZES:
            probs.append(f"{n}: shot_size '{size}' is not one of {', '.join(SIZES)}")
        elif size not in [x.lower() for x in s.get("shot_size", [])]:
            probs.append(f"{n}: planned {size}, Blender gives {' -> '.join(s.get('shot_size', []))}")
        got = [a["name"] for a in s.get("camera_angle", [])]
        if not got:
            probs.append(f"{n}: no camera angle in the export (run blender_export.py again)")
        else:
            base = ang.replace(" dutch", "").strip()
            if base not in ANGLES:
                probs.append(f"{n}: angle '{ang}' is not one of {', '.join(ANGLES)} (add ' dutch' for a tilted frame)")
            elif not any(g.replace(" dutch", "") == base for g in got):
                probs.append(f"{n}: planned {ang} angle, Blender gives {' -> '.join(got)}")
            elif ("dutch" in ang) != any("dutch" in g for g in got):
                probs.append(f"{n}: planned {'a' if 'dutch' in ang else 'no'} dutch tilt, Blender gives {' -> '.join(got)}")
        want = [x.strip() for x in mv.split("+") if x.strip()]
        have = s.get("camera_move", {}).get("label", "")
        if not want or any(x not in MOVES for x in want):
            probs.append(f"{n}: move '{mv}' must be static or a + list of {', '.join(MOVES[1:])}")
        elif want == ["static"] and have != "static" or want != ["static"] and any(x not in have for x in want):
            probs.append(f"{n}: planned move {mv}, Blender camera does {have}")
        ax = r.get("axis", "").strip()
        if ax:
            sides = s.get("axis_side", [{}, {}])
            if ax not in sides[0]:
                probs.append(f"{n}: axis {ax} is planned but there are no Empties AXIS.{ax}.A / .B in the Blender file")
            else:
                if ax in last_side and last_side[ax] != sides[0][ax] and r.get("cross_line", "").lower() not in ("yes", "y", "1"):
                    probs.append(f"{n}: the camera jumps across the line {ax} ({last_side[ax]} -> {sides[0][ax]}); "
                                 "keep the side, or plan the crossing (cross_line yes, with a move or a neutral shot)")
                last_side[ax] = sides[-1].get(ax, sides[0][ax])
    return probs


def c_animatic(root):
    import shutil
    v = sorted((root / "05_previs").glob("animatic_v*.mp4"))
    if not v or v[-1].stat().st_size < 1000:
        return ["no 05_previs/animatic_vNN.mp4 of the whole episode"]
    probs = []
    m, ex, idx = by_shot(root, probs)
    total = sum(s["frame_end"] - s["frame_start"] + 1 for d, s in idx.values())
    if not shutil.which("ffprobe"):
        return probs + ["ffprobe is not on PATH: the animatic length cannot be measured"]
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                        "stream=nb_read_frames", "-of", "csv=p=0", str(v[-1])], capture_output=True, text=True)
    got = q.stdout.strip().split(",")[0]
    if not got.isdigit() or int(got) != total:
        probs.append(f"{v[-1].name}: {got or 'unreadable'} frames, the shots add up to {total}")
    return probs


CHECKS = {"scenes": c_scenes, "cameras": c_cameras, "states": c_states, "motion": c_motion, "renders": c_renders,
          "animatic": c_animatic}


def token(root):
    files = sorted((root / "05_previs" / "layout").glob("*.export.json"))
    files += [root / "05_previs" / "shot_states.csv", root / "05_previs" / "motion_plan.csv",
              root / "05_previs" / "camera_plan.csv"]
    files += sorted((root / "05_previs").glob("animatic_v*.mp4"))[-1:]
    if blender_mode(root) == "full3d":
        m, _, idx = by_shot(root, [])
        errors, evidence = tool_review(root, m, idx)
        if errors:
            raise Bad(errors[0])
        files.extend([root / "05_previs" / "blender_mode.json", *evidence])
    errors, evidence = coverage(root)
    if errors:
        raise Bad(errors[0])
    h = hashlib.sha256("".join(sha(f) for f in files).encode())
    for f in evidence:
        h.update(f.relative_to(root).as_posix().encode() + b"\0" + sha(f).encode())
    return h.hexdigest()


def draft(root):
    probs = []
    m, ex, idx = by_shot(root, probs)
    out = root / "05_previs" / "shot_states_draft.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow("scene,shot,order,moment,entity,state,mark,pose,holding,action,path,cut".split(","))
        for o, n in enumerate(sorted(idx), 1):
            d, s = idx[n]
            for e, both in s["entities"].items():
                for moment in ("start", "end"):
                    b = both[moment]
                    w.writerow([d["location"], n, o, moment, e, b["state"], b["mark"], b["pose"], b["holding"], "", "", ""])
    cs = root / "05_previs" / "camera_sheet.csv"
    with cs.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow("shot,camera,lens_mm,shot_size,angle,move,axis_side".split(","))
        for n in sorted(idx):
            s = idx[n][1]
            w.writerow([n, s["camera"], " -> ".join(str(x) for x in s["lens"]), " -> ".join(s.get("shot_size", [])),
                        " -> ".join(a["name"] for a in s.get("camera_angle", [])), s["camera_move"]["label"],
                        "; ".join(f"{k}:{v}" for k, v in (s.get("axis_side") or [{}])[0].items())])
    print("wrote", out, "- marks are from Blender; fill action and path, then save it as shot_states.csv")
    print("wrote", cs, "- what each Blender camera really does; compare it with camera_plan.csv")
    return probs


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3 or sys.argv[2] not in (*CHECKS, "sheets", "coverage", "tool-plan", "all", "draft", "inspect", "approval"):
        print(__doc__)
        return 2
    root, what = Path(sys.argv[1]).resolve(), sys.argv[2]
    try:
        if what == "tool-plan":
            for error in tool_plan(root):
                print("FAIL", error)
                return 1
            return 0
        if what in ("sheets", "coverage"):
            probs = coverage(root, what == "coverage")[0]
        elif what == "draft":
            probs = draft(root)
        else:
            names = [what] if what in CHECKS else list(CHECKS)
            probs = [p for n in names for p in CHECKS[n](root)]
            if not probs and what == "inspect":
                print("REVIEW_ONLY", token(root))
                return 0
            if not probs and what == "approval":
                f = root / "05_previs" / "previs_approval.json"
                a = json.loads(f.read_text(encoding="utf-8-sig")) if f.is_file() else {}
                if not (a.get("owner_approved") is True and str(a.get("approval_ref", "")).strip()
                        and a.get("digest") == token(root)):
                    probs.append("owner approval of the director's book is missing or older than the files")
    except Bad as e:
        print("FAIL", e)
        return 1
    except (OSError, KeyError, ValueError, TypeError, AttributeError, ImportError) as e:
        print("bad input:", repr(e))
        return 2
    probs = list(dict.fromkeys(probs))
    for p in probs:
        print(p if p.startswith(("FAIL", "WARN")) else "FAIL " + p)
    print(f"{what}: {len(probs)} problem(s) -> {'FAIL' if probs else 'PASS'}")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
