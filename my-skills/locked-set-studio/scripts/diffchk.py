# usage: python diffchk.py ref.png test.png out.jpg  -> red = changed pixels (static room should stay black)
import sys,numpy as np
from PIL import Image, ImageFilter
r=Image.open(sys.argv[1]).convert('RGB').resize((960,536)); t=Image.open(sys.argv[2]).convert('RGB').resize((960,536))
d=np.abs(np.asarray(r.filter(ImageFilter.GaussianBlur(2)),float)-np.asarray(t.filter(ImageFilter.GaussianBlur(2)),float)).mean(2)
m=(d>28)
o=np.asarray(t,float)*0.45; o[m]=[255,40,40]
Image.fromarray(o.astype(np.uint8)).save(sys.argv[3]); print(sys.argv[2].split('/')[-1], 'changed%%=%.1f'%(m.mean()*100))
