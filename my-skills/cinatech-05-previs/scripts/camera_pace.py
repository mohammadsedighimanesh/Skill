"""Measure decoded optical motion and edge energy. Diagnostic only, not an approval.
Use same resolution, fps, framing and renderer. Moving actors and scene detail affect both.
"""
import argparse, csv
from pathlib import Path

def measure(src):
    import cv2 as cv
    import numpy as np
    v = cv.VideoCapture(str(src))
    try:
        fps = v.get(cv.CAP_PROP_FPS)
        ok, frame = v.read()
        if not ok or fps <= 0:
            raise ValueError("unreadable input")
        scale = frame.shape[1] / 960.
        prev = None
        rows = []
        while ok:
            gray = cv.cvtColor(cv.resize(frame, (960, round(frame.shape[0]/scale)),
                               interpolation=cv.INTER_AREA), cv.COLOR_BGR2GRAY)
            if prev is not None:
                pts = cv.goodFeaturesToTrack(prev, 600, .005, 8)
                speeds = []
                if pts is not None:
                    p, a, _ = cv.calcOpticalFlowPyrLK(prev, gray, pts, None)
                    back, b, _ = cv.calcOpticalFlowPyrLK(gray, prev, p, None)
                    valid = (a[:,0]>0) & (b[:,0]>0) & (np.linalg.norm((pts-back)[:,0],axis=1)<.75)
                    speeds = np.linalg.norm((p-pts)[valid,0], axis=1)*scale
                val = float(np.percentile(speeds,85)) if len(speeds)>=15 else None
                rows.append((len(rows)+2, (len(rows)+1)/fps, len(speeds), val,
                             float(cv.Laplacian(gray,cv.CV_64F).var())))
            prev = gray
            ok, frame = v.read()
        if not rows or len(rows)+1 < int(v.get(cv.CAP_PROP_FRAME_COUNT)):
            raise ValueError("single frame or incomplete decode")
        return rows
    finally:
        v.release()

def pace(rows, width, fps):
    """Normalized p85 optical flow at 1920 pixels and 24 fps."""
    import numpy as np
    if width <= 0 or fps <= 0 or not rows:
        raise ValueError("bad video geometry or timing")
    values = [r[3] * (1920 / width) * (fps / 24) for r in rows if r[3] is not None]
    if len(values) != len(rows) or not np.isfinite(values).all():
        raise ValueError("unverified motion: insufficient tracking")
    return {"median":float(np.median(values)), "p95":float(np.percentile(values, 95)),
            "peak":float(max(values)), "peak_frame":int(rows[int(np.argmax(values))][0])}


def review(src, rows, episode, stage):
    import cv2 as cv
    import hashlib, json
    root = episode.resolve()
    spec = json.loads((root/"state/camera_pace_lock.json").read_text(encoding="utf-8-sig"))
    target = spec["references"][stage]
    ref = (root/target["path"]).resolve()
    if not ref.is_relative_to(root) or hashlib.sha256(ref.read_bytes()).hexdigest() != target["sha256"]:
        raise ValueError("reference unavailable or changed")
    cap = cv.VideoCapture(str(src))
    try:
        stats = pace(rows, cap.get(cv.CAP_PROP_FRAME_WIDTH), cap.get(cv.CAP_PROP_FPS))
    finally:
        cap.release()
    limit = target["metrics"]
    over = [k for k in ("p95", "peak") if stats[k] > limit[k]+1e-6]
    print(json.dumps(dict(stage=stage, measured=stats, reference=limit, above=over,
                          verdict="REVIEW_SPEED" if over else "WITHIN_REFERENCE")))
    return 2 if over else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video",type=Path)
    parser.add_argument("new_csv",type=Path)
    parser.add_argument("--episode", type=Path)
    parser.add_argument("--stage", choices=("guide","film"))
    args=parser.parse_args()
    if bool(args.episode) != bool(args.stage):
        parser.error("--episode and --stage must be supplied together")
    rows=measure(args.video)
    with args.new_csv.open("x",newline="",encoding="utf8") as f:
        writer=csv.writer(f)
        writer.writerow(["frame","sec","valid_points","flow_p85_px","laplacian_var_960"])
        writer.writerows(rows)
    if args.episode:
        raise SystemExit(review(args.video, rows, args.episode, args.stage))
