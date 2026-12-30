r"""Teaser from the clean FINAL film: vertical 1080x1920 for Instagram, or with --site horizontal 1280x720 for the site.

  python teaser.py plan.json cuts.json [--vo voice.wav --vo-start 0.4] [--chip]
  python teaser.py plan.json cuts.json --site [same options]   # same cuts, same template, 16:9

--site: the same three parts in 16:9 (cards from overlays.*_wide, «لینک‌ها در بایو» left out), whole frames
(x and mode are ignored), the films' 1080p watermark in the films' bottom-left place, encoded at 1280x720.
Both teasers stay under 10 MB.

cuts.json: {"cuts": [{"start": 12.3, "end": 17.9, "x": 0.5, "mode": "crop"}, ...],
            "chip": "optional text for the title chip",
            "chip_y": 1060}   # move the chip (centre y, 1060-1560) when it would cover a face
  x    = horizontal centre of the 9:16 window inside the 16:9 frame (0 = left, 1 = right)
  mode = "crop" (fill the frame, default) or "fit" (whole frame over a blurred copy)

Fixed teaser template (approved structure, same for every film):
  1. opening card, 3 s: CinaTech mark, «سیناتک تقدیم می‌کند», series, story name (big, gold),
     season/episode, English names, the three addresses; CinaTech sound logo.
  2. the story cuts (cuts.json, ~51-52 s) with the studio watermark (mark + cinatech.ir, the films'
     PNG) in the bottom-left corner (above Instagram's caption area) for the whole part. Optional title chip (--chip).
  3. end card, 5.5 s: mark, series · title, «قصه، ادامه دارد...», search box with www.cinatech.ir, «لینک‌ها در بایو»,
     the three addresses; CinaTech sound logo.
Total about 60 s. Loudness -14 LUFS, true peak below -1. Never overwrites.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import quality as Q  # noqa: E402
import overlays as O  # noqa: E402

W, H, FPS = 1080, 1920, 24
END_SEC = 5.5
OPEN_SEC = 3.0
# Watermark on the story part: the films' PNG (200x150 box at 720p scale) in the bottom-left
# corner, same left margin as the films, its box ending at y=1600 so Instagram's caption area
# (1600-1920 px) does not cover it. User decision 2026-12-10.
WATERMARK = C.ASSETS / "watermark" / "cinatech-watermark-720p.png"
WM_X, WM_Y = 20, 1600 - 150
STING = C.ASSETS / "logo" / "cinatech-logo-sting.mp4"   # CinaTech animated logo with sound logo (6.8 s)


def segment_filter(i, cut, src_w, src_h, fade_first, tag="", site=False):
    dur = cut["end"] - cut["start"]
    if site:
        v = f"[{i}:v]{tag}scale={W}:{H}:flags=lanczos"
    elif cut.get("mode", "crop") == "fit":
        v = (f"[{i}:v]{tag}split[a{i}][b{i}];[a{i}]scale={W}:{H}:force_original_aspect_ratio=increase,"
             f"crop={W}:{H},boxblur=30:2,eq=brightness=-0.12[bg{i}];[b{i}]scale={W}:-2[fg{i}];"
             f"[bg{i}][fg{i}]overlay=0:(H-h)/2")
    else:
        cw = round(src_h * 9 / 16 / 2) * 2
        x = int(min(max(cut.get("x", 0.5) * src_w - cw / 2, 0), src_w - cw))
        v = f"[{i}:v]{tag}crop={cw}:{src_h}:{x}:0,scale={W}:{H}:flags=lanczos"
    v += f",setsar=1,fps={FPS},format=yuv420p"
    if fade_first:
        v += ",fade=t=in:st=0:d=0.3"
    v += f"[v{i}]"
    a = (f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.06,"
         f"afade=t=out:st={max(dur - 0.15, 0):.3f}:d=0.15[a{i}]")
    return v + ";" + a


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("cuts")
    ap.add_argument("--vo")
    ap.add_argument("--vo-start", type=float, default=0.4)
    ap.add_argument("--film-under-vo-db", type=float, default=-12.0)
    ap.add_argument("--chip", action="store_true", help="also show the title chip over the first cut")
    ap.add_argument("--site", action="store_true", help="horizontal 16:9 teaser for the site")
    a = ap.parse_args()
    global W, H
    if a.site:
        W, H = 1920, 1080
    pj = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    form, plan = pj["form"], pj["plan"]
    out_dir = Path(plan["out_dir"])
    n = plan["names"]
    src = out_dir / n["final"]
    key = "teaser_site" if a.site else "teaser"
    if key not in plan.get("outputs", C.OUTPUTS):
        sys.exit(f"{key} is not in this plan's outputs (owner's choice); nothing was made.")
    dst = out_dir / n[key]
    if dst.exists():
        sys.exit(f"Already exists, nothing was changed: {dst}")
    cj = json.loads(Path(a.cuts).read_text(encoding="utf-8"))
    cuts = cj["cuts"]
    info = C.probe(src)
    color = C.load_codes()["series"].get(form["code"], {}).get("world_color", "#FFC53D")
    chip_text = cj.get("chip") or f"{form['series_fa']} · {form['title_fa']}"
    ep_label = None
    if form.get("kind") != "film" and form.get("episode"):
        ep_label = f"فصل {form.get('season', 1)} · قسمت {form['episode']}".translate(O.FA_DIGITS)
    work = out_dir / n["qa_dir"] / ("teaser_site_work" if a.site else "teaser_work")
    if a.site:
        ov = O.draw_all_wide(work, chip_text, form["series_fa"], form["title_fa"], color,
                             ep_label, form.get("series_en"), form.get("title_en"))
    else:
        ov = O.draw_all(work, chip_text, form["series_fa"], form["title_fa"], color, int(cj.get("chip_y", 1060)),
                        ep_label, form.get("series_en"), form.get("title_en"))
    wm_png, (wm_x, wm_y) = WATERMARK, (WM_X, WM_Y)
    if a.site:   # the films' 1080p watermark at the films' first corner (bottom-left)
        import watermark as WMK
        wm_png = C.ASSETS / "watermark" / "cinatech-watermark-1080p.png"
        wm_x, wm_y = (2 * int(-(-c * 1.5 // 2)) for c in WMK.CORNERS[0])

    def sting_audio(idx, dur, label):
        return (f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur},"
                f"asetpts=PTS-STARTPTS,apad=whole_dur={dur},afade=t=out:st={dur - 0.8:.2f}:d=0.8[{label}]")

    cmd = ["ffmpeg", "-n", "-v", "error", "-stats"]
    for c in cuts:
        cmd += ["-ss", f"{c['start']:.3f}", "-t", f"{c['end'] - c['start']:.3f}", "-i", src]
    k = len(cuts)
    i_open, i_end = k, k + 1
    cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{OPEN_SEC}", "-i", ov["open"]]
    cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{END_SEC}", "-i", ov["end"]]
    i_snd = k + 2
    if STING.exists():
        cmd += ["-i", STING, "-i", STING]
        open_audio, end_audio = sting_audio(i_snd, OPEN_SEC, "ao"), sting_audio(i_snd + 1, END_SEC, "ae")
    else:
        cmd += ["-f", "lavfi", "-t", f"{OPEN_SEC}", "-i", "anullsrc=r=48000:cl=stereo",
                "-f", "lavfi", "-t", f"{END_SEC}", "-i", "anullsrc=r=48000:cl=stereo"]
        open_audio, end_audio = f"[{i_snd}:a]anull[ao]", f"[{i_snd + 1}:a]anull[ae]"
    i_wm, i_chip = k + 4, k + 5
    cmd += ["-loop", "1", "-framerate", str(FPS), "-i", wm_png, "-loop", "1", "-i", ov["chip"]]
    vo_i = k + 6 if a.vo else None
    if a.vo:
        cmd += ["-i", a.vo]

    main_dur = sum(c["end"] - c["start"] for c in cuts)
    tag = C.tag709(info)
    g = [segment_filter(i, c, info["width"], info["height"], i == 0, tag, a.site) for i, c in enumerate(cuts)]
    g.append("".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[mv][ma]")
    # Studio watermark (mark + cinatech.ir, the same PNG as the films) on the whole story part.
    g.append(f"[{i_wm}:v]format=rgba,trim=0:{main_dur:.3f},fade=t=in:st=0.3:d=0.8:alpha=1,"
             f"scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[wm]")
    g.append(f"[mv][wm]overlay={wm_x}:{wm_y}:shortest=1[m1]")
    if a.chip:
        g.append(f"[{i_chip}:v]format=rgba,trim=0:4.8,fade=t=in:st=0.5:d=0.5:alpha=1,"
                 f"fade=t=out:st=4.2:d=0.5:alpha=1,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[ch]")
        g.append("[m1][ch]overlay=0:0:eof_action=pass[m2]")
    else:
        g.append("[m1]null[m2]")
    if a.vo:
        gain = 10 ** (a.film_under_vo_db / 20)
        delay = int(a.vo_start * 1000)
        g.append(f"[ma]volume={gain:.3f}[mf];[{vo_i}:a]aresample=48000,aformat=channel_layouts=stereo,"
                 f"adelay={delay}|{delay}[vo];[mf][vo]amix=inputs=2:normalize=0:duration=first[ma2]")
    else:
        g.append("[ma]anull[ma2]")
    g.append(f"[{i_open}:v]scale={W}:{H}:out_color_matrix=bt709:out_range=tv,setsar=1,fps={FPS},format=yuv420p,fade=t=in:st=0:d=0.4,"
             f"fade=t=out:st={OPEN_SEC - 0.35:.2f}:d=0.35[ov]")
    g.append(open_audio)
    g.append(f"[{i_end}:v]scale={W}:{H}:out_color_matrix=bt709:out_range=tv,setsar=1,fps={FPS},format=yuv420p,fade=t=in:st=0:d=0.5[ev]")
    g.append(end_audio)
    g.append("[ov][ao][m2][ma2][ev][ae]concat=n=3:v=1:a=1[vout][aout]")
    tmp = work / "teaser_premix.mp4"
    if tmp.exists():
        tmp.unlink()
    cmd += ["-filter_complex", ";".join(g), "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "10", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "pcm_s16le", "-ar", "48000", tmp.with_suffix(".mkv")]
    C.run(cmd)
    premix = tmp.with_suffix(".mkv")
    # Smallest teaser that still looks right on a phone: two-pass, never over 9.5 MB (quality.py).
    ew, eh = (1280, 720) if a.site else (W, H)
    pick = Q.pick_bitrate(premix, ew, eh, Q.TEASER_MAX_MB, Q.TEASER_AUDIO_K)
    print(f"teaser: {pick['kbps']} kb/s, about {pick['expected_mb']} MB (phone VMAF {pick['phone_vmaf']})")
    log = str(work / "teaser_2pass")
    v = [*Q.X264, "-b:v", f"{pick['kbps']}k", "-passlogfile", log,
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    if (ew, eh) != (W, H):
        v = ["-vf", f"scale={ew}:{eh}:flags=lanczos", *v]
    C.run(["ffmpeg", "-y", "-v", "error", "-i", premix, *v, "-pass", "1", "-an", "-f", "mp4", Q.NUL])
    C.run(["ffmpeg", "-n", "-v", "error", "-i", premix, *v, "-pass", "2", "-af", C.loudnorm_filter(premix),
           "-c:a", "aac", "-b:a", f"{Q.TEASER_AUDIO_K}k", "-ar", "48000", "-movflags", "+faststart", dst])
    for f in work.glob("teaser_2pass*"):
        f.unlink()
    (work / "teaser_quality.json").write_text(json.dumps(pick, indent=1), encoding="utf-8")
    premix.unlink()
    print(json.dumps({"teaser": str(dst), "duration": round(OPEN_SEC + main_dur + END_SEC, 2),
                      "sting": STING.exists(), "voice": bool(a.vo)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
