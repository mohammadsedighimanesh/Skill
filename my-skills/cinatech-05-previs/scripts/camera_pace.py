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

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video",type=Path)
    parser.add_argument("new_csv",type=Path)
    args=parser.parse_args()
    rows=measure(args.video)
    with args.new_csv.open("x",newline="",encoding="utf8") as f:
        writer=csv.writer(f)
        writer.writerow(["frame","sec","valid_points","flow_p85_px","laplacian_var_960"])
        writer.writerows(rows)
