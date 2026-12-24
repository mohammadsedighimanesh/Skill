"""Numeric gate for one generated take. Run it before anyone writes "checked", shows the take or grades it.

   python -B take_qc.py TAKE.mp4 PLAN.json [OUT_DIR] [--sheet 12]

PLAN.json  {"fps": 24, "frames": 288, "width": 1920, "height": 1080, "cuts_f": [217], "audio": true}
  Frames are counted from 1, like Blender: time = (frame - 1) / fps. cuts_f = first frame of every new shot.
  Optional: "cut_tol_f" (default 1), "extra_frames_ok" (default 2: models often return one frame more).
Checks  frame rate, frame count, size, audio stream, every planned cut within the tolerance, no unplanned cut, no repeated frame.
Writes  OUT_DIR/take_qc.csv and take_qc.json (with the sha256 of the take). --sheet N also writes sheets of every Nth frame.
Exit    0 PASS, 1 FAIL, 2 bad input.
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
    return [row("frame rate", plan["fps"], m["fps"], abs(m["fps"] - plan["fps"]) < .01),
            row("frame count", plan["frames"], m["frames"], 0 <= m["frames"] - plan["frames"] <= extra, "extra frames are cut off in the edit"),
            row("size", f'{plan["width"]}x{plan["height"]}', f'{m["width"]}x{m["height"]}', (m["width"], m["height"]) == (plan["width"], plan["height"])),
            row("audio stream", plan.get("audio", False), m["audio"], m["audio"] or not plan.get("audio", False)),
            row("cut", " ".join(f"F{f} ({t(f)} s)" for f in want) or "none", " ".join(f"F{f} ({t(f)} s)" for f in got) or "none", cut_ok,
                f"first frame of each new shot, tolerance {tol} frame"),
            row("repeated frames", 0, len(m["repeated_f"]), not m["repeated_f"], " ".join(f"F{f}" for f in m["repeated_f"]))]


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
    rows = judge(m, plan); bad = any(r["verdict"] == "FAIL" for r in rows)
    with (out / "take_qc.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    (out / "take_qc.json").write_text(json.dumps({"take": take.name, "sha256": hashlib.sha256(take.read_bytes()).hexdigest(), "plan": plan, "measured": m,
                                                 "result": "FAIL" if bad else "PASS"}, ensure_ascii=False, indent=1), encoding="utf-8")
    if step: print("sheets", sheets(take, out, step, plan["fps"]))
    for r in rows: print(r["verdict"], r["check"], "| plan", r["plan"], "| measured", r["measured"], "|", r["note"])
    print("RESULT", "FAIL" if bad else "PASS"); return int(bad)


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
