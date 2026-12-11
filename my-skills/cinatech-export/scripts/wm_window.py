r"""Find where the watermark may show: not over the CinaTech logo at the start, not over the end card.

  python wm_window.py <film.mp4>   -> {"wm_start": 7.6, "wm_end": 449.1, "logo": true, "end_card": true}

Logo: the film's first seconds are compared with the CinaTech logo clip (assets/logo/cinatech-logo-sting.mp4).
End card: a still, dark image that lasts to the end (>= 4 s) found with freezedetect on the last 60 s.
Brand guide: watermark is off on the logo and on the end card.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402

LOGO = C.ASSETS / "logo" / "cinatech-logo-sting.mp4"
DEFAULT_START = 0.8   # first fade-in when the film has no logo intro
AFTER_LOGO = 0.8      # start this long after the logo ends
BEFORE_CARD = 1.0     # end this long before the end card is fully up


def frame(path, t, w=64, h=36):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1",
                          "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).astype(np.float32) if len(raw) == w * h else None


def logo_end(src):
    if not LOGO.exists():
        return None
    ld = C.probe(LOGO)["duration"]
    diffs = []
    for t in (1.0, 2.5, ld - 1.0):
        a, b = frame(src, t), frame(LOGO, t)
        if a is None or b is None:
            return None
        diffs.append(float(np.abs(a - b).mean()))
    return ld if max(diffs) < 12 else None


def end_card_start(src, duration):
    st = max(0.0, duration - 60)
    err = subprocess.run(["ffmpeg", "-v", "info", "-ss", f"{st:.3f}", "-i", str(src), "-an",
                          "-vf", "freezedetect=n=0.003:d=4", "-f", "null", "-"], capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", err)]
    if not starts or len(ends) == len(starts):   # last freeze must run to the end
        return None
    t0 = st + starts[-1]
    f = frame(src, min(duration - 0.5, t0 + 1))
    if f is None or f.mean() > 70:                # end cards are dark (#0E0D14)
        return None
    return t0


def window(src):
    d = C.probe(src)["duration"]
    le = logo_end(src)
    ec = end_card_start(src, d)
    start = le + AFTER_LOGO if le else DEFAULT_START
    end = ec - BEFORE_CARD if ec else d
    return {"wm_start": round(start, 2), "wm_end": round(end, 2), "logo": bool(le), "end_card": bool(ec),
            "duration": round(d, 2)}


if __name__ == "__main__":
    print(json.dumps(window(sys.argv[1]), ensure_ascii=False))
