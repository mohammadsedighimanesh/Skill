"""Run local segmentation, optional TripoSR candidates, then a Blender study. Never installs or downloads."""
from pathlib import Path
import argparse,json,subprocess,sys
from PIL import Image,ImageOps
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
for a in ['photo','plan','output']:ap.add_argument(a,type=Path)
ap.add_argument('--blender')
args=ap.parse_args()
cfg=json.loads(args.plan.read_text(encoding='utf-8-sig'))
boxes=cfg.pop('boxes')
requests=cfg.pop('candidates',[])
for name,box in boxes.items():
 if not name.replace('_','').isalnum() or len(box)!=4 or not(0<=box[0]<box[2]<=1 and 0<=box[1]<box[3]<=1):raise ValueError('Invalid normalised box '+name)
for candidate in requests:
 if candidate['mask'] not in boxes:raise ValueError('Missing box '+candidate['mask'])
root=args.output.resolve()
root.mkdir(parents=True,exist_ok=False)
def wpath(p):
 return subprocess.check_output(['wsl.exe','-e','wslpath','-a',str(p)],encoding='utf8').strip()
def invoke(env,script,*paths):
 cmd=['wsl.exe','-e','bash','-c','exec "$HOME/venvs/'+env+'/bin/python" -B "$@"','shot',wpath(here/script),*[wpath(p) for p in paths]]
 with (root/(env+'.log')).open('wb') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
plate=ImageOps.exif_transpose(Image.open(args.photo)).convert('RGB')
if 'crop' in cfg:plate=plate.crop(cfg.pop('crop'))
plate.save(root/'input.png')
(root/'boxes.json').write_text(json.dumps(boxes),encoding='utf8')
invoke('sam2','sam_masks.py',root/'input.png',root/'masks',root/'boxes.json')
if requests:
 paths=list(dict.fromkeys(root/'masks'/(a['mask']+'_crop.png') for a in requests))
 invoke('triposr','tripo.py',root/'candidates',*paths)
 for a in requests:
  f=root/'candidates'/(a.pop('mask')+'_crop.glb')
  if not f.is_file():raise FileNotFoundError(f)
  a['file']=str(f);cfg.setdefault('assets',[]).append(a)
cfg['candidate_only']=True
(root/'review.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2),encoding='utf8')
cmd=[sys.executable,'-B',str(here/'run.py'),str(root/'input.png'),str(root/'review.json'),str(root/'review')]
if args.blender:cmd+=['--blender',args.blender]
subprocess.run(cmd,check=True)
print('REVIEW ONLY',root/'review'/'shot.blend')
