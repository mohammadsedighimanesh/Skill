# remove the extra head (frames ~104-126): plate = the same valley just before and after, shifted by measured camera drift
import cv2,numpy as np,shutil,json
F=lambda i:cv2.imread(f'f/{i:04d}.png').astype(np.float32)
X0,Y0,X1,Y1=1062,236,1172,312
A,B=100,132
ref=F(B)
def sh(i):
    g=cv2.cvtColor(F(i).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); r=cv2.cvtColor(ref.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
    box=np.s_[300:420,1100:1240]; (dx,dy),resp=cv2.phaseCorrelate(r[box],g[box],cv2.createHanningWindow((140,120),cv2.CV_32F)); return dx,dy
S={i:sh(i) for i in range(A,B+1)}; print({k:(round(a,1),round(b,1)) for k,(a,b) in S.items() if k%4==0})
def warp(j,i):
    dx,dy=S[i][0]-S[j][0],S[i][1]-S[j][1]; return cv2.warpAffine(F(j),np.float32([[1,0,dx],[0,1,dy]]),(1280,720),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
rep=[]
for i in range(1,290):
    if not A<i<B: shutil.copy(f'f/{i:04d}.png',f'c/{i:04d}.png'); continue
    x=F(i); w=(i-A)/(B-A); p=warp(A,i)*(1-w)+warp(B,i)*w
    d=np.abs(cv2.GaussianBlur(x-p,(0,0),1.2)).max(2); m=np.zeros(d.shape,np.uint8); m[Y0:Y1,X0:X1]=(d[Y0:Y1,X0:X1]>13)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
    for q in range(1,n):
        if s[q,4]>40: k[l==q]=255
    rep.append((i,int((k>0).sum()))); k=cv2.dilate(k,np.ones((9,9),np.uint8)); a=cv2.GaussianBlur(k.astype(np.float32)/255,(0,0),2.2)[...,None]
    cv2.imwrite(f'c/{i:04d}.png',np.clip(x*(1-a)+p*a,0,255).astype(np.uint8))
print(rep)
t=lambda D:np.vstack([np.hstack([cv2.resize(cv2.imread(f'{D}/{i:04d}.png')[210:330,1010:1210],None,fx=1.9,fy=1.9) for i in r]) for r in ((103,106,109,112,115),(118,121,124,127,130))])
cv2.imwrite('ghost_cmp.png',np.vstack([t('f'),t('c')]))
