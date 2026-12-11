r"""Make the three film outputs from a confirmed plan.

  python export_film.py form.json

1. FINAL (clean archive): picture copied untouched when it is already H.264 yuv420p,
   audio loudness-normalised to -14 LUFS / true peak below -1 (AAC 320k, 48 kHz).
2. FINAL_WM (YouTube + site) and 3. INSTAGRAM_WM (720p) with the rotating watermark.
Never overwrites. Prints the paths it wrote.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402
import form as F  # noqa: E402
import watermark as W  # noqa: E402
import wm_window as WW  # noqa: E402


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
    final = out / n["final"]
    make_final(form["src"], final)
    win = WW.window(final)  # auto-detect, then let wm_start / wm_end in form.json override each on its own
    for k in ("wm_start", "wm_end"):
        if form.get(k) is not None:
            win[k] = form[k]
    print(f"watermark window: {win}")
    q = W.site_and_instagram(final, out / n["final_wm"], out / n["instagram"], win["wm_start"], win.get("wm_end"))
    (qa / "quality.json").write_text(json.dumps(q, indent=1), encoding="utf-8")
    print(json.dumps({"final": str(final), "final_wm": str(out / n["final_wm"]),
                      "instagram": str(out / n["instagram"]),
                      "plan": str(qa / "plan.json")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
