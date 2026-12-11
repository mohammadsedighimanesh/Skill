# ovl.py SCENE tmp [ids] -> tmp/ovl_<SCENE>.png sheet of 50/50 overlays (frame1 over start frame)
import sys, os, glob
from PIL import Image, ImageDraw
EP = r"G:\Movie\04_قسمت‌ها\دسته_01_نخستین_شاهان_و_پیدایش_تمدن\E001_کیومرث_و_سیامک\05_سکانس‌ها"
SEQ = {'S07': '07_S07_هشدار_سروش', 'S08': '08_S08_خبر_و_آماده_شدن', 'S13': '14_S13_خبر', 'S14': '15_S14_آغاز_سوگ'}
sc, tmp = sys.argv[1], sys.argv[2]; ids = sys.argv[3].split(',') if len(sys.argv) > 3 else None
fs = sorted(glob.glob(os.path.join(tmp, 'still', '*_0001.png')))
items = []
for f in fs:
    sh = os.path.basename(f).split('_')[0]
    if ids and sh not in ids: continue
    ph = Image.open(os.path.join(EP, SEQ[sc], sh, '01_قاب_آغاز.png')).convert('RGB').resize((1280, 720))
    bl = Image.open(f).convert('RGB').resize((1280, 720))
    items.append((sh, Image.blend(ph, bl, 0.5)))
W, H = int(os.environ.get('OW', 800)), int(os.environ.get('OW', 800)) * 9 // 16; cols = int(os.environ.get('OC', 2)); rows = (len(items) + cols - 1) // cols
S = Image.new('RGB', (cols * W, rows * (H + 14)), 'black'); d = ImageDraw.Draw(S)
for k, (sh, im) in enumerate(items):
    im = im.resize((W, H)); g = ImageDraw.Draw(im)
    for i in range(1, 10):
        g.line([(W * i // 10, 0), (W * i // 10, H)], fill=(0, 200, 200)); g.line([(0, H * i // 10), (W, H * i // 10)], fill=(0, 200, 200))
        g.text((W * i // 10 + 2, 2), str(i), fill=(255, 255, 0)); g.text((2, H * i // 10 + 2), str(i), fill=(255, 255, 0))
    x, y = (k % cols) * W, (k // cols) * (H + 14); S.paste(im, (x, y + 14)); d.text((x + 3, y), sc + '-' + sh, fill='white')
S.save(os.path.join(tmp, f'ovl_{sc}.png'))
