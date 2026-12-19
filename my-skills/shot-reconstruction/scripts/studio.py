"""Add a separate editable LeoMoon lighting variant in a background copy."""
import bpy,sys,json
from pathlib import Path
argv=sys.argv[sys.argv.index("--")+1:]
out=Path(argv[0]).resolve()
out.mkdir(exist_ok=False)
s=bpy.context.scene
assert bpy.app.background and s.camera and not s.LLStudio.initialized
cam=s.camera
saved=cam.matrix_world.copy()
before=set(bpy.data.objects.keys())
area=next(a for a in bpy.context.screen.areas if a.type=="VIEW_3D")
with bpy.context.temp_override(area=area):
    assert bpy.ops.scene.create_leomoon_light_studio()=={'FINISHED'}
    if len(argv)>1:
        assert bpy.ops.lls_list.import_profiles(filepath=str(Path(argv[1]).resolve()))=={'FINISHED'}
    else:
        assert bpy.ops.scene.add_leomoon_studio_light()=={'FINISHED'}
    assert bpy.ops.lls_list.export_profiles(filepath=str(out/"studio.lls"))=={'FINISHED'}
assert (out/"studio.lls").stat().st_size>10
s.camera=cam
bpy.context.view_layer.update()
assert cam.matrix_world==saved
print('Added',[(x.name,x.type) for x in s.objects if x.name not in before])
s.render.filepath=str(out/"light.png")
s.render.image_settings.file_format="PNG"
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(out/"studio.blend"))
bpy.ops.render.render(write_still=True)

