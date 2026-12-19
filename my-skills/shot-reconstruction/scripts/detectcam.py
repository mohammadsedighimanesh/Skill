import bpy, sys, json, addon_utils
from pathlib import Path
out=Path(sys.argv[sys.argv.index('--')+1])
assert addon_utils.enable("bl_ext.user_default.perspective_match",default_set=True)
from bl_ext.user_default.perspective_match import camera,ops,detect
scene=bpy.context.scene
cam=scene.camera
image=cam.data.background_images[0].image
det=detect.detect(ops.photo_pixels(image,detect.WORK_SIZE))
plan=detect.plan(det,camera.current_state(cam,scene))
data={'ok':bool(plan),'reason':str(det.reason)}
if plan:
    mode,a,b,lines,state=plan
    msg=camera.write_state(cam,scene,state)
    if msg: raise ValueError(msg)
    bpy.context.view_layer.update()
    data.update(mode=mode,axes=[a,b],lines=lines,lens=cam.data.lens,shift=[cam.data.shift_x,cam.data.shift_y],matrix=[list(r) for r in cam.matrix_world])
print(data)
with out.open('x',encoding='utf8') as f:json.dump(data,f,indent=2,default=float)
