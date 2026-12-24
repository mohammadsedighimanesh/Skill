# B018 guide v10 from v9 (v9 is only read). Changes: nobody is switched off for shot 2; the two travelers keep walking through the cut
# (their walk is continued by repeating their last full step cycle); their trackers are baked again for frames 1-288; beats get timeline markers.
import bpy, os, sys, math, numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SAVE = os.environ.get('V10_SAVE') == '1'; BOY = os.environ.get('V10_BOY', 'show'); SHIFT = int(os.environ.get('V10_SHIFT', '0')); END = 288
O = 'G:/Movie/E001_tools_lab_1540/v35_guide_v10/'; out = O + 'B018_guide_v10.blend'
s = bpy.context.scene; ob = bpy.data.objects
def bags(act): return [cb for l in act.layers for st in l.strips for cb in st.channelbags]
def fcs(act): return [fc for cb in bags(act) for fc in cb.fcurves]
HIDE = {'hide_render', 'hide_viewport'}
def show(o):
    ad = o.animation_data
    if ad and ad.action:
        for cb in bags(ad.action):
            for fc in [f for f in cb.fcurves if f.data_path in HIDE]: cb.fcurves.remove(fc)
        if not fcs(ad.action): o.animation_data_clear()
    o.hide_render = False; o.hide_viewport = False
TR = ('Carrier', 'Woman'); H = {}
s.frame_set(216); g = bpy.context.evaluated_depsgraph_get()
for w in TR:
    e = ob['A_' + w].evaluated_get(g); H[w] = (e.matrix_world @ e.pose.bones['Hips'].head).z - ob['T_' + w].matrix_world.translation.z
for w in TR:                                                    # continue the walk past frame 216
    F = [fc for fc in fcs(ob['A_' + w].animation_data.action) if len(fc.keyframe_points) == 216]; V = np.empty((len(F), 216))
    for i, fc in enumerate(F):
        co = np.empty(432); fc.keyframe_points.foreach_get('co', co); assert co[0] == 1 and co[-2] == 216; V[i] = co[1::2]
    loc = np.array([fc.data_path.endswith('location') for fc in F]); rot = np.array(['rotation' in fc.data_path for fc in F])
    err = {P: float(((V[rot, 215] - V[rot, 215 - P]) ** 2).sum()) for P in range(18, 40)}; P = min(err, key=err.get); d = V[:, 215] - V[:, 215 - P]
    ramp = rot & (np.abs(d) < .3); need = END + SHIFT; n = need - 216; ext = np.empty((len(F), n))
    for j in range(n):
        f = 217 + j; k = (f - 217) // P + 1; src = f - k * P
        ext[:, j] = V[:, src - 1]; ext[loc, j] += k * d[loc]; ext[ramp, j] += d[ramp] * (1 - (src - (216 - P)) / P)
    for i, fc in enumerate(F):
        fc.keyframe_points.add(n); co = np.empty(2 * (216 + n)); fc.keyframe_points.foreach_get('co', co)
        co[432::2] = np.arange(217, need + 1); co[433::2] = ext[i]; co[0::2] -= SHIFT; fc.keyframe_points.foreach_set('co', co)
        for kp in fc.keyframe_points[216:]: kp.interpolation = 'LINEAR'
        fc.update()
    print('Q', w, 'step cycle frames', P, 'mismatch', round(err[P], 4), 'second best', sorted(err.values())[1].__round__(4), 'channels', len(F), 'ramped', int(ramp.sum()), 'of', int(rot.sum()))
for w in ('Siamak', 'Elder') + TR:                              # nobody is switched off
    for o in ob['A_' + w].children:
        if o.animation_data and o.animation_data.action and {fc.data_path for fc in fcs(o.animation_data.action)} & HIDE: show(o)
if BOY == 'show':
    for n in ('Boy body', 'Boy hair', 'Boy pouch', 'Sack'): show(ob[n])
D = {}; M = {}
for f in range(1, END + 1):
    s.frame_set(f); g = bpy.context.evaluated_depsgraph_get()
    for w in TR:
        a = ob['A_' + w]; e = a.evaluated_get(g)
        for n, o in (('Hips', 'T_' + w), ('Head', 'T_head_' + w)):
            p = e.pose.bones[n]; v = e.matrix_world.to_3x3() @ p.matrix.to_3x3() @ a.data.bones[n].matrix_local.to_3x3().inverted() @ Vector((0, -1, 0)); D[o, f] = ((e.matrix_world @ p.head).copy(), v.copy())
    e = ob['A_Siamak'].evaluated_get(g); k = ob['A_King2'].evaluated_get(g); hk = k.pose.bones['Head']
    M[f] = dict(sh=(e.matrix_world @ e.pose.bones['Head'].head).z, sx=ob['T_Siamak'].evaluated_get(g).matrix_world.translation.copy(), sack=ob['Sack'].evaluated_get(g).matrix_world.translation.copy(),
                cam=ob['GuideCam'].evaluated_get(g).matrix_world.translation.copy(), kz=((k.matrix_world.to_3x3() @ hk.matrix.to_3x3()) @ Vector((0, 1, 0))).normalized().copy())
for w in TR:
    for n, o in (('Hips', 'T_' + w), ('Head', 'T_head_' + w)):
        b = ob[o]; b.animation_data_clear(); b.rotation_mode = 'QUATERNION'
        for f in range(1, END + 1):
            q, v = D[o, f]; b.location = (q.x, q.y, q.z - H[w] if n == 'Hips' else q.z); b.rotation_quaternion = v.to_track_quat('X', 'Z'); b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_quaternion', frame=f)
def first(cond, a=1, b=216): return next((f for f in range(a, b + 1) if cond(f)), None)
sp = lambda key, f, n=6: (M[min(f + n, 216)][key] - M[f][key]).length * 24 / max(1, min(f + n, 216) - f)
zmax = max(M[f]['sack'].z for f in range(1, 217)); zmin = min(M[f]['sack'].z for f in range(1, 217)); stand = float(np.median([M[f]['sh'] for f in range(20, 80)]))
B = {'siamak_stops': first(lambda f: all(sp('sx', x) < .15 for x in range(f, min(f + 12, 210)))),
     'camera_rests': first(lambda f: all(sp('cam', x) < .05 for x in range(f, min(f + 12, 210)))),
     'sack_off_shoulder': first(lambda f: M[f]['sack'].z < zmax - .05 and all(M[x]['sack'].z <= M[x - 1]['sack'].z + 1e-4 for x in range(f, f + 6)), 60),
     'sack_down': first(lambda f: M[f]['sack'].z <= zmin + .01, 60)}
low = min(range(B['sack_down'] or 100, 217), key=lambda f: M[f]['sh']); B['siamak_up'] = first(lambda f: M[f]['sh'] >= stand - .04, low)
pit = {f: math.degrees(math.asin(max(-1, min(1, M[f]['kz'].z)))) for f in range(217, END + 1)}; lo = min(pit, key=pit.get)
print('Q king head pitch deg in shot 2: start', round(pit[217], 1), 'lowest', round(pit[lo], 1), 'at frame', lo, 'end', round(pit[END], 1))
if pit[217] - pit[lo] > 3 and pit[END] - pit[lo] > 1.5: B['king_nod'] = lo
for k, f in B.items():
    print('Q beat', k, f, None if f is None else round((f - 1) / 24, 2))
    if f: s.timeline_markers.new(k, frame=f)
print('Q sack z max/min', round(zmax, 2), round(zmin, 2), 'siamak head standing', round(stand, 2), 'lowest', round(M[low]['sh'], 2), 'at', low)
for f in (1, 60, 110, 135, 160, 185, 200, 216, 217, 250, 288):
    s.frame_set(f); c = s.camera
    print('Q screen', f, c.name, ' '.join('%s(%.2f,%.2f,%.1f)' % (n[7:10], *w2c(s, c, ob[n].matrix_world.translation)) for n in ('T_head_Carrier', 'T_head_Woman', 'T_head_King', 'T_head_Boy', 'T_head_Siamak')))
r = s.render
if SAVE:
    assert not os.path.exists(out); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); print('Q SAVED', out)
    r.filepath = O + 'frames/f_'; s.frame_start = 1; s.frame_end = END; bpy.ops.render.render(animation=True); print('Q RENDERED')
else:
    for f in (1, 60, 110, 135, 160, 185, 216, 217, 250):
        s.frame_set(f); r.filepath = O + 'check/S%d_F%03d' % (SHIFT, f); bpy.ops.render.render(write_still=True)
    print('Q STILLS')
