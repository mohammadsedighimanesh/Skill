# usage: python roomfit.py imgA imgB [imgC ...] -> similarity (scale, dx, dy) of room between consecutive images
import sys,cv2,numpy as np
def load(p):
    im=cv2.imdecode(np.fromfile(p,np.uint8),cv2.IMREAD_GRAYSCALE); return cv2.resize(im,(1920,1080))
sift=cv2.SIFT_create(6000); bf=cv2.BFMatcher()
def fit(a,b):
    ka,da=sift.detectAndCompute(a,None); kb,db=sift.detectAndCompute(b,None)
    m=[x for x,y in bf.knnMatch(da,db,k=2) if x.distance<0.7*y.distance]
    pa=np.float32([ka[x.queryIdx].pt for x in m]); pb=np.float32([kb[x.trainIdx].pt for x in m])
    M,inl=cv2.estimateAffinePartial2D(pa,pb,method=cv2.RANSAC,ransacReprojThreshold=3)
    s=float(np.hypot(M[0,0],M[1,0])); return s,M[0,2]+(s-1)*960,M[1,2]+(s-1)*540,int(inl.sum()),len(m)
ims=sys.argv[1:]
for i in range(len(ims)-1):
    s,dx,dy,n,t=fit(load(ims[i]),load(ims[i+1]))
    print(f"{ims[i].split('/')[-1][-28:]:>28} -> {ims[i+1].split('/')[-1][-28:]:<28} scale={s:.3f} dx={dx:+.0f}px dy={dy:+.0f}px inliers={n}/{t}")
