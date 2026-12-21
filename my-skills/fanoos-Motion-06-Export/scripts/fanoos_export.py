"""Read-only source planning, gated distribution builds. Python 3.10+, FFmpeg."""
from pathlib import Path
import argparse,subprocess as sp,json,math,re,hashlib,sys,os,statistics,struct
FPS=30
def require(ok,msg):
    if not ok:raise ValueError(msg)
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):
    with p.open('x',encoding='utf8') as f:json.dump(x,f,ensure_ascii=False,indent=2)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
    return h.hexdigest()
def capture(*args):return sp.check_output([str(a) for a in args],stderr=sp.PIPE)
def probe(p):
    return json.loads(capture('ffprobe','-v','error','-show_streams','-show_format','-of','json',p))
def read_inputs(ep,brand):
    m=brand.parent
    paths={'video':ep/'05_output/master_clean_1080p.mp4','srt':ep/'05_output/master_clean_1080p.srt','config':ep/'episode.json','voice':ep/'03_voice/narration.wav','timing':ep/'03_voice/timing.json','brand':brand}
    b=load(brand);c=load(paths['config'])
    require(re.fullmatch(r'E[0-9]{2,}',c['id']),'Bad episode id')
    t=load(paths['timing'])['lines']
    if any(not l.get('text') for l in t):
        paths['script']=ep/'03_voice/lines_casual.json'
        ls=load(paths['script']);by={x['id']:x for x in ls}
        require(len(ls)==len(by)==len(t),'Script mismatch')
        for l in t:
            x=by[l['id']];require(x['shot']==l['shot'],'Shot mismatch')
            l['text']=x['text']
    for key,s in b['assets'].items():
        p=m/s['path'];require(sha(p)==s['sha256'],'Changed brand asset '+key)
        paths['asset_'+key]=p
    for key in ('sample','opening','ending'):
        if b.get(key) and (key=='sample' or c.get('use_brand_plates',False)):paths[key]=m/b[key]
    if c.get('use_brand_plates'):
        require(c.get('plate_episode')==c['id'] and all(k in paths for k in ('opening','ending')),'Require correct episode plates')
    for k in ('vertical','cover','captionless','alignment'):
        if c.get(k):paths[k]=ep/c[k]
    return b,c,t,paths
def quiet(data,start,end):
    # Read narration only. Reject loud transients at the join even if metadata claims a pause.
    x=data[max(0,int(start*8000))*2:int(end*8000)*2]
    return len(x)>0 and max(abs(v[0]) for v in struct.iter_unpack('<h',x))<1100
def compute(ep,brand):
    b,c,ls,paths=read_inputs(ep,brand);cfg=b['export'];q=probe(paths['video'])
    v=next(x for x in q['streams'] if x['codec_type']=='video')
    n=int(v['nb_frames']);dur=n/FPS
    require(v['avg_frame_rate']=='30/1' and abs(float(v['duration'])-dur)<.034 and (v['width'],v['height'])==(1920,1080),'Require CFR 1080p30')
    require(any(x['codec_type']=='audio' for x in q['streams']),'Missing audio')
    pcm=capture('ffmpeg','-v','error','-i',paths['voice'],'-ac','1','-ar','8000','-f','s16le','-')
    require(ls and len(set(l['id'] for l in ls))==len(ls),'Empty or duplicate lines')
    cuts=[0];breaks=[0];rejected=[];prev=0
    for i,l in enumerate(ls):
        require(prev<=l['start']<l['end']<=dur and l['text'].strip() and l['shot'] in c['shots'],'Check line '+l['id'])
        if i and l['shot']!=ls[i-1]['shot']:
            a=ls[i-1];j=round((prev+l['start'])*FPS/2);s=j/FPS
            protected=(a['id'] in c.get('protected_after',[]) or a.get('keep_next') or
                a.get('pair') and a['pair']==l.get('pair') or
                a['text'].rstrip(' »"').endswith(('؟','?',':','،',',')) and a['id'] not in c.get('resolved_questions',[]))
            if protected or not prev+.04<s<l['start']-.04 or not quiet(pcm,s-.04,s+.04):
                rejected.append(a['id'])
            else:cuts.append(j);breaks.append(i)
        prev=l['end']
    require(len(pcm)/16000>=prev-.05,'Narration shorter than transcript')
    cuts.append(n);breaks.append(len(ls))
    cards=[round(cfg[k]*FPS) for k in ('card_in_s','card_out_s')]
    limit=math.ceil(float(cfg['reel_limit_s'])*FPS)-1
    require(min(cards)>0 and limit>0,'Invalid limits')
    if n+sum(cards)==limit+1 and cards[-1]>1:cards[-1]-=1
    overhead=sum(cards)
    if n+overhead<=limit:route=[0,len(cuts)-1]
    else:
        cap=min(limit,math.floor(cfg['part_max_s']*FPS))
        # Additive lexicographic cost. For fixed count and duration minimizing squares minimizes variance.
        dp={0:((0,0,0),[0])}
        for j in range(1,len(cuts)):
            best=[]
            for i in range(j):
                length=cuts[j]-cuts[i]+overhead
                if length>cap or i not in dp:continue
                (k,r,z),seq=dp[i]
                best.append(((k+1,r+int(length<cfg.get('min_s',45)*FPS),z+length*length),seq+[j]))
            if best:dp[j]=min(best)
        require(len(cuts)-1 in dp,'No legal cut sequence. Check shot spans and question groups '+str(rejected))
        route=dp[len(cuts)-1][1]
    parts=[]
    for k,(i,j) in enumerate(zip(route,route[1:]),1):
        lines=ls[breaks[i]:breaks[j]];a,z=lines[0],lines[-1]
        key=a['shot']+'-'+z['shot']
        title=c.get('titles',{}).get(key,c['shots'][a['shot']]+(' تا '+c['shots'][z['shot']] if a['shot']!=z['shot'] else ''))
        parts.append(dict(number=k,start_frame=cuts[i],end_frame=cuts[j],start_s=round(cuts[i]/FPS,6),end_s=round(cuts[j]/FPS,6),with_cards_s=round((cuts[j]-cuts[i]+overhead)/FPS,6),shots=key,title=title if len(route)>2 else c['title'],first=a['text'],last=z['text'],lines=[l['id'] for l in lines]))
    hashes={key:sha(p) for key,p in paths.items()}
    plan=dict(episode=c['id'],frames=n,seconds=dur,probe_seconds=float(q['format']['duration']),card_frames=cards,inputs=hashes,split=len(parts)>1,excluded_after=rejected,parts=parts)
    plan['plan_id']=hashlib.sha256(json.dumps(plan,sort_keys=True).encode()).hexdigest()
    return plan,(b,c,ls,paths)
def main():
    a=argparse.ArgumentParser()
    a.add_argument('operation',choices=['plan','build']);a.add_argument('episode',type=Path)
    a.add_argument('--brand',required=True,type=Path);a.add_argument('--version',type=int);a.add_argument('--approval',type=Path)
    x=a.parse_args();ep=x.episode.resolve();plan,args=compute(ep,x.brand.resolve());dest=ep/'06_export'
    if x.operation=='plan':
        version=x.version or 1+max([int(p.name[1:]) for p in dest.glob('v*') if p.name[1:].isdigit()]+[0])
        require(version>0,'Invalid version')
        out=dest/f'v{version:03d}';out.mkdir(parents=True,exist_ok=False);save(out/'parts.json',plan)
        print(out);print(json.dumps(plan['parts'],ensure_ascii=False,indent=2));return
    require(x.version and x.version>0,'Select the planned --version')
    out=dest/f'v{x.version:03d}'
    require(plan==load(out/'parts.json'),'Plan or source changed. Replan.')
    require(x.approval and x.approval.is_file(),'Owner approvals required. See references/contract.md')
    ok=load(x.approval);b,c,ls,p=args
    require(ok.get('clean_sha256')==plan['inputs']['video'] and ok.get('clean_at'),'Clean master not approved')
    require(ok.get('brand_sha256')==plan['inputs']['brand'] and ok.get('brand_at') and (not b.get('sample') or ok.get('sample_sha256')==plan['inputs']['sample']),'Brand approval missing')
    if c.get('use_brand_plates'):
        require(all(ok.get(k+'_sha256')==plan['inputs'][k] for k in ('opening','ending')),'Approve both plate images')
    require(not plan['split'] or (ok.get('plan_id')==plan['plan_id'] and ok.get('cuts_at')),'Cut approval missing')
    require(not c.get('burned_subtitles',True) or 'captionless' in p,'Supply aligned captionless source. Never double captions.')
    from delivery import build
    build(out,plan,*args)
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,sp.CalledProcessError) as e:
        print('STOP:',e,file=sys.stderr);sys.exit(2)
