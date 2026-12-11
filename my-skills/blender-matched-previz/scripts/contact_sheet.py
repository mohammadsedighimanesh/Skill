# contact sheet with 10% grid. usage: sheet.py out.png W cols img1 label1 img2 label2 ...
import sys
from PIL import Image, ImageDraw
out, W, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); a = sys.argv[4:]
items = [(a[i], a[i+1]) for i in range(0, len(a), 2)]
H = W*9//16; rows = (len(items)+cols-1)//cols
S = Image.new('RGB', (cols*W, rows*(H+16)), 'black'); d = ImageDraw.Draw(S)
for k, (p, lab) in enumerate(items):
    x, y = (k % cols)*W, (k//cols)*(H+16)
    try: im = Image.open(p).convert('RGB').resize((W, H))
    except Exception: im = Image.new('RGB', (W, H), 'gray')
    g = ImageDraw.Draw(im)
    for i in range(1, 10):
        c = (255, 255, 0) if i == 5 else (0, 255, 255)
        g.line([(W*i//10, 0), (W*i//10, H)], fill=c); g.line([(0, H*i//10), (W, H*i//10)], fill=c)
    S.paste(im, (x, y+16)); d.text((x+3, y+2), lab, fill='white')
S.save(out)
