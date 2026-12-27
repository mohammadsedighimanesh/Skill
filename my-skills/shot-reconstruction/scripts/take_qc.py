"""Numeric gate for one generated take. Run it before anyone writes "checked", shows the take or grades it.

   python -B take_qc.py TAKE.mp4 PLAN.json [OUT_DIR] [--sheet 12]

PLAN.json  {"fps": 24, "frames": 288, "width": 1920, "height": 1080, "cuts_f": [217], "audio": true}
  Frames are counted from 1, like Blender: time = (frame - 1) / fps. cuts_f = first frame of every new shot.
  Optional: "cut_tol_f" (default 1), "extra_frames_ok" (default 2: models often return one frame more).
  Optional: "background": {"take_box": [x0,y0,x1,y1], "frames": [a,b], "jump": .003,
                           "guide": "GUIDE.mp4", "guide_box": [x0,y0,x1,y1], "tol_width": .005}
    Boxes are shares of the picture (0-1) around a part WITHOUT people that keeps still in the world: a ridge, a rock.
    It says whether that part moves as one piece, and how far it travels in the take beside the guide (camera follow).
    "guide" is read from the folder of PLAN.json. Without "tol_width" (the owner's number) camera follow stays UNVERIFIED.
Checks  frame rate, frame count, size, audio stream, every planned cut within the tolerance, no unplanned cut, no repeated frame, optional background.
Writes  OUT_DIR/take_qc.csv and take_qc.json (with the sha256 of the take). --sheet N also writes sheets of every Nth frame.
Exit    0 PASS, 1 FAIL, 2 bad input, 3 nothing failed but a background row is UNVERIFIED.
The tolerances are this project's proposals, not a standard; the owner may change them in PLAN.json.
It measures numbers only. People count, faces, weight of props and lips are judged from the sheets and from lip_table.py
by a reviewer who did not make the take. A repeated frame inside a shot that should move is a FAIL even when the eye misses it.
"""
import csv, hashlib, json, statistics, subprocess, sys
from pathlib import Path

REPEAT, FLOOR, CUT, CUT_MIN = .15, .3, 6.0, 12.0   # share of the local median, lowest median that counts as motion, cut factor, lowest cut difference (0-255)


def _local(d, i, w):
    near = d[max(0, i - w):i] + d[i + 1:i + 1 + w]
    return statistics.median(near) if near else 0.0


def repeated(d, w=6):
    """Frames (from 1) that show the previous picture again. d[j] = difference between frame j+1 and frame j+2."""
    return [j + 2 for j in range(len(d)) if _local(d, j, w) > FLOOR and d[j] < REPEAT * _local(d, j, w)]


def cuts(d, w=12):
    """First frame (from 1) of every new shot."""
    return [j + 2 for j in range(len(d)) if d[j] > max(CUT_MIN, CUT * _local(d, j, w))]


def diffs(path, size=(640, 360)):
    import cv2, numpy as np
    c, prev, d, n = cv2.VideoCapture(str(path)), None, [], 0
    while True:
        ok, f = c.read()
        if not ok: break
        g = cv2.cvtColor(cv2.resize(f, size), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is not None: d.append(float(abs(g - prev).mean()))
        prev, n = g, n + 1
    c.release(); return d, n


def probe(path):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)], capture_output=True, text=True).stdout or "{}")
    v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
    a, b = (v.get("avg_frame_rate") or "0/1").split("/")
    return {"fps": round(float(a) / float(b or 1), 3) if float(b or 1) else 0.0, "width": v.get("width"), "height": v.get("height"),
            "audio": any(s.get("codec_type") == "audio" for s in j.get("streams", []))}


def judge(m, plan):
    tol, extra = plan.get("cut_tol_f", 1), plan.get("extra_frames_ok", 2)
    want, got = sorted(plan.get("cuts_f", [])), sorted(m["cuts_f"])
    cut_ok = len(want) == len(got) and all(abs(a - b) <= tol for a, b in zip(want, got))
    t = lambda f: round((f - 1) / plan["fps"], 3)
    row = lambda c, p, g, ok, note="": {"check": c, "plan": p, "measured": g, "verdict": "PASS" if ok else "FAIL", "note": note}
    return evidence(plan)+[row("frame rate", plan["fps"], m["fps"], abs(m["fps"] - plan["fps"]) < .01),
            row("frame count", plan["frames"], m["frames"], 0 <= m["frames"] - plan["frames"] <= extra, "extra frames are cut off in the edit"),
            row("size", f'{plan["width"]}x{plan["height"]}', f'{m["width"]}x{m["height"]}', (m["width"], m["height"]) == (plan["width"], plan["height"])),
            row("audio stream", plan.get("audio", False), m["audio"], m["audio"] or not plan.get("audio", False)),
            row("cut", " ".join(f"F{f} ({t(f)} s)" for f in want) or "none", " ".join(f"F{f} ({t(f)} s)" for f in got) or "none", cut_ok,
                f"first frame of each new shot, tolerance {tol} frame"),
            row("repeated frames", 0, len(m["repeated_f"]), not m["repeated_f"], " ".join(f"F{f}" for f in m["repeated_f"]))]


def _follow(path, box, a, b, w=960):
    """Steps (frame, dx, dy, share of points that agree) and total (dx, dy, size) of one box, in shares of the picture width."""
    import cv2, numpy as np
    cap, i, prev, first, live, steps, last = cv2.VideoCapture(str(path)), 0, None, None, None, [], 0
    lk = lambda p, g, q: cv2.calcOpticalFlowPyrLK(p, g, q, None, winSize=(21, 21))
    while True:
        ok, f = cap.read(); i += 1
        if not ok or (b and i > b): break
        if i < a: continue
        g = cv2.cvtColor(cv2.resize(f, (w, round(w * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY); last = i
        x0, y0, x1, y1 = (round(v * k) for v, k in zip(box, (w, g.shape[0], w, g.shape[0])))
        mask = np.zeros_like(g); mask[y0:y1, x0:x1] = 255
        mid = np.array([(x0 + x1) / 2, (y0 + y1) / 2, 1.0])
        if prev is not None:
            q = cv2.goodFeaturesToTrack(prev, 200, .01, 5, mask=mask) if prev[y0:y1, x0:x1].std() > 3 else None
            if q is None or len(q) < 12: cap.release(); return None, None, last
            n, st, _ = lk(prev, g, q); st = st[:, 0] == 1
            M, inl = cv2.estimateAffinePartial2D(q[st], n[st], ransacReprojThreshold=1.0) if st.sum() >= 4 else (None, None)
            d = (M @ mid - mid[:2]) / w if M is not None else np.zeros(2)
            steps.append((i, float(d[0]), float(d[1]), float(inl.sum()) / len(q) if M is not None else 0.0))
            if first is None: first, live, good = q, q, np.ones(len(q), bool)
            live, st, _ = lk(prev, g, live); good &= st[:, 0] == 1
        prev = g
    cap.release()
    if not steps: return None, None, last
    M = cv2.estimateAffinePartial2D(first[good], live[good], ransacReprojThreshold=1.5)[0] if good.sum() >= 12 else None
    return steps, None if M is None else (*((M @ mid - mid[:2]) / w).tolist(), float(np.hypot(M[0, 0], M[1, 0]))), last


def foot_stance(shoe, ground, confidence, tolerance_px, metres_per_px=None):
    import math
    if confidence<.8 or len(shoe)!=len(ground) or len(shoe)<2: return "UNVERIFIED",None,None
    rel=[(x-u,y-v) for (x,y),(u,v) in zip(shoe,ground)]
    slip=max(math.dist(p,rel[0]) for p in rel)
    return ("PASS" if slip<=tolerance_px else "FAIL"),slip,(slip*metres_per_px if metres_per_px else None)


def evidence(plan):
    rows=[]
    def add(name,v,note):
        rows.append(dict(check=name,plan="per person",measured="",verdict=v,note=note))
    for k in plan.get("people",[]):
        for field in ("left","right","back","strap","identity","step"):
            r=plan.get("votes",{}).get(k,{}).get(field,{})
            ok=(r.get("reviewer") and r.get("position_checked") and r.get("visible")
                and 1<=r.get("frame",0)<=plan["frames"] and r.get("verdict") in ("PASS","FAIL"))
            add(k+" "+field,r["verdict"] if ok else "UNVERIFIED",str(r))
    for c in plan.get("stances",[]):
        v,px,m=foot_stance(**c["samples"])
        add(c["id"]+" stance",v,f"{px} px; {m} m")
    return rows


def crops(path,plan,out):
    import cv2,re
    out=Path(out)/"crops"
    cap=cv2.VideoCapture(str(path))
    step=min(8,max(6,plan.get("crop_step",6)))
    wanted={1,plan["frames"],*plan.get("contact_frames",[]),*plan.get("crossing_frames",[])}
    for i in range(1,plan["frames"]+1):
        ok,img=cap.read()
        if not ok: break
        if i not in wanted and (i-1)%step: continue
        h,w=img.shape[:2]
        for k,b in plan.get("boxes",{}).get(str(i),{}).items():
            if not re.fullmatch("[A-Za-z0-9_-]+",k): raise ValueError("unsafe id")
            l,t,r,u=[max(0,min(n,round(v*n))) for v,n in zip(b,[w,h,w,h])]
            if r-l<3 or u-t<3: continue
            (out/k).mkdir(parents=True,exist_ok=True)
            tile=cv2.resize(img[t:u,l:r],(max(1,round((r-l)*360/(u-t))),360))
            cv2.imencode(".jpg",tile)[1].tofile(str(out/k/f"{i:04}.jpg"))
    cap.release()


def camera_metrics(gt,total):
    import math
    ref=math.hypot(*gt[:2]); got=math.hypot(*total[:2])
    ratio=got/ref if ref>.003 else None
    direction="absolute" if ratio is None else "forward" if sum(a*b for a,b in zip(gt[:2],total[:2]))>0 else "reverse"
    return ratio,direction,total[2]-gt[2]


def background(take, plan):
    boxes=plan.get("layers",[])
    if plan.get("moving_camera") and (len({o.get("depth") for o in boxes if o.get("depth")})<2 or
        len({tuple(o["take_box"]) for o in boxes})<2 or any(not o.get("guide") for o in boxes)):
        return [dict(check="camera layers",plan="two depths with guide",measured="",verdict="UNVERIFIED",note="missing depth evidence")]
    if boxes:
        rows=[]
        for o in boxes:
            for r in _layer(take,dict(plan,background=o)):
                r["check"]=str(o["depth"])+" "+r["check"]
                rows.append(r)
        return rows
    return _layer(take,plan)


def _layer(take, plan):
    """Rows for the optional "background" entry of PLAN.json; no entry, no rows."""
    o = plan.get("background")
    if not o: return []
    a, b = o.get("frames") or (1, 0); inside = [c for c in plan.get("cuts_f", []) if c > a and (not b or c <= b)]
    if inside: raise ValueError(f"background frames contain the cut at F{inside[0]}: give the frames of one shot")
    jump, tol = o.get("jump", .003), o.get("tol_width")
    row = lambda c, p, g, v, note="": {"check": c, "plan": p, "measured": g, "verdict": v, "note": note}
    steps, total, last = _follow(take, o["take_box"], a, b)
    if steps is None: return [row("background jump", "one piece", "not measurable", "UNVERIFIED", "too little detail in take_box; choose another part or look at the frames")]
    near = lambda k, j: _local([s[k] for s in steps], j, 6)
    bad = [s[0] for j, s in enumerate(steps) if s[3] < .6 or ((s[1] - near(1, j)) ** 2 + (s[2] - near(2, j)) ** 2) ** .5 > jump]
    rows = [row("background jump", "one piece", f"{len(bad)} jumps, F{a}-F{last}", "FAIL" if bad else "PASS", " ".join(f"F{f}" for f in bad))]
    if not o.get("guide"): return rows
    gs, gt, gl = _follow(o["guide"], o["guide_box"], a, last)
    say = lambda t: f"{t[0] * 100:+.1f}% {t[1] * 100:+.1f}% of width, size x{t[2]:.3f}" if t else "not measurable"
    if bad or not total or not gt or gl != last or (b and last!=b) or (gs and any(x[3]<.6 for x in gs)):
        return rows + [row("camera against guide", say(gt), say(total), "UNVERIFIED", f"background jumps, too little detail, or the guide ends at F{gl}")]
    off = max(((total[0] - gt[0]) ** 2 + (total[1] - gt[1]) ** 2) ** .5, abs(total[2] - gt[2]) * (o["take_box"][2] - o["take_box"][0]) / 2)
    v = "UNVERIFIED" if tol is None else "PASS" if off <= tol else "FAIL"
    ratio,direction,scale=camera_metrics(gt,total)
    warn=ratio is not None and not .8<=ratio<=1.25
    if direction=="reverse": v="FAIL"
    if warn and v=="PASS": v="UNVERIFIED"
    if o.get("scale_tol") is not None and abs(scale)>o["scale_tol"]: v="FAIL"
    rows.append(row("camera diagnostics","0.8-1.25 advisory",str(ratio),v,f"{direction}, scale delta={scale:.5f}, warning={warn}"))
    return rows + [row("camera against guide", say(gt), say(total), v, f"difference {off * 100:.1f}% of width; " + ("no owner tolerance (tol_width)" if tol is None else f"tolerance {tol * 100:.1f}%"))]


def sheets(path, out, step, fps, cols=4, width=480):
    import cv2, numpy as np
    c, i, tiles, k = cv2.VideoCapture(str(path)), 0, [], 0
    def flush():
        nonlocal tiles, k
        if not tiles: return
        while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
        k += 1; cv2.imwrite(str(out / f"sheet_{k:02d}.jpg"), np.vstack([np.hstack(tiles[r:r + cols]) for r in range(0, len(tiles), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88]); tiles = []
    while True:
        ok, f = c.read()
        if not ok: break
        if i % step == 0:
            f = cv2.resize(f, (width, round(width * f.shape[0] / f.shape[1])))
            for col, th in (((0, 0, 0), 4), ((0, 255, 255), 2)): cv2.putText(f, f"F{i + 1}  {i / fps:.2f}s", (8, 26), cv2.FONT_HERSHEY_SIMPLEX, .7, col, th, cv2.LINE_AA)
            tiles.append(f)
            if len(tiles) == cols * 4: flush()
        i += 1
    flush(); c.release(); return k


def main(a):
    step = int(a[a.index("--sheet") + 1]) if "--sheet" in a else 0
    a = [x for i, x in enumerate(a) if x != "--sheet" and (i == 0 or a[i - 1] != "--sheet")]
    if len(a) < 2 or not Path(a[0]).is_file() or not Path(a[1]).is_file(): print(__doc__); return 2
    take, plan = Path(a[0]), json.loads(Path(a[1]).read_text(encoding="utf-8")); out = Path(a[2]) if len(a) > 2 else take.parent
    out.mkdir(parents=True, exist_ok=True); d, n = diffs(take); m = probe(take); m.update(frames=n, cuts_f=cuts(d), repeated_f=repeated(d))
    if plan.get("background", {}).get("guide"): plan["background"]["guide"] = str(Path(a[1]).resolve().parent / plan["background"]["guide"])
    for o in plan.get("layers",[]):
        if o.get("guide"): o["guide"]=str(Path(a[1]).resolve().parent/o["guide"])
    if plan.get("boxes"): crops(take,plan,out)
    try: rows = judge(m, plan) + background(take, plan)
    except (ValueError, KeyError) as e: print("BAD INPUT", e); return 2
    seen = {r["verdict"] for r in rows}; result = "FAIL" if "FAIL" in seen else "UNVERIFIED" if "UNVERIFIED" in seen else "PASS"
    with (out / "take_qc.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    (out / "take_qc.json").write_text(json.dumps({"take": take.name, "sha256": hashlib.sha256(take.read_bytes()).hexdigest(), "plan": plan, "measured": m,
                                                 "result": result}, ensure_ascii=False, indent=1), encoding="utf-8")
    if step: print("sheets", sheets(take, out, step, plan["fps"]))
    for r in rows: print(r["verdict"], r["check"], "| plan", r["plan"], "| measured", r["measured"], "|", r["note"])
    print("RESULT", result); return {"PASS": 0, "FAIL": 1, "UNVERIFIED": 3}[result]


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
