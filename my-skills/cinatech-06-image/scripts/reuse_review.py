"""Offline read-only triage of expected image rows. Never create or approve an asset."""
import argparse, csv, hashlib
from pathlib import Path

def classify(root, row):
    from PIL import Image
    root = Path(root).resolve()
    name = row.get("file") or ""
    p = (root / name).resolve()
    if not name or not p.is_relative_to(root):
        return "INVALID_PATH"
    if not p.exists():
        return "MISSING"
    if not p.is_file():
        return "INVALID_PATH"
    try:
        with Image.open(p) as im:
            im.load()
            size = "%dx%d" % im.size
        if row.get("size") and size != row["size"]:
            return "SIZE_REVIEW"
        if not row.get("sha256"):
            return "NO_DIGEST"
        if hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"].lower():
            return "HASH_REVIEW"
    except (OSError, ValueError, Image.DecompressionBombError):
        return "UNREADABLE"
    return "REUSE_CANDIDATE"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("root", "manifest", "new_csv"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    with args.manifest.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or "file" not in rows[0]:
        parser.error("Need non-empty expected rows with file, sha256 and optional size")
    with args.new_csv.open("x", encoding="utf-8-sig", newline="") as f:
        out = csv.DictWriter(f, fieldnames=[*rows[0], "file_review", "visual_review"])
        out.writeheader()
        for row in rows:
            out.writerow(dict(row, file_review=classify(args.root,row), visual_review="PENDING"))

if __name__ == "__main__":
    main()
