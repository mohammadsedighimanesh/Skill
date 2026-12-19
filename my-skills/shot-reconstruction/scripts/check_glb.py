import bpy,sys
from pathlib import Path
p=Path(sys.argv[-1]);s=bpy.context.scene
for o in list(s.objects):
 if o.type not in {'CAMERA','LIGHT'}:bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.import_scene.gltf(filepath=str(p/'Room.glb'))
s.render.filepath=str(p/'blender_roundtrip.png')
bpy.ops.render.render(write_still=True)
