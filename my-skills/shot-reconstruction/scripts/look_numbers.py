"""Numbers of a picture's look, per shot, 8-bit video scale. Read-only.
python -B look_numbers.py FILE FIRST-LAST [FIRST-LAST ...] [--crop W:H:X:Y]   (frames from 1, crop away black bars)
Prints the median of each value: YLOW/YHIGH = dark and bright end (10/90 %), YAVG = brightness, SATAVG = colour strength, UAVG/VAVG = blue/red balance (128 = neutral)."""
import statistics, subprocess, sys

KEYS = ["YLOW", "YAVG", "YHIGH", "SATAVG", "UAVG", "VAVG"]


def measure(path, crop=None):
    vf = (f"crop={crop}," if crop else "") + "format=yuv420p,signalstats,metadata=print:file=-"
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-fps_mode", "passthrough", "-vf", vf, "-f", "null", "-"], capture_output=True, text=True, check=True).stdout
    d = {k: [] for k in KEYS}
    for line in out.splitlines():
        k, _, v = line.partition("signalstats.")[2].partition("=")
        if k in d: d[k].append(float(v))
    return d


if __name__ == "__main__":
    a = sys.argv[1:]; crop = None
    if "--crop" in a: i = a.index("--crop"); crop = a[i + 1]; del a[i:i + 2]
    if len(a) < 2: sys.exit(__doc__)
    d = measure(a[0], crop); n = len(d["YAVG"])
    for r in a[1:]:
        x, y = map(int, r.split("-"))
        if not 1 <= x <= y <= n: sys.exit(f"{r}: the file has {n} frames")
        print(r, *(f"{k} {statistics.median(d[k][x - 1:y]):.1f}" for k in KEYS))
