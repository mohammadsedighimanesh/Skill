"""Strict structural preflight for one episode. Never grants creative approval."""
import csv, sys, subprocess, argparse, math
from pathlib import Path
p = argparse.ArgumentParser()
p.add_argument("states", type=Path)
p.add_argument("--checker", type=Path, default=Path(__file__).resolve().parents[2]/"cinatech-06-image/scripts/check_continuity.py")
p.add_argument("--colors", nargs=3, metavar=("BOXES","PALETTE","ROOT"))
a = p.parse_args()
def need(ok, why):
    if not ok:
        p.error(why)
def table(file, fields):
    with open(file, encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    need(rows and all(all((r.get(k) or "").strip() for k in fields.split()) for r in rows), f"{file}: need {fields}")
    return rows
need(a.checker.is_file(), "Missing CinaTech checker. Supply --checker")
shots, orders, entities, seen = {}, {}, {}, set()
for r in table(a.states, "scene shot order moment entity state mark pose holding"):
    s, n, m, e = [r[k].strip() for k in ("scene","shot","moment","entity")]
    o = float(r["order"])
    need(math.isfinite(o) and shots.setdefault(n,(s,o))==(s,o) and orders.setdefault(o,n)==n, f"ambiguous shot/order {n}")
    need(m in ("start","end") and (n,m,e) not in seen, f"duplicate or bad moment {n} {m} {e}")
    seen.add((n,m,e))
    entities.setdefault(s,set()).add(e)
for n,(s,o) in shots.items():
    for e in entities[s]:
        for m in ("start","end"):
            need((n,m,e) in seen, f"missing {n} {m} {e}, use explicit offscreen state")
def run(*args):
    result = subprocess.run([sys.executable,"-B",str(a.checker),*args],capture_output=True,text=True)
    print(result.stdout, result.stderr)
    if result.returncode or any(line.startswith("WARN ") for line in result.stdout.splitlines()):
        sys.exit(result.returncode or 1)
run("states",str(a.states))
if a.colors:
    boxes, palette, root = a.colors
    from PIL import Image
    def key(r):
        return tuple(r[k].strip() for k in ("asset_id","state","part"))
    keys = set()
    for r in table(palette,"asset_id state part hex"):
        need(key(r) not in keys and 0 <= float(r.get("tolerance_deltaE") or 5) <= 5, "duplicate or threshold outside 0..5")
        keys.add(key(r))
    for r in table(boxes,"frame asset_id state part x0 y0 x1 y1"):
        x,y,X,Y = [int(r[k]) for k in ("x0","y0","x1","y1")]
        with Image.open(Path(root)/r["frame"]) as im:
            need(key(r) in keys and 0<=x<X<=im.width and 0<=y<Y<=im.height, f"bad region {r}")
    run("colors",boxes,palette,"--root",root)
print("Technical checks only. Visual review and owner approval still required.")
