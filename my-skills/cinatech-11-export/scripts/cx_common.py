"""Shared helpers for the cinatech-11-export skill: paths, probing, naming, loudness."""
import json
import re
import subprocess
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
ASSETS = SKILL / "assets"
CODES_FILE = SKILL / "series_codes.json"
LOUD_I, LOUD_TP, LOUD_LRA = -14.0, -1.5, 11.0


def run(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], check=True, **kw)


def probe(path):
    """Return dict: width, height, fps (string), duration, vcodec, pix_fmt, has_audio, sample_rate."""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,color_space,color_range:format=duration",
         "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    info = json.loads(out)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if v is None:
        raise SystemExit(f"No video stream in {path}")
    return {
        "width": v["width"], "height": v["height"], "fps": v["r_frame_rate"],
        "duration": float(info["format"]["duration"]), "vcodec": v["codec_name"],
        "pix_fmt": v.get("pix_fmt"), "has_audio": a is not None,
        "sample_rate": int(a["sample_rate"]) if a else None,
        "color_space": v.get("color_space"), "color_range": v.get("color_range"),
    }


def tag709(info):
    """Filter prefix that labels an untagged (or BT.709) HD source as BT.709 limited range.
    ffmpeg 7+/9 converts frames whose colour tags differ from the output tags; an untagged film is then
    read as BT.601 and re-matrixed to BT.709, which darkens warm colours (found on QC EP01, 12-2026).
    Labelling the source keeps its pixels exactly as approved. A source tagged otherwise is left to ffmpeg."""
    if info.get("color_space") in (None, "unknown", "bt709") and info.get("color_range") in (None, "unknown", "tv"):
        return "setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709,"
    return ""


def load_codes():
    return json.loads(CODES_FILE.read_text(encoding="utf-8"))


def save_codes(data):
    CODES_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def base_name(code, season=None, episode=None):
    """QC_S01_E01 for a series episode, ARS_FILM for a single film."""
    code = code.upper()
    if episode is None:
        return f"{code}_FILM"
    return f"{code}_S{int(season):02d}_E{int(episode):02d}"


def episode_folder(season=None, episode=None):
    return "FILM" if episode is None else f"S{int(season):02d}E{int(episode):02d}"


def next_version(out_dir, base):
    """Next free vNNN for base in out_dir (looks at every file of that base)."""
    best = 0
    if out_dir.exists():
        for p in out_dir.iterdir():
            m = re.match(re.escape(base) + r"_.*?_v(\d{3})", p.stem)
            if m:
                best = max(best, int(m.group(1)))
    return best + 1


def names(base, ver):
    """Every file the export makes (owner's list, 2026-12-15). Nothing else is written to the export folder."""
    v = f"v{ver:03d}"
    return {
        "final": f"{base}_FINAL_{v}.mp4",              # 1. full film, titles added, no watermark
        "final_wm": f"{base}_FINAL_{v}_WM.mp4",        # 2. full film, watermark, full quality
        "web": f"{base}_WEB_{v}_WM.mp4",               # 3. watermark, small file for site + YouTube
        "instagram": f"{base}_INSTAGRAM_{v}_WM.mp4",   # 4. watermark, small file for Instagram
        "cover_instagram": f"{base}_COVER_INSTAGRAM_{v}.jpg",   # 5. 1080x1920, text inside the 4:5 middle
        "cover_web": f"{base}_COVER_YOUTUBE_SITE_{v}.jpg",      # 5. 1280x720, under 2 MB
        "teaser": f"{base}_TEASER_INSTAGRAM_{v}_WM.mp4",  # 6. vertical 1080x1920, under 10 MB
        "teaser_site": f"{base}_TEASER_SITE_{v}_WM.mp4",  # 6. horizontal 1280x720, same template, under 10 MB
        "info_instagram": f"{base}_INFO_INSTAGRAM_{v}.docx",    # 7. Word forms
        "info_youtube": f"{base}_INFO_YOUTUBE_{v}.docx",
        "info_site": f"{base}_INFO_SITE_{v}.docx",
        "qa_dir": f"QA_{v}",                           # work folder; removed in the clean-up step
        "report": f"{base}_EXPORT_REPORT_{v}.docx",    # saved in the project's گزارش‌ها folder, not here
    }

OUTPUTS = ["final", "final_wm", "web", "instagram", "cover_instagram", "cover_web", "teaser", "teaser_site",
           "info_instagram", "info_youtube", "info_site"]

# Owner's rule 2026-12-30: the owner chooses which outputs an export makes.
# "final" (titled film without watermark, the archive master) is always made.
GROUPS = {
    "site": ["web", "cover_web", "teaser_site", "info_youtube", "info_site"],          # YouTube + website
    "instagram": ["instagram", "cover_instagram", "teaser", "info_instagram"],          # + parts if longer than 3 min
}
GROUPS["all"] = GROUPS["site"] + GROUPS["instagram"]
WORDS = {  # what the owner may type after the skill name, Persian or English
    "site": "site web youtube yt سایت یوتیوب وب",
    "instagram": "instagram insta ig reels اینستاگرام اینستا ریلز",
    "all": "all both همه هردو هر‌دو کامل",
    "final_wm": "final_wm wm-full master_wm باکیفیت_واترمارک",
}


FILLER = {"و", "and", "&", "فقط", "only", "just", "خروجی", "خروجی‌های", "outputs", "output", "برای", "for", "export"}


def resolve_outputs(spec):
    """Turn the owner's choice into the ordered list of output keys.
    spec: None (old form: every output, as before 2026-12-30), a string such as "اینستاگرام" or
    "site,-teaser_site", or a list of group names, output keys and "-key" to drop one.
    Returns (keys, problems)."""
    if spec is None:
        return list(OUTPUTS), []
    if isinstance(spec, str):
        spec = [x for x in re.split(r"[\s,،+]+", spec.strip()) if x and x not in FILLER]
    want, drop, problems = set(), set(), []
    for raw in spec:
        tok = str(raw).strip().lower()
        neg = tok.startswith("-")
        tok = tok.lstrip("-")
        key = next((g for g, w in WORDS.items() if tok in w.split()), tok)
        keys = GROUPS.get(key, [key])
        if any(k not in OUTPUTS for k in keys):
            problems.append(f"خروجی ناشناخته: {raw} (مجاز: site، instagram، all یا نام یک خروجی)")
            continue
        (drop if neg else want).update(keys)
    keys = [k for k in OUTPUTS if k == "final" or (k in want and k not in drop)]
    if keys == ["final"] and not problems:
        problems.append("هیچ بسته‌ای انتخاب نشده است: site (یوتیوب و سایت)، instagram یا all.")
    return keys, problems


def measure_loudness(path, start=None, dur=None):
    """Integrated LUFS and true peak via ebur128."""
    cmd = ["ffmpeg", "-hide_banner", "-nostats"]
    if start is not None:
        cmd += ["-ss", f"{start}"]
    if dur is not None:
        cmd += ["-t", f"{dur}"]
    cmd += ["-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    summ = err[err.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", summ)
    tp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ)
    return (float(i.group(1)) if i else None, float(tp.group(1)) if tp else None)


def loudnorm_filter(path, extra_pre=""):
    """Two-pass loudnorm: measure, then return the second-pass filter string."""
    pre = (extra_pre + ",") if extra_pre else ""
    err = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af",
         f"{pre}loudnorm=I={LOUD_I}:TP={LOUD_TP}:LRA={LOUD_LRA}:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    js = json.loads(err[err.rfind("{"):err.rfind("}") + 1])
    return (f"{pre}loudnorm=I={LOUD_I}:TP={LOUD_TP}:LRA={LOUD_LRA}"
            f":measured_I={js['input_i']}:measured_TP={js['input_tp']}"
            f":measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}"
            f":offset={js['target_offset']}:linear=true,aresample=48000")
