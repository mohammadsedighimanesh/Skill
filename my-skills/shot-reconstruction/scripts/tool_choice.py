"""One recorded decision per shot for every Blender extension: used, not needed (why), or useful but not ready (why).

  python -B tool_choice.py new FILE.csv SHOT [SHOT ...]   writes an empty table, never overwrites
  python -B tool_choice.py check FILE.csv                 exit 0 when every row is decided, 1 otherwise
"""
import csv, sys
from pathlib import Path
TOOLS = ("Kimodo Bridge", "Mixamo Rig", "Flow", "Perspective Match", "fSpy", "AutoTrack", "BlenderKit", "PolyQuilt",
         "Ucupaint", "Parallax Node", "LeoMoon LightStudio", "VRM", "Masked SVG", "Higgsfield Blender")
HEAD = ["shot", "tool", "status", "reason_or_evidence"]; OK = {"used", "not_needed", "not_ready"}


def check(rows):
    bad, seen = [], {}
    for r in rows:
        k = (r["shot"], r["tool"])
        if k in seen: bad.append(f"{k[0]} / {k[1]}: written twice")
        seen[k] = r
        if r["tool"] not in TOOLS: bad.append(f"{k[0]} / {k[1]}: unknown tool")
        if r["status"] not in OK: bad.append(f"{k[0]} / {k[1]}: status must be used, not_needed or not_ready")
        elif len(r["reason_or_evidence"].strip()) < 5: bad.append(f"{k[0]} / {k[1]}: give the reason, or the file that proves the use")
    for s in {r["shot"] for r in rows}:
        bad += [f"{s} / {t}: missing" for t in TOOLS if (s, t) not in seen]
    return bad or ([] if rows else ["empty table"])


def main(a):
    if len(a) >= 3 and a[0] == "new":
        with Path(a[1]).open("x", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f); w.writerow(HEAD); w.writerows([s, t, "", ""] for s in a[2:] for t in TOOLS)
        return 0
    if len(a) == 2 and a[0] == "check":
        with Path(a[1]).open(encoding="utf-8-sig", newline="") as f: bad = check(list(csv.DictReader(f)))
        print("\n".join(bad) or "PASS"); return int(bool(bad))
    print(__doc__); return 2


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
