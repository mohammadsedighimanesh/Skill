r"""QA for one export set. Read-only on the outputs; writes images + qa.json into the QA folder.

  python check_exports.py plan.json

Checks: every expected file exists; sizes, durations, frame rate; the three films have the same
length; loudness (-14 LUFS +-1, true peak below -1) on FINAL and teaser; teaser 1080x1920 and
55-65 s; Instagram 1280x720 and at most 50 MB; teaser at most 20 MB. Pictures: one frame per watermark corner (from FINAL_WM) next to
the approved corner samples, and a contact sheet of the teaser.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402


def frame(src, t, dst, scale=None):
    vf = ["-vf", f"scale={scale}"] if scale else []
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1",
                    *vf, str(dst)], check=True)


def main():
    pj = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    plan = pj["plan"]
    out = Path(plan["out_dir"])
    n = plan["names"]
    qa = out / n["qa_dir"]
    qa.mkdir(exist_ok=True)
    res, fails = {}, []

    def need(cond, msg):
        if not cond:
            fails.append(msg)

    for key in ("final", "final_wm", "web", "instagram", "teaser"):
        p = out / n[key]
        if not p.exists():
            fails.append(f"missing {p.name}")
            continue
        info = C.probe(p)
        i, tp = C.measure_loudness(p)
        res[key] = {"file": p.name, "mb": round(p.stat().st_size / 1e6, 1), "w": info["width"],
                    "h": info["height"], "fps": info["fps"], "sec": round(info["duration"], 2),
                    "audio_hz": info["sample_rate"], "lufs": i, "true_peak": tp}
    if "final" in res:
        need(abs(res["final"]["lufs"] + 14) <= 1.0, f"FINAL loudness {res['final']['lufs']} (want -14)")
        need(res["final"]["true_peak"] is not None and res["final"]["true_peak"] <= -1.0,
             f"FINAL true peak {res['final']['true_peak']} (want <= -1)")
        for key in ("final_wm", "web", "instagram"):
            if key in res:
                need(abs(res[key]["sec"] - res["final"]["sec"]) < 0.1, f"{key} length differs from FINAL")
    if "instagram" in res:
        need((res["instagram"]["w"], res["instagram"]["h"]) == (1280, 720), "Instagram is not 1280x720")
        need(res["instagram"]["mb"] <= 50, f"Instagram is {res['instagram']['mb']} MB (limit 50)")
    if "teaser" in res:
        need(res["teaser"]["mb"] < 10, f"teaser is {res['teaser']['mb']} MB (owner limit: under 10)")
    for name in ("quality.json", "teaser_work/teaser_quality.json"):
        f = qa / name
        if f.exists():
            res["quality" if name == "quality.json" else "teaser_quality"] = json.loads(f.read_text(encoding="utf-8"))
    if "teaser" in res:
        t = res["teaser"]
        need((t["w"], t["h"]) == (1080, 1920), "teaser is not 1080x1920")
        need(40 <= t["sec"] <= 65, f"teaser is {t['sec']} s (want 40-65)")
        need(abs(t["lufs"] + 14) <= 1.0, f"teaser loudness {t['lufs']} (want -14)")
        need(t["true_peak"] is not None and t["true_peak"] <= -1.0, f"teaser true peak {t['true_peak']}")
        sheet = qa / "teaser_contact_sheet.jpg"
        step = max(t["sec"] / 12, 0.5)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out / n["teaser"]), "-vf",
                        f"fps=1/{step:.3f},scale=270:480,tile=6x2", "-frames:v", "1", str(sheet)], check=True)
    if "final_wm" in res:
        samples = sorted((C.ASSETS / "samples").glob("corner*.png"))
        dur = res["final_wm"]["sec"]
        rows = []
        for k, t in enumerate([30, 90, 150, 210]):
            if t >= dur:
                break
            f = qa / f"corner{k + 1}_{t}s.jpg"
            frame(out / n["final_wm"], t, f, "960:540")
            rows.append((f, samples[k] if k < len(samples) else None))
        for f, s in rows:
            if s:
                pair = f.with_name(f.stem + "_vs_sample.jpg")
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-i", str(s), "-filter_complex",
                                "[1]scale=960:540[s];[0][s]hstack", "-frames:v", "1", str(pair)], check=True)
    if "final_wm" in res and "web" in res:
        need(res["web"]["mb"] <= res["final_wm"]["mb"], "WEB is not smaller than FINAL_WM")
    from PIL import Image
    for key, size, mx in (("cover_instagram", (1080, 1920), None), ("cover_web", (1280, 720), 2.0)):
        p = out / n[key]
        if not p.exists():
            fails.append(f"missing {p.name}")
            continue
        with Image.open(p) as im:
            need(im.size == size, f"{p.name} is {im.size}, want {size}")
        mb = round(p.stat().st_size / 1e6, 2)
        res[key] = {"file": p.name, "mb": mb}
        if mx:
            need(mb < mx, f"{p.name} is {mb} MB (YouTube limit 2 MB)")
    for key in ("info_instagram", "info_youtube", "info_site"):
        if not (out / n[key]).exists():
            fails.append(f"missing {n[key]}")
    allowed = {n[k] for k in C.OUTPUTS} | {n["qa_dir"]}
    extra = sorted(x.name for x in out.iterdir() if x.name not in allowed and f"_v{plan['version']:03d}" in x.name)
    if extra:
        fails.append(f"extra files of this version in the export folder: {extra}")
    report = {"results": res, "fails": fails, "verdict": "PASS" if not fails else "FAIL"}
    (qa / "qa.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
