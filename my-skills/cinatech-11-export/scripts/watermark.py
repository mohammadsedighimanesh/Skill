r"""Rotating CinaTech watermark (studio rule, unchanged look).

The mark + cinatech.ir sits in a corner and moves every 60 s: bottom-left, bottom-right,
top-right, top-left, then round again. First fade-in at 0.8 s, 1.2 s cross-fades.
Same maths as the original make_exports.py in "00- قاعده خروجی و واترمارک".

  python watermark.py <clean FINAL.mp4>     # old behaviour: writes _WM and _INSTAGRAM_..._WM beside it
"""
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import quality as Q  # noqa: E402

ART = C.ASSETS / "watermark"
# Top-left of the 200x150 watermark box in a 1280x720 frame, in order of appearance.
CORNERS = [(20, 570), (1068, 570), (1068, -2), (20, -2)]
HOLD = 60.0
FADE = 1.2
START = 0.8


def render(src, dst, height, video, audio, wm_start=START, wm_end=None, x264=None):
    """Watermark shows from wm_start to wm_end (default: whole film). Corners change every HOLD s from wm_start.
    video: {"crf": n} (one pass) or {"kbps": n} (two-pass, exact size); a bare int means CRF."""
    if isinstance(video, int):
        video = {"crf": video}
    x264 = x264 or Q.X264
    info = C.probe(src)
    fps, duration = info["fps"], info["duration"]
    wm_end = duration if wm_end is None else min(wm_end, duration)
    span = wm_end - wm_start
    scale = height / 720
    png = ART / f"cinatech-watermark-{height}p.png"
    cmd = ["ffmpeg", "-n", "-v", "error", "-stats", "-i", str(src)]
    graph = [f"[0:v]{C.tag709(info)}scale={height * 16 // 9}:{height}:flags=lanczos,setsar=1[v0]"]
    count = max(1, math.ceil((span - FADE / 2) / HOLD))
    for k in range(count):
        begin = wm_start if k == 0 else wm_start + k * HOLD - FADE / 2
        last = k == count - 1
        end = wm_end if last else wm_start + (k + 1) * HOLD + FADE / 2
        length = end - begin
        cmd += ["-loop", "1", "-framerate", fps, "-t", f"{length:.3f}", "-i", str(png)]
        tail = wm_end < duration - 0.05
        out = (f",fade=t=out:st={length - FADE:.3f}:d={FADE}:alpha=1" if (not last or tail) else "")
        graph.append(
            f"[{k + 1}:v]format=rgba,fade=t=in:st=0:d={FADE}:alpha=1{out},"
            f"scale=out_color_matrix=bt709:out_range=tv,format=yuva420p,"
            f"setpts=PTS+{begin:.3f}/TB[w{k}]")
        x, y = (2 * math.ceil(c * scale / 2) for c in CORNERS[k % 4])
        graph.append(f"[v{k}][w{k}]overlay={x}:{y}:eof_action=pass[v{k + 1}]")
    cmd += ["-filter_complex", ";".join(graph), "-map", f"[v{count}]"]
    tags = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-t", f"{duration:.3f}"]
    if "kbps" in video:
        log = str(Path(dst).with_suffix("")) + "_2pass"
        rate = ["-b:v", f"{video['kbps']}k", "-passlogfile", log]
        pass1 = ["-y" if c == "-n" else c for c in cmd]          # pass 1 writes to NUL
        subprocess.run(pass1 + [*Q.X264, *rate, "-pass", "1", *tags, "-an", "-f", "mp4", Q.NUL], check=True)
        subprocess.run(cmd + ["-map", "0:a?", *Q.X264, *rate, "-pass", "2", *tags, *audio,
                              "-movflags", "+faststart", str(dst)], check=True)
        for f in Path(log).parent.glob(Path(log).name + "*"):
            f.unlink()
    else:
        subprocess.run(cmd + ["-map", "0:a?", *x264, "-crf", str(video["crf"]), *tags, *audio,
                              "-movflags", "+faststart", str(dst)], check=True)
    print(f"\n{Path(dst).name}: {Path(dst).stat().st_size / 1e6:.0f} MB")


FULL_CRF = 16   # output 2: full film with watermark at full quality (VMAF ~98.6 on EP01)


def all_watermarked(final, full, web, insta, wm_start=START, wm_end=None, web_rule="strict"):
    """The watermarked films (owner's list, 2026-12-15); a path that is None is not made (owner's choice, 2026-12-30):
    2. full: same height, CRF 16 (full quality), audio copied.
    3. web (site + YouTube): same height, highest CRF with VMAF >= 97 on samples (smallest file
       without visible loss), audio copied.
    4. Instagram: 720p, two-pass at the lowest bitrate with phone-VMAF >= 93, never over 48 MB, AAC 96k.
    wm_start/wm_end: watermark window (keeps the title cards clean).
    Returns the choices and their scores."""
    info = C.probe(final)
    height = info["height"]
    for path in (full, web, insta):
        if path and Path(path).exists():
            sys.exit(f"Already exists, nothing was changed: {path}")
    skip = (wm_start, wm_end or info["duration"])
    res = {}
    if web:
        yt = Q.pick_crf(final, skip=skip, rule=web_rule)
        print(f"site/YouTube: CRF {yt['crf']} (VMAF {yt['vmaf']}, about {yt.get('expected_mb')} MB)", flush=True)
        res["web"] = yt
    if insta:
        # A film that fits one Reel (3 minutes or less) is aimed under 20 MB; a longer one keeps the 48 MB limit
        # and is also cut into parts by parts.py.
        ig_max = Q.IG_SHORT_MAX_MB if info["duration"] <= 180 else Q.IG_MAX_MB
        ig = Q.pick_bitrate(final, 1280, 720, ig_max, Q.IG_AUDIO_K, skip=skip)
        print(f"Instagram: {ig['kbps']} kb/s, about {ig['expected_mb']} MB (phone VMAF {ig['phone_vmaf']})", flush=True)
        res["instagram"] = ig
    if full:
        render(final, full, height, {"crf": FULL_CRF}, ["-c:a", "copy"], wm_start, wm_end)
        res["full"] = {"crf": FULL_CRF}
    if web:
        render(final, web, height, {"crf": yt["crf"]}, ["-c:a", "copy"], wm_start, wm_end, x264=Q.X264_WEB)
    if insta:
        render(final, insta, 720, {"kbps": ig["kbps"]},
               ["-c:a", "aac", "-b:a", f"{Q.IG_AUDIO_K}k", "-ar", "48000"], wm_start, wm_end)
    return res


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1]).resolve()
    if "_FINAL_" not in src.stem or src.stem.endswith("_WM"):
        sys.exit("Input must be the clean final, e.g. QC_S01_E01_FINAL_v001.mp4 or SL_EP01_FINAL_v002.mp4")
    info = C.probe(src)
    if info["width"] * 9 != info["height"] * 16 or info["height"] not in (1080, 2160):
        sys.exit(f"Only 16:9 films at 1080p or 2160p are covered (got {info['width']}x{info['height']}).")
    all_watermarked(src, src.with_name(src.stem + "_WM.mp4"),
                    src.with_name(src.stem.replace("_FINAL_", "_WEB_") + "_WM.mp4"),
                    src.with_name(src.stem.replace("_FINAL_", "_INSTAGRAM_") + "_WM.mp4"))


if __name__ == "__main__":
    main()
