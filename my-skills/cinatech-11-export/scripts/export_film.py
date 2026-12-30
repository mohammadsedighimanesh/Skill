r"""Make the film outputs the owner chose, from a confirmed plan, after titles.py and film_check.py.

  python export_film.py form.json

Source: the titled film from titles.py (<QA_vNNN>/titles/titled.mp4); stops if it is missing.
1. FINAL: full film without watermark; picture copied when it is H.264 yuv420p,
   audio loudness-normalised to -14 LUFS / true peak below -1 (AAC 320k, 48 kHz).
2. FINAL_WM: full quality with the rotating watermark (only when "final_wm" is in plan outputs).
3. WEB_WM: site + YouTube, watermark, smallest file without visible loss (only with "site").
4. INSTAGRAM_WM: 720p, watermark, small file, never over 48 MB (only with "instagram").
FINAL is always made.
The watermark window comes from titles.json (never on the title cards). Never overwrites.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import form as F  # noqa: E402
import watermark as W  # noqa: E402


def make_final(src, dst):
    info = C.probe(src)
    if Path(dst).exists():
        sys.exit(f"Already exists, nothing was changed: {dst}")
    vcopy = info["vcodec"] == "h264" and info["pix_fmt"] == "yuv420p"
    video = ["-c:v", "copy"] if vcopy else [
        "-vf", C.tag709(info).rstrip(",") or "null",
        "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    if info["has_audio"]:
        audio = ["-af", C.loudnorm_filter(src), "-c:a", "aac", "-b:a", "320k", "-ar", "48000"]
    else:
        audio = ["-an"]
    C.run(["ffmpeg", "-n", "-v", "error", "-stats", "-i", src, "-map", "0:v:0", "-map", "0:a:0?",
           *video, *audio, "-movflags", "+faststart", dst])
    print(f"{Path(dst).name}: picture {'copied' if vcopy else 're-encoded CRF 14'}")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    form = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    p = F.plan(form)
    if not p["ok"]:
        sys.exit("Plan has problems:\n" + "\n".join(p["problems"]))
    out = Path(p["out_dir"])
    out.mkdir(parents=True, exist_ok=True)
    n = p["names"]
    qa = out / n["qa_dir"]
    qa.mkdir(exist_ok=True)
    (qa / "plan.json").write_text(json.dumps({"form": form, "plan": p}, ensure_ascii=False, indent=2),
                                  encoding="utf-8")
    tj = qa / "titles" / "titles.json"
    if not tj.exists():
        sys.exit(f"Run titles.py and film_check.py first (missing {tj}).")
    titles = json.loads(tj.read_text(encoding="utf-8"))
    fc = qa / "film_check.json"
    if not fc.exists() or json.loads(fc.read_text(encoding="utf-8"))["verdict"] == "FAIL":
        sys.exit("film_check.py has not passed; fix the film first (or get the owner's yes and set verdict by hand).")
    final = out / n["final"]
    todo = p["new_outputs"] if p.get("new_outputs") is not None else p["outputs"]
    if p.get("new_outputs") is not None and final.exists():
        print(f"{final.name}: kept (adding {todo} to v{p['version']:03d})")
    else:
        make_final(titles["titled"], final)
    win = {"wm_start": titles["wm_start"], "wm_end": titles["wm_end"]}
    for k in ("wm_start", "wm_end"):
        if form.get(k) is not None:
            win[k] = form[k]
    print(f"watermark window: {win}")
    outs = p["outputs"]
    films = {k: (out / n[k] if k in todo else None) for k in ("final_wm", "web", "instagram")}
    q = W.all_watermarked(final, films["final_wm"], films["web"], films["instagram"],
                          win["wm_start"], win.get("wm_end"), web_rule=form.get("web_quality", "strict"))
    qf = qa / "quality.json"
    if qf.exists():  # keep the scores of the outputs made earlier in this version
        q = {**json.loads(qf.read_text(encoding="utf-8")), **q}
    qf.write_text(json.dumps(q, indent=1), encoding="utf-8")
    made = {"final": str(final), **{k: str(v) for k, v in films.items() if v}}
    print(json.dumps({**made, "outputs": outs, "plan": str(qa / "plan.json")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
