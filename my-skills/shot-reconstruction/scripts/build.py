"""Run inside a fresh background Blender instance."""
import json, sys, math
from pathlib import Path
import bpy
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

spec, image, folder = map(Path, sys.argv[sys.argv.index("--")+1:])
cfg = json.loads(spec.read_text(encoding="utf-8-sig"))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.render.engine = "CYCLES"
scene.cycles.samples = cfg.get("samples", 6)
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = cfg["resolution"]
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.world = bpy.data.worlds.new("Ambient")
scene.world.color = cfg.get("ambient", [.05]*3)
scene.view_settings.view_transform = "AgX"
cam = cfg["camera"]
bpy.ops.object.camera_add(location=cam["position"])
camera = bpy.context.object
scene.camera = camera
camera.name = "C | Match"
camera.data.sensor_fit = "HORIZONTAL"
camera.data.sensor_width = cam["gate_mm"]
camera.data.lens = cam["lens_mm"]
camera.data.clip_start = .01
camera.data.clip_end = 1000

def look(obj, target, roll=0):
    delta = Vector(target)-obj.location
    if delta.length < 1e-5:
        raise ValueError("Aim must differ from origin")
    obj.rotation_euler = (delta.to_track_quat("-Z","Y").to_matrix() @
                          Matrix.Rotation(math.radians(roll),3,"Z")).to_euler()

look(camera, cam["aim"], cam.get("roll_deg",0))
camera.data.dof.use_dof = cam.get("dof", False)
camera.data.dof.focus_distance = cam["focus_m"]
camera.data.dof.aperture_fstop = cam["fstop"]
camera.data.show_background_images = True
bg = camera.data.background_images.new()
bg.image = bpy.data.images.load(str(image))
bg.image.pack()
bg.alpha = .35
bg.display_depth = "FRONT"
bpy.context.view_layer.update()
width, height = cfg["resolution"]
aspect = width / height
span = cam["gate_mm"]/cam["lens_mm"]

def unproject(u,v,depth):
    if depth <= .01:
        raise ValueError("Depth must be positive")
    return camera.matrix_world @ Vector(((u-.5)*span*depth,(.5-v)*span*depth/aspect,-depth))

def material(name, rgb, emission=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb,1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*rgb,1)
    if emission:
        shader.inputs["Emission Color"].default_value = (*rgb,1)
        shader.inputs["Emission Strength"].default_value = emission
    return mat

def solid(name, kind, pos, size, mat, rotation=(0,0,0)):
    if min(size)<=0:
        raise ValueError(name+" has nonpositive dimensions")
    if kind == "box":
        bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
    elif kind == "sphere":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.5,location=pos)
        bpy.ops.object.shade_smooth()
    elif kind == "cylinder":
        bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,location=pos)
    else:
        raise ValueError(kind)
    obj = bpy.context.object
    obj.name = name
    obj.scale = size
    obj.rotation_euler = [math.radians(x) for x in rotation]
    obj.data.materials.append(mat)
    return obj

groups = {}
points = {}
for item in cfg["objects"]:
    name = item["id"]
    if name in points:
        raise ValueError("Duplicate ID: "+name)
    if "uvd" in item:
        pos = unproject(*item["uvd"])
    else:
        pos = Vector(item["position"])
    points[name] = pos
    mat = material(name,item["rgb"],item.get("emission",0))
    if item.get("polyhaven"):
        tex=item["polyhaven"]
        if tex not in ("wood_floor","denim_fabric"):raise ValueError("Unknown Poly Haven material")
        tree=mat.node_tree
        bs=tree.nodes.get("Principled BSDF")
        for role,socket in [("Diffuse","Base Color"),("Rough","Roughness"),("nor_gl","Normal")]:
            node=tree.nodes.new("ShaderNodeTexImage")
            node.image=bpy.data.images.load(str(Path("G:/AI_Tools/PolyHaven")/tex/(role+".jpg")),check_existing=True)
            if role!="Diffuse":node.image.colorspace_settings.name="Non-Color"
            if role=="nor_gl":
                n=tree.nodes.new("ShaderNodeNormalMap")
                tree.links.new(node.outputs[0],n.inputs["Color"])
                node=n
            tree.links.new(node.outputs[0],bs.inputs[socket])
    if "end" in item:
        end = Vector(item["end"])
        direction = end-pos
        part = solid(name,"cylinder",(pos+end)/2,[item["diameter"]]*2+[direction.length],mat)
        part.rotation_euler = direction.to_track_quat("Z","Y").to_euler()
    else:
        part = solid(name,item["kind"],pos,item["size"],mat,item.get("rotation",[0]*3))
    group = item.get("group","Set")
    if group not in groups:
        groups[group] = bpy.data.collections.new(group)
        scene.collection.children.link(groups[group])
    groups[group].objects.link(part)
    scene.collection.objects.unlink(part)

if cfg.get("assets"):
    import runpy
    for spec_asset in cfg["assets"]:
        key=spec_asset["id"]
        if key in points: raise ValueError("Duplicate ID "+key)
        points[key]=Vector(spec_asset["contact"])
    runpy.run_path(str(Path(__file__).with_name("assets.py")))["install_assets"](cfg["assets"],folder)
if any(x.get("polyhaven") for x in cfg["objects"]):
    bpy.ops.file.pack_all()
for src in cfg["lights"]:
    bpy.ops.object.light_add(type=src["type"],location=src["position"])
    lamp = bpy.context.object
    lamp.name = src["id"]
    lamp.data.energy = src["energy"]
    lamp.data.color = src["rgb"]
    look(lamp,src["aim"])
    if src["type"] == "AREA":
        lamp.data.shape = "RECTANGLE"
        lamp.data.size,lamp.data.size_y = src["size"]
    elif src["type"] == "SUN":
        lamp.data.angle = math.radians(src.get("angle",.53))
    else:
        lamp.data.shadow_soft_size = src.get("radius",.08)
        if src["type"] == "SPOT":
            lamp.data.spot_size = math.radians(src["angle"])

bpy.context.view_layer.update()
def project(pos):
    v = world_to_camera_view(scene,camera,Vector(pos))
    if v.z<=0:
        raise ValueError("Landmark behind camera")
    return [v.x,1-v.y]

tests=[]
for mark in cfg["checks"]:
    position = points[mark["id"]] + Vector(mark.get("offset",[0,0,0]))
    uv = project(position)
    delta = [(a-b)*n for a,b,n in zip(uv,mark["uv"],[width,height])]
    tests.append(dict(mark,projected=uv,error_px=round(math.hypot(*delta),2)))
axis = Vector(cam["aim"])-camera.location
metrics = dict(checks=tests,positions={k:list(v) for k,v in points.items()},
    hfov=math.degrees(2*math.atan(span/2)),vfov=math.degrees(2*math.atan(span/(2*aspect))),
    pan=math.degrees(math.atan2(axis.x,axis.y)),tilt=math.degrees(math.atan2(axis.z,math.hypot(axis.x,axis.y))),
    corners=[list(unproject(u,v,cam["focus_m"])) for u,v in [(0,0),(1,0),(1,1),(0,1)]])
(folder/"metrics.json").write_text(json.dumps(metrics,indent=2,ensure_ascii=False),encoding="utf8")
bpy.data.texts.new("Shot.json").write(json.dumps(cfg,indent=2,ensure_ascii=False))
scene.render.filepath = "//light.png"
bpy.ops.wm.save_as_mainfile(filepath=str(folder/"shot.blend"))
def render(label):
    scene.render.filepath = str(folder/(label+".png"))
    bpy.ops.render.render(write_still=True)

render("light")
scene.render.engine = "BLENDER_WORKBENCH"
scene.display.shading.light = "STUDIO"
scene.display.shading.color_type = "MATERIAL"
scene.display.shading.show_cavity = True
render("geometry")
bpy.ops.object.camera_add(location=cfg["overview"])
overview = bpy.context.object
look(overview,cam["aim"])
overview.data.type = "ORTHO"
overview.data.ortho_scale = cfg["overview_width"]
scene.camera = overview
guide = material("Camera guide",[.02,.65,1])
def line(a,b,mat):
    v = Vector(b)-Vector(a)
    if v.length<.001:
        return
    obj = solid("Sightline","cylinder",(Vector(a)+Vector(b))/2,[.018,.018,v.length],mat)
    obj.rotation_euler = v.to_track_quat("Z","Y").to_euler()
corners = metrics["corners"]
for i,c in enumerate(corners):
    line(camera.location,c,guide)
    line(c,corners[i-1],guide)
solid("Camera body","box",camera.location,[.25,.32,.2],guide)
for src in cfg["lights"]:
    colour = material("Light guide",src["rgb"])
    solid(src["id"],"sphere",src["position"],[.16]*3,colour)
    line(src["position"],src["aim"],colour)
render("overview")

frames = int(cfg.get("orbit_frames",0))
if frames:
    center = Vector(cam["aim"])
    base = overview.location-center
    scene.frame_end = frames
    scene.render.fps = 24
    for frame in range(1,frames+1):
        theta = math.radians(48*(frame-1)/max(1,frames-1)-24)
        overview.location = center + Matrix.Rotation(theta,3,"Z") @ base
        look(overview,center)
        overview.keyframe_insert(data_path="location",frame=frame)
        overview.keyframe_insert(data_path="rotation_euler",frame=frame)
    scene.frame_set(1)
    scene.render.filepath = "//orbit/"
    bpy.ops.wm.save_as_mainfile(filepath=str(folder/"rig.blend"))
    scene.render.filepath = str(folder/"orbit")+"/"
    bpy.ops.render.render(animation=True)
