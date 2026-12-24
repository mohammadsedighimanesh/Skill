from rl import *
import time,sys,os
D=r'G:\Movie\E001_tools_lab_1540\v27_resolve_B018_T04'; tl,name,mode=sys.argv[1:4]
ts={p.GetTimelineByIndex(i+1).GetName():p.GetTimelineByIndex(i+1) for i in range(p.GetTimelineCount())}; assert p.SetCurrentTimeline(ts[tl])
ext='mov' if mode=='prores' else 'mp4'; assert not os.path.exists(f'{D}\\{name}.{ext}')
fc=p.GetRenderFormats(); 
if mode=='prores':
    cs=p.GetRenderCodecs('mov'); c=[v for k,v in cs.items() if '422 HQ' in k][0]; assert p.SetCurrentRenderFormatAndCodec('mov',c),cs
else: assert p.SetCurrentRenderFormatAndCodec('mp4','H264_NVIDIA') or p.SetCurrentRenderFormatAndCodec('mp4','H264')
st=dict(SelectAllFrames=True,TargetDir=D,CustomName=name,ExportVideo=True,ExportAudio=True,FormatWidth=1920,FormatHeight=1080,FrameRate=24,AudioCodec='lpcm' if mode=='prores' else 'aac',AudioSampleRate=48000,AudioBitDepth=24 if mode=='prores' else 16)
res.OpenPage('edit'); time.sleep(2); res.OpenPage('deliver'); time.sleep(1)
print('settings',p.SetRenderSettings(st)); j=p.AddRenderJob(); assert j; assert p.StartRendering([j],False); t0=time.time()
while p.IsRenderingInProgress(): time.sleep(1)
print(p.GetRenderJobStatus(j),round(time.time()-t0)); pm.SaveProject()
