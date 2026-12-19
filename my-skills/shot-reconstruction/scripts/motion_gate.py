"""Run with Python -B motion_gate.py EPISODE [--inspect]. Never creates approvals."""
from pathlib import Path
import csv,sys,hashlib,json
from PIL import Image
def require(ok,msg):
 if not ok:raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 require(rows,'empty '+str(p))
 return rows
def check(root,inspect=False):
 root=root.resolve()
 states=root/'05_previs/shot_states.csv'
 plan=root/'05_previs/motion_plan.csv'
 frames=root/'06_image/motion_frames.csv'
 manifest=root/'06_image/images_manifest.csv'
 files=[states,plan,frames,manifest]
 shots={}
 for r in read(states):shots[r['shot']]=int(r['order'])
 keys=[];seen=set();prev=None;moving=set();images={}
 for r in read(plan):
  sh,c=r['shot'],r['clip'];n=int(r['target_frames'])
  require(c.strip() and c not in seen and n>=2,'duplicate clip or bad duration '+c);seen.add(c)
  require(sh in shots and (not keys or shots[sh]>=shots[keys[-1][0]]),'shot order '+sh)
  require(r['join'] in (('first',) if not keys else ('continuous','cut','time_jump')),'join '+c)
  require(r['join'] not in ('cut','time_jump') or r['reason'].strip(),'missing cut reason '+c)
  require(r['mode'] in ('hold','motion'),'mode '+c)
  if r["mode"]=="motion":moving.add(c)
  ids=[int(x) for x in r['frames'].split('|')]
  require(ids==sorted(set(ids)) and ids[0]==0 and ids[-1]==n-1 and (r['mode']=='hold' or len(ids)>=3),'missing or unordered beats '+c)
  keys.extend((sh,c,i,r['join'] if i==0 else '') for i in ids)
 require(set(shots)=={k[0] for k in keys},'missing shots')
 rows=read(frames);require(len(rows)==len(keys),'missing or extra frames')
 with manifest.open(encoding='utf-8-sig',newline='') as f:entries=list(csv.reader(f))[1:]
 for r,(sh,c,i,join) in zip(rows,keys):
  label=f'{sh}/{c}/{i}'
  require((r['shot'],r['clip'],int(r['frame']))==(sh,c,i),'sequence '+label)
  require(all(r[k].strip() for k in ('beat','state','camera','image_id')),'missing description '+label)
  p=(root/r['file']).resolve();require(root in p.parents and p.is_file(),'image '+label)
  with Image.open(p) as im:im.load();size=im.size
  digest=sha(p);images.setdefault(c,set()).add(digest)
  require(digest==r['sha256'] and r['review']=='PASS','unverified '+label)
  require(any(r['image_id'] in e and digest in e for e in entries),'manifest '+label)
  if prev:
   if join!='time_jump' and join:require(prev[0]==r['state'],'state jump '+label)
   if join=='continuous':require(prev[1]==digest and prev[2]==r['camera'],'continuous boundary '+label)
   if not join:require(prev[3]==size,'dimensions '+label)
   if not join and prev[0]!=r['state']:require(prev[1]!=digest,'repeated image '+label)
  prev=r['state'],digest,r['camera'],size
 for c in moving:require(len(images[c])>=2,"no visible motion "+c)
 token=hashlib.sha256(''.join(sha(f) for f in files).encode()).hexdigest()
 if inspect:return 'REVIEW_ONLY '+token
 lock=json.loads((root/'06_image/motion_approval.json').read_text(encoding='utf-8-sig'))
 require(lock['owner_approved'] is True and lock['approval_ref'].strip() and lock['digest']==token,'missing or stale approval')
 return 'STRUCTURAL_PASS '+token
if __name__=='__main__':
 try:print(check(Path(sys.argv[1]),'--inspect' in sys.argv))
 except Exception as e:print('BLOCKED',e);sys.exit(1)


