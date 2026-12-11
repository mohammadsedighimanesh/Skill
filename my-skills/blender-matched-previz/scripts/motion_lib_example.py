# LOC01 motion previz library (S07 S08 S13 S14), round 2 "matched + animated".
# Each shot is built in its own bpy scene, CAMERA-RELATIVE: camera at (0,0,camz) looking +Y with a pitch.
# Characters, rocks, seat stone and the far ridge lines are placed in SCREEN SPACE from the approved start frame
# (u = 0 left .. 1 right, v = 0 top .. 1 bottom), so frame 1 lines up with 01_قاب_آغاز.png by construction.
# Colours/heights follow loc01_lib (copied here as loc01_lib_motion.py for reference; not imported at runtime).
import bpy, bmesh, math
from mathutils import Vector, Matrix, Euler

FPS = 24
SW, SH_ = 36.0, 36.0 * 9 / 16
COLORS = {'K': (0.55, 0.25, 0.10), 'S': (0.95, 0.75, 0.15), 'B': (0.20, 0.75, 0.95), 'OM': (0.92, 0.92, 0.88),
          'MW': (0.70, 0.20, 0.55), 'YW': (0.95, 0.45, 0.65), 'P': (0.45, 0.45, 0.50), 'SOR': (0.97, 0.93, 0.80),
          'MS': (0.45, 0.60, 0.25), 'BM': (0.25, 0.25, 0.30), 'P2': (0.55, 0.50, 0.58), 'P3': (0.38, 0.42, 0.45)}
HEIGHTS = {'K': 1.82, 'S': 1.84, 'B': 1.30, 'OM': 1.70, 'MW': 1.65, 'YW': 1.66, 'P': 1.72, 'SOR': 1.68, 'MS': 1.76, 'BM': 1.86}
ENV = {'sky': (0.40, 0.60, 0.95), 'ground': (0.62, 0.52, 0.38), 'rock': (0.80, 0.78, 0.72), 'far': (0.45, 0.52, 0.66),
       'mid': (0.66, 0.56, 0.42), 'bush': (0.22, 0.34, 0.14), 'red': (1.0, 0.0, 0.0), 'seat': (0.88, 0.85, 0.78)}
TOD = {'morning': ((0.40, 0.60, 0.95), 4.0, (55, 0, -60)), 'dawn': ((0.45, 0.50, 0.62), 2.0, (70, 0, -90)),
       'sunset': ((0.85, 0.55, 0.35), 3.5, (78, 0, 100)), 'overcast': ((0.62, 0.64, 0.68), 2.0, (35, 0, 20))}

class Shot:
    def __init__(self, name, dur, lens=35, pitch=0.0, camz=1.6, tod='morning', roll=0.0, hz=None):
        if hz is not None: pitch = math.degrees(math.atan((hz - 0.5) * SH_ / lens))
        self.ground_set = False
        self.name, self.dur, self.lens = name, dur, lens
        sc = bpy.data.scenes.new(name); self.sc = sc
        sc.frame_start, sc.frame_end = 1, int(round(dur * FPS))
        sc.render.fps = FPS
        sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1280, 720, 100
        sc.render.engine = 'BLENDER_EEVEE'
        sc.view_settings.view_transform = 'Standard'
        sc.eevee.taa_render_samples = 8
        sc.render.image_settings.file_format = 'PNG'
        self.mats = {}
        sky, en, rot = TOD[tod]
        w = bpy.data.worlds.new(name + '_W'); sc.world = w; w.use_nodes = True
        bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (*sky, 1); bg.inputs['Strength'].default_value = 0.45
        ld = bpy.data.lights.new(name + '_sun', 'SUN'); ld.energy = en * 0.55
        so = bpy.data.objects.new(name + '_sun', ld); so.rotation_euler = [math.radians(a) for a in rot]; sc.collection.objects.link(so)
        cd = bpy.data.cameras.new(name + '_cam'); cd.lens = lens; cd.sensor_width = SW; cd.sensor_fit = 'HORIZONTAL'
        cd.clip_start = 0.02; cd.clip_end = 5000
        cam = bpy.data.objects.new('CAM_' + name, cd); sc.collection.objects.link(cam); sc.camera = cam
        cam.location = (0, 0, camz)
        cam.rotation_euler = (math.radians(90 + pitch), math.radians(roll), 0)
        self.cam, self.camz, self.pitch = cam, camz, pitch
        self.base_cam = cam.matrix_basis.copy()
        self.actors = []
        # ground plane
        self.mesh_obj('ground', 'cube', (0, 150, -0.05), (400, 400, 0.1), ENV['ground'])

    # ---------- helpers ----------
    def mat(self, rgb):
        k = tuple(round(c, 3) for c in rgb)
        if k not in self.mats:
            m = bpy.data.materials.new('m_%s_%d' % (self.name, len(self.mats))); m.use_nodes = True
            b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = 0.85
            m.diffuse_color = (*rgb, 1); self.mats[k] = m
        return self.mats[k]

    def mesh_obj(self, name, kind, loc, scale, rgb, rot=(0, 0, 0), parent=None):
        me = bpy.data.meshes.new(name); bm = bmesh.new()
        if kind == 'cube': bmesh.ops.create_cube(bm, size=1.0)
        elif kind == 'cyl': bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=1, radius2=1, depth=1)
        elif kind == 'cone': bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=1, radius2=0, depth=1)
        elif kind == 'sphere': bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=1)
        elif kind == 'ico': bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
        bm.to_mesh(me); bm.free(); me.materials.append(self.mat(rgb))
        o = bpy.data.objects.new(self.name + '_' + name, me); self.sc.collection.objects.link(o)
        o.location, o.scale, o.rotation_euler = loc, scale, rot
        if parent: o.parent = parent
        return o

    def empty(self, name, loc=(0, 0, 0), parent=None):
        o = bpy.data.objects.new(self.name + '_' + name, None); self.sc.collection.objects.link(o)
        o.location = loc; o.empty_display_size = 0.1
        if parent: o.parent = parent
        return o

    def cam_matrix(self):
        return self.base_cam

    def ray(self, u, v, depth):
        """world point at screen (u,v) whose distance along the camera axis is depth"""
        x = (u - 0.5) * SW / self.lens * depth
        y = (0.5 - v) * SH_ / self.lens * depth
        return self.base_cam @ Vector((x, y, -depth))

    def cam_axes(self):
        m = self.base_cam.to_3x3()
        return m @ Vector((1, 0, 0)), m @ Vector((0, 0, -1)), Vector((0, 0, 1))

    # ---------- environment ----------
    def ridge(self, pts, depth, rgb, bottom=1.6, name='ridge'):
        """silhouette strip: pts = [(u,v),...] left->right; filled down to v=bottom, at camera depth"""
        me = bpy.data.meshes.new(name); bm = bmesh.new()
        top = [bm.verts.new(self.ray(u, v, depth)) for (u, v) in pts]
        bot = [bm.verts.new(self.ray(u, bottom, depth)) for (u, v) in pts]
        for i in range(len(pts) - 1):
            bm.faces.new((bot[i], bot[i + 1], top[i + 1], top[i]))
        bm.to_mesh(me); bm.free(); me.materials.append(self.mat(rgb))
        o = bpy.data.objects.new(self.name + '_' + name + str(depth), me); self.sc.collection.objects.link(o)
        return o

    def blob(self, kind, u, v, wf, hf, depth, rgb, name='rock'):
        """ellipsoid/box centred at screen (u,v), wf/hf = fraction of frame width/height, at depth"""
        c = self.ray(u, v, depth)
        w = wf * SW / self.lens * depth; h = hf * SH_ / self.lens * depth
        return self.mesh_obj(name, kind, c, (w / 2, max(w, h) / 2 * 0.8, h / 2), rgb)

    def sky_only(self):
        self.sc.objects.get(self.name + '_ground').hide_render = True

    # ---------- characters ----------
    def person(self, who, pose='stand', u=0.5, vt=0.2, vb=None, vc=None, face=0, H=None, rgb=None, seat=None, keys=None, ground_pad=True):
        """vt = head-top v, vb = lowest-point v (feet/knees/seat contact) OR vc = chin v (close-ups).
        face: screen-relative heading, 0 = toward camera, 90 = screen right, 180 = away, 270 = screen left."""
        H = H or HEIGHTS.get(who, 1.75); rgb = rgb or COLORS.get(who, COLORS['P'])
        head_rgb = tuple(min(1, c * 1.15 + 0.05) for c in rgb)
        n = who + str(len(self.actors))
        root = self.empty(n + '_root')
        hip = self.empty(n + '_hip', (0, 0, 0.49 * H), root)
        tor = self.mesh_obj(n + '_torso', 'cyl', (0, 0, 0.17 * H), (0.105 * H, 0.07 * H, 0.34 * H), rgb, parent=hip)
        neck = self.empty(n + '_neck', (0, 0, 0.38 * H), hip)
        self.mesh_obj(n + '_head', 'sphere', (0, 0, 0.065 * H), (0.055 * H, 0.06 * H, 0.068 * H), head_rgb, parent=neck)
        self.mesh_obj(n + '_nose', 'cone', (0, 0.07 * H, 0.06 * H), (0.018 * H, 0.018 * H, 0.06 * H), ENV['red'], rot=(-math.pi / 2, 0, 0), parent=neck)
        legs, arms = {}, {}
        for side, sx in (('R', 1), ('L', -1)):
            th = self.empty(n + '_thigh' + side, (sx * 0.055 * H, 0, 0), hip)
            self.mesh_obj(n + '_thighm' + side, 'cyl', (0, 0, -0.1225 * H), (0.045 * H, 0.045 * H, 0.245 * H), rgb, parent=th)
            kn = self.empty(n + '_knee' + side, (0, 0, -0.245 * H), th)
            self.mesh_obj(n + '_shin' + side, 'cyl', (0, 0, -0.1225 * H), (0.035 * H, 0.035 * H, 0.245 * H), rgb, parent=kn)
            legs[side] = (th, kn)
            sh = self.empty(n + '_shoulder' + side, (sx * 0.135 * H, 0, 0.32 * H), hip)
            self.mesh_obj(n + '_arm' + side, 'cyl', (0, 0, -0.2 * H), (0.03 * H, 0.03 * H, 0.4 * H), rgb, parent=sh)
            self.mesh_obj(n + '_hand' + side, 'sphere', (0, 0, -0.41 * H), (0.03 * H, 0.03 * H, 0.04 * H), head_rgb, parent=sh)
            arms[side] = sh
        A = dict(who=who, root=root, hip=hip, neck=neck, legs=legs, arms=arms, H=H, face=face)
        self.set_pose(A, pose)
        root.rotation_euler = (0, 0, math.radians(180 + face))
        # bounds of the posed rig in root space
        zs = self._zbounds(root)
        if vb is not None:
            d = (self.lens / SH_) * (zs[1] - zs[0]) / (vb - vt)
            p = self.ray(u, vb, d)
            root.location = p - Vector((0, 0, zs[0]))
        else:  # head top / chin -> head size 0.136H
            d = (self.lens / SH_) * (0.136 * H) / (vc - vt)
            p = self.ray(u, vt, d)
            root.location = p - Vector((0, 0, zs[1]))
        A['depth'] = d; A['p0'] = root.location.copy()
        if vb is not None:
            z0 = root.location.z + zs[0]
            g = self.sc.objects[self.name + '_ground']
            if not self.ground_set:
                g.location.z = z0 - 0.05; self.ground_set = True
            elif ground_pad and abs(z0 - (g.location.z + 0.05)) > 0.1:
                self.mesh_obj(n + '_pad', 'cyl', (root.location.x, root.location.y, z0 - 0.03), (0.55, 0.55, 0.06), ENV['ground'])
        self.actors.append(A)
        if keys: self.animate(A, keys)
        return A

    def _zbounds(self, root):
        lo, hi = 1e9, -1e9
        def wm(o):
            m = o.matrix_basis.copy()
            while o.parent is not None and o.parent != root:
                o = o.parent; m = o.matrix_basis @ m
            return m
        rot = Matrix.Rotation(root.rotation_euler.z, 4, 'Z')
        for o in self.sc.collection.objects:
            if o.type == 'MESH' and self._is_child(o, root):
                m = rot @ wm(o)
                for vv in o.data.vertices:
                    z = (m @ vv.co).z; lo = min(lo, z); hi = max(hi, z)
        return lo, hi

    def _is_child(self, o, root):
        while o.parent is not None:
            if o.parent == root: return True
            o = o.parent
        return False

    POSES = {  # hipz/H, thigh fwd deg, knee deg, lean deg
        'stand': (0.49, 0, 0, 0), 'sit': (0.25, 90, -90, 0), 'sitground': (0.06, 85, -150, 8), 'kneel': (0.27, 0, -90, 5),
        'kneelsit': (0.17, 20, -150, 15), 'crouch': (0.18, 115, -140, 25), 'lie': (0.07, 90, 0, -55), 'bow': (0.49, 0, 0, 25),
        'sitslump': (0.25, 90, -90, 25), 'sitgroundslump': (0.06, 85, -150, 30),
    }
    def set_pose(self, A, pose, f=None):
        hz, th, kn, lean = self.POSES[pose]; H = A['H']
        A['hip'].location = (0, 0, hz * H); A['hip'].rotation_euler = (-math.radians(lean), 0, 0)
        for side in ('R', 'L'):
            t, k = A['legs'][side]
            t.rotation_euler = (math.radians(th), 0, 0); k.rotation_euler = (math.radians(kn), 0, 0)
            if f is not None:
                t.keyframe_insert('rotation_euler', frame=f); k.keyframe_insert('rotation_euler', frame=f)
        if f is not None:
            A['hip'].keyframe_insert('location', frame=f); A['hip'].keyframe_insert('rotation_euler', frame=f)

    def animate(self, A, keys):
        """keys: list of (t_sec, dict). dict keys: pose, face, head (screen heading), nod, armR/armL (fwd deg),
        armRs/armLs (side deg), move (dx right, dy away, dz up) metres from the start, bob (True during a walk segment)."""
        H = A['H']; root = A['root']
        for t, d in keys:
            f = 1 + int(round(t * FPS))
            if 'pose' in d: self.set_pose(A, d['pose'], f)
            if 'face' in d:
                root.rotation_euler = (0, 0, math.radians(180 + d['face'])); root.keyframe_insert('rotation_euler', frame=f)
                A['cur_face'] = d['face']
            if 'head' in d or 'nod' in d:
                cf = A.get('cur_face', A['face'])
                A['cur_head'] = d.get('head', A.get('cur_head', cf)); A['cur_nod'] = d.get('nod', A.get('cur_nod', 0))
                A['neck'].rotation_euler = (math.radians(-A['cur_nod']), 0, math.radians(A['cur_head'] - cf))
                A['neck'].keyframe_insert('rotation_euler', frame=f)
            for side in ('R', 'L'):
                if 'arm' + side in d or 'arm' + side + 's' in d:
                    s = A['arms'][side]
                    s.rotation_euler = (math.radians(d.get('arm' + side, 0)), math.radians((1 if side == 'R' else -1) * d.get('arm' + side + 's', 0)), 0)
                    s.keyframe_insert('rotation_euler', frame=f)
            if 'move' in d:
                rx, fw, up = self.cam_axes(); fw = Vector((fw.x, fw.y, 0)).normalized()
                dx, dy, dz = d['move']
                root.location = A['p0'] + rx * dx + fw * dy + Vector((0, 0, dz))
                root.keyframe_insert('location', frame=f)
        # walking bob: between consecutive move keys flagged bob, add small vertical bob keys
        mk = [(t, d) for t, d in keys if 'move' in d]
        for (t0, d0), (t1, d1) in zip(mk, mk[1:]):
            if d1.get('bob'):
                n = int((t1 - t0) / 0.25)
                rx, fw, up = self.cam_axes(); fw = Vector((fw.x, fw.y, 0)).normalized()
                for i in range(1, n):
                    a = i / n; t = t0 + (t1 - t0) * a
                    m = [d0['move'][j] + (d1['move'][j] - d0['move'][j]) * a for j in range(3)]
                    root.location = A['p0'] + rx * m[0] + fw * m[1] + Vector((0, 0, m[2] + (0.03 if i % 2 else 0.0)))
                    root.keyframe_insert('location', frame=1 + int(round(t * FPS)))

    # ---------- props ----------
    def hand(self, u, v, wf, depth, rgb, yaw=0, pitch=0, keys=None, name='hand'):
        """flat hand (palm + 4 fingers + thumb) centred at screen (u,v), palm width = wf of frame width"""
        c = self.ray(u, v, depth); w = wf * SW / self.lens * depth
        root = self.empty(name, c); root.rotation_euler = (math.radians(pitch), 0, math.radians(yaw))
        self.mesh_obj(name + '_palm', 'cube', (0, 0, 0), (w, w * 1.0, w * 0.28), rgb, parent=root)
        fingers = []
        for i in range(4):
            fe = self.empty(name + '_f%d' % i, (-w * 0.375 + i * w * 0.25, w * 0.5, 0), root)
            self.mesh_obj(name + '_fm%d' % i, 'cube', (0, w * 0.4, 0), (w * 0.2, w * 0.8, w * 0.2), rgb, parent=fe)
            fingers.append(fe)
        te = self.empty(name + '_thumb', (w * 0.55, 0, 0), root)
        self.mesh_obj(name + '_tm', 'cube', (w * 0.25, w * 0.2, 0), (w * 0.5, w * 0.2, w * 0.2), rgb, rot=(0, 0, 0.6), parent=te)
        fingers.append(te)
        if keys:
            for t, d in keys:
                f = 1 + int(round(t * FPS))
                if 'grip' in d:
                    for fe in fingers:
                        fe.rotation_euler = (math.radians(-100 * d['grip']), 0, 0); fe.keyframe_insert('rotation_euler', frame=f)
                if 'move' in d:
                    root.location = c + Vector(d['move']) * w; root.keyframe_insert('location', frame=f)
        return root

    def quad(self, kind, u, vt, vb, face, depth=None, rgb=(0.95, 0.55, 0.05), keys=None, name='quad'):
        """leopard / ibex / bird as boxes; vt/vb = top/bottom v; face as for person"""
        sizes = {'leopard': (1.6, 0.75), 'ibex': (1.3, 1.25), 'bird': (0.35, 0.3)}
        L, Ht = sizes[kind]
        root = self.empty(name + '_root')
        hb = Ht * 0.55
        self.mesh_obj(name + '_body', 'cube', (0, 0, hb), (0.35 * Ht if kind != 'bird' else 0.18, L * 0.75, Ht * 0.4), rgb, parent=root)
        self.mesh_obj(name + '_head', 'sphere', (0, L * 0.45, Ht * 0.85), (0.09 * L, 0.12 * L, 0.09 * L), rgb, parent=root)
        self.mesh_obj(name + '_nose', 'cone', (0, L * 0.58, Ht * 0.85), (0.03 * L, 0.03 * L, 0.08 * L), ENV['red'], rot=(-math.pi / 2, 0, 0), parent=root)
        if kind != 'bird':
            for k, (lx, ly) in enumerate(((0.1, 0.3), (-0.1, 0.3), (0.1, -0.3), (-0.1, -0.3))):
                self.mesh_obj(name + '_leg%d' % k, 'cube', (lx * L, ly * L, hb * 0.5), (0.07, 0.07, hb), rgb, parent=root)
        root.rotation_euler = (0, 0, math.radians(180 + face))
        d = depth or (self.lens / SH_) * Ht / (vb - vt)
        root.location = self.ray(u, vb, d)
        p0 = root.location.copy()
        if keys:
            rx, fw, up = self.cam_axes(); fw = Vector((fw.x, fw.y, 0)).normalized()
            for t, dd in keys:
                f = 1 + int(round(t * FPS))
                if 'move' in dd:
                    dx, dy, dz = dd['move']; root.location = p0 + rx * dx + fw * dy + Vector((0, 0, dz)); root.keyframe_insert('location', frame=f)
                if 'face' in dd:
                    root.rotation_euler = (0, 0, math.radians(180 + dd['face'])); root.keyframe_insert('rotation_euler', frame=f)
                if 'down' in dd:  # lie down: squash
                    root.scale = (1, 1, 1 - 0.5 * dd['down']); root.keyframe_insert('scale', frame=f)
        return root

    def cam_keys(self, keys):
        """camera moves: (t, (dx right, dy forward, dz up)) metres"""
        rx, fw, up = self.cam_axes()
        for t, (dx, dy, dz) in keys:
            self.cam.location = Vector((0, 0, self.camz)) + rx * dx + fw * dy + Vector((0, 0, dz))
            self.cam.keyframe_insert('location', frame=1 + int(round(t * FPS)))

    def light_keys(self, keys):
        sun = self.sc.objects[self.name + '_sun']
        for t, en in keys:
            sun.data.energy = en * 0.55; sun.data.keyframe_insert('energy', frame=1 + int(round(t * FPS)))
