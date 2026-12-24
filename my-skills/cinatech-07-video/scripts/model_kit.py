"""Everything one shot gives to ANY video model, collected after the lock. The pipeline does not depend on the model.

  python -B model_kit.py EPISODE SHOT_ID

Runs the video gate first, then writes shots/<SHOT_ID>/model_kit.json: the locked pictures of the shot in order,
the Blender start and end renders, the preview and depth guide videos, the camera (lens, shot size, move), the
length, and who is where in which costume holding what. Take from it what the chosen model accepts:
  start picture only ........ frames[0]                       (image-to-video models)
  start and end picture ..... frames[0] and frames[-1]        (first/last-frame models)
  several reference pictures  frames + the locked sheets      (multi-reference models)
  reference video ........... ref3d.video, the finished 3D render of the shot (owner's rule: always given)
  control video ............. guides.depth or guides.preview  (depth / pose / video-to-video control)
A model that takes less is given less; nothing new is made here and nothing is invented for a model.
"""
import csv, json, subprocess, sys
from pathlib import Path

GATE = Path(__file__).resolve().parent / "gated_run.py"


def table(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def continuity_review(root, shot):
    """Read-only editorial context. Never pass adjacent images or notes to a provider automatically."""
    d = root / "05_previs"
    states = table(d / "shot_states.csv")
    plans = table(d / "camera_plan.csv")
    frames = table(root / "06_image" / "motion_frames.csv")
    order = {}
    for r in states:
        order.setdefault(r["shot"], float(r["order"]))
    sequence = sorted(order, key=order.get)
    i = sequence.index(shot)
    def edge(j, moment):
        if not 0 <= j < len(sequence):
            return None
        key = sequence[j]
        rows = [r for r in states if r["shot"] == key and r["moment"].lower() == moment]
        candidates = [r for r in frames if r["shot"] == key]
        if not rows or not candidates:
            raise ValueError(f"{key}: missing locked frame or state for {moment}")
        # Clip-local frame numbers may restart. Preserve each clip boundary for review.
        groups = {}
        for r in candidates:
            groups.setdefault(r["clip"], []).append(r)
        pick = min if moment == "start" else max
        return {"shot": key, "moment": moment, "entities": rows,
                "camera_plan": [r for r in plans if r["shot"] == key],
                "clip_edges": [{k: r[k] for k in ("clip", "frame", "file", "sha256")}
                               for group in groups.values() for r in [pick(group, key=lambda x: int(x["frame"]))]]}
    review = {"local_review_only": True, "previous_end": edge(i-1, "end"),
              "current_start": edge(i, "start"), "current_end": edge(i, "end"),
              "next_start": edge(i+1, "start")}
    tool_file = d / "shot_tools.csv"
    if tool_file.is_file() and json.loads((d / "blender_mode.json").read_text(encoding="utf-8-sig"))["mode"] == "full3d":
        review["tools"] = [r for r in table(tool_file) if r["shot"] == shot]
    return review



def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    root, shot = Path(sys.argv[1]).resolve(), sys.argv[2]
    rc = subprocess.run([sys.executable, "-B", str(GATE), str(root), "--check"], capture_output=True).returncode
    if rc:
        print(f"BLOCKED: the episode is not locked (exit {rc}); no model kit")
        return rc
    rec = None
    for f in sorted((root / "05_previs" / "layout").glob("*.export.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for s in d["shots"]:
            if s["shot"] == shot:
                rec, loc = s, d
    if rec is None:
        print("unknown shot", shot)
        return 2
    kit = {"shot": shot, "location": loc["location"], "fps": loc["fps"], "resolution": loc["resolution"],
           "frames_total": rec["frame_end"] - rec["frame_start"] + 1,
           "camera": {"name": rec["camera"], "lens_mm": rec["lens"], "shot_size": rec["shot_size"], "move": rec["camera_move"],
                      "angle": rec.get("camera_angle", []), "axis_side": rec.get("axis_side", []),
                      "matrix_start": rec["matrix_start"], "matrix_end": rec["matrix_end"]},
           "frames": [{"frame": int(r["frame"]), "clip": r["clip"], "beat": r["beat"], "file": r["file"], "sha256": r["sha256"]}
                      for r in table(root / "06_image" / "motion_frames.csv") if r["shot"] == shot],
           "blender_renders": rec["renders"], "guides": rec["guides"], "ref3d": rec.get("ref3d", {}),
           "clips": [r for r in table(root / "05_previs" / "motion_plan.csv") if r["shot"] == shot],
           "states": [r for r in table(root / "05_previs" / "shot_states.csv") if r["shot"] == shot]}
    try:
        kit["continuity_review"] = continuity_review(root, shot)
    except (OSError, KeyError, ValueError) as exc:
        print("BLOCKED: incomplete continuity context", exc)
        return 1
    out = root / "shots" / shot / "model_kit.json"
    out.write_text(json.dumps(kit, ensure_ascii=False, indent=1), encoding="utf-8")
    print("KIT", out, "|", len(kit["frames"]), "locked pictures |", ", ".join(kit["guides"]), "|", kit["camera"]["shot_size"][0], "|", kit["camera"]["move"]["label"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
