"""Prepare the plate and build an independent, versioned shot study."""
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
import json, subprocess, argparse, shutil, os

parser = argparse.ArgumentParser()
parser.add_argument("photo", type=Path)
parser.add_argument("spec", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--blender")
args = parser.parse_args()
installed = sorted(Path("C:/Program Files/Blender Foundation").glob("Blender */blender.exe"))
exe = args.blender or shutil.which("blender") or (str(installed[-1]) if installed else None)
if not exe:
    parser.error("Specify --blender with the executable path")
cfg = json.loads(args.spec.read_text(encoding="utf-8-sig"))
plate = ImageOps.exif_transpose(Image.open(args.photo)).convert("RGB")
if "crop" in cfg:
    plate = plate.crop(cfg["crop"])
plate.thumbnail((cfg.get("max_px",1280),)*2)
cfg["resolution"] = list(plate.size)
cfg.setdefault("objects",[])
if not cfg["lights"] or not (cfg["objects"] or cfg.get("assets")) or not cfg["checks"]:
    parser.error("Need geometry, lighting and check landmarks")
out = args.output.resolve()
out.mkdir(parents=True,exist_ok=False)
plate.save(out/"reference.png")
spec = out/"shot.json"
spec.write_text(json.dumps(cfg,indent=2,ensure_ascii=False),encoding="utf8")
cmd = [exe,"-b","--factory-startup","--offline-mode","--disable-autoexec","--python-exit-code","1",
       "--python",str(Path(__file__).with_name("build.py").resolve()),"--",str(spec),
       str(out/"reference.png"),str(out)]
with (out/"blender.log").open("wb") as log:
    code = subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT).returncode
if code:
    raise SystemExit("Blender failed. Read "+str(out/"blender.log"))
metrics = json.loads((out/"metrics.json").read_text(encoding="utf8"))
def read(name):
    return Image.open(out/(name+".png")).convert("RGB")
overlay = Image.blend(plate,read("geometry"),.5)
overlay.save(out/"overlay.png")
fontfile = Path(os.environ.get("WINDIR","C:/Windows"))/"Fonts/arial.ttf"
def font(size):
    return ImageFont.truetype(str(fontfile),size) if fontfile.exists() else ImageFont.load_default()
ink = "#eaf1f6"
gold = "#ffbb67"
cyan = "#53d9fa"
cam = cfg["camera"]
def plan(vertical):
    im=Image.new("RGB",(720,405),"#111d29")
    draw=ImageDraw.Draw(im)
    index=2 if vertical else 1
    def xy(p):
        return p[1 if vertical else 0],p[index]
    coords = [cam["position"],cam["aim"],*metrics["corners"],*metrics["positions"].values()]
    for light in cfg["lights"]:
        coords.extend([light["position"],light["aim"]])
    xs,ys=zip(*(xy(p) for p in coords))
    zoom=min(560/max(.01,max(xs)-min(xs)),300/max(.01,max(ys)-min(ys)))
    def pt(p):
        x,y=xy(p)
        return (360+zoom*(x-(max(xs)+min(xs))/2),200-zoom*(y-(max(ys)+min(ys))/2))
    def mark(p,label,color):
        x,y=pt(p)
        draw.ellipse((x-5,y-5,x+5,y+5),fill=color)
        draw.text((x+7,y-18),label,font=font(16),fill=color,stroke_width=2,stroke_fill="#111d29")
    for corner in metrics["corners"]:
        draw.line([pt(cam["position"]),pt(corner)],cyan,2)
    for l in cfg["lights"]:
        draw.line([pt(l["position"]),pt(l["aim"])],"#9e7644",2)
        mark(l["position"],l["id"],gold)
    for item in cfg["objects"]+cfg.get("assets",[]):
        if item.get("label",False):
            mark(metrics["positions"][item["id"]],item["id"],ink)
    mark(cam["position"],"C",cyan)
    draw.text((20,370),"Y / Z     side" if vertical else "X / Y     top",font=font(17),fill=ink)
    draw.line((460,380,460+min(180,zoom),380),ink,3)
    draw.text((460,352),f"{min(180,zoom)/zoom:.2f} m",font=font(16),fill=ink)
    return im

board=Image.new("RGB",(1500,1470),"#0b111a")
draw=ImageDraw.Draw(board)
draw.text((22,15),"SHOT STUDY    /    "+cfg["title"],font=font(28),fill=ink)
draw.text((22,58),f"PROPOSAL     {cam['lens_mm']} mm    |    gate {cam['gate_mm']} mm    |    f/{cam['fstop']}    |    focus {cam['focus_m']} m    |    FOV {metrics['hfov']:.1f} x {metrics['vfov']:.1f} deg",font=font(20),fill=gold)
views=[("Reference",plate),("Cycles  /  proposed light",read("light")),
       ("Reference + geometry  /  50%",overlay),("Rig  /  camera and light axes",read("overview")),
       ("Plan  /  metres",plan(False)),("Elevation  /  metres",plan(True))]
for i,(name,im) in enumerate(views):
    x,y=20+740*(i%2),92+456*(i//2)
    draw.text((x,y),name,font=font(20),fill=cyan)
    fit=ImageOps.contain(im,(720,405))
    board.paste(fit,(x+(720-fit.width)//2,y+32+(405-fit.height)//2))
board.save(out/"study.png")
print(out)

if cfg.get("orbit_frames"):
    subprocess.run(["ffmpeg","-v","error","-n","-framerate","24","-start_number","1",
                    "-i",str(out/"orbit/%04d.png"),"-loop","1","-framerate","24",
                    "-i",str(out/"reference.png"),"-filter_complex",
                    "[1:v][0:v]vstack=inputs=2:shortest=1,pad=ceil(iw/2)*2:ceil(ih/2)*2",
                    "-frames:v",str(cfg["orbit_frames"]),"-c:v","libx264","-pix_fmt","yuv420p",
                    str(out/"breakdown.mp4")],check=True)
