"""Mouth against the approved voice, phrase by phrase. The only evidence that may be called a lip check.

   python -B lip_table.py voice DIALOGUE.wav [--fps 24] [--at-f 1]
        prints every phrase of the approved audio as it sits in the shot: first and last voiced frame and second.
   python -B lip_table.py strip TAKE.mp4 ROI.json FROM_F TO_F OUT.jpg [--audio DIALOGUE.wav] [--at-f 1]
        one enlarged tile of the mouth for every frame, with the loudness of the approved audio under it.
        ROI.json: [{"f": 95, "x": 1410, "y": 402, "half": 28}, ...]  centre and half size in pixels, interpolated between the keys.
   python -B lip_table.py check EVENTS.csv [--tol 2] [--min-px 16] [--fps 24]
        EVENTS.csv: line,speaker,lip,audio_start_f,audio_end_f,mouth_first_f,mouth_last_f,mouth_px,note
        lip: L0 speech off the lips (not measured), L1 small visible mouth, L2 readable mouth.
        mouth_first_f / mouth_last_f: read from the strip by a reviewer; "none" if the mouth never moves; empty if it cannot be read.
        Writes lip_table.csv beside it. Exit 0 all IN, 1 any OUT, 3 no OUT but something UNVERIFIED.

Frames are counted from 1: time = (frame - 1) / fps. Negative offset = the mouth moves before the voice.
Comparing the model's audio with the approved audio says nothing about the mouth and is never written as a lip result.
A loudness edge does not name the speaker or the sound; this tool only compares when the mouth starts and stops.
Below about 60 pixels of mouth width the shape of the lips cannot be judged at all; say so in the report.
The 2-frame tolerance is this project's proposal, not a standard.
"""
import csv, subprocess, sys
from pathlib import Path


def envelope(path, rate=100):
    """Loudness in dB, `rate` values per second."""
    import numpy as np
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    h = 16000 // rate; n = len(x) // h
    return [float(20 * np.log10(np.sqrt((x[i * h:(i + 1) * h] ** 2).mean()) + 1e-9)) for i in range(n)]


def segments(e, rate, fps=24, at_f=1, gap=.25, floor=-30.0, least=.08):
    """Phrases as (first frame, last frame, start second, end second). floor is dB below the loudest point."""
    top = max(e); on = [v > top + floor for v in e]; out, s = [], None
    for i, v in enumerate(on + [False] * int(gap * rate + 1)):
        if v and s is None: s = i
        if v: last = i
        if s is not None and not v and i - last >= gap * rate:
            if (last + 1 - s) / rate >= least: out.append((s / rate, (last + 1) / rate))
            s = None
    f = lambda t, end=False: at_f + (int(round(t * fps)) - (1 if end else 0))
    return [(f(a), f(b, True), round(a, 3), round(b, 3)) for a, b in out]


def check(rows, tol=2, min_px=16, fps=24):
    num = lambda v: int(float(v)) if str(v).strip().lstrip("-").replace(".", "", 1).isdigit() else None
    out, seen = [], {}
    for r in rows:
        a0, a1, m0, m1, px = num(r.get("audio_start_f")), num(r.get("audio_end_f")), num(r.get("mouth_first_f")), num(r.get("mouth_last_f")), num(r.get("mouth_px"))
        o = dict(r); o.update(start_off_f="", end_off_f="", start_off_ms="", end_off_ms=""); note = [r.get("note", "")] if r.get("note") else []
        if str(r.get("lip", "")).upper() == "L0": o["verdict"] = "N/A"; note.append("speech off the lips")
        elif str(r.get("mouth_first_f", "")).strip().lower() == "none": o["verdict"] = "OUT"; note.append("the mouth does not move under this phrase")
        elif None in (a0, a1, m0, m1) or (px is not None and px < min_px):
            o["verdict"] = "UNVERIFIED"; note.append("mouth too small to read" if px is not None and px < min_px else "mouth or audio frames missing")
        else:
            s, e = m0 - a0, m1 - a1
            o.update(start_off_f=s, end_off_f=e, start_off_ms=round(s * 1000 / fps), end_off_ms=round(e * 1000 / fps), verdict="IN" if abs(s) <= tol and abs(e) <= tol else "OUT")
            first = seen.setdefault(r.get("speaker"), s)
            if abs(s - first) > tol: note.append(f"drift inside this speaker's lines: {first:+d} to {s:+d} frames; one shift of the whole voice cannot fix it")
        o["note"] = "; ".join(note); out.append(o)
    return out


def strip(take, roi, f0, f1, out, env=None, rate=100, at_f=1, fps=24, cols=12, tile=160):
    import cv2, numpy as np
    keys = sorted(roi, key=lambda k: k["f"]); ks = [k["f"] for k in keys]
    at = lambda f, n: float(np.interp(f, ks, [k[n] for k in keys]))
    c = cv2.VideoCapture(str(take)); c.set(cv2.CAP_PROP_POS_FRAMES, f0 - 1); tiles = []
    top = max(env) if env else 0
    for f in range(f0, f1 + 1):
        ok, img = c.read()
        if not ok: break
        h = int(at(f, "half")); x, y = int(at(f, "x")) - h, int(at(f, "y")) - h
        x, y = max(0, min(img.shape[1] - 2 * h, x)), max(0, min(img.shape[0] - 2 * h, y))
        t = cv2.resize(img[y:y + 2 * h, x:x + 2 * h], (tile, tile), interpolation=cv2.INTER_CUBIC); bar = np.full((14, tile, 3), 30, np.uint8)
        if env:
            a, b = int((f - at_f) / fps * rate), int((f - at_f + 1) / fps * rate) + 1
            lvl = max(env[a:b]) if 0 <= a < len(env) else -99
            cv2.rectangle(bar, (2, 2), (2 + int(max(0, min(1, (lvl - (top - 36)) / 36)) * (tile - 4)), 11), (0, 220, 0), -1)
        t = np.vstack([t, bar])
        for col, th in (((0, 0, 0), 3), ((0, 255, 255), 1)): cv2.putText(t, f"F{f} {(f - 1) / fps:.2f}", (3, 15), cv2.FONT_HERSHEY_SIMPLEX, .48, col, th, cv2.LINE_AA)
        tiles.append(t)
    c.release()
    while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(str(out), np.vstack([np.hstack(tiles[r:r + cols]) for r in range(0, len(tiles), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 92]); return len(tiles)


def main(a):
    import json
    def opt(name, default, kind=float):
        if name in a: i = a.index(name); v = kind(a[i + 1]); del a[i:i + 2]; return v
        return default
    fps, at_f, tol, min_px, audio = opt("--fps", 24.0), opt("--at-f", 1, int), opt("--tol", 2, int), opt("--min-px", 16, int), opt("--audio", None, str)
    if len(a) == 2 and a[0] == "voice":
        for i, (f0, f1, s0, s1) in enumerate(segments(envelope(a[1]), 100, fps, at_f), 1): print(f"phrase {i}: F{f0} to F{f1}   {s0:.2f} to {s1:.2f} s of the file   ({(f0 - 1) / fps:.2f} to {f1 / fps:.2f} s of the shot)")
        return 0
    if len(a) == 6 and a[0] == "strip":
        print("tiles", strip(a[1], json.loads(Path(a[2]).read_text(encoding="utf-8")), int(a[3]), int(a[4]), a[5], envelope(audio) if audio else None, at_f=at_f, fps=fps)); return 0
    if len(a) == 2 and a[0] == "check":
        sys.stdout.reconfigure(encoding="utf-8")
        with open(a[1], encoding="utf-8-sig", newline="") as f: res = check(list(csv.DictReader(f)), tol, min_px, fps)
        with (Path(a[1]).parent / "lip_table.csv").open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, res[0].keys()); w.writeheader(); w.writerows(res)
        for r in res: print(r["verdict"], r.get("line"), r.get("speaker"), "start", r["start_off_f"], "end", r["end_off_f"], "|", r["note"])
        v = [r["verdict"] for r in res]; n = lambda k: v.count(k)
        print(f"RESULT in {n('IN')} / out {n('OUT')} / unverified {n('UNVERIFIED')} / off the lips {n('N/A')}, tolerance {tol} frames")
        return 1 if n("OUT") else 3 if n("UNVERIFIED") else 0
    print(__doc__); return 2


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
