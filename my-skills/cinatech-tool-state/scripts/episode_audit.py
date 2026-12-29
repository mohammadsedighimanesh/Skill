"""CinaTech evidence checklist. Run on one episode root. No network or generation."""
import argparse,json,hashlib,sys,subprocess,tempfile,os,zipfile
from pathlib import Path
from datetime import datetime,timezone
import state_check as sc
HERE=Path(__file__).resolve().parent
SKILLS=HERE.parents[1]
PLAN=[
('شروع','شناسایی قسمت و نسخهٔ پروژه|اعتبارسنجی وضعیت و تعیین هماهنگ‌کننده|ثبت هدف، خروجی و محدودهٔ کار'),
('فیلمنامه','نسخهٔ مصوب فیلمنامه|فهرست کامل صحنه‌ها و نماها با شناسه و زمان|کنترل منطق، مسیر حرکت و راکورد'),
('مسیر تولید','مشخصات فریم، نسبت، رنگ و صدا|مدل و محدودیت ورودی و طول هر کلیپ|بودجه، مجوزها و مسیر جایگزین'),
('دارایی‌ها','شیت هویت، قد، چهره، دست و ژست همهٔ افراد|شیت همهٔ لباس‌ها و پالت دقیق|فهرست وسایل، اندازه، تعداد و مختصات|پلیت خالی، چیدمان و زوایای دکور|تأیید و قفل دارایی‌ها'),
('صدا','متن و شناسهٔ گوینده و اجازهٔ صدا|ضبط یا ساخت گفتار و زمان‌بندی|بازبینی و قفل صدای راهنما'),
('کتاب کارگردانی در Blender','صحنهٔ سه‌بعدی Blender هر مکان با اندازهٔ واقعی و نشانه‌های جایگاه|دوربین هر نما در Blender با لنز، زاویه، حرکت و طول|جایگاه و وضعیت آغاز و پایان همهٔ افراد و اشیا، خوانده‌شده از Blender|مسیر حرکت، لحظه‌های میانی، تماس، پل و زمان هر کلیپ|رندر آغاز و پایان هر نما از دوربین خودش و استوری‌برد همهٔ نماها|انیماتیک کل قسمت|تطبیق با فهرست مادر و تأیید مالک بر کتاب کارگردانی'),
('قفل تصاویر','همهٔ تصاویر آغاز، میانه، پل و پایان قسمت|تطبیق هویت، دست، لباس، رنگ، وسایل و دکور|بازبینی مستقل حرکت بدون متن و تمام مرزها|برگهٔ Word تصویری کل قسمت|تأیید مالک و قفل هش‌ها'),
('ویدیو','انطباق ورودی و راهنمای حرکت با مدل منتخب|ساخت و ثبت برداشت‌های مجاز همهٔ کلیپ‌ها|مقایسهٔ لحظه‌ها و مرزهای واقعی و رد پرش|انتخاب و تأیید برداشت‌های نهایی'),
('تدوین','توالی نماها، ریتم و کنترل فریم‌های اتصال|رنگ، اصلاحات و نسخهٔ مستر تصویری|قفل تصویر'),
('صداگذاری','همگامی گفتار، لب و حرکت|افکت، محیط، موسیقی و حقوق استفاده|کنترل بلندی و قفل میکس'),
('کنترل نهایی','بازبینی کامل تصویری و راکورد|کنترل فنی تصویر، صدا و حقوق|رفع ایراد، آزمون مجدد و تأیید نهایی'),
('تحویل','تیتراژ و اعتبارها|ساخت همهٔ خروجی‌های مصوب|بازگشایی و کنترل کامل فایل‌ها و هش‌ها|تحویل و ثبت نسخهٔ نهایی')]
TASKS={f'{i:02}.{j:02}':label for i,(_,items) in enumerate(PLAN) for j,label in enumerate(items.split('|'),1)}
# Rows proved by a program every time the ledger is read. '@' is the episode root.
PG='cinatech-05-previs/scripts/previs_gate.py'
AUTO={'03.01':(PG,'@','sheets'),'05.01':(PG,'@','scenes'),'05.02':(PG,'@','cameras'),'05.03':(PG,'@','states'),'05.04':(PG,'@','motion'),'05.05':(PG,'@','renders'),'05.06':(PG,'@','animatic'),'05.07':(PG,'@','approval'),
 '06.02':('cinatech-06-image/scripts/image_gate.py','@'),'06.05':('shot-reconstruction/scripts/motion_gate.py','@')}
# Evidence the program adds itself, so a later change of any of them reopens the row.
EXTRA={'03.01':['03_assets/scene_sheets.json'],'05.03':['05_previs/shot_states.csv'],'05.04':['05_previs/shot_states.csv','05_previs/motion_plan.csv'],
 '05.07':['05_previs/previs_approval.json','05_previs/shot_states.csv','05_previs/motion_plan.csv'],
 '06.02':['06_image/motion_frames.csv','03_assets/palette.csv'],
 '06.05':['06_image/motion_approval.json','06_image/motion_frames.csv','06_image/images_manifest.csv','05_previs/motion_plan.csv','05_previs/shot_states.csv']}
HOME={1:('01_development',),2:('02_route',),3:('03_assets',),4:('04_voice',),5:('05_previs',),6:('06_image',),7:('shots','07_video'),8:('08_post',),9:('09_sound',),10:('10_qc',),11:('11_export',)}
REVIEWED=('03.05','05.07','06.03','06.05')
def auto_files(root,key):
 out=list(EXTRA.get(key,[]))
 if key.startswith('05.'):out+=[f.relative_to(root).as_posix() for f in sorted((root/'05_previs/layout').glob('*.export.json'))]
 if key=='03.01' and (root/out[0]).is_file():
  try:
   data=json.loads((root/out[0]).read_text(encoding='utf-8-sig'))
   out+=sorted({data['sheets'][x] for row in data['shots'].values() for x in row['characters']})
  except (ValueError,KeyError,TypeError,AttributeError):
   pass  # The sheets check reports the invalid manifest.
 return out
def sha(f):
 h=hashlib.sha256()
 with f.open('rb') as stream:
  for b in iter(lambda:stream.read(4194304),b''):h.update(b)
 return h.hexdigest()
def validpath(root,name):
 p=(root/name).resolve()
 if root not in p.parents or not p.is_file() or not p.stat().st_size:raise ValueError('فایل مفقود یا خالی '+str(name))
 return p
def run(*cmd):
 q=subprocess.run([sys.executable,'-B',*map(str,cmd)],capture_output=True,encoding='utf8',errors='replace',env=dict(os.environ,PYTHONUTF8='1'))
 if q.returncode:raise ValueError((q.stdout+q.stderr).strip()[-700:] or 'خطای بررسی')
 return q.stdout.strip()
def audit(root,db):
 rows=[];prev='ROOT';stop=False
 if set(db['items'])-set(TASKS):raise ValueError('شناسهٔ ناشناخته در دفتر بررسی')
 for key,name in TASKS.items():
  rec=db['items'].get(key);label='TODO';note='شاهد ثبت نشده'
  try:
   if key=='00.01':
    state=json.loads(validpath(root,'state/project_state.json').read_text(encoding='utf-8-sig'))
    if rec and rec.get('project_id')!=state.get('project_id'):raise ValueError('شناسهٔ پروژه تغییر کرده است')
   if key=='00.02':
    msg=run(HERE/'state_check.py','validate',root)
    if 'WARN' in msg:raise ValueError(msg[:500])
   if key in AUTO and rec and rec.get('result')!='FIX':
    run(SKILLS/AUTO[key][0],*[root if x=='@' else x for x in AUTO[key][1:]])
   if rec:
    if rec.get('result')=='FIX':raise ValueError(rec['review'])
    if rec.get('result') not in ('PASS','NA') or (rec['result']=='NA' and not key.startswith('04.')):raise ValueError('ناهماهنگی نتیجه')
    if not rec['review'].strip() or not rec['files']:raise ValueError('شاهد بازبینی ناقص')
    for path,digest in rec['files'].items():
     if sha(validpath(root,path))!=digest:raise ValueError('فایل تغییر کرده '+path)
    if rec['task']!=name or rec['previous']!=prev or stop:label='STALE';note='مرحلهٔ قبل یا برنامه تغییر کرده است'
    else:label=rec['result'];note=rec['review']
   elif stop:label='WAIT';note='پس از رفع مراحل قبل'
  except (ValueError,OSError,KeyError) as e:label='FIX';note=str(e)
  if label not in ('PASS','NA'):stop=True
  prev=hashlib.sha256(json.dumps([prev,rec],sort_keys=True).encode()).hexdigest()
  rows.append(dict(id=key,task=name,status=label,note=note,chain=prev))
 return rows
def main():
 ap=argparse.ArgumentParser();ap.add_argument('root',type=Path);ap.add_argument('--record',choices=TASKS);ap.add_argument('--agent');ap.add_argument('--review');ap.add_argument('--file',action='append',default=[]);ap.add_argument('--fail',action='store_true');ap.add_argument('--na',action='store_true');ap.add_argument('--json',action='store_true');ap.add_argument('--before-video',action='store_true');ap.add_argument('--reviewer')
 sys.stdout.reconfigure(encoding='utf-8');a=ap.parse_args();root=a.root.resolve();rel='state/episode_checks.json';f=root/rel
 db=json.loads(f.read_text(encoding='utf-8-sig')) if f.exists() else {'rev':0,'items':{}}
 rows=audit(root,db)
 if a.record:
  sc.need_lock(str(root),a.agent)
  if not a.fail and any(Path(n).name in ('project_state.json','episode_checks.json','events.jsonl','COORDINATOR.lock') for n in a.file):ap.error('Use stable evidence, not a changing project log')
  if not a.agent or not a.review or not a.review.strip() or (not a.file and not a.fail and a.record not in AUTO):ap.error('agent, review and files required')
  i=list(TASKS).index(a.record)
  if a.na and not a.record.startswith('04.'):ap.error('Only dialogue tasks can be waived with documented reason')
  if not a.fail and any(r['status'] not in ('PASS','NA') for r in rows[:i]):ap.error('Earlier steps require review')
  files=list(dict.fromkeys(list(a.file)+auto_files(root,a.record)))
  if a.fail:files=[]
  stage=int(a.record[:2])
  if not a.fail:
   try:norm={validpath(root,n).relative_to(root).as_posix() for n in files}
   except ValueError as e:ap.error(str(e))
   if a.record=='06.04':
    docs=[n for n in norm if n.lower().endswith('.docx')]
    if not docs or not all(zipfile.is_zipfile(root/n) and 'word/document.xml' in zipfile.ZipFile(root/n).namelist() for n in docs):ap.error('A real Word board (.docx) is required')
   if stage in HOME and not any(n.split('/')[0] in HOME[stage] for n in norm):ap.error('Evidence must include a file of this stage, inside '+' or '.join(HOME[stage]))
   if stage and a.record not in AUTO and any(k!=a.record and {n.replace(chr(92),'/') for n in v.get('files',{})}==norm for k,v in db['items'].items()):ap.error('The same evidence already proves another row; each row needs its own evidence')
   if a.record in REVIEWED and (not a.reviewer or not a.reviewer.strip() or a.reviewer.strip().lower()==a.agent.strip().lower()):ap.error('This row is a review or an approval: --reviewer is required and must not be the maker (--agent)')
  db['items'][a.record]=dict(project_id=json.loads((root/'state/project_state.json').read_text(encoding='utf-8-sig'))['project_id'],task=TASKS[a.record],result='FIX' if a.fail else 'NA' if a.na else 'PASS',agent=a.agent,reviewer=a.reviewer or '',review=a.review,files={str(validpath(root,n).relative_to(root)):sha(validpath(root,n)) for n in files},previous=rows[i-1]['chain'] if i else 'ROOT',date=datetime.now(timezone.utc).isoformat())
  db['rev']+=1
  if not a.fail:
   got=audit(root,db)[i]
   if got['status'] not in ('PASS','NA'):ap.error('Check failed: '+got['note'])
  with tempfile.TemporaryDirectory() as tmp:
   t=Path(tmp)/'update.json';t.write_text(json.dumps(db,ensure_ascii=False),encoding='utf8')
   run(HERE/'state_check.py','write',root,rel,'--from',t,'--agent',a.agent,'--event','review '+a.record)
  rows=audit(root,json.loads(f.read_text(encoding='utf8')))
 todo=[r for r in rows if r['status'] not in ('PASS','NA')]
 if not a.json:
  print('بررسی از ابتدا',root.name,'|',sum(r['status']=='PASS' for r in rows),'از',len(rows),'| مستنداً لازم نیست',sum(r['status']=='NA' for r in rows))
  for directory in sorted(root.iterdir()) if root.is_dir() else []:
   if directory.is_dir() and (directory.name[:2].isdigit() or directory.name=='shots'):
    count=sum(1 for f in directory.rglob('*') if f.is_file())
    print('موجودی بدون تأیید خودکار',directory.name,count)
 if a.json:print(json.dumps(rows,ensure_ascii=False,indent=2))
 else:
  for r in rows:
   if r['id'].endswith('.01'):print('\n'+PLAN[int(r['id'][:2])][0])
   print({'PASS':'✅','NA':'➖','TODO':'⬜','WAIT':'⏳','FIX':'❌','STALE':'🔄'}[r['status']],r['id'],r['task'],'—',r['note'])
  print('گام بعدی',todo[0]['id'] if todo else 'پایان')
 if a.before_video:return 3 if any(r['id']<'07' for r in todo) else 0
 return 1 if any(r['status'] in ('FIX','STALE') for r in rows) else 0
if __name__=='__main__':sys.exit(main())


