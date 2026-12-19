r"""Smallest file that still looks right (user rule, 2026-12).

Measured on QC EP01 (3D animated storybook look, 24 fps), with VMAF against lossless samples:
  YouTube/site 1080p, x264 slow + tune animation:  CRF 16 = 9.9 Mb/s VMAF 98.6 · CRF 20 = 6.1 Mb/s VMAF 97.5
                                                    CRF 22 = 4.6 Mb/s VMAF 96.6
  Instagram 720p, two-pass, phone VMAF model:      230 k = 80-88 · 350 k = 90-95 · 500 k = 95-98 · 700 k = 98-100

Targets
  - YouTube/site: the highest CRF (smallest file) whose worst sample keeps VMAF >= 97 (no visible loss);
    YouTube re-encodes anyway, so a transparent upload is all that is needed.
  - Instagram film: the lowest bitrate whose worst sample keeps phone-VMAF >= 93; never above 48 MB
    (hard limit 50 MB). Short films land under 20 MB by themselves.
  - Teaser: same rule, never above 9.5 MB (owner's hard limit: under 10 MB).

  python quality.py yt  <film.mp4>            # prints the chosen CRF and the sample scores
  python quality.py ig  <film.mp4> [max_mb]   # prints the chosen bitrate, expected MB and scores
"""
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402

X264 = ["-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-pix_fmt", "yuv420p"]
YT_VMAF_MIN = 97.0
PHONE_VMAF_MIN = 93.0
IG_MAX_MB, TEASER_MAX_MB = 48.0, 9.5   # teaser: owner rule, under 10 MB
IG_SHORT_MAX_MB = 19.5                 # owner rule 2026-12-19: a film of 3 minutes or less, and every part, under 20 MB
IG_AUDIO_K, TEASER_AUDIO_K = 96, 128
MUX = 0.97                     # container overhead allowance when turning MB into a bitrate
NUL = "NUL" if sys.platform == "win32" else "/dev/null"
SAME = ["-fps_mode", "passthrough"]   # test encodes keep every frame 1:1 with the reference


def _run(cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8",
                          errors="replace")


def samples(src, work, n=3, sec=12, skip=None):
    """n lossless clips spread over the film (skipping the logo/end card), frame-exact for VMAF."""
    dur = C.probe(src)["duration"]
    a, b = skip if skip else (0.0, dur)
    b = min(b, dur) - sec
    if b <= a:
        a, b = 0.0, max(dur - sec, 0.0)
    out = []
    for k in range(n):
        t = a + (b - a) * (k + 1) / (n + 1)
        p = Path(work) / f"ref{k}.mp4"   # mp4, not mkv: mkv rounds timestamps and frames slip
        _run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", src, "-t", sec, "-an",
              "-c:v", "libx264", "-preset", "ultrafast", "-qp", "0", "-pix_fmt", "yuv420p", *SAME, p])
        out.append(p)
    return out


def vmaf(dist, ref, w, h, phone=False):
    model = ":model=version=vmaf_v0.6.1\\\\:enable_transform=true" if phone else ""
    g = (f"[0:v]scale={w}:{h}:flags=bicubic[d];[1:v]scale={w}:{h}:flags=lanczos[r];"
         f"[d][r]libvmaf=n_threads=8:n_subsample=2{model}")
    err = _run(["ffmpeg", "-hide_banner", "-i", dist, "-i", ref, "-lavfi", g, "-f", "null", "-"]).stderr
    m = re.search(r"VMAF score: ([\d.]+)", err)
    if not m:
        raise RuntimeError("VMAF failed (ffmpeg built without libvmaf?)\n" + err[-400:])
    return round(float(m.group(1)), 1)


def pick_crf(src, skip=None, crfs=(22, 21, 20, 19, 18)):
    """Highest CRF whose worst sample keeps VMAF >= YT_VMAF_MIN. Falls back to 18."""
    info = C.probe(src)
    w, h = info["width"], info["height"]
    with tempfile.TemporaryDirectory() as work:
        refs = samples(src, work, skip=skip)
        tried = {}
        for crf in crfs:
            scores = []
            for r in refs:
                d = Path(work) / f"yt{crf}_{r.stem}.mp4"
                _run(["ffmpeg", "-v", "error", "-y", "-i", r, *X264, *SAME, "-crf", crf, d])
                scores.append(vmaf(d, r, w, h))
            tried[crf] = scores
            if min(scores) >= YT_VMAF_MIN:
                return {"crf": crf, "vmaf": scores, "tried": tried}
    return {"crf": 18, "vmaf": tried.get(18), "tried": tried}


def _encode_2pass(src, dst, kbps, vf, log):
    base = ["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, *X264, *SAME, "-b:v", f"{kbps}k",
            "-passlogfile", log]
    _run(base + ["-pass", "1", "-an", "-f", "mp4", NUL])
    _run(base + ["-pass", "2", "-an", dst])


def mb_to_kbps(mb, dur, audio_k):
    return int(mb * 8e6 * MUX / dur / 1000 - audio_k)


def pick_bitrate(src, w, h, max_mb, audio_k, skip=None, vf_extra=""):
    """Lowest video bitrate (kb/s) whose worst sample keeps phone-VMAF >= PHONE_VMAF_MIN,
    capped so the whole file stays under max_mb. Binary search on the samples."""
    dur = C.probe(src)["duration"]
    cap = mb_to_kbps(max_mb, dur, audio_k)
    vf = f"{vf_extra}scale={w}:{h}:flags=lanczos"
    with tempfile.TemporaryDirectory() as work:
        refs = samples(src, work, skip=skip)
        cache = {}

        def score(k):
            if k not in cache:
                s = []
                for r in refs:
                    d = Path(work) / f"ig{k}_{r.stem}.mp4"
                    _encode_2pass(r, d, k, vf, str(Path(work) / f"pl{k}_{r.stem}"))
                    s.append(vmaf(d, r, w, h, phone=True))
                cache[k] = s
            return min(cache[k])

        lo, hi = 150, max(cap, 151)
        if score(hi) < PHONE_VMAF_MIN:          # even the size limit is not enough: use the limit
            best = hi
        else:
            while hi - lo > 40:
                mid = (lo + hi) // 2
                if score(mid) >= PHONE_VMAF_MIN:
                    hi = mid
                else:
                    lo = mid
            best = hi
        best = int(math.ceil(best / 10) * 10)
        best = min(best, cap)
        if best not in cache:
            score(best)
    mb = (best + audio_k) * dur / 8000 / MUX
    return {"kbps": best, "audio_k": audio_k, "expected_mb": round(mb, 1), "max_mb": max_mb,
            "phone_vmaf": cache[best], "limited_by_size": best >= cap,
            "tried": {k: v for k, v in sorted(cache.items())}}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    if sys.argv[1] == "yt":
        print(json.dumps(pick_crf(sys.argv[2]), indent=1))
    else:
        mx = float(sys.argv[3]) if len(sys.argv) > 3 else IG_MAX_MB
        print(json.dumps(pick_bitrate(sys.argv[2], 1280, 720, mx, IG_AUDIO_K), indent=1))
