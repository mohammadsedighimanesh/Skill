"""Usage in WSL unlimited-svg venv: masked_svg.py prepare photo.png mask.png name OR finish name"""
import sys,ctypes as C
from PIL import Image
from pathlib import Path
def save(im,p):
 with p.open('xb') as fp:im.save(fp,'PNG')
def run():
 op,*args=sys.argv[1:]
 base=Path(args[-1]).resolve()
 file=lambda ext:base.parent/(base.name+ext)
 if op=='prepare':
  src=Image.open(args[0]).convert('RGB')
  m=Image.open(args[1]).convert('L')
  if m.size!=src.size or not m.getbbox():raise ValueError("mask")
  save(m,file('-alpha.png'))
  save(Image.composite(src,Image.new('RGB',src.size,'white'),m),file('-obj.png'))
 elif op=='finish':
  svg=file('-obj.svg')
  if not file('-obj.json').exists():raise ValueError("Use local verified launcher")
  import json
  if not json.loads(file('-obj.json').read_text())['ok']:raise ValueError('failed')
  lib=C.CDLL("librsvg-2.so.2")
  lib.rsvg_handle_new_from_file.restype=lib.rsvg_handle_get_pixbuf.restype=C.c_void_p
  h=lib.rsvg_handle_new_from_file(bytes(svg),None)
  if not h:raise ValueError("invalid SVG")
  pix=lib.rsvg_handle_get_pixbuf(C.c_void_p(h))
  full=file('-raster.png')
  if full.exists():raise FileExistsError(full)
  if not pix or not lib.gdk_pixbuf_save(C.c_void_p(pix),bytes(full),b'png',None,None):raise ValueError('raster')
  im=Image.open(full).convert('RGBA')
  if im.width!=im.height:raise ValueError("square SVG expected")
  rgb=Image.new('RGB',im.size,'white')
  rgb.paste(im,mask=im.getchannel('A'))
  m=Image.open(file('-alpha.png')).convert('L')
  w,h=m.size
  u,v=[round(i*2048/max(w,h)) for i in [w,h]]
  x,y=round((2048-u)/2),round((2048-v)/2)
  out=rgb.resize((2048,2048),Image.Resampling.BILINEAR).crop((x,y,x+u,y+v)).resize((w,h),Image.Resampling.BOX)
  out.putalpha(m)
  save(out,file('-rgba.png'))
 else:raise ValueError(op)
if __name__=='__main__':run()
