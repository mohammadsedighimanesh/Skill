# usage: python fixstretch.py in.mp4 out.mp4  -> undo gradual horizontal stretch (ref = first frame)
import sys,os,glob,shutil,subprocess,numpy as np
from PIL import Image
src,out=sys.argv[1:3]; T='zf'; shutil.rmtree(T,ignore_errors=True); os.makedirs(T+'/in'); os.makedirs(T+'/out')
subprocess.run(['ffmpeg','-v','error','-i',src,T+'/in/%04d.png'],check=True)
P=sorted(glob.glob(T+'/in/*.png')); R=Image.open(P[0]).convert('RGB'); W,H=R.size; q=4
Rs=np.asarray(R.convert('L').resize((W//q,H//q)),float); h0,w0=Rs.shape
mask=np.zeros((h0,w0),bool); mask[:,5:110]=1; mask[:,w0-110:w0-5]=1
def fit(Fl,sx):
  w=int(W*sx/q); G=np.asarray(Fl.resize((w,h0)),float); C=np.full((h0,w0),np.nan); x0=(w0-w)//2
  xs,xe=max(0,x0),min(w0,x0+w); C[:,xs:xe]=G[:,xs-x0:xe-x0]; return C
A={}
for i,p in enumerate(P):
  if i%6 and i!=len(P)-1: continue
  Fl=Image.open(p).convert('L'); A[i]=min(((np.nanmean(abs(fit(Fl,s)-Rs)[mask]) if True else 0,s) for s in np.arange(0.96,1.04,0.002)))[1]
idx=sorted(A); t=np.arange(len(P)); sm=np.polyval(np.polyfit(t,np.interp(t,idx,[A[i] for i in idx]),3),t); sm+=1-sm[0]
print('scale start/mid/end',round(sm[0],4),round(sm[len(sm)//2],4),round(sm[-1],4))
for p,sx in zip(P,sm):
  F=Image.open(p).convert('RGB'); w=round(W*sx); C=R.copy(); C.paste(F.resize((w,H),Image.LANCZOS),((W-w)//2,0)); C.save(T+'/out/'+os.path.basename(p))
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',T+'/out/%04d.png','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',out],check=True)
