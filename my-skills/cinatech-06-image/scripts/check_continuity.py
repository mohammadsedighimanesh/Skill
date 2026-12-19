"""Episode continuity checks for CinaTech (see references/episode-image-lock.md).

  python check_continuity.py states <shot_states.csv>
      Jumps between shots, teleports and silent changes inside a shot,
      entities that appear or vanish, unplanned costume changes.

  python check_continuity.py colors <color_boxes.csv> <palette.csv> [--root DIR]
      Median colour of each box in each frame against palette.csv (CIEDE2000).
      color_boxes.csv: frame,asset_id,state,part,x0,y0,x1,y1   (pixels)
      palette.csv:     asset_id,state,part,hex[,tolerance_deltaE]

Exit code 0 = PASS, 1 = FAIL found, 2 = bad input.
"""
import csv, math, os, sys
from collections import defaultdict

FIELDS = ("state", "mark", "pose", "holding")


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def check_states(path):
    rows = read_csv(path)
    need = {"scene", "shot", "order", "moment", "entity"} | set(FIELDS)
    if not rows or need - set(rows[0]):
        print("bad input: columns needed:", ", ".join(sorted(need)))
        return 2
    shots = {}
    for r in rows:
        try:
            o = float(r["order"])
        except ValueError:
            print("bad order value in shot", r["shot"]); return 2
        s = shots.setdefault(r["shot"], {"scene": r["scene"], "order": o, "start": {}, "end": {}})
        m = r["moment"].lower()
        if m not in ("start", "end"):
            print("bad moment", r["moment"], "in", r["shot"]); return 2
        s[m][r["entity"]] = r
    order = sorted(shots, key=lambda k: shots[k]["order"])
    errors, warns = [], []
    for sh in order:
        s = shots[sh]
        for e in set(s["start"]) | set(s["end"]):
            a, b = s["start"].get(e), s["end"].get(e)
            if not a or not b:
                if not (b or a).get("action"):
                    warns.append(f"{sh} {e}: only in {'start' if a else 'end'} row and no action says it enters or leaves")
                continue
            diff = [f for f in FIELDS if a[f] != b[f]]
            if "mark" in diff and not (b.get("path") and b.get("action")):
                errors.append(f"{sh} {e}: TELEPORT inside shot {a['mark']} -> {b['mark']} with no path/action; add path or a bridge shot")
            other = [f for f in diff if f != "mark"]
            if other and not b.get("action"):
                errors.append(f"{sh} {e}: {', '.join(other)} change inside shot with no action: " + "; ".join(f"{f} {a[f]} -> {b[f]}" for f in other))
    for n, m in zip(order, order[1:]):
        p, q = shots[n], shots[m]
        if p["scene"] != q["scene"]:
            continue
        for e in set(p["end"]) | set(q["start"]):
            a, b = p["end"].get(e), q["start"].get(e)
            if not a or not b:
                leaving = a and not b
                explained = (a or {}).get("action") or (b or {}).get("action")
                if not explained:
                    warns.append(f"{n} -> {m} {e}: {'missing at start of ' + m if leaving else 'appears at start of ' + m} with no action")
                continue
            cut = b.get("cut", "") or "continuous"
            diff = [f for f in FIELDS if a[f] != b[f]]
            if diff and not cut.startswith("time_jump:"):
                errors.append(f"{n} -> {m} {e}: JUMP between shots: " + "; ".join(f"{f} {a[f]} -> {b[f]}" for f in diff))
            elif diff:
                warns.append(f"{n} -> {m} {e}: allowed by {cut}: " + ", ".join(diff))
    for w in warns:
        print("WARN ", w)
    for x in errors:
        print("FAIL ", x)
    print(f"{len(order)} shots, {len(errors)} FAIL, {len(warns)} WARN -> {'FAIL' if errors else 'PASS'}")
    return 1 if errors else 0


def hex_to_lab(h):
    h = h.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return rgb_to_lab(rgb)


def rgb_to_lab(rgb):
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    x = (0.4124564 * lin[0] + 0.3575761 * lin[1] + 0.1804375 * lin[2]) / 0.95047
    y = (0.2126729 * lin[0] + 0.7151522 * lin[1] + 0.0721750 * lin[2])
    z = (0.0193339 * lin[0] + 0.1191920 * lin[1] + 0.9503041 * lin[2]) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 216 / 24389 else (24389 / 27 * t + 16) / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def de2000(l1, l2):
    L1, a1, b1 = l1; L2, a2, b2 = l2
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2)
    Cb = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7)))
    a1p, a2p = (1 + G) * a1, (1 + G) * a2
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360
    h2p = math.degrees(math.atan2(b2, a2p)) % 360
    dL, dC = L2 - L1, C2p - C1p
    if C1p * C2p == 0:
        dh = 0
    elif abs(h2p - h1p) <= 180:
        dh = h2p - h1p
    else:
        dh = h2p - h1p - 360 if h2p > h1p else h2p - h1p + 360
    dH = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dh / 2))
    Lb, Cbp = (L1 + L2) / 2, (C1p + C2p) / 2
    if C1p * C2p == 0:
        hb = h1p + h2p
    elif abs(h1p - h2p) <= 180:
        hb = (h1p + h2p) / 2
    else:
        hb = (h1p + h2p + 360) / 2 if h1p + h2p < 360 else (h1p + h2p - 360) / 2
    T = (1 - 0.17 * math.cos(math.radians(hb - 30)) + 0.24 * math.cos(math.radians(2 * hb))
         + 0.32 * math.cos(math.radians(3 * hb + 6)) - 0.20 * math.cos(math.radians(4 * hb - 63)))
    Sl = 1 + 0.015 * (Lb - 50) ** 2 / math.sqrt(20 + (Lb - 50) ** 2)
    Sc, Sh = 1 + 0.045 * Cbp, 1 + 0.015 * Cbp * T
    Rt = (-2 * math.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7))
          * math.sin(math.radians(60 * math.exp(-((hb - 275) / 25) ** 2))))
    return math.sqrt((dL / Sl) ** 2 + (dC / Sc) ** 2 + (dH / Sh) ** 2 + Rt * (dC / Sc) * (dH / Sh))


def check_colors(boxes_path, palette_path, root):
    try:
        from PIL import Image
    except ImportError:
        print("bad input: Pillow is needed (pip install pillow)"); return 2
    pal = {}
    for r in read_csv(palette_path):
        pal[(r["asset_id"], r["state"], r["part"])] = (r["hex"], float(r.get("tolerance_deltaE") or 5))
    cache, fails, n = {}, 0, 0
    for r in read_csv(boxes_path):
        key = (r["asset_id"], r["state"], r["part"])
        if key not in pal:
            print("FAIL ", r["frame"], "/".join(key), ": not in palette.csv"); fails += 1; continue
        p = os.path.join(root, r["frame"])
        if p not in cache:
            cache[p] = Image.open(p).convert("RGB")
        box = tuple(int(float(r[k])) for k in ("x0", "y0", "x1", "y1"))
        raw = cache[p].crop(box).tobytes()
        px = [raw[i:i + 3] for i in range(0, len(raw), 3)]
        if not px:
            print("bad input: empty box", r["frame"], box); return 2
        med = [sorted(c[i] for c in px)[len(px) // 2] / 255 for i in range(3)]
        hexv, tol = pal[key]
        d = de2000(hex_to_lab(hexv), rgb_to_lab(med))
        got = "#%02X%02X%02X" % tuple(round(c * 255) for c in med)
        ok = d <= tol
        n += 1; fails += not ok
        print("PASS " if ok else "FAIL ", f"{r['frame']} {'/'.join(key)} expected {hexv} got {got} dE2000={d:.1f} (max {tol:g})")
    print(f"{n} boxes, {fails} FAIL -> {'FAIL' if fails else 'PASS'}")
    return 1 if fails else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["states"] and len(a) == 2:
        sys.exit(check_states(a[1]))
    if a[:1] == ["colors"] and len(a) >= 3:
        root = a[a.index("--root") + 1] if "--root" in a else "."
        sys.exit(check_colors(a[1], a[2], root))
    print(__doc__); sys.exit(2)
