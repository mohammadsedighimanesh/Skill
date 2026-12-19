import bpy,sys,json
from pathlib import Path
from mathutils import Vector
p=Path(sys.argv[-1]);p.mkdir()
s=bpy.context.scene
def vec(v):return [100*v.y,100*v.x,100*v.z]
def meta(o):
 m=o.matrix_world
 return dict(position=vec(m.translation),forward=vec(m.to_quaternion()@Vector((0,0,-1))),up=vec(m.to_quaternion()@Vector((0,1,0))))
c=s.camera
cfg=dict(camera=dict(**meta(c),lens=c.data.lens,sensor=c.data.sensor_width,focus_cm=c.data.dof.focus_distance*100,fstop=c.data.dof.aperture_fstop,shift=[c.data.shift_x,c.data.shift_y]),lights={o.name:dict(**meta(o),watts=o.data.energy,size_cm=100*o.data.size,color=list(o.data.color)) for o in s.objects if o.type=='LIGHT'},resolution=[s.render.resolution_x,s.render.resolution_y])
bpy.ops.object.select_all(action='DESELECT')
obs=[o for o in s.objects if o.type in ('MESH','CURVE') and not o.hide_render]
for o in obs:o.select_set(True)
bpy.context.view_layer.objects.active=obs[0]
bpy.ops.object.convert(target='MESH')
cfg['meshes']=len(bpy.context.selected_objects)
def tris():return sum(sum(len(f.vertices)-2 for f in o.data.polygons) for o in bpy.context.scene.objects if o.type=='MESH' and not o.hide_render)
cfg['triangles']=tris()
(p/'layout.json').write_text(json.dumps(cfg,indent=2))
assert 'FINISHED' in bpy.ops.export_scene.gltf(filepath=str(p/'Room.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(p/'Room.glb'))
(p/'roundtrip.json').write_text(json.dumps(dict(meshes=len([o for o in bpy.context.scene.objects if o.type=='MESH']),triangles=tris())))

