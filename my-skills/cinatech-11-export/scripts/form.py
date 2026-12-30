r"""Pre-fill the export form and show the plan.

  python form.py guess [path]            # guess every field from a film file or a folder; prints JSON
  python form.py plan  form.json          # check a filled form, compute names/version; prints JSON + table

form.json keys: src, kind (series|film), code, series_fa, series_en, season, episode,
title_fa, title_en, kids (bool), teaser_voice (film|local|elevenlabs|file), voice_file,
titles (bool: add opening title and end credits, default true), credits (list of "نقش: نام" lines),
outputs = which outputs to make (owner's rule 2026-12-30): "site" (YouTube + website), "instagram", "all",
  or a list such as ["site", "-teaser_site", "final_wm"]; the titled FINAL without watermark is always made,
  FINAL_WM (full quality with watermark) only when named. A form without "outputs" makes every output (old behaviour).
web_quality = "strict" (default: every sample VMAF >= 97) or "balanced" (average >= 97, none under 95): smaller WEB file.
version = (optional) add outputs to an existing export version instead of starting a new one: the titled FINAL,
  titles and film check of that version are reused and only the outputs it does not have yet are made.
out_dir = the folder where every output is saved: the episode's own 11_export folder
(<episode folder>\11_export). Nothing is saved anywhere else.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402

STUDIO = Path(r"G:\04) CinaTech Studio")
PERSIAN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")


def latest_film(folder):
    vids = [p for p in folder.rglob("*.mp4")
            if not re.search(r"_WM|TEASER|INSTAGRAM|_raw|take\d|QA_", p.name, re.I)]
    return max(vids, key=lambda p: p.stat().st_mtime) if vids else None


def episode_root_of(path):
    """The episode's own folder: the nearest parent with state/ or 11_export/, else a parent named
    like 'EP01 - ...' or 'S01E01', else the film's folder."""
    for parent in list(path.parents):
        if (parent / "state").is_dir() or (parent / "11_export").is_dir():
            return parent
    for parent in list(path.parents):
        if re.match(r"(EP\s*\d+|S\d{2}E\d{2})", parent.name.translate(PERSIAN_DIGITS), re.I):
            return parent
    return path.parent


def series_root_of(path):
    codes = C.load_codes()["series"]
    for parent in [path] + list(path.parents):
        for code, s in codes.items():
            if parent.name == s.get("folder"):
                return parent, code
        if (parent / "11_EXPORTS").is_dir():
            return parent, None
    return None, None


def guess(arg):
    p = Path(arg).resolve() if arg else Path.cwd()
    src = p if p.is_file() else latest_film(p)
    form = {"src": str(src) if src else None, "kind": "series", "code": None, "series_fa": None,
            "series_en": None, "season": 1, "episode": None, "title_fa": None, "title_en": None,
            "kids": None, "teaser_voice": "film", "voice_file": None, "titles": True,
            "credits": ["ساخت: سیناتک"], "outputs": "all"}
    if src:
        root, code = series_root_of(src)
        if code:
            s = C.load_codes()["series"][code]
            form.update(code=code, series_fa=s["fa"], series_en=s.get("en"), kids=s.get("kids"))
        form["series_root"] = str(root) if root else None
        text = str(src).translate(PERSIAN_DIGITS)
        m = re.search(r"\bEP?(\d{1,3})\b|EP(\d{1,3})|_E(\d{2})", text, re.I)
        if m:
            form["episode"] = int(next(g for g in m.groups() if g))
        m = re.search(r"_S(\d{2})", text)
        if m:
            form["season"] = int(m.group(1))
        for parent in src.parents:  # episode folder like "EP01- کدو قلقله‌زن"
            m = re.match(r"EP\s*\d+\s*-\s*(.+)$", parent.name.translate(PERSIAN_DIGITS))
            if m:
                form["title_fa"] = m.group(1).strip()
                break
        season = None if form["kind"] == "film" else form["season"]
        form["out_dir"] = str(episode_root_of(src) / "11_export")
        info = C.probe(src)
        form["src_info"] = {k: info[k] for k in ("width", "height", "fps", "duration")}
        try:
            import wm_window
            w = wm_window.window(src)
            form.update(wm_start=w["wm_start"], wm_end=w["wm_end"], wm_logo=w["logo"], wm_end_card=w["end_card"])
        except Exception as e:  # detection is a convenience; the user can type the window
            form["wm_note"] = f"wm window not detected: {e}"
    form.setdefault("out_dir", None)
    missing = [k for k in ("src", "out_dir", "code", "series_fa", "episode", "title_fa", "title_en", "kids")
               if form.get(k) in (None, "")]
    form["missing"] = missing
    return form


def plan(form):
    problems = []
    src = Path(form["src"])
    if not src.exists():
        problems.append(f"فایل فیلم پیدا نشد: {src}")
    film = form.get("kind") == "film"
    code = (form.get("code") or "").upper()
    if not re.fullmatch(r"[A-Z]{2,5}", code):
        problems.append("کد لاتین سریال باید ۲ تا ۵ حرف انگلیسی بزرگ باشد (مثل QC).")
    if not film and not form.get("episode"):
        problems.append("شمارهٔ قسمت لازم است.")
    for k, fa in (("title_fa", "نام فارسی"), ("title_en", "نام انگلیسی")):
        if not form.get(k):
            problems.append(f"{fa} خالی است.")
    if form.get("web_quality", "strict") not in ("strict", "balanced"):
        problems.append("کیفیت فیلم سایت یکی از strict (پیش‌فرض) یا balanced است.")
    voice = form.get("teaser_voice", "film")
    if voice not in ("film", "local", "elevenlabs", "file"):
        problems.append("صدای تیزر یکی از film / local / elevenlabs / file است.")
    if voice == "file" and not (form.get("voice_file") and Path(form["voice_file"]).exists()):
        problems.append("برای «فایل خودم» مسیر فایل صدا لازم است و باید وجود داشته باشد.")
    outputs, bad = C.resolve_outputs(form.get("outputs"))
    problems += bad
    season = None if film else form.get("season", 1)
    episode = None if film else form.get("episode")
    if form.get("out_dir"):
        out_dir = Path(form["out_dir"])
        if not out_dir.is_absolute():
            problems.append("مسیر ذخیره باید کامل باشد (مثل G:\\...\\EP01\\11_export).")
        elif not Path(out_dir.anchor).exists():
            problems.append(f"درایو مسیر ذخیره پیدا نشد: {out_dir.anchor}")
    else:
        out_dir = episode_root_of(src) / "11_export"
    base = C.base_name(code or "XX", season, episode)
    new_outputs = None
    if form.get("version"):  # add outputs to an existing version (owner's rule 2026-12-30)
        ver = int(form["version"])
        old = out_dir / f"QA_v{ver:03d}" / "plan.json"
        if not old.exists():
            problems.append(f"نسخهٔ v{ver:03d} در این پوشه پیدا نشد ({old}).")
        else:
            prev = json.loads(old.read_text(encoding="utf-8"))["plan"].get("outputs", C.OUTPUTS)
            new_outputs = [k for k in outputs if k not in prev]
            outputs = [k for k in C.OUTPUTS if k in prev or k in outputs]
            if not new_outputs:
                problems.append(f"همهٔ خروجی‌های خواسته‌شده در v{ver:03d} از قبل هست؛ چیزی برای ساختن نمانده.")
            if not (out_dir / C.names(base, ver)["final"]).exists():
                problems.append(f"فیلم FINAL نسخهٔ v{ver:03d} پیدا نشد؛ آن را دوباره از ابتدا بسازید.")
    else:
        ver = C.next_version(out_dir, base)
    info = C.probe(src) if src.exists() else {}
    if info and not (info["width"] * 9 == info["height"] * 16 and info["height"] in (1080, 2160)):
        problems.append(f"فیلم باید ۱۶:۹ با ۱۰۸۰ یا ۲۱۶۰ باشد؛ این فایل {info['width']}×{info['height']} است.")
    known = C.load_codes()["series"]
    new_code = bool(code) and code not in known
    dur = info.get("duration") or 0
    return {"ok": not problems, "problems": problems, "out_dir": str(out_dir), "base": base,
            "version": ver, "names": C.names(base, ver), "outputs": outputs, "new_outputs": new_outputs,
            "instagram_parts": "instagram" in outputs and dur > 180,
            "src_info": info, "new_series_code": new_code}


def table(p):
    rows = [("پوشهٔ خروجی", p["out_dir"]), ("نسخه", f"v{p['version']:03d}")]
    labels = {"final": "۱. فیلم کامل بدون واترمارک (با تیتراژ)", "final_wm": "۲. فیلم کامل با واترمارک",
              "web": "۳. سایت و یوتیوب، با واترمارک، حجم کم", "instagram": "۴. اینستاگرام، با واترمارک، حجم کم",
              "cover_instagram": "۵. کاور اینستاگرام", "cover_web": "۵. کاور یوتیوب و سایت",
              "teaser": "۶. تیزر اینستاگرام (عمودی)، زیر ۱۰ مگابایت",
              "teaser_site": "۶. تیزر سایت (افقی)، زیر ۱۰ مگابایت",
              "info_instagram": "۷. فرم اطلاعات اینستاگرام", "info_youtube": "۷. فرم اطلاعات یوتیوب",
              "info_site": "۷. فرم اطلاعات سایت"}
    outs = p.get("outputs", C.OUTPUTS)
    fresh = p.get("new_outputs")
    rows += [(labels[k] + ("" if fresh is None or k in fresh else " (از قبل هست)"), p["names"][k])
             for k in labels if k in outs]
    if p.get("instagram_parts"):
        rows.append(("۴ب. بخش‌های اینستاگرام (فیلم بلندتر از ۳ دقیقه)", f"{p['base']}_INSTAGRAM_P01ofNN_v{p['version']:03d}_WM.mp4 …"))
    skipped = [labels[k] for k in labels if k not in outs]
    if skipped:
        rows.append(("ساخته نمی‌شود (انتخاب شما)", " · ".join(s.split(". ", 1)[-1] for s in skipped)))
    out = "| مورد | مقدار |\n|---|---|\n" + "\n".join(f"| {a} | `{b}` |" for a, b in rows)
    if p["problems"]:
        out += "\n\nمشکل‌ها:\n" + "\n".join(f"- {x}" for x in p["problems"])
    return out


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("guess", "plan"):
        sys.exit(__doc__)
    if sys.argv[1] == "guess":
        print(json.dumps(guess(sys.argv[2] if len(sys.argv) > 2 else None), ensure_ascii=False, indent=2))
    else:
        form = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        p = plan(form)
        print(json.dumps(p, ensure_ascii=False, indent=2))
        print()
        print(table(p))


if __name__ == "__main__":
    main()
