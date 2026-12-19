"""Local-only TRELLIS.2 single-object adapter, blocked until readiness succeeds."""
from pathlib import Path
import subprocess,sys,os,hashlib,json
sys.path.insert(0,str(Path(sys.prefix)/"adapter"))
os.environ.update(FLEX_GEMM_USE_AUTOTUNE_CACHE="0",HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',ATTN_BACKEND='xformers',FLEX_GEMM_AUTOSAVE_AUTOTUNE_CACHE='0',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True')
if len(sys.argv)!=3:raise SystemExit('trellis_glb.py LOCAL_IMAGE NEW_OUTPUT_FOLDER')
image=Path(sys.argv[1]).resolve(strict=True);out=Path(sys.argv[2])
if out.exists():raise FileExistsError(out)
pre=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('trellis_preflight.py'))])
if pre.returncode:raise SystemExit('Blocked: missing dependencies or authorized local weights')
from PIL import Image
from trellis2.pipelines import Trellis2ImageTo3DPipeline
import o_voxel
root=Path('/mnt/g/AI_Tools/TRELLIS2/model')
net=Trellis2ImageTo3DPipeline.from_pretrained(str(root))
net.cuda()
mesh=net.run(Image.open(image),seed=42,pipeline_type="512")[0]
mesh.simplify(16777216)
model=o_voxel.postprocess.to_glb(vertices=mesh.vertices,faces=mesh.faces,attr_volume=mesh.attrs,
 coords=mesh.coords,attr_layout=mesh.layout,voxel_size=mesh.voxel_size,aabb=[[-.5]*3,[.5]*3],
 decimation_target=200000,texture_size=2048,remesh=True,remesh_band=1,remesh_project=0,verbose=True)
out.mkdir(parents=True)
model.export(str(out/'candidate.glb'))
data=(out/'candidate.glb').read_bytes()
if data[:4]!=b'glTF' or len(data)!=int.from_bytes(data[8:12],'little'):raise ValueError('Invalid GLB')
print(json.dumps({'sha256':hashlib.sha256(data).hexdigest(),'status':'REVIEW_ONLY'}))

