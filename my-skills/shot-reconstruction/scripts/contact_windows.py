"""Propose static-ground toe support windows. Units metres. NOT an artistic approval."""
import json, sys
from pathlib import Path
from motion_map import runs

def windows(frames, people, max_height=.055, tol=.04):
    for k in people:
        for side in ("LeftToeBase","RightToeBase"):
            track=[a["samples"].get(k,{}).get(side,{}) for a in frames]
            valid=[bool(p.get("ground") and -.01<=p["world"][2]-p["ground"][2]<=max_height) for p in track]
            for i,n in runs(valid):
                if n<6: continue
                span=track[i+1:i+n-1]
                if len({p["surface"] for p in span})!=1: continue
                # The first contact point stays fixed. Subtracting the ray below each moving
                # toe would erase the horizontal slip we need to measure.
                yield dict(id=k,kind=side,frame=frames[i+1]["frame"],foot=[p["world"] for p in span],
                           ground=[span[0]["ground"]]*len(span),confidence=.8,tol_m=tol,source="candidate: static surface")

if __name__=="__main__":
    src,output,*people=sys.argv[1:]
    data=[json.loads(line) for line in Path(src).read_text(encoding="utf8").splitlines()]
    if not people or any(a["frame"]+1!=b["frame"] for a,b in zip(data,data[1:])):
        raise ValueError("need consecutive frames and person IDs")
    Path(output).write_text(json.dumps(list(windows(data,people)),indent=1),encoding="utf8")
