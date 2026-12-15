r"""Two covers from frames of the finished film (no paid image generation).

  python covers.py <QA_vNNN>/plan.json --ig-t 123.4 [--ig-x 0.5] --web-t 210.0

--ig-t / --web-t: the second of the clean FINAL to use (pick them by looking at frames: a clear face,
no motion blur, no AI fault, nothing from the ending). --ig-x: centre of the 9:16 crop (0..1).

Instagram cover 1080x1920 (Reels cover): title block kept inside the middle 1080x1350, so the 4:5 grid
crop still shows it. YouTube + site cover 1280x720 JPEG, under 2 MB (YouTube's limit).
Text: series name, «فصل n · قسمت n», episode name (gold), CinaTech mark. Never overwrites.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import overlays as O  # noqa: E402
import titles as T  # noqa: E402


def grab(src, t, work):
    f = Path(work) / f"g{t:.2f}.png"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", str(f)],
                   check=True)
    return Image.open(f).convert("RGBA")


def shade(img, top, bottom, alpha=215):
    """Dark gradient from y=top (clear) to y=bottom (alpha)."""
    g = Image.new("L", (1, img.height), 0)
    for y in range(img.height):
        if y > top:
            g.putpixel((0, y), int(alpha * min(1.0, (y - top) / max(1, bottom - top))))
    layer = Image.new("RGBA", img.size, (8, 7, 12, 255))
    layer.putalpha(g.resize(img.size))
    img.alpha_composite(layer)


def title_block(form, scale=1.0):
    faf = O.find_font(O.FA_BOLD)
    parts = [O.text_img(form["series_fa"], faf, int(40 * scale), O.CREAM, True)] if form.get("series_fa") else []
    lab = T.ep_label(form)
    if lab:
        parts.append(O.text_img(lab, faf, int(30 * scale), O.CREAM + (220,), True))
    parts.append(O.text_img(form["title_fa"], faf, int(92 * scale), O.GOLD, True))
    gap = int(14 * scale)
    w = max(p.width for p in parts)
    h = sum(p.height for p in parts) + gap * (len(parts) - 1)
    b = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    y = 0
    for p in parts:
        b.alpha_composite(p, ((w - p.width) // 2, y))
        y += p.height + gap
    return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--ig-t", type=float, required=True)
    ap.add_argument("--ig-x", type=float, default=0.5)
    ap.add_argument("--web-t", type=float, required=True)
    a = ap.parse_args()
    pj = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    form, plan = pj["form"], pj["plan"]
    out, n = Path(plan["out_dir"]), plan["names"]
    src = out / n["final"]
    dig, dweb = out / n["cover_instagram"], out / n["cover_web"]
    for d in (dig, dweb):
        if d.exists():
            sys.exit(f"Already exists, nothing was changed: {d}")
    with tempfile.TemporaryDirectory() as work:
        # Instagram 1080x1920: crop 9:16 from the frame around --ig-x
        f = grab(src, a.ig_t, work)
        cw = int(f.height * 9 / 16)
        x0 = int(min(max(a.ig_x * f.width - cw / 2, 0), f.width - cw))
        ig = f.crop((x0, 0, x0 + cw, f.height)).resize((1080, 1920), Image.LANCZOS)
        shade(ig, 900, 1640)
        blk = title_block(form, 1.4)
        if blk.width > 1000:
            blk = blk.resize((1000, int(blk.height * 1000 / blk.width)), Image.LANCZOS)
        O.paste_center(ig, O.shadow(blk, 10, 0.8), top=1600 - blk.height + 4)
        O.paste_center(ig, blk, top=1600 - blk.height)          # bottom edge 1600 < 285+1350: inside 4:5
        O.paste_center(ig, O.mark(64), top=330)
        ig.convert("RGB").save(dig, quality=92)
        # YouTube + site 1280x720
        f = grab(src, a.web_t, work).resize((1280, 720), Image.LANCZOS)
        shade(f, 330, 720, 225)
        blk = title_block(form, 0.8)
        if blk.width > 1180:
            blk = blk.resize((1180, int(blk.height * 1180 / blk.width)), Image.LANCZOS)
        O.paste_center(f, O.shadow(blk, 8, 0.8), top=690 - blk.height + 3)
        O.paste_center(f, blk, top=690 - blk.height)
        f.alpha_composite(O.mark(44), (1280 - 44 * 216 // 120 - 28, 26))
        q = 92
        while True:
            f.convert("RGB").save(dweb, quality=q)
            if dweb.stat().st_size < 1.9e6 or q <= 70:
                break
            q -= 6
    print(json.dumps({"cover_instagram": str(dig), "cover_web": str(dweb),
                      "web_kb": round(dweb.stat().st_size / 1024)}, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
