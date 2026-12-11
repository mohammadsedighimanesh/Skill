r"""Print the ready-to-paste Codex job for the two covers (user rule: the user never hunts for prompts).

  python codex_job.py QA_vNNN/plan.json

The block uses only absolute paths, so it works when pasted into Codex from anywhere. Codex reads the
cover-prompt file by itself, makes both covers and saves them beside the films. Put the printed block,
unchanged, in the export report (under «گام بعدی پیشنهادی») and in the final chat reply.
"""
import json
import sys
from pathlib import Path


def job(plan_path):
    p = json.loads(Path(plan_path).read_text(encoding="utf-8"))
    pl = p["plan"]
    out = Path(pl["out_dir"])
    n = pl["names"]
    prompts = out / n["cover_prompts"]
    refs = out / n["qa_dir"] / "cover_refs"
    title = p["form"].get("title_fa") or ""
    return f"""Make the two covers for this CinaTech film. Do everything yourself; do not ask me for prompts.

1. Read this Word file completely (python-docx or any .docx reader): {prompts}
   It holds the English prompt for the film cover (section 1) and for the teaser cover (section 2).
2. Use every image in this folder as the reference for faces, clothes, colours and style: {refs}
3. Make and save, in this folder: {out}
   - {n['cover_film']}   (16:9, 1280x720, JPG under 2 MB) from section 1
   - {n['cover_teaser']} (9:16, 1080x1920, JPG) from section 2
4. Check each image: the Persian title is spelled exactly «{title}» (keep the zero-width non-joiner),
   faces match the references, no extra text, logo or watermark, hands and anatomy correct.
   If a check fails, fix it once and check again.
5. Never overwrite a file: if a name exists, add _b, _c.
6. Reply in Persian: the saved file paths, the tool you used, and PASS or FAIL for each check."""


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    print(job(sys.argv[1]))
