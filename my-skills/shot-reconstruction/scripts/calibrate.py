"""Blender background only. A reference shot with >=3 world-space fit points is required."""
import bpy,sys,json,addon_utils,math
from pathlib import Path
import numpy as np
from mathutils import Matrix,Vector
from bpy_extras.object_utils import world_to_camera_view
args=sys.argv[sys.argv.index("--")+1:]
lines_file,out=map(Path,args[:2])
out.mkdir(exist_ok=False)
opt=json.loads(lines_file.read_text(encoding="utf-8-sig"))
scene=bpy.context.scene
src=scene.camera
cfg=json.loads(bpy.data.texts["Shot.json"].as_string())
width,height=cfg["resolution"]
assert src.data.sensor_fit=="HORIZONTAL" and not (src.data.shift_x or src.data.shift_y)
objects={o["id"]:o for o in cfg["objects"]}
marks=[p for p in cfg["checks"] if p.get("role","fit")=="fit"]
assert len(marks)>=3 and all("position" in objects[p["id"]] for p in marks)
def fit(cam,name):
    bpy.context.view_layer.update()
    R=np.array(cam.matrix_world.to_3x3().transposed())
    f=cam.data.lens*width/cam.data.sensor_width
    assert abs(cam.data.shift_x)+abs(cam.data.shift_y)<1e-5
    A=[];b=[]
    for mark in marks:
        P=np.array(objects[mark["id"]]["position"])+mark.get("offset",[0,0,0])
        u,v=mark["uv"]
        for j,d in enumerate(((u-.5)*width/f,(.5-v)*height/f)):
            t=R[j]+d*R[2]
            A.append(t);b.append(t@P)
    C,_,rank,_=np.linalg.lstsq(A,b,rcond=None)
    assert rank==3
    cam.location=C
    bpy.context.view_layer.update()
    err=[]
    for mark in marks:
        P=Vector(objects[mark["id"]]["position"])+Vector(mark.get("offset",[0,0,0]))
        v=world_to_camera_view(scene,cam,P)
        assert v.z>0
        err.append(math.hypot((v.x-mark["uv"][0])*width,(1-v.y-mark["uv"][1])*height))
    c=dict(cfg["camera"])
    forward=-R[2]
    c.update(position=list(C),aim=list(C+c["focus_m"]*forward),lens_mm=cam.data.lens,gate_mm=cam.data.sensor_width)
    base=Vector(forward).to_track_quat("-Z","Y").to_matrix()
    roll=base.transposed()@cam.matrix_world.to_3x3()
    c["roll_deg"]=math.degrees(math.atan2(roll[1][0],roll[0][0]))
    print(name,"fit MAE",np.mean(err),"lens",cam.data.lens,"position",C)
    (out/(name+".json")).write_text(json.dumps(dict(cfg,camera=c,orbit_frames=0,calibration=dict(method=name,fit_mean_px=float(np.mean(err)),errors=err)),indent=2,ensure_ascii=False),encoding="utf8")
assert addon_utils.enable("bl_ext.user_default.perspective_match",default_set=True)
from bl_ext.user_default.perspective_match import model,camera
for lens in opt["lenses"]:
    cam=src.copy();cam.data=src.data.copy();scene.collection.objects.link(cam)
    cam.data.lens=lens
    bpy.context.view_layer.update()
    ax=opt["axis"]
    other="X" if ax=="Y" else "Y"
    res=model.solve_lines({ax:opt["segments"]},None,"ONE_VP",ax,other,camera.current_state(cam,scene))
    if not res.ok: raise ValueError(res.errors)
    msg=camera.write_state(cam,scene,res.state)
    if msg:raise ValueError(msg)
    camera.write_lines(cam.data.perspective_match,ax,opt["segments"])
    fit(cam,"PM-"+str(lens))
if len(args)>2:
    assert addon_utils.enable("fspy_blender",default_set=True)
    result=bpy.ops.fspy_blender.import_project(filepath=str(Path(args[2]).resolve()),update_existing_camera=False,import_background_image=False)
    assert "FINISHED" in result
    cam=bpy.context.active_object
    assert cam.name.startswith(Path(args[2]).name)
    assert (scene.render.resolution_x,scene.render.resolution_y)==(width,height)
    fit(cam,"fSpy")


