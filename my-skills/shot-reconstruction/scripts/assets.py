"""Local model placement for Blender background. Metres. A contact point anchors each model."""
import bpy,sys,json,hashlib,math,addon_utils
from pathlib import Path
from mathutils import Vector,Matrix
def add_asset(spec):
    file=Path(spec["file"]).resolve(strict=True)
    ident=spec["id"]
    if not ident or ident in bpy.data.objects:raise ValueError("Empty or duplicate asset ID")
    digest=hashlib.sha256(file.read_bytes()).hexdigest()
    if spec.get("sha256",digest)!=digest:raise ValueError("Asset version changed: "+ident)
    old_images=set(bpy.data.images)
    before=set(bpy.context.scene.objects);camera=bpy.context.scene.camera
    ext=file.suffix.lower()
    if ext==".glb":result=bpy.ops.import_scene.gltf(filepath=str(file))
    elif ext==".fbx":result=bpy.ops.import_scene.fbx(filepath=str(file),use_image_search=True,use_anim=False)
    elif ext==".vrm":
        assert addon_utils.enable("bl_ext.user_default.vrm",default_set=True)
        result=bpy.ops.import_scene.vrm(filepath=str(file))
    elif ext==".blend":
        label=spec["collection"]
        with bpy.data.libraries.load(str(file),link=False) as (src,dst):
            if label not in src.collections:raise ValueError("Missing collection "+label)
            dst.collections=[label]
        bpy.context.scene.collection.children.link(dst.collections[0]);result={'FINISHED'}
    else:raise ValueError("Expected local GLB, FBX, VRM or blend collection")
    if 'FINISHED' not in result:raise ValueError("Import cancelled for "+ident)
    bpy.context.scene.camera=camera
    items=set(bpy.context.scene.objects)-before
    if any(i.type in {'LIGHT','CAMERA'} for i in items):raise ValueError("Isolate the model before importing lights or cameras")
    if ext==".fbx":
        for im in set(bpy.data.images)-old_images:
            local=file.parent.parent/'Textures'/Path(bpy.path.abspath(im.filepath)).name
            if local.is_file():
                im.filepath=str(local);im.reload()
    root=bpy.data.objects.new(ident,None);bpy.context.scene.collection.objects.link(root)
    for i in items:
        if i.parent is None:i.parent=root
    root.rotation_euler=[math.radians(x) for x in spec.get('rotation_deg',[0,0,0])]
    def bounds():
        bpy.context.view_layer.update()
        pts=[i.matrix_world@Vector(corner) for i in items if i.type=='MESH' for corner in i.bound_box]
        if not pts:raise ValueError('No mesh in '+ident)
        return [Vector([fun(v[j] for v in pts) for j in range(3)]) for fun in (min,max)]
    lo,hi=bounds()
    h=float(spec['height_m'])
    if not h>0 or hi.z<=lo.z:raise ValueError("Invalid height")
    root.scale=(h/(hi.z-lo.z),)*3
    lo,hi=bounds()
    root.location=Vector(spec['contact'])-Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
    root["sha256"]=digest;root["asset_file"]=file.name
    lo,hi=bounds()
    return dict(id=ident,sha256=digest,mesh_count=sum(o.type=="MESH" for o in items),bones=sum(len(o.data.bones) for o in items if o.type=="ARMATURE"),min=list(lo),max=list(hi))
def install_assets(specs,folder):
    data=[add_asset(x) for x in specs]
    (Path(folder)/'assets.json').write_text(json.dumps(data,indent=2),encoding='utf8')
    bpy.ops.file.pack_all()
    return data
if __name__=='__main__':
    assert bpy.app.background
    f,d=map(Path,sys.argv[sys.argv.index('--')+1:])
    d.mkdir(exist_ok=False)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    print(install_assets(json.loads(f.read_text(encoding='utf-8-sig')),d))
    bpy.ops.wm.save_as_mainfile(filepath=str(d/'assets.blend'))

