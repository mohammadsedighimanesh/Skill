# In memory only (nothing saved): put every person tracker back on its real armature in v8, so motion_map.py measures v8 and not the old v6 bake.
import bpy,math
from mathutils import Vector,Matrix
s=bpy.context.scene; W=('Siamak','Elder','Carrier','Woman','King','Boy'); D={}
for f in range(1,217):
    s.frame_set(f); g=bpy.context.evaluated_depsgraph_get()
    for w in W:
        a=bpy.data.objects['A_'+w]; e=a.evaluated_get(g)
        for n,o in(('Hips','T_'+w),('Head','T_head_'+w)):
            p=e.pose.bones[n]; v=e.matrix_world.to_3x3()@p.matrix.to_3x3()@a.data.bones[n].matrix_local.to_3x3().inverted()@Vector((0,-1,0)); q=e.matrix_world@p.head
            D[o,f]=(q.copy(),v.copy(),bpy.data.objects[o].matrix_world.copy())
old=max(((D['T_head_Siamak',f][1].xy.angle_signed(D['T_head_Siamak',f][2].to_3x3().col[0].xy)),f) for f in range(1,217)); print('Q largest head error of old tracker deg',round(math.degrees(old[0])),'frame',old[1])
for w in W:
    for o in('T_'+w,'T_head_'+w):
        b=bpy.data.objects[o]; b.animation_data_clear(); b.rotation_mode='QUATERNION'
        for f in range(1,217):
            q,v,m=D[o,f]; b.location=(q.x,q.y,m.translation.z); # keep ground height: the turn rule reads the walking path, hips height would count standing up as walking
            b.rotation_quaternion=v.to_track_quat('X','Z'); b.keyframe_insert('location',frame=f); b.keyframe_insert('rotation_quaternion',frame=f)
