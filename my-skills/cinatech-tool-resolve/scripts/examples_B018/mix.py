import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,sosfilt,fftconvolve
D='G:/Movie/E001_tools_lab_1540/v27_resolve_B018_T04/'; SR=48000; N=SR*12; rng=np.random.default_rng(18)
def rd(p):
    sr,x=wavfile.read(p); assert sr==SR,(p,sr); x=x.astype(np.float64)/{np.dtype('int16'):32768,np.dtype('int32'):2147483648}.get(x.dtype,1) if x.dtype.kind=='i' else x.astype(np.float64)
    return np.stack([x,x],1) if x.ndim==1 else x
db=lambda v:10**(v/20); pk=lambda x:20*np.log10(np.abs(x).max()+1e-9)
flt=lambda x,f,t,o=2:sosfiltfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
def fade(x,a,b):
    x=x.copy(); a=int(a*SR); b=int(b*SR); x[:a]*=np.linspace(0,1,a)[:,None]**.5 if a else 1; 
    if b: x[-b:]*=np.linspace(1,0,b)[:,None]
    return x
def put(T,x,t,peak,pan=0):  # pan -1..1, constant power
    x=x*db(peak-pk(x)); m=x.mean(1); s=(x[:,0]-x[:,1])/2; th=(pan+1)*np.pi/4; y=np.stack([m*np.cos(th)*1.414+s*.5,m*np.sin(th)*1.414-s*.5],1)*.9
    i=int(t*SR); j=0
    if i<0: j=-i; i=0
    n=min(len(y)-j,N-i); T[i:i+n]+=y[j:j+n]
P1,P2,P3,H1,H2,H3,A1,M02=[rd(f'sfx/{c}.wav') for c in 'P1 P2 P3 H1 H2 H3 A1 M02'.split()]
cut=lambda x,a,b,fi=.004,fo=.12:fade(x[int(max(a,0)*SR):int(b*SR)],fi,fo)
# --- dialogue: the approved track, never re-timed
dx=rd('G:/Movie/E001_tools_lab_1540/v26_READY_B018/Audio1_dialogue.wav')[:N]; raw=dx.copy()
dx=flt(dx,75,'highpass')
env=np.sqrt(sosfilt(butter(1,12,fs=SR,output='sos'),(dx.mean(1))**2).clip(1e-10)); g=np.minimum(1,(env/db(-20))**(1/1.8-1)); g=sosfilt(butter(1,18,fs=SR,output='sos'),g-1)+1; dx=dx*g[:,None]
ir=rng.standard_normal((int(.55*SR),2))*np.exp(-np.arange(int(.55*SR))/SR/.11)[:,None]; ir=flt(ir,[250,3800],'bandpass'); ir/=np.sqrt((ir**2).sum(0)); pre=np.zeros((int(.022*SR),2))
wet=np.concatenate([pre,np.stack([fftconvolve(dx[:,k],ir[:,k])[:N-len(pre)] for k in (0,1)],1)])
t=np.arange(N)/SR; off=np.clip((t-8.958)/.08,0,1)[:,None]   # Siamak is heard off-screen after the cut: a touch farther
dx=dx*(1-off*.13)+wet*db(-21)*(1+off*.6)
# --- footsteps: single contacts cut from the approved foley, laid on the measured heel frames
ons=[.26,.96,1.64,2.32,3.62,4.94,5.65,6.27]; hits=[cut(P1,o-.03,o+.55) for o in ons]
st=np.zeros((N,2)); k=0
for i,f in enumerate([13,27,40.5,55,70,86,98.5]):
    put(st,hits[(k*3)%8],f/24-.03,[-23,-22,-24,-22,-22,-23,-27][i]+rng.uniform(-1,1),-.18+.03*i); k+=1
for i,f in enumerate([14,28.5,42.5,57.5,72.5,87.5,101,115,126.5]):
    put(st,flt(hits[(k*3+1)%8],5200,'lowpass'),f/24-.03,-28+rng.uniform(-1.5,1),-.45+.02*i); k+=1
party=fade(np.concatenate([P3[int(.9*SR):int(10.9*SR)]]),.4,2.2); put(st,flt(party,3600,'lowpass'),.0,-35,-.35)
# --- cloth, sack
cl=np.zeros((N,2))
for i,(a,at,p,pan) in enumerate([(.05,.35,-33,-.1),(.05,1.5,-34,-.05),(.05,2.75,-33,0)]): put(cl,cut(H1,a,a+.8,.05,.3),at,p,pan)
put(cl,cut(H2,.1,1.6,.05,.4),4.45,-25,-.05)      # sack leaves the shoulder
put(cl,cut(H1,3.3,5.0,.05,.5),5.0,-28,-.05)
put(cl,cut(H3,6.76,7.9,.004,.4),143.5/24-.06,-15.5,-.06)  # sack on the ground, measured frame 143-144
put(cl,cut(H2,2.4,3.4,.02,.35),6.35,-32,-.06)    # hide settles
put(cl,cut(H1,3.3,4.6,.05,.5),6.95,-30,-.05)     # Siamak rises
put(cl,cut(H1,.02,1.2,.1,.5),9.15,-35,.05)
# --- air
am=A1[SR*4:SR*16].copy(); am=fade(am,.25,.35); near=flt(am,5000,'lowpass')*db(-2.5); am=am*(1-off)+near*off; am*=db(4)
# --- score: approved M02, first strings arrive under Siamak's answer
mu=fade(M02[:N],.6,1.6); act=np.abs(raw.mean(1))>db(-45); d=sosfilt(butter(1,1.2,fs=SR,output='sos'),act.astype(float)).clip(0,1); mu=mu*(1-.32*d)[:,None]
S=dict(DX=dx,STEPS=st,CLOTH_SACK=cl,AIR=am,MUSIC=mu)
G=json.load(open('gains.json')) if __import__('os').path.exists('gains.json') else {}
for n,x in S.items():
    x=x*db(G.get(n,0)); S[n]=x; wavfile.write(D+f'stems/B018_{n}_v2.wav',SR,(np.clip(x,-1,1)*(2**31-1)).astype(np.int32)); print(n,round(pk(x),1))
wavfile.write(D+'stems/_check_sum_v2.wav',SR,(np.clip(sum(S.values()),-1,1)*(2**31-1)).astype(np.int32))
