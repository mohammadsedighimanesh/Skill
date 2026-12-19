from pathlib import Path
import sys,torch,hashlib,json,os
os.environ['HF_HUB_OFFLINE']='1'
from PIL import Image
from tsr.system import TSR
root=Path('/mnt/g/AI_Tools/TripoSR/model')
if __name__=='__main__':
 out=Path(sys.argv[1])
 out.mkdir(exist_ok=False)
 h=hashlib.sha256()
 with (root/'model.ckpt').open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 if h.hexdigest()!='429e2c6b22a0923967459de24d67f05962b235f79cde6b032aa7ed2ffcd970ee':raise ValueError('Incomplete or changed weights')
 net=TSR.from_pretrained(str(root),'config.yaml','model.ckpt').eval().to('cuda')
 net.renderer.set_chunk_size(8192)
 for arg in sys.argv[2:]:
  f=Path(arg); im=Image.open(f).convert('RGBA')
  size=int(max(im.size)/.85)
  bg=Image.new('RGB',(size,size),(128,128,128))
  bg.paste(im,((size-im.width)//2,(size-im.height)//2),im.getchannel('A'))
  with torch.no_grad():
   codes=net([bg],device='cuda')
   mesh=net.extract_mesh(codes,has_vertex_color=True,resolution=160)[0]
   if not len(mesh.faces):raise ValueError('empty surface')
   if mesh.volume<0:mesh.invert()
   mesh.export(str(out/(f.stem+'.glb')))
   print(json.dumps(dict(name=f.name,faces=len(mesh.faces),vertices=len(mesh.vertices),closed=bool(mesh.is_watertight),peak=int(torch.cuda.max_memory_allocated()))),flush=True)

