"""Episode image gate: the locked pictures belong to the Blender layout and to the palette. Plain Python + Pillow.

  python -B image_gate.py EPISODE

Checks, for 06_image/motion_frames.csv:
  * every picture has the film's aspect ratio and is at least 720 px wide;
  * the camera of each picture is the Blender camera of its shot;
  * 03_assets/palette.csv and color_boxes.csv exist, every picture has a colour box, every character or object the
    shot shows has a box in that shot, and check_continuity.py colors passes (CIEDE2000 against the palette).
Exit 0 PASS, 1 FAIL, 2 bad input. It does not judge faces, hands or beauty: a person does that.
"""
import csv, json, subprocess, sys, os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def table(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    from PIL import Image
    root = Path(sys.argv[1]).resolve()
    gate = HERE.parents[1] / "cinatech-05-previs/scripts/previs_gate.py"
    if subprocess.run([sys.executable, "-B", str(gate), str(root), "approval"]).returncode:
        print("FAIL: check scene sheets, storyboard and current previs approval")
        return 1
    probs = []
    try:
        frames = table(root / "06_image" / "motion_frames.csv")
        cams, res, shown = {}, None, {}
        for f in sorted((root / "05_previs" / "layout").glob("*.export.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            res = d["resolution"]
            for s in d["shots"]:
                cams[s["shot"]] = s["camera"]
                shown[s["shot"]] = {e for e, b in s["entities"].items() if b["start"]["in_frame"] or b["end"]["in_frame"]}
        if not cams:
            probs.append("no Blender export: the pictures have no layout to belong to")
        pal = root / "03_assets" / "palette.csv"
        boxes = next((p for p in (root / "06_image" / "color_boxes.csv", root / "05_previs" / "color_boxes.csv") if p.is_file()), None)
        if not pal.is_file() or boxes is None:
            probs.append("03_assets/palette.csv or 06_image/color_boxes.csv is missing: costume and object colours are unchecked")
            box_rows = []
        else:
            box_rows = table(boxes)
        boxed = {r["frame"].replace("\\", "/") for r in box_rows}
        assets = {r["asset_id"] for r in table(pal)} if pal.is_file() else set()
        per_shot = {}
        for r in frames:
            p = root / r["file"]
            with Image.open(p) as im:
                w, h = im.size
            if w < 720 or (res and abs(w * res[1] - h * res[0]) > max(w, h)):
                probs.append(f"{r['file']}: {w}x{h} is too small or not the film's aspect ratio {res}")
            if r["shot"] in cams and not r["camera"].startswith(cams[r["shot"]]):
                probs.append(f"{r['file']}: camera {r['camera']!r} is not the Blender camera {cams[r['shot']]!r} of {r['shot']}")
            if r["shot"] not in cams and cams:
                probs.append(f"{r['file']}: shot {r['shot']} is not staged in Blender")
            name = r["file"].replace("\\", "/")
            if box_rows and name not in boxed:
                probs.append(f"{r['file']}: no colour box")
            per_shot.setdefault(r["shot"], set()).update(b["asset_id"] for b in box_rows if b["frame"].replace("\\", "/") == name)
        for sh, got in per_shot.items():
            for e in sorted((shown.get(sh, set()) & assets) - got):
                probs.append(f"{sh}: {e} is in frame but none of its colours is measured in this shot")
        if box_rows:
            q = subprocess.run([sys.executable, "-B", str(HERE / "check_continuity.py"), "colors", str(boxes), str(pal), "--root", str(root)],
                               capture_output=True, encoding="utf-8", errors="replace", env=dict(os.environ, PYTHONUTF8="1"))
            if q.returncode:
                probs += [x for x in q.stdout.splitlines() if x.startswith("FAIL")] or ["colour check failed: " + (q.stdout + q.stderr).strip()[-300:]]
    except (OSError, KeyError, ValueError) as e:
        print("bad input:", repr(e))
        return 2
    for p in probs:
        print(p if p.startswith("FAIL") else "FAIL " + p)
    print(f"images: {len(probs)} problem(s) -> {'FAIL' if probs else 'PASS'}")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
