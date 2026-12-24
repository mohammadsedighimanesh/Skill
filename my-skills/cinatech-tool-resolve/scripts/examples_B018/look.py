import numpy as np,cv2,sys
from scipy.ndimage import map_coordinates
def cube(p):
    L=[l.split() for l in open(p) if l.strip() and (l[0].isdigit() or l[0]=='-')]; a=np.array([[float(v) for v in l[:3]] for l in L if len(l)>=3]); n=round(len(a)**(1/3)); return a.reshape(n,n,n,3)  # b,g,r
K=cube(r'C:/ProgramData/Blackmagic Design/DaVinci Resolve/Support/LUT/Film Looks/Rec709 Kodak 2383 D65.cube')
def app(L,x):
    n=L.shape[0]; c=np.clip(x,0,1)*(n-1); q=[c[...,2],c[...,1],c[...,0]]; return np.stack([map_coordinates(L[...,k],q,order=1,mode='nearest') for k in range(3)],-1)
OFF=10**((95-685)/300)
cin=lambda l:(685+300*np.log10(np.clip(l,0,None)*(1-OFF)+OFF))/1023
W=np.array([.2126,.7152,.0722])
def grade(x,exp=0,warm=(1.05,1.0,.93),mix=.62,sat=.93,lift=.012):
    lin=np.clip(x,0,1)**2.4*np.array(warm)*2**exp
    f=app(K,cin(lin)); b=np.clip(lin,0,1)**(1/2.4); y=b*(1-mix)+f*mix
    l=(y*W).sum(-1,keepdims=True); 
    # split tone: cool-teal shadows, amber highlights, small
    y=y+np.array([-.010,.002,.014])*(1-l)**3+np.array([.016,.005,-.018])*l**2
    # keep skin/earth, calm the electric blue of the sky and hills
    blue=np.clip((y[...,2:3]-y[...,0:1])*4,0,1); s=sat-.20*blue; y=l+(y-l)*s
    return np.clip(lift+y*(1-lift),0,1)
def bake(p,n=65,**k):
    g=np.linspace(0,1,n); b,gg,r=np.meshgrid(g,g,g,indexing='ij'); o=grade(np.stack([r,gg,b],-1),**k).reshape(-1,3)
    open(p,'w').write(f'TITLE "B018"\nLUT_3D_SIZE {n}\n'+'\n'.join('%.6f %.6f %.6f'%tuple(v) for v in o))
if __name__=='__main__':
    R=[]
    for i in (1,120,200,250):
        x=cv2.imread(f'c/{i:04d}.png')[12:652][...,::-1]/255.; row=[x]
        for k in (dict(mix=.45,exp=.05),dict(mix=.65,exp=.15),dict(mix=.8,exp=.3,warm=(1.09,1,.88))): row.append(grade(x,**k))
        R.append(np.hstack([cv2.resize(r,(640,320),interpolation=cv2.INTER_AREA) for r in row]))
    cv2.imwrite('look.png',(np.vstack(R)[...,::-1]*255).astype(np.uint8))
