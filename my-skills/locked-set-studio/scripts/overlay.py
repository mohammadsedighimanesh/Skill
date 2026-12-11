# usage: python overlay.py first.png last.png out.jpg  -> first=red, last=cyan; grey room = same, double edges = moved
import sys,numpy as np
from PIL import Image
A=Image.open(sys.argv[1]).convert('L'); W,H=A.size
B=Image.open(sys.argv[2]).convert('L').resize((W,H))
a,b=np.asarray(A,float),np.asarray(B,float)
Image.fromarray(np.dstack([a,b,b]).astype('uint8')).resize((W//2,H//2)).save(sys.argv[3])
