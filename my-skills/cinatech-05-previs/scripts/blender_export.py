"""Export the director's layout of ONE location from Blender. Run inside Blender, never by hand-typing numbers.

  blender -b EPISODE/05_previs/layout/LOC01.blend --python-exit-code 1 -P blender_export.py -- EPISODE [--render] [--tolerance 0.3]

Conventions inside the .blend (one file per location, metres, real scale):
  * one timeline marker per shot, named with the shot ID (SC01-SH003) and bound to that shot's camera
    (Marker > Bind Camera to Markers). A shot runs from its marker to the frame before the next marker.
  * every character and every movable prop carries the custom property  ct_entity = its asset ID.
    Optional animated custom properties ct_state, ct_pose, ct_holding describe costume state, pose, held object.
  * every standing or resting place is an Empty named MARK.<name> (MARK.bench, MARK.table_left ...).
  * a prop in someone's hand is parented to that character (or has an active Child Of constraint): its mark
    becomes held:<asset ID>. A thing that is not in the scene at that moment has render visibility off: offscreen.
Writes EPISODE/05_previs/layout/<blend name>.export.json and, with --render, one still for the first and the
last frame of every shot from that shot's own camera. It never saves or changes the .blend.
"""
import bpy, sys, json, hashlib, re, os
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view

SHOT = re.compile(r"^SC\d{2}-SH\d{3}$")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if not argv:
    raise SystemExit("usage: blender -b FILE.blend -P blender_export.py -- EPISODE [--render] [--tolerance 0.3]")
root = Path(argv[0]).resolve()
render = "--render" in argv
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
                    "state": str(o.get("ct_state", "")), "pose": str(o.get("ct_pose", "")),
                    "holding": str(o.get("ct_holding", ""))}
    cm = [round(x, 5) for row in cam.matrix_world for x in row]
    return out, cm, round(cam.data.lens, 4)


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
    es, ms, ls = snapshot(a, cam)
    ee, me, le = snapshot(b, cam)
    rec = {"shot": m.name, "camera": cam.name, "frame_start": a, "frame_end": b, "lens": [ls, le],
           "sensor_width": round(cam.data.sensor_width, 3), "matrix_start": ms, "matrix_end": me,
           "camera_moves": ms != me or ls != le,
           "entities": {e: {"start": es[e], "end": ee[e]} for e in es}, "renders": {}}
    for moment, fr in (("start", a), ("end", b)):
        f = still(fr, cam, f"{m.name}_{moment}.png") if render else layout / "renders" / f"{m.name}_{moment}.png"
        if f.is_file():
            rec["renders"][moment] = {"file": f.relative_to(root).as_posix(), "sha256": sha(f)}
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
print("EXPORTED", out, len(shots), "shots", "rendered" if render else "no render")
