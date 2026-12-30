r"""QA for one export set. Read-only on the outputs; writes images + qa.json into the QA folder.

  python check_exports.py plan.json

Checks: every expected file exists; sizes, durations, frame rate; the films made have the same
length; loudness (-14 LUFS +-1, true peak below -1) on FINAL and both teasers; Instagram teaser 1080x1920,
site teaser 1280x720, both 40-65 s and under 10 MB; Instagram film 1280x720 and at most 50 MB; covers;
the three Word forms; no extra file of this version. Only the outputs in plan["outputs"] are expected
(owner's choice, 2026-12-30); a plan without that list expects every output. Pictures: one frame per watermark corner (from FINAL_WM)
next to the approved corner samples, and a contact sheet of each teaser.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import overlays as O  # noqa: E402


def frame(src, t, dst, scale=None):
    vf = ["-vf", f"scale={scale}"] if scale else []
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1",
                    *vf, str(dst)], check=True)


def main():
    pj = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    plan = pj["plan"]
    out = Path(plan["out_dir"])
    n = plan["names"]
    outs = plan.get("outputs", C.OUTPUTS)
    qa = out / n["qa_dir"]
    qa.mkdir(exist_ok=True)
    res, fails = {}, []

    def need(cond, msg):
        if not cond:
            fails.append(msg)

    fa_font, en_font = O.font_names()  # owner's rule 2026-12-21: all card text in IRANSans
    res["fonts"] = {"persian": fa_font, "latin": en_font}
    need("IRANSans" in fa_font and "IRANSans" in en_font,
         f"cards use {fa_font} / {en_font}, not IRANSans: install IRANSans and build the cards again")

    res["outputs"] = outs
    for key in ("final", "final_wm", "web", "instagram", "teaser", "teaser_site"):
        if key not in outs:
            continue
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
    for key, size in (("teaser", (1080, 1920)), ("teaser_site", (1280, 720))):
        if key in res:
            t = res[key]
            need(t["mb"] < 10, f"{key} is {t['mb']} MB (owner limit: under 10)")
            need((t["w"], t["h"]) == size, f"{key} is {t['w']}x{t['h']}, want {size[0]}x{size[1]}")
            need(40 <= t["sec"] <= 65, f"{key} is {t['sec']} s (want 40-65)")
            need(abs(t["lufs"] + 14) <= 1.0, f"{key} loudness {t['lufs']} (want -14)")
            need(t["true_peak"] is not None and t["true_peak"] <= -1.0, f"{key} true peak {t['true_peak']}")
    if "teaser" in res and "teaser_site" in res:
        need(abs(res["teaser"]["sec"] - res["teaser_site"]["sec"]) < 0.2, "the two teasers differ in length")
    for name in ("quality.json", "teaser_work/teaser_quality.json", "teaser_site_work/teaser_quality.json"):
        f = qa / name
        if f.exists():
            res[name.split("/")[0].replace("_work", "_quality") if "/" in name else "quality"] = \
                json.loads(f.read_text(encoding="utf-8"))
    for key, scale, tile in (("teaser", "270:480", "6x2"), ("teaser_site", "480:270", "4x3")):
        if key in res:
            step = max(res[key]["sec"] / 12, 0.5)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out / n[key]), "-vf",
                            f"fps=1/{step:.3f},scale={scale},tile={tile}", "-frames:v", "1",
                            str(qa / f"{key}_contact_sheet.jpg")], check=True)
    wm_key = next((k for k in ("final_wm", "web", "instagram") if k in res), None)  # corners from the best film made
    if wm_key:
        samples = sorted((C.ASSETS / "samples").glob("corner*.png"))
        dur = res[wm_key]["sec"]
        res["corner_check_from"] = wm_key
        rows = []
        for k, t in enumerate([30, 90, 150, 210]):
            if t >= dur:
                break
            f = qa / f"corner{k + 1}_{t}s.jpg"
            frame(out / n[wm_key], t, f, "960:540")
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
        if key not in outs:
            continue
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
        if key in outs and not (out / n[key]).exists():
            fails.append(f"missing {n[key]}")
    # Instagram parts of a film longer than 3 minutes (parts.py)
    pjs = qa / "parts.json"
    part_names = set()
    if "instagram" in outs and "final" in res and res["final"]["sec"] > 180:
        need(pjs.exists(), "the film is longer than 3 minutes but there is no parts.json (run parts.py)")
    if pjs.exists():
        pp = json.loads(pjs.read_text(encoding="utf-8"))
        res["parts"] = []
        for a_, b_ in zip(pp["parts"], pp["parts"][1:]):
            need(abs(a_["end"] - b_["start"]) < 0.002, f"parts {a_['k']} and {b_['k']} overlap or leave a gap")
        need(abs(pp["parts"][0]["start"] - pp["story"][0]) < 0.06 and abs(pp["parts"][-1]["end"] - pp["story"][1]) < 0.06,
             "the parts do not cover the whole story")
        for p_ in pp["parts"]:
            part_names |= {p_["file"], p_["cover"]}
            f, c = out / p_["file"], out / p_["cover"]
            if not f.exists() or not c.exists():
                fails.append(f"missing part {p_['k']}: {p_['file']} or its cover")
                continue
            info = C.probe(f)
            i, tp = C.measure_loudness(f)
            r = {"file": f.name, "mb": round(f.stat().st_size / 1e6, 1), "w": info["width"], "h": info["height"],
                 "sec": round(info["duration"], 2), "lufs": i, "true_peak": tp}
            res["parts"].append(r)
            need((r["w"], r["h"]) == (1280, 720), f"{f.name} is not 1280x720")
            need(r["sec"] < 179.5, f"{f.name} is {r['sec']} s (a part must stay under 3 minutes)")
            need(r["mb"] < 20, f"{f.name} is {r['mb']} MB (limit 20)")
            need(i is not None and abs(i + 14) <= 1.0, f"{f.name} loudness {i} (want -14)")
            with Image.open(c) as im:
                need(im.size == (1080, 1920), f"{c.name} is {im.size}, want (1080, 1920)")
    allowed = {n[k] for k in outs} | {n["qa_dir"]} | part_names
    extra = sorted(x.name for x in out.iterdir() if x.name not in allowed and f"_v{plan['version']:03d}" in x.name)
    if extra:
        fails.append(f"extra files of this version in the export folder: {extra}")
    report = {"results": res, "fails": fails, "verdict": "PASS" if not fails else "FAIL"}
    (qa / "qa.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
