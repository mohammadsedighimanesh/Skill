from pathlib import Path
import json,sys,hashlib
from PIL import Image
import numpy as np
ref,blender,candidate,out=map(Path,sys.argv[1:5])
def load(f):
 im=Image.open(f)
 if im.size!=(1920,1080):raise ValueError((str(f),im.size))
 return np.asarray(im.convert('RGB'),dtype=float)
x,y,z=map(load,[ref,blender,candidate])
def mae(a,b):return round(float(np.abs(a-b).mean()),4)
report={'reference_vs_blender':mae(x,y),'reference_vs_candidate':mae(x,z),'blender_vs_candidate':mae(y,z),'sha256':{str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in [ref,blender,candidate]}}
with out.open('x') as f:json.dump(report,f,indent=2)
print(report)
