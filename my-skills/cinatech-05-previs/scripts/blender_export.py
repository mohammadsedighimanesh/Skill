"""Export the director's layout of ONE location from Blender. Run inside Blender, never by hand-typing numbers.

  blender -b EPISODE/05_previs/layout/LOC01.blend --python-exit-code 1 -P blender_export.py -- EPISODE [--render] [--guides] [--flat] [--full3d] [--tolerance 0.3]

Conventions inside the .blend (one file per location, metres, real scale):
  * one timeline marker per shot, named with the shot ID (SC01-SH003) and bound to that shot's camera
    (Marker > Bind Camera to Markers). A shot runs from its marker to the frame before the next marker.
  * every character and every movable prop carries the custom property  ct_entity = its asset ID.
    Optional animated custom properties ct_state, ct_pose, ct_holding describe costume state, pose, held object.
  * every standing or resting place is an Empty named MARK.<name> (MARK.bench, MARK.table_left ...).
  * every line of action (the 180-degree line between two characters) is two Empties AXIS.<name>.A and
    AXIS.<name>.B; the export says on which side of it each camera stands, and the camera angle of each shot.
  * a prop in someone's hand is parented to that character (or has an active Child Of constraint): its mark
    becomes held:<asset ID>. A thing that is not in the scene at that moment has render visibility off: offscreen.
Writes EPISODE/05_previs/layout/<blend name>.export.json and, with --render, one still for the first and the
last frame of every shot from that shot's own camera. With --guides it also renders, for every shot, the two
model-neutral guide videos any video model may need: <shot>_preview.mp4 (the staged motion from the shot camera)
and <shot>_depth.mp4 (near = white, far = black). It also names the shot size (from how tall the main character
is in frame) and the camera move (from the camera's real travel). It never saves or changes the .blend.
With --flat (after the owner's yes for that shot; wide crowd shots) it also renders <shot>_flat.mp4: the same frames
and camera, one flat colour per role, everything else grey. The custom property  ct_color = "R,G,B"  (0-1) is put on
the ct_entity object of each person or prop, and on the ground path; children take the colour of their parent.
A colour must not exist in any costume or place photo. Rules: shot-reconstruction/references/video-guide.md, step 8.
With --full3d (owner's rule 2026-12-21, needed for every shot) it renders the shot as a finished 3D scene with
its real materials and lights on the graphics card (Cycles with OptiX or CUDA, else EEVEE): <shot>_ref3d.mp4,
the reference video every video model is given, and five stills in time order <shot>_ref3d_01.png .. _05.png
(start, 25 %, 50 %, 75 %, end) that the pictures of cinatech-06-image are made from, in that order.
"""
import bpy, sys, json, hashlib, re, os, math
from mathutils import Vector, Matrix
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view

SHOT = re.compile(r"^SC\d{2}-SH\d{3}$")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if not argv:
    raise SystemExit("usage: blender -b FILE.blend -P blender_export.py -- EPISODE [--render] [--tolerance 0.3]")
root = Path(argv[0]).resolve()
render = "--render" in argv
guides = "--guides" in argv
full3d = "--full3d" in argv
flat = "--flat" in argv
tol = float(argv[argv.index("--tolerance") + 1]) if "--tolerance" in argv else 0.3
blend = Path(bpy.data.filepath).resolve()
layout = root / "05_previs" / "layout"
if layout not in blend.parents and blend.parent != layout:
    raise SystemExit(f"the .blend must be saved inside {layout}")
scene = bpy.context.scene


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


marks = {o.name[5:]: o for o in scene.objects if o.name.startswith("MARK.") and o.name[5:]}
entities = {str(o["ct_entity"]): o for o in scene.objects if o.get("ct_entity")}
tl = sorted((m for m in scene.timeline_markers if SHOT.match(m.name)), key=lambda m: m.frame)
problems = []
if not tl:
    problems.append("no timeline marker named like SC01-SH001")
if not marks:
    problems.append("no Empty named MARK.<name>")
if not entities:
    problems.append("no object with the custom property ct_entity")
if len({m.name for m in tl}) != len(tl):
    problems.append("two markers carry the same shot ID")
if problems:
    raise SystemExit("BLOCKED " + "; ".join(problems))


def flat_color(o):
    """ct_color of this object or of the nearest parent that has one, else None. Accepts "R,G,B" or three numbers."""
    while o is not None:
        v = o.get("ct_color")
        if v is not None:
            try:
                c = tuple(float(x) for x in (v.split(",") if isinstance(v, str) else v))
            except (TypeError, ValueError):
                c = ()
            if len(c) != 3 or not all(0 <= x <= 1 for x in c):
                raise SystemExit(f"BLOCKED {o.name}: ct_color must be three numbers from 0 to 1, like 0.0,0.3,0.27")
            return c
        o = o.parent
    return None


if flat:
    none = sorted(e for e, o in entities.items() if flat_color(o) is None)
    if none:
        raise SystemExit("BLOCKED --flat: no ct_color on " + ", ".join(none))


def holder(o):
    """The entity that carries this object right now (parent chain or an active Child Of constraint)."""
    seen, cur = set(), o
    while cur is not None and cur.name not in seen:
        seen.add(cur.name)
        nxt = cur.parent
        for c in cur.constraints:
            if c.type == "CHILD_OF" and c.target is not None and not c.mute and c.influence > 0.5:
                nxt = c.target
        if nxt is not None and nxt.get("ct_entity") and nxt is not o:
            return str(nxt["ct_entity"])
        cur = nxt
    return ""


ground_objects=[o for o in scene.objects if o.type=="MESH" and o.get("ct_ground")]


def snapshot(frame, cam):
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    out = {}
    for eid, o in sorted(entities.items()):
        p = o.matrix_world.translation
        near = min(marks.items(), key=lambda kv: (kv[1].matrix_world.translation.xy - p.xy).length)
        d = (near[1].matrix_world.translation.xy - p.xy).length
        v = world_to_camera_view(scene, cam, p)
        visible = not o.hide_render
        out[eid] = {"x": round(p.x, 3), "y": round(p.y, 3), "z": round(p.z, 3),
                    "mark": "offscreen" if not visible else "held:" + holder(o) if holder(o) else near[0] if d <= tol else "",
                    "mark_distance": round(d, 3), "visible": visible,
                    "in_frame": bool(visible and 0 <= v.x <= 1 and 0 <= v.y <= 1 and v.z > 0),
                    "height_in_frame": height_in_frame(o, cam) if visible else 0.0,
                    "state": str(o.get("ct_state", "")), "pose": str(o.get("ct_pose", "")),
                    "holding": str(o.get("ct_holding", ""))}
        rig = o if o.type=="ARMATURE" else o.find_armature() or bpy.data.objects.get("RIG_"+eid)
        if rig and rig.type=="ARMATURE":
            from mathutils import Vector
            contact={}
            for b in rig.pose.bones:
                key=b.name.split(":")[-1]
                if key not in {side+part for side in ("Left","Right") for part in ("Hand","Foot","ToeBase","Heel")}: continue
                world=rig.matrix_world @ b.head
                uv=world_to_camera_view(scene,cam,world)
                sample={"world":list(world),"uv":[uv.x,1-uv.y],"ground":None}
                if not key.endswith("Hand"):
                    hits=[]
                    for surface in ground_objects:
                        obj=surface.evaluated_get(bpy.context.evaluated_depsgraph_get())
                        mat=obj.matrix_world
                        inv=mat.inverted_safe()
                        hit,pt,_,_=obj.ray_cast(inv@(world+Vector((0,0,.45))),inv.to_3x3()@Vector((0,0,-1)))
                        if hit and (mat@pt-world).length<1.5: hits.append(((mat@pt).z,obj.name,list(mat@pt)))
                    if hits:
                        _,name,pt=max(hits)
                        sample.update(ground=pt,surface=name)
                contact[key]=sample
            out[eid]["contact_samples"]=contact
    cm = [round(x, 5) for row in cam.matrix_world for x in row]
    return out, cm, round(cam.data.lens, 4)


def height_in_frame(o, cam):
    """Fraction of the frame height that the object's bounding box covers (can exceed 1 in a close-up)."""
    ys = [world_to_camera_view(scene, cam, o.matrix_world @ Vector(c)) for c in o.bound_box]
    if all(v.z <= 0 for v in ys):
        return 0.0
    return round(max(v.y for v in ys) - min(v.y for v in ys), 3)


def shot_size(h):
    for limit, name in ((0.0, ""), (0.2, "extreme long shot"), (0.45, "long shot"), (0.85, "full shot"),
                        (1.6, "medium shot"), (3.0, "medium close-up"), (6.0, "close-up")):
        if h <= limit:
            return name
    return "extreme close-up"


def camera_angle(cm):
    """Vertical angle and roll of the camera: eye level, high, low, overhead, worm's-eye; dutch when tilted."""
    M = Matrix([cm[i:i + 4] for i in range(0, 16, 4)]).to_3x3()
    fwd, right = -(M @ Vector((0, 0, 1))), M @ Vector((1, 0, 0))
    pitch = math.degrees(math.asin(max(-1.0, min(1.0, fwd.normalized().z))))
    roll = math.degrees(math.asin(max(-1.0, min(1.0, right.normalized().z))))
    name = ("overhead" if pitch < -60 else "high" if pitch < -10 else "eye level" if pitch <= 10
            else "low" if pitch <= 45 else "worm's-eye")
    return {"name": name + (" dutch" if abs(roll) > 5 else ""), "pitch": round(pitch, 1), "roll": round(roll, 1)}


def axis_sides(cm):
    """Side of every line of action (AXIS.<name>.A -> AXIS.<name>.B, two Empties) the camera stands on."""
    pos = Matrix([cm[i:i + 4] for i in range(0, 16, 4)]).translation
    out = {}
    for o in scene.objects:
        if o.name.startswith("AXIS.") and o.name.endswith(".A"):
            b = scene.objects.get(o.name[:-2] + ".B")
            if b:
                a, bb = o.matrix_world.translation, b.matrix_world.translation
                z = (bb - a).cross(pos - a).z
                out[o.name[5:-2]] = "left" if z > 0 else "right"
    return out


def camera_move(a, b, la, lb):
    A, B = Matrix([a[i:i + 4] for i in range(0, 16, 4)]), Matrix([b[i:i + 4] for i in range(0, 16, 4)])
    d = B.translation - A.translation
    rot = math.degrees(A.to_quaternion().rotation_difference(B.to_quaternion()).angle)
    fwd = -(A.to_3x3() @ Vector((0, 0, 1)))
    along = d.dot(fwd)
    side = (d - fwd * along).length
    parts = []
    if d.length > 0.02:
        parts.append(("push in" if along > 0 else "pull back") if abs(along) >= side else
                     ("crane" if abs(d.z) > Vector((d.x, d.y)).length else "truck"))
    if rot > 0.5:
        parts.append("pan/tilt")
    if abs(lb - la) > 0.05:
        parts.append("zoom in" if lb > la else "zoom out")
    return {"label": " + ".join(parts) or "static", "travel_m": round(d.length, 3), "rotation_deg": round(rot, 2),
            "lens_from_to": [la, lb]}


def depth_material(far):
    m = bpy.data.materials.new("CT_DEPTH_GUIDE")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    cam, mp = nt.nodes.new("ShaderNodeCameraData"), nt.nodes.new("ShaderNodeMapRange")
    em, out = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial")
    mp.inputs["From Min"].default_value, mp.inputs["From Max"].default_value = 0.0, far
    mp.inputs["To Min"].default_value, mp.inputs["To Max"].default_value = 1.0, 0.0
    nt.links.new(cam.outputs["View Z Depth"], mp.inputs["Value"])
    nt.links.new(mp.outputs["Result"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m


def movie(a, b, cam, name, depth_far=None, flat=False):
    """One guide video of frames a..b from this camera. Scene settings are restored afterwards."""
    r, vs, vl = scene.render, scene.view_settings, bpy.context.view_layer
    keep = (r.engine, r.filepath, r.image_settings.media_type, r.image_settings.file_format, r.ffmpeg.format,
            r.ffmpeg.codec, scene.frame_start, scene.frame_end, scene.camera, vs.view_transform, vl.material_override,
            r.film_transparent)
    sh = scene.display.shading
    look = ("light", "color_type", "show_shadows", "show_cavity", "show_object_outline")
    keep_look, keep_color = {k: getattr(sh, k) for k in look}, {}
    f = layout / "guides" / name
    f.parent.mkdir(parents=True, exist_ok=True)
    try:
        scene.camera, scene.frame_start, scene.frame_end = cam, a, b
        r.image_settings.media_type = "VIDEO"
        r.image_settings.file_format = "FFMPEG"
        r.ffmpeg.format, r.ffmpeg.codec = "MPEG4", "H264"
        r.filepath = str(f)
        if depth_far:
            r.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in {e.identifier for e in type(r).bl_rna.properties["engine"].enum_items} else "BLENDER_EEVEE_NEXT"
            vs.view_transform = "Standard"
            r.film_transparent = False
            vl.material_override = depth_material(depth_far)
        else:
            r.engine = "BLENDER_WORKBENCH"
        if flat:
            vs.view_transform = "Standard"
            sh.light, sh.color_type, sh.show_shadows, sh.show_cavity, sh.show_object_outline = "STUDIO", "OBJECT", False, True, False
            for o in bpy.data.objects:  # also the members of instanced collections
                if hasattr(o, "color"):
                    keep_color[o] = tuple(o.color)
                    o.color = (*(flat_color(o) or (0.33, 0.33, 0.33)), 1)
        bpy.ops.render.render(animation=True)
    finally:
        (r.engine, r.filepath, r.image_settings.media_type, r.image_settings.file_format, r.ffmpeg.format, r.ffmpeg.codec,
         scene.frame_start, scene.frame_end, scene.camera, vs.view_transform, vl.material_override, r.film_transparent) = keep
        for k, v in keep_look.items():
            setattr(sh, k, v)
        for o, c in keep_color.items():
            o.color = c
    return f


def use_gpu():
    """Cycles on the graphics card (OptiX, else CUDA). Returns the engine name used for the full 3D render."""
    r = scene.render
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for kind in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
            try:
                prefs.compute_device_type = kind
            except TypeError:
                continue
            prefs.get_devices()
            gpus = [d for d in prefs.devices if d.type == kind]
            if gpus:
                for d in prefs.devices:
                    d.use = d.type == kind
                r.engine = "CYCLES"
                scene.cycles.device = "GPU"
                return f"CYCLES-{kind}"
    except KeyError:
        pass
    eng = {e.identifier for e in type(r).bl_rna.properties["engine"].enum_items}
    r.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in eng else "BLENDER_EEVEE"
    return r.engine


def full3d_render(a, b, cam, shot):
    """Finished 3D reference of one shot: video plus five ordered stills, from the shot's own camera."""
    r = scene.render
    keep = (r.engine, r.filepath, r.image_settings.media_type, r.image_settings.file_format, r.ffmpeg.format,
            r.ffmpeg.codec, scene.frame_start, scene.frame_end, scene.camera, scene.frame_current)
    out = {"engine": "", "video": None, "stills": []}
    try:
        out["engine"] = use_gpu()
        scene.camera = cam
        d = layout / "ref3d"
        d.mkdir(parents=True, exist_ok=True)
        r.image_settings.media_type = "IMAGE"
        r.image_settings.file_format = "PNG"
        for k, t in enumerate((0.0, 0.25, 0.5, 0.75, 1.0), 1):
            fr = round(a + (b - a) * t)
            scene.frame_set(fr)
            f = d / f"{shot}_ref3d_{k:02d}.png"
            r.filepath = str(f)
            bpy.ops.render.render(write_still=True)
            out["stills"].append({"order": k, "frame": fr, "file": f.relative_to(root).as_posix(), "sha256": sha(f)})
        scene.frame_start, scene.frame_end = a, b
        r.image_settings.media_type = "VIDEO"
        r.image_settings.file_format = "FFMPEG"
        r.ffmpeg.format, r.ffmpeg.codec = "MPEG4", "H264"
        f = d / f"{shot}_ref3d.mp4"
        r.filepath = str(f)
        bpy.ops.render.render(animation=True)
        out["video"] = {"file": f.relative_to(root).as_posix(), "sha256": sha(f)}
    finally:
        (r.engine, r.filepath, r.image_settings.media_type, r.image_settings.file_format, r.ffmpeg.format,
         r.ffmpeg.codec, scene.frame_start, scene.frame_end, scene.camera, cur) = keep
        scene.frame_set(cur)
    return out


def still(frame, cam, name):
    scene.frame_set(frame)
    scene.camera = cam
    f = layout / "renders" / name
    f.parent.mkdir(parents=True, exist_ok=True)
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(f)
    bpy.ops.render.render(write_still=True)
    return f


shots = []
for i, m in enumerate(tl):
    cam = m.camera
    if cam is None or cam.type != "CAMERA":
        raise SystemExit(f"BLOCKED marker {m.name} is not bound to a camera")
    a, b = m.frame, (tl[i + 1].frame - 1 if i + 1 < len(tl) else scene.frame_end)
    if b <= a:
        raise SystemExit(f"BLOCKED shot {m.name} has no length ({a}..{b})")
    if "--contacts" in argv:
        layout.mkdir(parents=True,exist_ok=True)
        with (layout/(m.name+".contacts.jsonl")).open("w",encoding="utf8") as stream:
            for frame in range(a,b+1):
                entities_at_frame,_,_=snapshot(frame,cam)
                samples={k:v["contact_samples"] for k,v in entities_at_frame.items() if v["visible"] and "contact_samples" in v}
                stream.write(json.dumps({"frame":frame,"samples":samples})+"\n")
    es, ms, ls = snapshot(a, cam)
    ee, me, le = snapshot(b, cam)
    rec = {"shot": m.name, "camera": cam.name, "frame_start": a, "frame_end": b, "lens": [ls, le],
           "sensor_width": round(cam.data.sensor_width, 3), "matrix_start": ms, "matrix_end": me,
           "camera_moves": ms != me or ls != le, "camera_move": camera_move(ms, me, ls, le), "guides": {},
           "camera_angle": [camera_angle(ms), camera_angle(me)], "axis_side": [axis_sides(ms), axis_sides(me)],
           "entities": {e: {"start": es[e], "end": ee[e]} for e in es}, "renders": {}}
    for moment, fr in (("start", a), ("end", b)):
        f = still(fr, cam, f"{m.name}_{moment}.png") if render else layout / "renders" / f"{m.name}_{moment}.png"
        if f.is_file():
            rec["renders"][moment] = {"file": f.relative_to(root).as_posix(), "sha256": sha(f)}
    chars = [(v["start"]["height_in_frame"], e) for e, v in rec["entities"].items() if v["start"]["in_frame"]]
    lead = max(chars)[1] if chars else ""
    rec["subject"] = lead
    rec["shot_size"] = [shot_size(rec["entities"][lead][m_]["height_in_frame"]) if lead else "" for m_ in ("start", "end")]
    far = max((Vector(ms[3::4][:3]) - o.matrix_world.translation).length for o in scene.objects if o.type == "MESH") * 1.2 if guides else 0
    for kind in ("preview", "depth", "flat"):
        f = layout / "guides" / f"{m.name}_{kind}.mp4"
        if flat if kind == "flat" else guides:
            f = movie(a, b, cam, f.name, far if kind == "depth" else None, kind == "flat")
        if f.is_file():
            rec["guides"][kind] = {"file": f.relative_to(root).as_posix(), "sha256": sha(f)}
    if full3d:
        rec["ref3d"] = full3d_render(a, b, cam, m.name)
    else:
        old = layout / "ref3d" / f"{m.name}_ref3d.mp4"
        stills = sorted((layout / "ref3d").glob(f"{m.name}_ref3d_0?.png")) if (layout / "ref3d").is_dir() else []
        if old.is_file():
            rec["ref3d"] = {"engine": "earlier run", "video": {"file": old.relative_to(root).as_posix(), "sha256": sha(old)},
                            "stills": [{"order": int(p.stem[-2:]), "frame": None, "file": p.relative_to(root).as_posix(),
                                        "sha256": sha(p)} for p in stills]}
    shots.append(rec)

r = scene.render
data = {"schema": 1, "location": blend.stem, "blend": blend.relative_to(root).as_posix(), "blend_sha256": sha(blend),
        "blender": bpy.app.version_string, "fps": [r.fps, round(r.fps_base, 6)],
        "resolution": [r.resolution_x, r.resolution_y], "unit_system": scene.unit_settings.system,
        "scale_length": round(scene.unit_settings.scale_length, 6), "tolerance_m": tol,
        "marks": {k: [round(x, 3) for x in o.matrix_world.translation] for k, o in sorted(marks.items())},
        "shots": shots}
out = layout / (blend.stem + ".export.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print("EXPORTED", out, len(shots), "shots", "rendered" if render else "no render", "guides" if guides else "no guides", "flat" if flat else "no flat",
      "full 3D" if full3d else "no full 3D")
