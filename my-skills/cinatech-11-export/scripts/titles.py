r"""Opening title and end credits, joined to the finished film (owner rule, 2026-12-15).

  python titles.py form.json

Opening title (OPEN_SEC): CinaTech mark, «سیناتک تقدیم می‌کند», series name, «فصل n · قسمت n»,
episode name (big, gold), English names. End credits (END_SEC): series · episode, the credits lines
from form["credits"], «قصه، ادامه دارد...», www.cinatech.ir. Both with the CinaTech sound logo when
assets/logo/cinatech-logo-sting.mp4 exists. Cards are drawn at the film's own size and frame rate.

Writes <export>/QA_vNNN/titles/titled.mp4 (H.264 CRF 12, PCM audio is not kept: AAC 320k) and
titles.json {open_sec, end_sec, film_sec, wm_start, wm_end}. export_film.py uses both.
If form["titles"] is false the film is used as it is (it already has its titles).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import form as F  # noqa: E402
import overlays as O  # noqa: E402
import wm_window as WW  # noqa: E402

OPEN_SEC, END_SEC, FADE = 5.0, 8.0, 0.6
STING = C.ASSETS / "logo" / "cinatech-logo-sting.mp4"
CW, CH = 1920, 1080   # drawn at 1080p, then scaled to the film


def _bg():
    c = Image.new("RGBA", (CW, CH), O.BG + (255,))
    glow = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([CW / 2 - 640, CH / 2 - 420, CW / 2 + 640, CH / 2 + 420], fill=(38, 34, 50, 255))
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(170)))
    return c


def ep_label(form):
    if form.get("kind") == "film" or not form.get("episode"):
        return None
    return f"فصل {form.get('season', 1)} · قسمت {form['episode']}".translate(O.FA_DIGITS)


def opening(path, form):
    faf, enf = O.find_font(O.FA_BOLD), O.find_font(O.EN_SEMI)
    c = _bg()
    y = O.paste_center(c, O.mark(96), top=200) + 26
    y = O.paste_center(c, O.text_img("سیناتک تقدیم می‌کند", faf, 30, O.CREAM + (190,), True), top=y) + 34
    if form.get("series_fa"):
        y = O.paste_center(c, O.text_img(form["series_fa"], faf, 48, O.CREAM, True), top=y) + 20
    lab = ep_label(form)
    if lab:
        y = O.paste_center(c, O.text_img(lab, faf, 34, O.CREAM + (210,), True), top=y) + 22
    y = O.paste_center(c, O.text_img(form["title_fa"], faf, 96, O.GOLD, True), top=y) + 24
    en = " · ".join(x for x in (form.get("series_en"), form.get("title_en")) if x)
    if en:
        O.paste_center(c, O.text_img(en, enf, 28, O.CREAM + (160,)), top=y)
    # Owner's rule 2026-12-19: website, YouTube and Instagram addresses on both cards of the film.
    O.paste_center(c, O.text_img(O.ADDRESSES, enf, 24, O.CREAM + (191,)), top=c.height - 90)
    c.convert("RGB").save(path)


def credits(path, form):
    faf, enf = O.find_font(O.FA_BOLD), O.find_font(O.EN_SEMI)
    c = _bg()
    head = " · ".join(x for x in (form.get("series_fa"), form.get("title_fa")) if x)
    y = O.paste_center(c, O.text_img(head, faf, 44, O.GOLD, True), top=150) + 16
    lab = ep_label(form)
    if lab:
        y = O.paste_center(c, O.text_img(lab, faf, 30, O.CREAM + (200,), True), top=y) + 40
    else:
        y += 24
    for line in (form.get("credits") or ["ساخت: سیناتک"])[:10]:
        y = O.paste_center(c, O.text_img(line, faf, 32, O.CREAM, True), top=y) + 14
    y = O.paste_center(c, O.mark(70), top=max(y + 30, 760)) + 20
    y = O.paste_center(c, O.text_img("قصه، ادامه دارد...", faf, 34, O.CREAM, True), top=y) + 14
    O.paste_center(c, O.text_img(O.SEARCH_TEXT, enf, 28, O.CREAM + (200,)), top=y)
    # Owner's rule 2026-12-19: website, YouTube and Instagram addresses on both cards of the film.
    O.paste_center(c, O.text_img(O.ADDRESSES, enf, 24, O.CREAM + (191,)), top=c.height - 90)
    c.convert("RGB").save(path)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    form = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    p = F.plan(form)
    if not p["ok"]:
        sys.exit("Plan has problems:\n" + "\n".join(p["problems"]))
    work = Path(p["out_dir"]) / p["names"]["qa_dir"] / "titles"
    work.mkdir(parents=True, exist_ok=True)
    src = Path(form["src"])
    info = C.probe(src)
    w0 = WW.window(src)
    if form.get("titles", True) is False:
        res = {"titled": str(src), "open_sec": 0, "end_sec": 0, "film_sec": info["duration"],
               "wm_start": w0["wm_start"], "wm_end": w0["wm_end"], "added": False}
        (work / "titles.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps(res, ensure_ascii=False))
        return
    dst = work / "titled.mp4"
    if dst.exists():
        sys.exit(f"Already exists, nothing was changed: {dst}")
    opening(work / "open.png", form)
    credits(work / "end.png", form)
    W, H, fps = info["width"], info["height"], info["fps"]
    card = (f"scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p,"
            "fade=t=in:st=0:d={f},fade=t=out:st={o}:d={f}")
    cmd = ["ffmpeg", "-n", "-v", "error", "-stats",
           "-loop", "1", "-framerate", str(fps), "-t", f"{OPEN_SEC}", "-i", work / "open.png",
           "-i", src,
           "-loop", "1", "-framerate", str(fps), "-t", f"{END_SEC}", "-i", work / "end.png"]
    if STING.exists():
        cmd += ["-i", STING, "-i", STING]
        sa = lambda i, d, l: (f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},"  # noqa: E731
                              f"asetpts=PTS-STARTPTS,apad=whole_dur={d},afade=t=out:st={d - 0.8:.2f}:d=0.8[{l}]")
    else:
        cmd += ["-f", "lavfi", "-t", f"{OPEN_SEC}", "-i", "anullsrc=r=48000:cl=stereo",
                "-f", "lavfi", "-t", f"{END_SEC}", "-i", "anullsrc=r=48000:cl=stereo"]
        sa = lambda i, d, l: f"[{i}:a]anull[{l}]"  # noqa: E731
    film_a = ("[1:a]aresample=48000,aformat=channel_layouts=stereo[fa]" if info["has_audio"] else
              f"anullsrc=r=48000:cl=stereo,atrim=0:{info['duration']:.3f}[fa]")
    g = [f"[0:v]{card.format(f=FADE, o=OPEN_SEC - FADE)}[ov]",
         f"[1:v]{C.tag709(info)}scale={W}:{H},setsar=1,format=yuv420p,fps={fps}[fv]",
         f"[2:v]{card.format(f=FADE, o=END_SEC - FADE)}[ev]",
         sa(3, OPEN_SEC, "oa"), film_a, sa(4, END_SEC, "ea"),
         "[ov][oa][fv][fa][ev][ea]concat=n=3:v=1:a=1[v][a]"]
    cmd += ["-filter_complex", ";".join(g), "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", dst]
    C.run([str(x) for x in cmd])
    film = info["duration"]
    res = {"titled": str(dst), "open_sec": OPEN_SEC, "end_sec": END_SEC, "film_sec": round(film, 3),
           "wm_start": round(OPEN_SEC + w0["wm_start"], 3),
           "wm_end": round(OPEN_SEC + (w0["wm_end"] if w0.get("wm_end") else film), 3), "added": True,
           "open_png": str(work / "open.png"), "end_png": str(work / "end.png")}
    (work / "titles.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
