"""Run the official fSpy 1.0.3 CLI with one VP. No photo upload."""
import argparse,subprocess,json,struct,os,math
from pathlib import Path
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument("plate",type=Path,help="oriented reference.png from run.py")
p.add_argument("lines",type=Path)
p.add_argument("output",type=Path)
p.add_argument("--lens",type=float,required=True,help="assumed focal length on 36 mm gate")
p.add_argument("--exe",type=Path,default=Path(os.environ.get("LOCALAPPDATA",""))/"Programs/fSpy-1.0.3/fSpy.exe")
a=p.parse_args()
o=a.output.resolve()
d=json.loads(a.lines.read_text(encoding="utf-8-sig"))
assert d["axis"]=="Y" and a.lens>0
def xy(pt):return dict(x=pt[0],y=pt[1])
ls=[[xy(pt) for pt in pair] for pair in d["segments"]]
assert len(ls)==2 and all(len(t)==2 for t in ls)
with Image.open(a.plate) as im:w,h=im.size
assert w>=h,"Use fSpy GUI for portrait"
g=dict(globalSettings=dict(calibrationMode="OneVanishingPoint",imageOpacity=.6,overlay3DGuide="None"),
calibrationSettingsBase=dict(referenceDistanceAxis=None,referenceDistance=1,referenceDistanceUnit="Meters",cameraData=dict(presetId=None,presetData=None,customSensorWidth=36,customSensorHeight=36*h/w),firstVanishingPointAxis="yPositive",secondVanishingPointAxis="xPositive"),
calibrationSettings1VP=dict(principalPointMode="Default",absoluteFocalLength=a.lens),
calibrationSettings2VP=dict(principalPointMode="Default",quadModeEnabled=False),
controlPointsStateBase=dict(principalPoint=xy([.5,.5]),origin=xy(d["origin"]),referenceDistanceAnchor=xy(d["origin"]),referenceDistanceHandleOffsets=[.13,.06],firstVanishingPoint=dict(lineSegments=ls)),
controlPointsState1VP=dict(horizon=[xy(pt) for pt in d.get("horizon",[[.2,.5],[.8,.5]])]),
controlPointsState2VP=dict(secondVanishingPoint=dict(lineSegments=[[xy([.1,.2]),xy([.8,.23])],[xy([.1,.7]),xy([.8,.6])]]),thirdVanishingPoint=dict(lineSegments=[[xy([.1,.1]),xy([.1,.8])],[xy([.8,.1]),xy([.8,.8])]])))
o.mkdir(exist_ok=False)
(o/'state.json').write_text(json.dumps(g,indent=2),encoding="utf8")
subprocess.run([str(a.exe.resolve()),"-w",str(w),"-h",str(h),"-s","state.json","-o","result.json"],cwd=o,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0),timeout=35,check=True)
r=json.loads((o/'result.json').read_text())
if r.get("errors") or not r.get("cameraParameters"): raise ValueError(r)
g['cameraParameters']=r["cameraParameters"]
s=json.dumps(g).encode()
img=a.plate.read_bytes()
(o/"camera.fspy").write_bytes(struct.pack("<4I",2037412710,1,len(s),len(img))+s+img)
print(r.get('warnings'),"FOV",math.degrees(g['cameraParameters']['horizontalFieldOfView']))

