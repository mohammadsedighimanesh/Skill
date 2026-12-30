r"""Write a Word deliverable from a Markdown draft. Export folders hold Word only (user rule 2026-12).

  python to_word.py <draft.md in the scratchpad> <target .docx in the export folder>

The draft stays in the scratchpad; nothing .md is written beside the films. Never overwrites.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import md2docx as m  # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    if dst.suffix.lower() != ".docx":
        sys.exit("target must be .docx")
    if dst.exists():
        sys.exit(f"Already exists, nothing was changed: {dst}")
    m.USE_HEADING_STYLES = True
    m.convert(str(src), str(dst))
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # Persian names on a cp1252 console
    print(dst)
