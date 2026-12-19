"""Offline readiness report only. It never authenticates or downloads weights."""
import os,json,importlib,sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.prefix)/"adapter"))
os.environ.update(FLEX_GEMM_USE_AUTOTUNE_CACHE="0",HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",ATTN_BACKEND="xformers",FLEX_GEMM_AUTOSAVE_AUTOTUNE_CACHE="0")
root=Path('/mnt/g/AI_Tools/TRELLIS2')
cfg=json.loads((root/'model/pipeline.json').read_text())['args']
index={i['rfilename']:i.get('size') for i in json.loads((root/'index.json').read_text())['siblings']}
failed={}
for module in ['torch','cv2','xformers.ops','cumesh','flex_gemm','nvdiffrast.torch','nvdiffrec_render','o_voxel','trellis2.pipelines']:
 try:
  m=importlib.import_module(module)
  if module=='torch' and not m.cuda.is_available():raise RuntimeError("CUDA unavailable")
  if module=='trellis2.pipelines':getattr(m,'Trellis2ImageTo3DPipeline')
 except Exception as ex:failed[module]=str(ex)[:400]
for f in cfg['models'].values():
 for ext in ['.json','.safetensors']:
  name=f+ext
  path=root/'model'/name
  if not path.is_file() or not path.stat().st_size or index.get(name) and path.stat().st_size!=index[name]:failed[name]="missing or incomplete"
from huggingface_hub import try_to_load_from_cache
for k in ['image_cond_model','rembg_model']:
 repo=cfg[k]['args']['model_name']
 if not Path(repo).is_dir() and not any(isinstance(try_to_load_from_cache(repo,f),str) for f in ['model.safetensors','model.safetensors.index.json','pytorch_model.bin']):failed[repo]='need authorized local copy'
print(json.dumps({'blocked':failed,'inference':'NOT_RUN'},indent=2))
sys.exit(2 if failed else 0)


