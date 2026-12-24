from rl import *
res.OpenPage('edit')
import sys
D='G:/Movie/E001_tools_lab_1540/v27_resolve_B018_T04/'; W=D.replace('/','\\')
TL=sys.argv[1]
for k,v in (('timelineFrameRate','24'),('timelineResolutionWidth','1920'),('timelineResolutionHeight','1080')):
    if float(p.GetSetting(k))!=float(v): assert p.SetSetting(k,v)
mp=p.GetMediaPool(); root=mp.GetRootFolder(); have={c.GetName():c for c in root.GetClipList()}
def imp(f):
    n=f.split('/')[-1]
    if n in have: return have[n]
    r=mp.ImportMedia([(D+f).replace('/','\\')]); assert r and len(r)==1,f; return r[0]
v=imp('media/B018_T04_clean_v1.mov'); assert int(v.GetClipProperty('Frames'))==288,v.GetClipProperty('Frames')
print('superscale set',v.SetClipProperty('Super Scale',2),'->',v.GetClipProperty('Super Scale'),v.GetClipProperty('Resolution'),v.GetClipProperty('FPS'))
S=['DX','STEPS','CLOTH_SACK','AIR','MUSIC']; au=[imp(f'stems/B018_{s}_v2.wav') for s in S]; wm=imp('media/cinatech_mark_v1.mov')
assert TL not in [p.GetTimelineByIndex(i+1).GetName() for i in range(p.GetTimelineCount())]
t=mp.CreateEmptyTimeline(TL); assert t and p.SetCurrentTimeline(t); s=t.GetStartFrame()
print('tl fps',t.GetSetting('timelineFrameRate'),s)
t.AddTrack('video')
while t.GetTrackCount('audio')<5: t.AddTrack('audio','stereo')
for i,n in enumerate(['Dialogue (approved)','Footsteps','Cloth + sack','Air','Score M02']): t.SetTrackName('audio',i+1,n)
t.SetTrackName('video',1,'Picture'); t.SetTrackName('video',2,'Mark')
def add(m,a,b,at,tr,mt): 
    r=mp.AppendToTimeline([dict(mediaPoolItem=m,startFrame=a,endFrame=b,mediaType=mt,trackIndex=tr,recordFrame=s+at)]); assert r and r[0],(m.GetName(),tr); c=r[0]; print(m.GetName(),tr,c.GetStart()-s,c.GetDuration(),c.GetSourceStartFrame(),c.GetSourceEndFrame(),flush=True); return c
A=add(v,0,215,0,1,1); B=add(v,215,288,215,1,1)
if A.GetDuration()==214: print('END EXCLUSIVE')
for i,a in enumerate(au): add(a,0,288,0,i+1,2)
m=add(wm,0,288,0,2,1)
print('end',t.GetEndFrame()-s); pm.SaveProject()
assert (A.GetDuration(),B.GetDuration(),t.GetEndFrame()-s)==(215,73,288)
if m.GetDuration()!=288: print('mark duration',m.GetDuration())
LAST={}
def comp(c,lut,dy,push,name):
    k=c.AddFusionComp(); assert k; k.Lock()
    try:
        a=k.FindTool('MediaIn1'); o=k.FindTool('MediaOut1'); T=lambda n,r:(lambda x:(x.SetAttrs({'TOOLS_Name':r}),x)[1])(k.AddTool(n,1,1))
        f=T('BetterResize','Fit1080'); f.Width=1920; f.Height=1080; f.KeepAspect=0; h=T('ChangeDepth','Float32'); h.SetInput('Depth',4); h.Input=a.Output; f.Input=h.Output
        l=T('FileLUT','Look_Kodak2383'); l.LUTFile=(D+'look/'+lut).replace('/','\\'); l.Input=f.Output
        g=T('SoftGlow','Halation'); g.Threshold=.72; g.Gain=.22; g.XGlowSize=16; g.RedScale=1; g.GreenScale=.5; g.BlueScale=.28; g.Input=l.Output
        q=T('BrightnessContrast','EdgeFall'); q.Gain=.80; q.Input=g.Output
        e=T('EllipseMask','EdgeMask'); e.Width=1.18; e.Height=1.12; e.SoftEdge=.32; e.Invert=1; q.EffectMask=e.Mask
        x=T('Transform','Frame_2to1'); x.Input=q.Output; x.SetInput('Center',[.5,.5-dy/1080])
        if push: x.Size.SetExpression('1.0+%g*(time/%d)'%(push,c.GetDuration()-1))
        n=T('FilmGrain','Grain'); n.Input=x.Output; n.MasterStrength=.012; n.MasterRoughness=.3; n.MasterOffset=0
        b=T('Background','Bars'); b.UseFrameFormatSettings=0; b.Width=1920; b.Height=1080; b.TopLeftRed=0; b.TopLeftGreen=0; b.TopLeftBlue=0; b.TopLeftAlpha=1
        m2=T('Merge','Final'); m2.Background=b.Output; m2.Foreground=n.Output
        r=T('RectangleMask','Aspect2to1'); r.Width=1.01; r.Height=960/1080; m2.EffectMask=r.Mask
        o.Input=m2.Output
        print(name,{t.Name:t.ID for t in k.GetToolList().values()})
        gi={i.ID:(i.Name,n.GetInput(i.ID)) for i in n.GetInputList().values() if n.GetInput(i.ID) is not None}; print('grain',{a:b for a,b in gi.items() if isinstance(b[1],(int,float))})
        print('lut',l.GetInput('LUTFile'),'glow',g.GetInput('Threshold'),g.GetInput('Gain'),'size',f.GetInput('Width'),f.GetInput('Height'))
    finally: k.Unlock()
    o=k.FindTool('MediaOut1'); o.Input=k.FindTool('Bars').Output; o.Input=k.FindTool('Final').Output  # must be wired outside Lock or the render ignores the comp
comp(A,'B018_wide_K2383_v2.cube',6,0,'A'); comp(B,'B018_king_K2383_v2.cube',56,.025,'B')
pm.SaveProject()

for c in (A,B):
    k=c.GetFusionCompByIndex(1); x=k.FindTool('Frame_2to1'); print('center',x.GetInput('Center'),'depth',k.FindTool('Float32').GetInput('Depth'),'expr',x.Size.GetExpression())

import time
for tc,n in (('01:00:00:00','a'),('01:00:05:00','b'),('01:00:08:08','c'),('01:00:10:10','d')):
    t.SetCurrentTimecode(tc); time.sleep(.5); print(n,p.ExportCurrentFrameAsStill(r'C:\\scratch\\t4\\bis\\st_%s.png'%n))
pm.SaveProject()
