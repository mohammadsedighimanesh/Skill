# B018 guide v9: v8 with one change, Siamak's head only. v8 is only read. Paths, body, sack, camera, timing untouched.
# v8 faced the lens (22 deg) as the answer began. v9 already holds 52 deg from f174, before the first word (f176), and never faces the lens.
import bpy,math
from mathutils import Vector
s=bpy.context.scene; a=bpy.data.objects['A_Siamak']; N=bpy.data.objects['Siamak head turn']
c=[c for c in a.pose.bones['Head'].constraints if c.target==N][0]; c.use_x=c.use_y=True # one-axis copy flipped the head 180 deg on f112
def ss(x,p,q): x=max(0,min(1,(x-p)/(q-p))); return x*x*(3-2*x)
def yaw(f):
    s.frame_set(f); e=a.evaluated_get(bpy.context.evaluated_depsgraph_get()); p=e.pose.bones['Head']; t=s.camera.matrix_world.translation-e.matrix_world@p.head
    w=e.matrix_world.to_3x3()@p.matrix.to_3x3()@a.data.bones['Head'].matrix_local.to_3x3().inverted()@Vector((0,-1,0)); return (math.degrees(math.atan2(w.y,w.x)-math.atan2(t.y,t.x))+180)%360-180
R=range(108,217); old={f:yaw(f) for f in R}; z={}
for f in R: s.frame_set(f); z[f]=N.rotation_euler.z
want=lambda f: old[108]+(45-old[108])*ss(f,108,126)-13*ss(f,130,146)+20*ss(f,158,174) # one smooth curve: father side, down to the sack, up to 52
for f in R:
    N.rotation_euler=(0,0,z[f]+math.radians(want(f)-old[f])); N.keyframe_insert('rotation_euler',frame=f)
print('Q head deg to camera (frame, v8, v9)',[(f,round(old[f]),round(yaw(f))) for f in (108,114,120,128,140,150,160,168,174,176,184,190,204,216)])
new={f:yaw(f) for f in R}; j=max((abs((new[f]-new[f-1]+180)%360-180),f) for f in range(109,217)); e=max(abs((new[f]-want(f)+180)%360-180) for f in R); print('Q biggest head step deg/frame',j,'max error from plan',round(e,1)); assert j[0]<8 and e<3
import os; out='G:/Movie/E001_tools_lab_1540/v25_guide_v9/B018_guide_v9.blend'
assert not os.path.exists(out), 'EXAMPLE ONLY: the output exists. Copy this script and change the output path: '+out
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('Q saved',s.render.engine)
