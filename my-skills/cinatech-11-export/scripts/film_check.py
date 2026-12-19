r"""Quality check of the titled film before any output is made.

  python film_check.py <QA_vNNN>/titles/titles.json

Measures and writes <QA_vNNN>/film_check.json and <QA_vNNN>/film_check_sheet.jpg:
  - size, frame rate, length, audio present, picture and sound the same length;
  - loudness (LUFS, true peak) for information; the outputs are normalised to -14 LUFS later;
  - black stretches (>= 0.5 s) and frozen picture (>= 2 s) inside the film part (not the title cards);
  - silences >= 3 s inside the film part (often fine, listed for a look);
  - frames at the joins (title -> film, film -> credits) and through the film, tiled into one sheet.
FAIL only for hard faults (no audio, length mismatch, black or frozen stretch in the film part).
Everything else is a note. Looking at the sheet is still required: the script cannot judge the picture.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402


def _err(cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8",
                          errors="replace").stderr


def spans(text, key):
    s = [float(x) for x in re.findall(key + r"_start: ?([\d.]+)", text)]
    e = [float(x) for x in re.findall(key + r"_end: ?([\d.]+)", text)]
    return [(round(a, 2), round(b, 2)) for a, b in zip(s, e)]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    tj = Path(sys.argv[1])
    t = json.loads(tj.read_text(encoding="utf-8"))
    qa = tj.parent.parent
    src = Path(t["titled"])
    info = C.probe(src)
    dur = info["duration"]
    a0, a1 = t["open_sec"], t["open_sec"] + t["film_sec"]
    fails, notes = [], []
    if not info["has_audio"]:
        fails.append("فیلم صدا ندارد")
    vdur_lines = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                 "stream=duration", "-of", "csv=p=0", str(src)],
                                capture_output=True, text=True).stdout.strip().splitlines()
    durations = {float(x.strip()) for x in vdur_lines if x.strip() and x.strip() != "N/A"}
    if len(durations)>1: raise ValueError("conflicting stream durations")
    vdur = next(iter(durations), dur)
    if abs(vdur - dur) > 0.2:
        fails.append(f"طول تصویر ({vdur:.2f}s) و کل فایل ({dur:.2f}s) یکی نیست")
    lufs, tp = C.measure_loudness(src) if info["has_audio"] else (None, None)
    log = _err(["ffmpeg", "-hide_banner", "-i", src, "-vf",
                "blackdetect=d=0.5:pix_th=0.10,freezedetect=n=-60dB:d=2", "-af", "silencedetect=n=-50dB:d=3",
                "-f", "null", "-"])
    inside = lambda s: s[1] > a0 + 0.3 and s[0] < a1 - 0.3  # noqa: E731
    black = [s for s in spans(log, "black") if inside(s)]
    freeze = [(float(a), float(b)) for a, b in zip(re.findall(r"freeze_start: ([\d.]+)", log),
                                                   re.findall(r"freeze_end: ([\d.]+)", log))]
    freeze = [s for s in freeze if inside(s)]
    silence = [s for s in spans(log, "silence") if inside(s)]
    long_black = [s for s in black if s[1] - s[0] >= 2.0]
    if long_black:
        fails.append(f"تصویر سیاه ۲ ثانیه یا بیشتر داخل فیلم: {long_black}")
    if len(long_black) < len(black):
        notes.append(f"سیاهی کوتاه (شاید فید عمدی است؛ نگاه کنید): {[s for s in black if s not in long_black]}")
    if freeze:
        fails.append(f"تصویر ثابت (یخ‌زده) داخل فیلم: {freeze}")
    if silence:
        notes.append(f"سکوت ۳ ثانیه یا بیشتر (گوش کنید): {silence}")
    if info["height"] not in (1080, 2160):
        fails.append(f"ارتفاع تصویر {info['height']} است؛ ۱۰۸۰ یا ۲۱۶۰ لازم است")
    marks = sorted({1.0, a0 - 0.4, a0 + 0.4, a0 + (a1 - a0) * 0.25, a0 + (a1 - a0) * 0.5,
                    a0 + (a1 - a0) * 0.75, a1 - 0.4, a1 + 0.4, dur - 1.0})
    marks = [m for m in marks if 0 <= m < dur]
    work = qa / "film_check_frames"
    work.mkdir(exist_ok=True)
    for k, m in enumerate(marks):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{m:.2f}", "-i", str(src), "-frames:v", "1",
                        "-vf", "scale=480:-2", str(work / f"f{k:02d}.jpg")], check=True)
    sheet = qa / "film_check_sheet.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "1", "-i", str(work / "f%02d.jpg"),
                    "-vf", "tile=3x3", "-frames:v", "1", str(sheet)], check=True)
    rep = {"file": str(src), "w": info["width"], "h": info["height"], "fps": info["fps"], "sec": round(dur, 2),
           "lufs": lufs, "true_peak": tp, "frames_at": [round(m, 2) for m in marks], "sheet": str(sheet),
           "fails": fails, "notes": notes, "verdict": "FAIL" if fails else "PASS (look at the sheet)"}
    (qa / "film_check.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rep, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
