"""Teaser overlays drawn with Pillow (no browser): brand tag, title chip, vertical end card.

The CinaTech mark is drawn from the geometry of cinatech-mark-*.svg (viewBox 10 24 216 120):
arc centre (70,84) r=44 from bottom round to upper-right, base line to x=210, three bars,
play triangle. Persian text is shaped with arabic_reshaper + python-bidi.
"""
import os
from pathlib import Path

import arabic_reshaper
from bidi.algorithm import get_display
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
SS = 3  # supersampling for clean edges
FONT_DIRS = [Path(r"C:\Windows\Fonts"), Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft/Windows/Fonts"]
# Owner's rule 2026-12-21: every text on the opening card, end card, credits, part cards and covers is IRANSans
# (Persian and Latin). IRANSans is a paid font: it is not in the repository, each computer installs its own copy.
# The other names are only a fallback, and using one prints a warning (see find_font).
IRANSANS_FA = ["IRANSansX-Black.ttf", "IRANSansX-ExtraBold.ttf", "IRANSansX-Bold.ttf",
               "IRANSansXFaNum-Black.ttf", "IRANSansXFaNum-ExtraBold.ttf", "IRANSansXFaNum-Bold.ttf",
               "IRANSans_Black.ttf", "IRANSans_Bold.ttf", "IRANSans(FaNum)_Black.ttf", "IRANSans(FaNum)_Bold.ttf",
               "IRANSansWeb_Black.ttf", "IRANSansWeb_Bold.ttf",
               "IRANSansWeb(FaNum)_Black.ttf", "IRANSansWeb(FaNum)_Bold.ttf"]
IRANSANS_EN = ["IRANSansX-DemiBold.ttf", "IRANSansX-Medium.ttf", "IRANSans_Medium.ttf", "IRANSansWeb_Medium.ttf",
               "IRANSansXFaNum-DemiBold.ttf", "IRANSansXFaNum-Medium.ttf", "IRANSans(FaNum)_Medium.ttf",
               "IRANSansWeb(FaNum)_Medium.ttf"]
FA_BOLD = IRANSANS_FA + ["Vazirmatn-Black.ttf", "Vazirmatn-ExtraBold.ttf", "Vazirmatn-Bold.ttf",
                         "Vazirmatn[wght].ttf", "tahomabd.ttf"]
EN_SEMI = IRANSANS_EN + ["Inter-SemiBold.ttf", "seguisb.ttf", "segoeuib.ttf", "arialbd.ttf"]
SEARCH_TEXT = "www.cinatech.ir"
CREAM, GOLD, CORAL, BG = (245, 243, 238), (242, 184, 58), (255, 90, 60), (14, 13, 20)


_warned = set()


def find_font(names):
    for n in names:  # list order decides, so IRANSans always wins when it is installed
        for d in FONT_DIRS:
            if (d / n).exists():
                if "IRANSans" not in n and n not in _warned:
                    _warned.add(n)
                    print(f"WARNING: IRANSans is not installed, the cards use {n}. Install IRANSans "
                          f"(the owner's rule) and build again before publishing.")
                if names is EN_SEMI and "FaNum" in n and n not in _warned:
                    _warned.add(n)
                    print(f"WARNING: the Latin text uses {n}, which draws 0-9 as Persian digits. Install IRANSansX "
                          f"(without FaNum) so English lines keep 0-9.")
                return str(d / n)
    raise SystemExit(f"None of these fonts is installed: {names}")


def font_names():
    return Path(find_font(FA_BOLD)).name, Path(find_font(EN_SEMI)).name


def fa(text):
    return get_display(arabic_reshaper.reshape(text))


def mark(height, line=(255, 255, 255), tri=CORAL):
    """CinaTech mark as RGBA, `height` px tall (aspect 216:120)."""
    s = height * SS / 120.0
    w = int(216 * s) + 2
    img = Image.new("RGBA", (w, int(120 * s) + 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    P = lambda x, y: ((x - 10) * s, (y - 24) * s)  # noqa: E731
    sw = int(16 * s)
    cx, cy = P(70, 84)
    r = 44 * s
    d.arc([cx - r - sw / 2, cy - r - sw / 2, cx + r + sw / 2, cy + r + sw / 2], 90, 315, fill=line, width=sw)
    for (x1, y1), (x2, y2) in [((70, 128), (210, 128)), ((150, 128), (150, 94)),
                               ((180, 128), (180, 72)), ((210, 128), (210, 50))]:
        d.line([P(x1, y1), P(x2, y2)], fill=line, width=sw)
    for x, y in [(101.1, 52.9), (70, 128), (210, 128), (150, 94), (180, 72), (210, 50)]:
        px, py = P(x, y)
        d.ellipse([px - sw / 2, py - sw / 2, px + sw / 2, py + sw / 2], fill=line)
    d.polygon([P(60, 68), P(88, 84), P(60, 100)], fill=tri)
    return img.resize((img.width // SS, img.height // SS), Image.LANCZOS)


_SUBST = {"\u00b7": "\u2022", "\u2022": "|"}  # a sign the font lacks -> the nearest sign it has
_cmaps = {}


def fit_font(text, font_path):
    """Replace signs the font does not have (IRANSansWeb Medium has no middle dot) so no empty box is drawn."""
    if "IRANSans" in Path(font_path).name:
        # IRANSansX draws · and • on the baseline and IRANSansWeb Medium has no ·, so on every IRANSans card the
        # separator is a thin bar (checked by eye 2026-12-21)
        text = text.replace("\u00b7", "|").replace("\u2022", "|")
    if font_path not in _cmaps:
        from fontTools.ttLib import TTFont
        _cmaps[font_path] = set(TTFont(font_path, lazy=True).getBestCmap())
    cm = _cmaps[font_path]
    for ch in sorted(set(text)):
        alt = ch
        while ord(alt) not in cm and alt in _SUBST:
            alt = _SUBST[alt]
        if alt != ch:
            text = text.replace(ch, alt)
    return text


def text_img(text, font_path, size, color, persian=False):
    text = fit_font(text, font_path)
    f = ImageFont.truetype(font_path, size * SS)
    t = fa(text) if persian else text
    box = f.getbbox(t)
    img = Image.new("RGBA", (box[2] - box[0] + 4 * SS, box[3] - box[1] + 4 * SS), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((2 * SS - box[0], 2 * SS - box[1]), t, font=f, fill=color)
    return img.resize((img.width // SS, img.height // SS), Image.LANCZOS)


def shadow(layer, blur=6, alpha=0.7):
    a = layer.split()[3].point(lambda v: int(v * alpha))
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh.putalpha(a)
    return sh.filter(ImageFilter.GaussianBlur(blur))


def paste_center(canvas, img, cy=None, top=None):
    x = (canvas.width - img.width) // 2
    y = top if top is not None else cy - img.height // 2
    canvas.alpha_composite(img, (x, y))
    return y + img.height


def brand_tag(path):
    enf = find_font(EN_SEMI)
    m, t = mark(56, tri=(255, 255, 255)), text_img("@CinatechTV", enf, 26, (255, 255, 255))
    row = Image.new("RGBA", (m.width + 14 + t.width + 20, 76), (0, 0, 0, 0))
    row.alpha_composite(m, (10, (76 - m.height) // 2))
    row.alpha_composite(t, (10 + m.width + 14, (76 - t.height) // 2))
    row.putalpha(row.split()[3].point(lambda v: int(v * 0.9)))
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_center(c, shadow(row), top=224)
    paste_center(c, row, top=222)
    c.save(path)


def title_chip(path, text, color_hex, cy=1060):
    faf = find_font(FA_BOLD)
    col = tuple(int(color_hex[i:i + 2], 16) for i in (1, 3, 5))
    t = text_img(text, faf, 40, CREAM, persian=True)
    cw, ch = t.width + 72, t.height + 34
    chip = Image.new("RGBA", (cw * SS, ch * SS), (0, 0, 0, 0))
    ImageDraw.Draw(chip).rounded_rectangle([0, 0, cw * SS - 1, ch * SS - 1], radius=ch * SS // 2,
                                           fill=(0, 0, 0, 178), outline=col, width=3 * SS)
    chip = chip.resize((cw, ch), Image.LANCZOS)
    chip.alpha_composite(t, ((cw - t.width) // 2, (ch - t.height) // 2))
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paste_center(c, chip, cy=cy)
    c.save(path)


def end_card(path, series_fa, title_fa):
    faf, enf = find_font(FA_BOLD), find_font(EN_SEMI)
    c = Image.new("RGBA", (W, H), BG + (255,))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W / 2 - 520, 860 - 520, W / 2 + 520, 860 + 520], fill=(38, 34, 50, 255))
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
    y = paste_center(c, mark(167), top=540) + 40
    y = paste_center(c, text_img(f"{series_fa} · {title_fa}", faf, 34, CREAM + (217,), True), top=y) + 40
    y = paste_center(c, text_img("قصه، ادامه دارد...", faf, 70, GOLD, True), top=y) + 22
    y = paste_center(c, text_img("The story goes on.", enf, 26, CREAM + (153,)), top=y) + 50
    # Search box always shows the website (user rule 2026-12-10), never a social handle.
    t = text_img(SEARCH_TEXT, enf, 34, (255, 255, 255))
    bw, bh = t.width + 110, t.height + 36
    box = Image.new("RGBA", (bw * SS, bh * SS), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box)
    bd.rounded_rectangle([0, 0, bw * SS - 1, bh * SS - 1], radius=bh * SS // 2,
                         fill=(255, 255, 255, 16), outline=CREAM + (85,), width=2 * SS)
    r, gx, gy = 9 * SS, 36 * SS, bh * SS // 2 - 2 * SS  # magnifier icon
    bd.ellipse([gx - r, gy - r, gx + r, gy + r], outline=(255, 255, 255), width=3 * SS)
    bd.line([gx + r * 0.7, gy + r * 0.7, gx + r * 1.6, gy + r * 1.6], fill=(255, 255, 255), width=3 * SS)
    box = box.resize((bw, bh), Image.LANCZOS)
    box.alpha_composite(t, (66, (bh - t.height) // 2))
    y = paste_center(c, box, top=y) + 26
    y = paste_center(c, text_img("لینک‌ها در بایو", faf, 30, CREAM + (204,), True), top=y) + 56
    paste_center(c, text_img("www.cinatech.ir · YouTube @CinatechTV · Instagram @cinatech.ir",
                             enf, 24, CREAM + (191,)), top=y)
    c.convert("RGB").save(path)


FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def opening_card(path, series_fa, title_fa, ep_label_fa, series_en, title_en):
    """Teaser title card (same look as the end card): who presents, series, story name, addresses."""
    faf, enf = find_font(FA_BOLD), find_font(EN_SEMI)
    c = Image.new("RGBA", (W, H), BG + (255,))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W / 2 - 520, 900 - 520, W / 2 + 520, 900 + 520], fill=(38, 34, 50, 255))
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
    y = paste_center(c, mark(130), top=520) + 34
    y = paste_center(c, text_img("سیناتک تقدیم می‌کند", faf, 30, CREAM + (190,), True), top=y) + 46
    y = paste_center(c, text_img(series_fa, faf, 46, CREAM, True), top=y) + 30
    y = paste_center(c, text_img(title_fa, faf, 104, GOLD, True), top=y) + 26
    if ep_label_fa:
        y = paste_center(c, text_img(ep_label_fa, faf, 32, CREAM + (204,), True), top=y) + 22
    en = " · ".join(x for x in (series_en, title_en) if x)
    if en:
        y = paste_center(c, text_img(en, enf, 26, CREAM + (153,)), top=y) + 8
    paste_center(c, text_img("www.cinatech.ir · YouTube @CinatechTV · Instagram @cinatech.ir",
                             enf, 24, CREAM + (191,)), top=1440)
    c.convert("RGB").save(path)


def _stack(c, items, cy):
    """Paste (image, gap_after) items as one block centred on cy."""
    total = sum(im.height + g for im, g in items) - items[-1][1]
    y = cy - total // 2
    for im, g in items:
        y = paste_center(c, im, top=y) + g


def _wide_bg(w, h):
    c = Image.new("RGBA", (w, h), BG + (255,))
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([w / 2 - 560, h / 2 - 420, w / 2 + 560, h / 2 + 420], fill=(38, 34, 50, 255))
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(160)))
    return c


ADDRESSES = "www.cinatech.ir · YouTube @CinatechTV · Instagram @cinatech.ir"


def opening_card_wide(path, series_fa, title_fa, ep_label_fa, series_en, title_en, w=1920, h=1080):
    """16:9 version of opening_card for the site teaser: same elements, same order."""
    faf, enf = find_font(FA_BOLD), find_font(EN_SEMI)
    c = _wide_bg(w, h)
    items = [(mark(110), 26), (text_img("سیناتک تقدیم می‌کند", faf, 28, CREAM + (190,), True), 34),
             (text_img(series_fa, faf, 44, CREAM, True), 22), (text_img(title_fa, faf, 96, GOLD, True), 22)]
    if ep_label_fa:
        items.append((text_img(ep_label_fa, faf, 30, CREAM + (204,), True), 16))
    en = " · ".join(x for x in (series_en, title_en) if x)
    if en:
        items.append((text_img(en, enf, 24, CREAM + (153,)), 0))
    _stack(c, items, h // 2 - 30)
    paste_center(c, text_img(ADDRESSES, enf, 22, CREAM + (191,)), top=h - 90)
    c.convert("RGB").save(path)


def end_card_wide(path, series_fa, title_fa, w=1920, h=1080):
    """16:9 version of end_card: mark, names, «قصه، ادامه دارد...», search box with the website, addresses.
    «لینک‌ها در بایو» is left out: a site has no bio."""
    faf, enf = find_font(FA_BOLD), find_font(EN_SEMI)
    c = _wide_bg(w, h)
    t = text_img(SEARCH_TEXT, enf, 32, (255, 255, 255))
    bw, bh = t.width + 110, t.height + 36
    box = Image.new("RGBA", (bw * SS, bh * SS), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box)
    bd.rounded_rectangle([0, 0, bw * SS - 1, bh * SS - 1], radius=bh * SS // 2,
                         fill=(255, 255, 255, 16), outline=CREAM + (85,), width=2 * SS)
    r, gx, gy = 9 * SS, 36 * SS, bh * SS // 2 - 2 * SS
    bd.ellipse([gx - r, gy - r, gx + r, gy + r], outline=(255, 255, 255), width=3 * SS)
    bd.line([gx + r * 0.7, gy + r * 0.7, gx + r * 1.6, gy + r * 1.6], fill=(255, 255, 255), width=3 * SS)
    box = box.resize((bw, bh), Image.LANCZOS)
    box.alpha_composite(t, (66, (bh - t.height) // 2))
    _stack(c, [(mark(130), 30), (text_img(f"{series_fa} · {title_fa}", faf, 32, CREAM + (217,), True), 30),
               (text_img("قصه، ادامه دارد...", faf, 66, GOLD, True), 18),
               (text_img("The story goes on.", enf, 24, CREAM + (153,)), 40), (box, 0)], h // 2 - 30)
    paste_center(c, text_img(ADDRESSES, enf, 22, CREAM + (191,)), top=h - 90)
    c.convert("RGB").save(path)


def title_chip_wide(path, text, color_hex, w=1920, h=1080):
    faf = find_font(FA_BOLD)
    col = tuple(int(color_hex[i:i + 2], 16) for i in (1, 3, 5))
    t = text_img(text, faf, 38, CREAM, persian=True)
    cw, ch = t.width + 72, t.height + 34
    chip = Image.new("RGBA", (cw * SS, ch * SS), (0, 0, 0, 0))
    ImageDraw.Draw(chip).rounded_rectangle([0, 0, cw * SS - 1, ch * SS - 1], radius=ch * SS // 2,
                                           fill=(0, 0, 0, 178), outline=col, width=3 * SS)
    chip = chip.resize((cw, ch), Image.LANCZOS)
    chip.alpha_composite(t, ((cw - t.width) // 2, (ch - t.height) // 2))
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    paste_center(c, chip, top=h - 200)
    c.save(path)


def draw_all_wide(work, chip_text, series_fa, title_fa, color_hex,
                  ep_label_fa=None, series_en=None, title_en=None):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    out = {"chip": work / "chip.png", "end": work / "end.png", "open": work / "open.png"}
    title_chip_wide(out["chip"], chip_text, color_hex)
    end_card_wide(out["end"], series_fa, title_fa)
    opening_card_wide(out["open"], series_fa, title_fa, ep_label_fa, series_en, title_en)
    return out


def draw_all(work, chip_text, series_fa, title_fa, color_hex, chip_y=1060,
             ep_label_fa=None, series_en=None, title_en=None):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    out = {"tag": work / "tag.png", "chip": work / "chip.png", "end": work / "end.png",
           "open": work / "open.png"}
    brand_tag(out["tag"])
    title_chip(out["chip"], chip_text, color_hex, chip_y)
    end_card(out["end"], series_fa, title_fa)
    opening_card(out["open"], series_fa, title_fa, ep_label_fa, series_en, title_en)
    return out
