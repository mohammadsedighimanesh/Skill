# usage: python objtrack.py clip.mp4 -> per object (box in first frame) scale & move vs first frame, worst over clip
import sys,cv2,numpy as np
cap=cv2.VideoCapture(sys.argv[1]); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(cv2.cvtColor(cv2.resize(f,(1920,1080)),cv2.COLOR_BGR2GRAY))
sift=cv2.SIFT_create(8000); bf=cv2.BFMatcher()
ka,da=sift.detectAndCompute(fr[0],None); P=np.float32([k.pt for k in ka])
B={'window':(600,0,1350,380),'drawings':(0,0,380,450),'shelf':(1400,150,1920,700),'bed':(0,250,700,750)}
res={k:(0,1,0) for k in B}
for i in range(3,len(fr),3):
    kb,db=sift.detectAndCompute(fr[i],None)
    m=[x for x,y in bf.knnMatch(da,db,k=2) if x.distance<0.7*y.distance]
    for n,(x0,y0,x1,y1) in B.items():
        mm=[x for x in m if x0<=P[x.queryIdx][0]<x1 and y0<=P[x.queryIdx][1]<y1]
        if len(mm)<12: continue
        pa=np.float32([P[x.queryIdx] for x in mm]); pb=np.float32([kb[x.trainIdx].pt for x in mm])
        M,inl=cv2.estimateAffinePartial2D(pa,pb,method=cv2.RANSAC,ransacReprojThreshold=2)
        if M is None or inl.sum()<10: continue
        s=np.hypot(M[0,0],M[1,0]); c=np.array([[x0,y0],[x1,y0],[x0,y1],[x1,y1]],float)
        d=np.abs(c@M[:,:2].T+M[:,2]-c).max()
        if d>res[n][0]: res[n]=(d,s,i/24)
print(sys.argv[1].split('/')[-1][8:-4].ljust(28),' | '.join(f"{n}: {v[0]:.0f}px x{v[1]:.3f} @{v[2]:.1f}s" for n,v in res.items()))
