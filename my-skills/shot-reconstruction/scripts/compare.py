"""Compare identical plate runs without pooling fit and validation measures."""
from pathlib import Path
from PIL import Image,ImageChops,ImageStat
from statistics import mean,median
import sys,json
runs=list(map(Path,sys.argv[1:]))
def read(p):return json.loads(p.read_text(encoding="utf-8-sig"))
base=runs[0]
plate=Image.open(base/'reference.png').convert('RGB')
w,h=plate.size
def compare(img):
    im=Image.open(img).convert("RGB")
    if im.size!=plate.size:raise ValueError("Pixel dimensions differ")
    diff=ImageChops.difference(plate,im)
    return dict(rgb_mae=round(mean(ImageStat.Stat(diff).mean),4),luma_mae=round(ImageStat.Stat(ImageChops.difference(plate.convert("L"),im.convert("L"))).mean[0],4))
def list_ids(path):
    return [(p["id"],p["uv"]) for p in read(path/"metrics.json")["checks"]]
results={}
for path in runs:
    img=path/"light.png"
    if not (path/"metrics.json").exists():
        if not (path/"studio.lls").exists():raise ValueError("Missing metrics")
        results[str(path)]=dict(**compare(img),note="Light-only render, check parent plate manually")
        continue
    if list_ids(base)!=list_ids(path) or Image.open(path/"reference.png").convert("RGB").tobytes()!=plate.tobytes():
        raise ValueError("Targets or plate differ")
    tests=read(path/"metrics.json")["checks"]
    scores={}
    for group in sorted(set(j.get("role","fit") for j in tests)):
        vals=[j["error_px"] for j in tests if j.get("role","fit")==group]
        scores[group]=dict(n=len(vals),mean_px=round(mean(vals),4),median_px=median(vals),max_px=max(vals),width_percent=round(mean(vals)*100/w,4))
    results[str(path)]=dict(**compare(img),scores=scores)
print(json.dumps(results,ensure_ascii=False,indent=2))
