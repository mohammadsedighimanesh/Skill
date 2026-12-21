"""Offline, versioned publishing package. No service clients or shell commands."""
import os,sys,subprocess as sp,math,json,shutil,re,zipfile,tempfile,textwrap,statistics
from xml.sax.saxutils import escape
from pathlib import Path
from fanoos_export import *
def fa(x):return str(x).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
def ff(*args):
    r=sp.run(['ffmpeg','-nostdin','-n','-hide_banner',*map(str,args)],capture_output=True)
    msg=r.stderr.decode('utf8','replace')
    if r.returncode:raise RuntimeError(msg[-1400:])
    return msg
def write(p,s):
    with Path(p).open('x',encoding='utf8') as f:f.write(s)
def docx(p,strings):
    with zipfile.ZipFile(p,'x',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
        z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
        body=''.join('<w:p><w:pPr><w:bidi/><w:spacing w:after="160"/></w:pPr><w:r><w:t>'+escape(str(s))+'</w:t></w:r></w:p>' for s in strings)
        z.writestr('word/document.xml','<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'+body+'</w:body></w:document>')
def stamp(t,ass=False):
    rate=100 if ass else 1000
    n=round(max(0,t)*rate);s,k=divmod(n,rate);h,s=divmod(s,3600);m,s=divmod(s,60)
    return f'{h}:{m:02}:{s:02}.{k:02}' if ass else f'{h:02}:{m:02}:{s:02},{k:03}'
def seconds(t):
    a,b,c=re.split(':',t);return int(a)*3600+int(b)*60+float(c.replace(',','.'))
def cues(p):
    for block in re.split(r'\n\s*\n',p.read_text(encoding='utf-8-sig').strip()):
        rows=block.strip().splitlines();a,b=rows[1].split(' --> ')
        yield seconds(a),seconds(b),' '.join(rows[2:])
def style(b,w,h):
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Brand,{b['font']},50,&H00FFFFFF,&H00FFFFFF,&H00141414,&H77000000,1,0,0,0,100,100,0,0,1,2,0,5,0,0,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def event(a,z,x,y,s,size,color='#FFFFFF',fade=110):
    color=color[5:7]+color[3:5]+color[1:3]
    s=str(s).replace('\\','').replace('{','').replace('}','').replace('\n',r'\N')
    return f'Dialogue: 1,{stamp(a,True)},{stamp(z,True)},Brand,,0,0,0,,{{\\pos({x},{y})\\fs{size}\\c&H{color}&\\fad({fade},{fade})}}{s}\n'
def meter(inputs,af):
    msg=ff(*inputs,'-vn','-af',af+',loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-')
    return json.loads(msg[msg.rfind('{'):msg.rfind('}')+1])
def norm(m):
    return 'loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:'+':'.join(a+'='+m[b] for a,b in [('measured_I','input_i'),('measured_TP','input_tp'),('measured_LRA','input_lra'),('measured_thresh','input_thresh'),('offset','target_offset')])+',aresample=48000'
codec=['-c:v','libx264','-preset','fast','-pix_fmt','yuv420p','-r','30','-movflags','+faststart']
def render(out,b,c,ls,p,part,num,first,last,subs):
    vert=part is not None;w,h=(1080,1920) if vert else (1920,1080)
    start=part['start_frame'] if vert else 0
    count=(part['end_frame']-start) if vert else int(next(v for v in probe(p['video'])['streams'] if v['codec_type']=='video')['nb_frames'])
    a=start/30;d=count/30;end=a+d;total=first+d+last
    label=fa(f"قسمت {int(c['id'][1:])}"+(f" · بخش {part['number']} از {len(num)}" if vert else ''))
    title=part['title'] if vert else c['title'];gold=b['colors']['gold'];ch=b['channel']
    ass=style(b,w,h);middle=h//2
    plates=not vert and all(k in p for k in ('opening','ending'))
    for lo,hi,main in [(0,first,title),(first+d,total,'قسمت کامل در یوتیوب' if vert else b['series'])]:
        if plates:continue
        if vert and lo and part['number']<len(num):main='بخش بعدی: '+num[part['number']]['title']
        ass+=event(lo,hi,w//2,middle-115,'\n'.join(textwrap.wrap(main,32)),64,gold)
        ass+=event(lo,hi,w//2,middle+90,ch,41)
        if not lo and vert and part['number']>1:ass+=event(lo,hi,w//2,middle+8,'در بخش قبل: '+num[part['number']-2]['title'],38)
        if not vert:ass+=event(lo,hi,w//2,240,label+' · '+b['series'],49)
        for idx,key in enumerate(c['hosts']):
            x=(idx+1)*w//(len(c['hosts'])+1)
            ass+=event(lo,hi,x,middle+330,b['hosts'][key]['site'],30 if vert else 40,gold)
    if vert:
        ass+=event(0,total,540,240,b['series'],47,gold,0)+event(0,total,540,323,label,49,fade=0)
        if 'vertical' not in p:
            ass+=event(first,first+d,540,1630,ch,39,gold)
            for lo,hi,s in subs:
                if hi<=a or lo>=end:continue
                lines=textwrap.wrap(fa(s),30,break_long_words=False)
                chunks=['\n'.join(lines[i:i+2]) for i in range(0,len(lines),2)]
                for j,t in enumerate(chunks):
                    u=max(a,lo);v=min(end,hi);step=(v-u)/len(chunks)
                    ass+=event(first+u-a+j*step,first+u-a+(j+1)*step,540,1440,t,52,fade=35)
    file=out.stem+'.ass';write(file,ass)
    source=p.get('vertical' if vert else 'captionless',p.get('captionless',p['video']))
    inputs=['-i',source,'-i',p['video']]
    graph=f'[0:v]trim=start_frame={start}:end_frame={start+count},setpts=PTS-STARTPTS,setsar=1'
    if vert and 'vertical' not in p:
        graph+=',split=2[bg][fg];[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=270:480,gblur=sigma=16,eq=brightness=-0.35,scale=1080:1920[blur];[fg]scale=1080:608[center];[blur][center]overlay=0:656'
    else:graph+=f',scale={w}:{h}'
    bg='0x'+b['colors']['background'].lstrip('#')
    graph+=f',setsar=1,tpad=start={round(first*30)}:stop={round(last*30)}:color={bg}[base];'
    layer='base';ix=2
    def image(key,x,y,width,when):
        nonlocal ix,layer,graph
        inputs.extend(['-i',p['asset_'+key]])
        graph+=f"[{ix}:v]scale={width}:-1[im{ix}];[{layer}][im{ix}]overlay=x={x}-w/2:y={y}-h/2:enable='{when}'[v{ix}];"
        layer='v'+str(ix);ix+=1
    cards=f'lt(t,{first})+gte(t,{first+d})'
    if plates:
        for key,lo,hi in [('opening',0,first),('ending',first+d,total)]:
            inputs.extend(['-loop','1','-framerate','30','-i',p[key]])
            graph+=f"[{ix}:v]scale=1920:1080,zoompan=z='1+0.018*min(1,on/{max(1,round(30*hi))})':d=1:s=1920x1080:fps=30[card{ix}];[{layer}][card{ix}]overlay=enable='between(t,{lo},{hi-0.001})':shortest=1[v{ix}];"
            layer='v'+str(ix);ix+=1
    else:image(b['watermark'],w//2,middle-345,356,cards)
    image(b['watermark'],w-177,115 if vert else 88,226,f'between(t,{first},{first+d})')
    for j,key in enumerate(c['hosts']):
        host=b['hosts'][key];x=(j+1)*w//(len(c['hosts'])+1)
        if not plates:image(host['signature'],x,middle+220,380 if vert else 460,cards)
        line=next((l for l in ls if l.get('speaker')==key and a<=l['start']<end),None)
        if not line:continue
        lo=first+line['start']-a;hi=min(first+line['end']-a,lo+6)
        x=540 if vert else (345 if not j else 1575);y=492 if vert else 709
        col='0x'+host['color'].lstrip('#')
        graph+=f"[{layer}]drawbox=x={x-305}:y={y-80}:w=610:h=178:color=black@0.75:t=fill:enable='between(t,{lo},{hi})'[plate{j}];[1:a]atrim=start={line['start']}:duration={hi-lo},asetpts=PTS-STARTPTS,showwaves=s=280x36:mode=cline:colors={col}:rate=30,format=rgba,colorkey=black:0.1:0.1,setpts=PTS+{lo}/TB[wave{j}];[plate{j}][wave{j}]overlay={x-140}:{y-112}:eof_action=pass:enable='between(t,{lo},{hi})'[host{j}];"
        layer='host'+str(j)
        image(host['signature'],x,y-19,395,f'between(t,{lo},{hi})')
        with open(file,'a',encoding='utf8') as f:f.write(event(lo,hi,x,y+58,host['site'],33))
    graph+=f"[{layer}]ass={file}:fontsdir=fonts,fade=in:d=0.22,fade=out:st={total-.24}:d=0.22[out]"
    af=f'atrim=start_sample={start*1600}:end_sample={(start+count)*1600},asetpts=PTS-STARTPTS'
    af='aresample=48000,'+af+f',adelay={round(first*48000)}S:all=1,apad,atrim=duration={total}'
    gain=norm(meter(['-i',p['video']],af))
    ff(*inputs,'-filter_complex',graph,'-map','[out]','-map','1:a:0','-af',af+','+gain,*codec,'-crf','16','-c:a','aac','-ar','48000','-b:a','192k','-t',total,out)
    return label

def cover(out,b,c,p,title,label,vert,t):
    w,h=(1080,1920) if vert else (1280,720)
    subtitle=label if vert else b['series']
    ass=style(b,w,h)+event(0,2,w//2,920 if vert else 478,c['title'],84,b['colors']['gold'],0)
    ass+=event(0,2,w//2,1090 if vert else 624,subtitle,60 if vert else 42,fade=0)
    if vert:ass+=event(0,2,540,1270,'\n'.join(textwrap.wrap(title,28)),54,b['colors']['gold'],0)
    file=out.stem+'.ass';write(file,ass)
    src=['-i',p['cover']] if 'cover' in p else ['-ss',t,'-i',p['video']]
    graph=f'[0:v]scale={w}:-2,pad={w}:{h}:0:(oh-ih)/2,eq=brightness=-0.18[b];[1:v]scale=254:-1[m];[b][m]overlay=(W-w)/2:{370 if vert else 36},ass={file}:fontsdir=fonts'
    ff(*src,'-i',p['asset_'+b['watermark']],'-filter_complex',graph,'-frames:v','1','-q:v','2',out)
    info=probe(out)['streams'][0]
    return dict(bytes=out.stat().st_size,width=info['width'],height=info['height'],ok=(info['width'],info['height'])==(w,h) and (vert or out.stat().st_size<2000000))
def fast(p):
    with p.open('rb') as f:
        while True:
            blk=f.read(8)
            if len(blk)!=8:return False
            n,k=struct.unpack('>I4s',blk)
            if k==b'moov':return True
            if k==b'mdat' or not n:return False
            if n==1:n=struct.unpack('>Q',f.read(8))[0]-8
            require(n>=8,'Invalid atom')
            f.seek(n-8,1)
def check(f,vert,limit):
    q=probe(f);v=next(x for x in q['streams'] if x['codec_type']=='video');a=next(x for x in q['streams'] if x['codec_type']=='audio')
    m=meter(['-i',f],'anull');n=int(v['nb_frames'])
    ff('-i',f,'-vf',f"select='eq(n,0)+eq(n,{n//2})+eq(n,{n-1})',scale=400:-2,tile=3x1",'-frames:v','1',f.with_suffix('.contact.jpg'))
    x=dict(duration=float(q['format']['duration']),dimensions=[v['width'],v['height']],fps=v['avg_frame_rate'],codec=v['codec_name'],pixel=v['pix_fmt'],audio=a['codec_name'],hz=int(a['sample_rate']),faststart=fast(f),lufs=float(m['input_i']),peak=float(m['input_tp']),frames=n,bytes=f.stat().st_size)
    x['ok']=((not vert or x['duration']<limit) and x['dimensions']==([1080,1920] if vert else [1920,1080]) and x['fps']=='30/1' and x['codec']=='h264' and x['pixel']=='yuv420p' and x['audio']=='aac' and x['hz']==48000 and x['faststart'] and abs(x['lufs']+14)<=1 and x['peak']<=-1)
    return x
def web(main,target):
    vmaf='libvmaf ' in capture('ffmpeg','-hide_banner','-filters').decode('utf8','replace')
    options=[]
    for crf in ([28,25,22,19] if vmaf else [23]):
        f=Path('test%d.mp4'%crf)
        ff('-i',main,*codec,'-crf',crf,'-c:a','copy',f)
        score=None
        if vmaf:
            log=ff('-i',f,'-i',main,'-lavfi','libvmaf=n_threads=4:n_subsample=6','-f','null','-')
            score=float(re.findall(r'VMAF score:\s*([\d.]+)',log)[-1])
        options.append((f.stat().st_size,crf,score))
        if score is None or score>=95:break
    selected=min([o for o in options if o[2] is None or o[2]>=95] or [options[-1]])
    with Path('test%d.mp4'%selected[1]).open('rb') as src,target.open('xb') as dst:shutil.copyfileobj(src,dst)
    return {'candidates':options,'chosen':selected,'visual_comparison':'UNVERIFIED'}
def build(out,plan,b,c,ls,p):
    orig=Path.cwd();report={'plan_id':plan['plan_id'],'outputs':{},'covers':{},'status':'FAIL','visual_qa':'UNVERIFIED','srt_three_points':'UNVERIFIED','listening':'UNVERIFIED'}
    require({f.name for f in out.iterdir()}=={'parts.json'},'Run already used. Replan in a fresh version.')
    cfg=b['export'];eid=c['id'];parts=plan['parts'];count=len(parts);sub=list(cues(p['srt']))
    def name(k,ext='mp4',pre=eid):return out/f'{pre}_{k}_{out.name}.{ext}'
    def video(f,v):report['outputs'][f.name]=check(f,v,cfg['reel_limit_s'])
    def poster(f,*args):report['covers'][f.name]=cover(f,b,c,p,*args)
    with tempfile.TemporaryDirectory() as td:
        try:
            os.chdir(td);Path('fonts').mkdir()
            for a in ('bold','medium'):shutil.copyfile(p['asset_'+a],Path('fonts')/(a+'.ttf'))
            for key in ('captionless','vertical'):
                if key in p:
                    v=next(v for v in probe(p[key])['streams'] if v['codec_type']=='video')
                    require(v['avg_frame_rate']=='30/1' and int(v['nb_frames'])==plan['frames'] and (key!='vertical' or v['width']*16==v['height']*9),'Mismatched visual master')
            start=round(cfg['opening_s']*30)/30;finish=round(cfg['ending_s']*30)/30
            main=name('YOUTUBE');label=render(main,b,c,ls,p,None,parts,start,finish,sub);video(main,False)
            report['web']=web(main,name('WEB'));video(name('WEB'),False)
            write(name('YOUTUBE','srt'),''.join(f'{j}\n{stamp(a+start)} --> {stamp(z+start)}\n{s}\n\n' for j,(a,z,s) in enumerate(sub,1)))
            poster(name('COVER_YOUTUBE','jpg'),c['title'],label,False,plan['seconds']*.5)
            links=[b['channel']]+[b['hosts'][h]['name']+' · '+b['hosts'][h]['site'] for h in c['hosts']]
            tags=' '.join('#'+s.replace(' ','_') for s in c['tags'])
            chap=['00:00 '+b['series']];seen=set()
            for line in ls:
                shot=line['shot']
                if shot not in seen:
                    seen.add(shot);s=int(line['start']+start);chap.append(f'{s//60:02d}:{s%60:02d} '+c['shots'][shot])
            docx(name('INFO_YOUTUBE','docx'),[label+' · '+c['title'],c['description'],*chap,tags,*links])
            rows=[]
            for j,pt in enumerate(parts):
                pre=eid if count==1 else f'{eid}-{j+1}of{count}'
                f=name('INSTAGRAM','mp4',pre);img=name('COVER_INSTAGRAM','jpg',pre)
                label=render(f,b,c,ls,p,pt,parts,*(i/30 for i in plan['card_frames']),sub)
                video(f,True);poster(img,pt['title'],label,True,(pt['start_s']+pt['end_s'])/2)
                rows.extend([fa(f'روز {j+1}'),label,pt['title'],c['description'],*(['ادامهٔ بخش قبل'] if j else []),'ادامه در بخش بعد' if j<count-1 else 'قسمت کامل در یوتیوب',tags,*links,f.name,img.name])
            docx(name('INFO_INSTAGRAM','docx'),rows)
            delta=abs(sum((report['outputs'][name('INSTAGRAM','mp4',eid if count==1 else f'{eid}-{j+1}of{count}').name]['frames']-sum(plan['card_frames'])) for j in range(count))-plan['frames'])/30
            safe=all(not any(l['start']<=pt['start_frame']/30<=l['end'] for l in ls) for pt in parts[1:])
            report.update(content_error_s=delta,no_speech_cut=safe,continuous=all(a['end_frame']==z['start_frame'] for a,z in zip(parts,parts[1:])))
            ok=safe and report['continuous'] and delta<.2 and all(x['ok'] for k in ('outputs','covers') for x in report[k].values())
            require(ok,'Technical QA failed')
            report['status']='AWAITING_MANUAL_QA'
        finally:
            os.chdir(orig);save(out/'export_report.json',report)


