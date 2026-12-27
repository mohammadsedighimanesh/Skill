"""Gate for one package before anything is uploaded or paid for. A package that is not PASS is not sent.

   python -B package_gate.py beats MOTION.json [DIALOGUE.wav] [--at-f 1]   writes beats.csv beside motion.json:
        every cut, every named marker of the Blender timeline, every move and stop, every phrase of the approved audio.
        The times in the text for the model are copied from this file, never typed from memory.
   python -B package_gate.py hash PACKAGE_DIR        writes the sha256 of every listed file into package.json
   python -B package_gate.py PACKAGE_DIR             checks the package, writes gate.csv. Exit 0 PASS, 1 FAIL, 3 UNVERIFIED, 2 bad input.

package.json (see examples_B018/package_example.json):
  shot, maker, fps, frames, model, mode, resolution
  lock     {"source": "E001_P117/short.csv", "rows": "...", "frames": 151, "same_as_lock": false, "note": "..."}
  motion   path of motion.json read by motion_map.py over the WHOLE clip;  beats  path of beats.csv
  shots    [{"from_f": 1, "people": ["Siamak", ...]}, {"from_f": 217, "people": ["King"]}]   ids as in tracks.json
  files    [{"role": "prompt", "file": "PROMPT.txt", "sha256": ""}, {"tag": "@Image1", "role": "image" | "start_image" | "video" | "audio", "file": "...", "sha256": "",
            "owns": ["King face", "King clothes"], "guide_frame": 1, "guide_sha256": "<sha256 of the guide video>"}]
            owns = the one job of this reference, in short words. No two references own the same thing,
            and camera, framing, timing, positions and cut belong to the guide video only.
            guide_frame (every image): the frame of the guide the still was made from, with the hash of that guide; null for a character card
            or an empty place. When the guide changes, stills made from the older guide fail until they are made again or their people are cropped out.
            The guide video is sent without a sound track (checked when ffprobe is installed).
  lines    [{"id": "LINE-031", "speaker": "King", "lip": "L0" | "L1" | "L2"}]   and   lip_pass  "none" | "LatentSync" | ...   (a sound file given to the model is not a lip pass)
  facts    [{"fact": "time of day", "prompt": "words of the text", "references": "what the pictures show", "same": true}]
           needed: time of day, sky, light direction, people per shot, props, where people stand (add "guide": what the guide frames show;
           every person seen in a reference image stands where the guide puts them, or the image shows no people). A reviewer fills it by looking;
           this tool cannot see pictures.
  compare  {"to": "../older/package.json", "one_variable": "model"}   optional; variables: model, resolution, prompt, guide, images, audio, lip_pass
review.json, written by a reviewer who did not make the package: {"reviewer": "...", "verdict": "PASS", "manifest": "<sha256 of package.json>"}

Checks: files and hashes; tags of the text against the files; limits of the model (models.json, dated); times of the text against Blender;
people and cuts of every shot against Blender; motion map; lip plan; text against pictures (with a scan of the text, above NEGATIVE, for words of
the time of day that the pictures do not show); one job per reference; stills from this guide; lock; one variable; second reviewer.
A lab test that is not the locked shot passes as TEST ONLY and must be called a test in every report.
"""
import csv, datetime, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
NEED = ["time of day", "sky", "light direction", "people per shot", "props", "where people stand"]
GUIDE_ONLY = {"camera", "framing", "timing", "positions", "cut"}      # only the guide video may own these
DAY_WORDS = ["dawn", "sunrise", "morning", "noon", "midday", "daytime", "afternoon", "evening", "dusk", "sunset", "twilight", "night", "golden hour", "moonlight", "moonlit"]
TOL, OLD = .08, 30                      # seconds (two frames at 24 fps), days a model record stays trusted
sys.path.insert(0, str(HERE))


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def has_sound(p):
    """True when ffprobe finds an audio stream in the file; None when ffprobe is missing or cannot read it."""
    exe = shutil.which("ffprobe")
    r = subprocess.run([exe, "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(p)], capture_output=True, text=True) if exe else None
    return bool(r.stdout.strip()) if r and r.returncode == 0 else None


TIME = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)\s*(?:(?:s(?:ec(?:onds?)?)?\s*)?(?:to|[-–—])\s*(\d+(?:\.\d+)?)\s*)?s(?:ec(?:onds?)?)?\b",re.I)
def times(text):
    return sorted({float(t) for pair in TIME.findall(text) for t in pair if t})

def check_time(text,pk,beats):
    rest=TIME.sub(" ", text)
    if re.search(r"\d\s*[:–—-]\s*\d|\d\s*(?:ms|sec|s\b|frames?\b|ثانیه)|\b(?:at|from|by|until)\s*\d+(?![\d.])",rest,re.I):
        return False
    if times(text): return all(not b or float(a)<=float(b) for a,b in TIME.findall(text))
    order=pk.get("beat_order",[])
    if not order or len(order)!=len(beats) or any(float(a["start_s"])>float(b["start_s"]) for a,b in zip(beats,beats[1:])): return False
    pos=0
    for phrase,beat in zip(order,beats):
        if not phrase or beat.get("what")!=phrase or text.find(phrase,pos)<0: return False
        pos=text.index(phrase,pos)+len(phrase)
    return True


def variables(pk, folder):
    h = lambda role: list((f["role"],f.get("tag"),sha(folder / f["file"])) for f in pk["files"] if f.get("role") in role and (folder / f["file"]).is_file())
    return {"model": [pk.get("model"), pk.get("mode")], "resolution": pk.get("resolution"), "prompt": h(["prompt"]), "guide": h(["video"]),
            "images": h(["image", "start_image", "end_image"]), "audio": h(["audio"]), "lip_pass": pk.get("lip_pass")}


def gate(folder, today=None):
    import motion_map
    folder, today, rows = Path(folder), today or datetime.date.today(), []
    pk = json.loads((folder / "package.json").read_text(encoding="utf-8"))
    def row(check, verdict, note=""): rows.append({"check": check, "verdict": verdict, "note": note})
    ok = lambda good: "PASS" if good else "FAIL"

    bad = [f["file"] for f in pk["files"] if not (folder / f["file"]).is_file() or sha(folder / f["file"]) != f.get("sha256")]
    probes={f["file"]:has_sound(folder/f["file"]) for f in pk["files"] if f.get("role")=="video" and f["file"] not in bad}
    unknown=[name for name,value in probes.items() if value is None]
    loud=[name for name,value in probes.items() if value]
    row("files and hashes", "FAIL" if bad or loud else "UNVERIFIED" if unknown else "PASS", "; ".join(x for x in ["unreadable audio stream: "+str(unknown) if unknown else "", "missing or changed: " + ", ".join(bad) if bad else "", "the guide video has a sound track, send the silent render: " + ", ".join(loud) if loud else ""] if x) or f'{len(pk["files"])} files')
    pf = next((folder / f["file"] for f in pk["files"] if f.get("role") == "prompt"), None)
    text = pf.read_text(encoding="utf-8") if pf and pf.is_file() else ""

    used, have = {x.lower() for x in re.findall(r"@(?:image|video|audio)\d+", text, re.I)}, {f["tag"].lower() for f in pk["files"] if f.get("tag")}   # some models write @image1
    row("tags", ok(used == have and text), " ".join([f"in the text without a file: {sorted(used - have)}" if used - have else "", f"file never named in the text: {sorted(have - used)}" if have - used else ""]).strip())

    ms = json.loads((HERE / "models.json").read_text(encoding="utf-8")); m, secs = ms.get(pk.get("model")), pk["frames"] / pk["fps"]
    if not m: row("model limits", "UNVERIFIED", "this model is not in models.json. Owner decision 2026-12-24: only the models listed there are used; another model needs a new decision of the owner, then its live record read and added with today's date")
    else:
        n = lambda role: sum(f.get("role") == role for f in pk["files"]); why = []
        if pk.get("mode") not in m["modes"]: why.append(f'mode {pk.get("mode")} is not offered')
        if pk.get("resolution") not in m["resolutions"]: why.append(f'{pk.get("resolution")} is not offered')
        if pk.get("resolution") in ms.get("_not_used", {}).get("resolutions", []): why.append(f'{pk.get("resolution")} is not used: ' + ms["_not_used"].get("why", ""))
        if not m["seconds"][0] <= secs <= m["seconds"][1]: why.append(f"{secs:.2f} s is outside {m['seconds']}")
        why += [f"{n(r)} {r} references, limit {m[r]}" for r in ("image", "video", "audio") if n(r) > m[r]]
        allowed={"prompt","image","audio","video","start_image","end_image"}
        if pk["mode"]=="t2v": allowed={"prompt"}
        if pk["mode"] not in ("generate","omni_reference"): allowed-={"start_image","end_image"}
        why.extend("invalid role: "+f["file"] for f in pk["files"] if f.get("role") not in allowed)
        if n("prompt")!=1 or max(n("start_image"),n("end_image"))>1: why.append("role cardinality")
        if not secs.is_integer(): why.append("duration must be whole seconds, never auto-round a lock")
        if (n("end_image") or n("start_image")) and not m["start_image_with_refs"] and n("image") + n("video") + n("audio"): why.append("a start image cannot go together with reference media on this model")
        age = (today - datetime.date.fromisoformat(m["checked"])).days
        row("model limits", "FAIL" if why else "UNVERIFIED" if age > OLD else "PASS", "; ".join(why) or f'record of {m["checked"]}' + (f", {age} days old: read the live record again" if age > OLD else ""))

    d = json.loads((folder / pk["motion"]).read_text(encoding="utf-8")) if pk.get("motion") and (folder / pk["motion"]).is_file() else None
    cuts = motion_map.find_cuts(d) if d else []
    bf = folder / pk.get("beats", "beats.csv")
    if not bf.is_file() or not d: row("times from Blender", "UNVERIFIED", "beats.csv or motion.json is missing: run motion_map.py over the whole clip, then package_gate.py beats")
    else:
        with bf.open(encoding="utf-8-sig", newline="") as f: edge = {0.0, round(secs, 3)} | {float(r[k]) for r in csv.DictReader(f) for k in ("start_s", "end_s")}
        with bf.open(encoding="utf-8-sig",newline="") as f: beats_list=list(csv.DictReader(f))
        row("time syntax or ordered beats",ok(check_time(text,pk,beats_list)),"check time units and untimed beat order")
        edge |= {(c - d["start"]) / pk["fps"] for c in cuts}
        lost = [t for t in times(text) if min(abs(t - e) for e in edge) > TOL]
        row("times from Blender", ok(not lost), "no beat in Blender for: " + ", ".join(f"{t} s" for t in lost) + ". Put a marker on the timeline or take the time out of the text" if lost else f"{len(times(text))} times")

    if not d: row("motion map", "UNVERIFIED", "motion.json is missing"); row("people and cuts", "UNVERIFIED", "motion.json is missing")
    else:
        fails = ["{0}: {1} {2} at frame {3}".format(k, *msg.split("|")) for lvl, k, msg in motion_map.review(d) if lvl == "FAIL"]
        if d["end"] - d["start"] + 1 != pk["frames"]: fails.append(f'the map covers frames {d["start"]} to {d["end"]}, the clip has {pk["frames"]}')
        row("motion map", ok(not fails), "; ".join(fails))
        if not any(v.get("s") for v in d["tracks"].values()): row("people and cuts", "UNVERIFIED", "this motion.json has no picture positions: read the scene again with the current motion_map.py")
        else:
            seen, said = {a: sorted(w) for a, w in motion_map.people_per_shot(d).items()}, {s["from_f"]: sorted(s["people"]) for s in pk.get("shots", [])}
            diff = [f"shot from frame {a}: Blender shows {seen.get(a, 'no shot')}, the package says {said.get(a, 'nothing')}" for a in sorted(set(seen) | set(said)) if seen.get(a) != said.get(a)]
            row("people and cuts", ok(not diff), "; ".join(diff) or "cuts at " + (", ".join(f"F{c}" for c in cuts) or "none"))

    lines = pk.get("lines", []); l2 = {l.get("speaker") for l in lines if l.get("lip") == "L2"}; why = []
    if any(l.get("lip") not in ("L0", "L1", "L2") for l in lines): why.append("every line needs a lip class L0, L1 or L2")
    if len(l2) > 1: why.append(f"{len(l2)} speakers with a readable mouth in one generation; one at most")
    if l2 and pk.get("lip_pass", "none") in ("none", "model audio reference"): why.append("a readable mouth needs a named lip pass made with the approved audio; a sound file given to the model is not a lip lock")
    row("lip plan", ok(not why), "; ".join(why) or ("no line on the lips" if not any(l.get("lip") in ("L1", "L2") for l in lines) else "small mouths (L1) are not promised and not judged" if not l2 else f'lip pass: {pk["lip_pass"]}'))

    facts = {f.get("fact"): f for f in pk.get("facts", [])}; clash = [f'{k}: the text says "{f.get("prompt")}", ' + (f'the guide shows "{f["guide"]}", ' if f.get("guide") else "") + f'the pictures show "{f.get("references")}"' for k, f in facts.items() if not f.get("same")]
    gone = [k for k in NEED if k not in facts]
    body, shown = re.split(r"(?mi)^NEGATIVE", text)[0].lower(), str(facts.get("time of day", {}).get("references", "")).lower()
    odd = [w for w in DAY_WORDS if "time of day" in facts and re.search(rf"\b{w}\b", body) and not re.search(rf"\b{w}\b", shown)]
    if odd: clash.append(f'time of day: the text uses "{", ".join(odd)}", the pictures show "{shown}"')
    row("text against pictures", "FAIL" if clash else "UNVERIFIED" if gone else "PASS", "; ".join(clash) or ("not compared yet: " + ", ".join(gone) if gone else ""))

    refs = [f for f in pk["files"] if f.get("role") != "prompt"]; own = {}; why = []
    for f in refs:
        for o in f.get("owns") or []: own.setdefault(o.strip().lower(), []).append(f)
    why += [f'{o}: owned by {" and ".join(f["file"] for f in fs)}' for o, fs in own.items() if len(fs) > 1]
    why += [f'{f["file"]} owns {o}, which belongs to the guide video' for o, fs in own.items() if o in GUIDE_ONLY for f in fs if f.get("role") != "video"]
    bare = [f["file"] for f in refs if not f.get("owns")]
    row("one job per reference", "FAIL" if why else "UNVERIFIED" if bare else "PASS", "; ".join(why) or ("no job written for: " + ", ".join(bare) if bare else ""))

    guide = next((f.get("sha256") for f in pk["files"] if f.get("role") == "video"), None); stills = [f for f in pk["files"] if f.get("role") in ("image", "start_image", "end_image")]
    stale, unsaid = [f["file"] for f in stills if f.get("guide_frame") is not None and f.get("guide_sha256") != guide], [f["file"] for f in stills if "guide_frame" not in f]
    row("stills from this guide", "FAIL" if stale else "UNVERIFIED" if unsaid else "PASS",
        "made from another version of the guide: " + ", ".join(stale) + ". Make them again from a frame of the guide that is sent, or crop the people out" if stale
        else "no guide frame written for: " + ", ".join(unsaid) + ". Write the frame each still was made from, or null for a character card or an empty place" if unsaid else "")

    lock = pk.get("lock")
    if not lock: row("lock", "UNVERIFIED", "no lock row: say which locked row this is, or that it is a lab test")
    elif not lock.get("same_as_lock"): row("lock", "TEST ONLY", f'lab test, not the locked shot ({lock.get("frames")} frames in {lock.get("source")}, {pk["frames"]} here). {lock.get("note", "")}'.strip())
    else: row("lock", ok(lock.get("frames") == pk["frames"]), f'{lock.get("source")}: {lock.get("frames")} frames, package {pk["frames"]}')

    cmp = pk.get("compare")
    if cmp:
        other = (folder / cmp["to"]).resolve(); a, b = variables(json.loads(other.read_text(encoding="utf-8")), other.parent), variables(pk, folder)
        changed = sorted(k for k in a if a[k] != b[k]); one = cmp.get("one_variable")
        row("one variable", ok(not one or changed == [one]), "changed: " + (", ".join(changed) or "nothing") + ("" if not one or changed == [one] else f". Only {one} may change; with more, the result does not say what caused the difference"))

    rf = folder / pk.get("review", "review.json")
    if not rf.is_file(): row("second reviewer", "UNVERIFIED", "review.json is missing: someone who did not make the package looks at it first")
    else:
        r = json.loads(rf.read_text(encoding="utf-8")); why = []
        if not r.get("reviewer") or r.get("reviewer") == pk.get("maker"): why.append("the reviewer is the maker")
        if r.get("manifest") != sha(folder / "package.json"): why.append("the package changed after the review")
        if r.get("verdict") != "PASS": why.append(f'reviewer verdict {r.get("verdict")}')
        row("second reviewer", ok(not why), "; ".join(why) or str(r.get("reviewer")))
    if pk.get("schema")==2:
        tags=[f.get("tag","").lower() for f in pk["files"] if f.get("tag")]
        row("unique tags",ok(len(tags)==len(set(tags))),"no duplicate tag")
        if pk.get("model")=="happy_wan":
            try:
                durations=[float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(folder/f["file"])])) for f in pk["files"] if f["role"]=="video"]
                row("reference duration",ok(bool(durations) and sum(durations)<=45 and abs(durations[0]-secs)<=.5/pk["fps"]),str(durations))
            except (OSError,subprocess.SubprocessError,ValueError):
                row("reference duration","UNVERIFIED","cannot probe guide")
        import lock_cast
        lock_cast.strict(pk,folder,d,text,row)
    return rows


def beats(motion, wav=None, at_f=1):
    import motion_map, lip_table
    d = json.loads(Path(motion).read_text(encoding="utf-8")); fps, t = d["fps"], lambda f: round((f - d["start"]) / d["fps"], 2)
    rows = [[t(c), t(c), "camera", "cut", "camera"] for c in motion_map.find_cuts(d)] + [[t(f), t(f), "", name, "marker"] for f, name in d.get("markers", [])]
    rows += [[r["from_s"], r["to_s"], r["id"], r["do"], "motion"] for r in motion_map.table(d)]
    if wav: rows += [[t(a), t(b + 1), "voice", f"phrase {i}", "audio"] for i, (a, b, *_) in enumerate(lip_table.segments(lip_table.envelope(wav), 100, fps, at_f + d["start"] - 1), 1)]
    out = Path(motion).parent / "beats.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as f: w = csv.writer(f); w.writerow(["start_s", "end_s", "who", "what", "source"]); w.writerows(sorted(rows, key=lambda r: (r[0], r[1])))
    return out, len(rows)


def main(a):
    sys.stdout.reconfigure(encoding="utf-8")
    at_f = int(a.pop(a.index("--at-f") + 1)) if "--at-f" in a else 1
    a = [x for x in a if x != "--at-f"]
    if len(a) >= 2 and a[0] == "beats" and Path(a[1]).is_file(): print(*beats(a[1], a[2] if len(a) > 2 else None, at_f)); return 0
    if len(a) == 2 and a[0] == "hash" and (Path(a[1]) / "package.json").is_file():
        p = Path(a[1]) / "package.json"; pk = json.loads(p.read_text(encoding="utf-8"))
        for f in pk["files"]: f["sha256"] = sha(Path(a[1]) / f["file"])
        p.write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8"); print("hashed", len(pk["files"]), "files; an older review.json no longer matches"); return 0
    if len(a) != 1 or not (Path(a[0]) / "package.json").is_file(): print(__doc__); return 2
    rows = gate(a[0])
    with (Path(a[0]) / "gate.csv").open("w", encoding="utf-8-sig", newline="") as f: w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    for r in rows: print(r["verdict"], "|", r["check"], "|", r["note"])
    v = [r["verdict"] for r in rows]; res = "FAIL" if "FAIL" in v else "UNVERIFIED" if "UNVERIFIED" in v else "PASS"
    print("RESULT", res, "(TEST ONLY: not the locked shot)" if "TEST ONLY" in v else ""); return {"PASS": 0, "FAIL": 1, "UNVERIFIED": 3}[res]


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
