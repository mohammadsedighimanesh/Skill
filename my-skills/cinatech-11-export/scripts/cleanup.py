r"""Keep only the approved versions inside the episode folder; delete the rest (owner rule, 2026-12-15).
Everything of an episode lives in its own folder; nothing is backed up elsewhere.

  python cleanup.py move  <episode folder> moves.json   # put files of an old film into the standard folders
  python cleanup.py plan  <episode folder> keep.json <list.csv>
  python cleanup.py apply <episode folder> <list.csv>

moves.json: [{"from": "rel/path", "to": "rel/path"}, ...] inside the episode folder; never overwrites.
keep.json:  {"keep": ["rel/path or glob", ...]} = the approved, final version of each thing
            (script, voice and dialogue, characters, locations, shot list, music and effects, edit,
            selected images and clips, and the export outputs of the approved version).
Always kept, whatever keep.json says: state/*.json and state/*.csv, the گزارش‌ها folder,
and the outputs listed in the newest 11_export/QA_vNNN/plan.json.
plan writes every other file with its size to list.csv and prints the totals per folder. It deletes nothing.
apply deletes exactly the files in list.csv (each checked again: same size and time), then empty folders.
Show the plan totals to the owner and run apply only after a clear yes: deletion is permanent.
"""
import csv
import fnmatch
import json
import os
import shutil
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cx_common as C  # noqa: E402

PROTECT_DIRS = {"گزارش‌ها", ".git"}


def rel(root, p):
    return p.relative_to(root).as_posix()


def protected(root):
    keep = set()
    st = root / "state"
    if st.is_dir():
        keep |= {rel(root, p) for p in st.iterdir() if p.is_file() and p.suffix in (".json", ".csv")}
    plans = sorted((root / "11_export").glob("QA_v*/plan.json"))
    if plans:
        pl = json.loads(plans[-1].read_text(encoding="utf-8"))["plan"]
        out = Path(pl["out_dir"])
        pj = plans[-1].parent / "parts.json"
        extra = [x for p_ in json.loads(pj.read_text(encoding="utf-8"))["parts"] for x in (p_["file"], p_["cover"])] if pj.exists() else []
        for k in [*C.OUTPUTS, *extra]:
            f = out / (pl["names"][k] if k in pl["names"] else k)
            if f.exists() and root in f.resolve().parents:
                keep.add(rel(root, f.resolve()))
    return keep


def cmd_move(root, mj):
    moves = json.loads(Path(mj).read_text(encoding="utf-8"))
    for m in moves:
        a, b = (root / m["from"]).resolve(), (root / m["to"]).resolve()
        for x in (a, b):
            if root not in x.parents:
                sys.exit(f"outside the episode folder: {x}")
        if not a.exists():
            print(f"missing, skipped: {m['from']}")
            continue
        if b.exists():
            sys.exit(f"target exists, nothing more was moved: {m['to']}")
        b.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(a), str(b))
        print(f"moved: {m['from']} -> {m['to']}")


def cmd_plan(root, kj, out_csv):
    pats = json.loads(Path(kj).read_text(encoding="utf-8"))["keep"]
    keep = protected(root)
    rows, tot = [], defaultdict(lambda: [0, 0])
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in PROTECT_DIRS]
        for fn in fns:
            p = Path(dp) / fn
            r = rel(root, p)
            if r in keep or any(fnmatch.fnmatch(r, g) or r.startswith(g.rstrip("/") + "/") for g in pats):
                continue
            s = p.stat()
            rows.append({"path": r, "bytes": s.st_size, "mtime": int(s.st_mtime)})
            top = r.split("/")[0] if "/" in r else "."
            tot[top][0] += 1
            tot[top][1] += s.st_size
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["path", "bytes", "mtime"])
        w.writeheader()
        w.writerows(rows)
    summary = {k: {"files": v[0], "mb": round(v[1] / 1e6, 1)} for k, v in sorted(tot.items())}
    print(json.dumps({"delete_files": len(rows), "delete_mb": round(sum(r["bytes"] for r in rows) / 1e6, 1),
                      "per_folder": summary, "list": str(out_csv)}, ensure_ascii=False, indent=1))


def cmd_apply(root, in_csv):
    keep = protected(root)
    done, skipped, freed = 0, [], 0
    with open(in_csv, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            p = (root / r["path"]).resolve()
            if root not in p.parents or r["path"] in keep or p.parts[len(root.parts)] in PROTECT_DIRS:
                skipped.append((r["path"], "protected"))
                continue
            if not p.is_file():
                skipped.append((r["path"], "gone"))
                continue
            s = p.stat()
            if s.st_size != int(r["bytes"]) or int(s.st_mtime) != int(r["mtime"]):
                skipped.append((r["path"], "changed since the plan"))
                continue
            p.unlink()
            done += 1
            freed += s.st_size
    for dp, dns, fns in sorted(os.walk(root), key=lambda x: -len(x[0])):
        d = Path(dp)
        if d != root and not any(d.iterdir()) and d.name not in PROTECT_DIRS:
            d.rmdir()
    print(json.dumps({"deleted": done, "freed_mb": round(freed / 1e6, 1), "skipped": skipped},
                     ensure_ascii=False, indent=1))


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    act, root = sys.argv[1], Path(sys.argv[2]).resolve()
    if not root.is_dir():
        sys.exit(f"not a folder: {root}")
    if act == "move":
        cmd_move(root, sys.argv[3])
    elif act == "plan" and len(sys.argv) == 5:
        cmd_plan(root, sys.argv[3], sys.argv[4])
    elif act == "apply":
        cmd_apply(root, sys.argv[3])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
