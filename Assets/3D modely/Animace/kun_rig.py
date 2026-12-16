# Kostra, váhy a animace koní (Horse) – Blender 5.x
import bpy, bmesh, math
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.bvhtree import BVHTree

FPS = 30
X = Vector((1, 0, 0))

# jméno: (rodič, hlava, ocas)
BONES = {
    'Root': (None, (0, 0, 0), (0, -0.4, 0)),
    'Hips': ('Root', (0, 0.6, 1.26), (0, 0.15, 1.24)),
    'Spine': ('Hips', (0, 0.15, 1.24), (0, -0.3, 1.24)),
    'Chest': ('Spine', (0, -0.3, 1.24), (0, -0.6, 1.28)),
    'Neck1': ('Chest', (0, -0.5, 1.35), (0, -0.7, 1.75)),
    'Neck2': ('Neck1', (0, -0.7, 1.75), (0, -0.86, 2.08)),
    'Head': ('Neck2', (0, -0.86, 2.08), (0, -1.26, 2.06)),
    'Jaw': ('Head', (0, -1.22, 1.95), (0, -1.57, 1.9)),
    'Ear.L': ('Head', (0.14, -0.87, 2.37), (0.15, -0.86, 2.72)),
    'Ear.R': ('Head', (-0.14, -0.87, 2.37), (-0.15, -0.86, 2.72)),
    'Tail1': ('Hips', (0, 0.86, 1.42), (0, 1.0, 1.3)),
    'Tail2': ('Tail1', (0, 1.0, 1.3), (0, 1.12, 1.14)),
    'Tail3': ('Tail2', (0, 1.12, 1.14), (0, 1.24, 0.94)),
}
for side, sx in (('L', 1), ('R', -1)):
    x = 0.2 * sx
    BONES[f'FrontLeg_Upper.{side}'] = ('Chest', (x, -0.5, 1.12), (x, -0.53, 0.6))
    BONES[f'FrontLeg_Lower.{side}'] = (f'FrontLeg_Upper.{side}', (x, -0.53, 0.6), (x, -0.5, 0.2))
    BONES[f'FrontHoof.{side}'] = (f'FrontLeg_Lower.{side}', (x, -0.5, 0.2), (x, -0.5, 0.0))
    BONES[f'BackLeg_Upper.{side}'] = ('Hips', (x, 0.5, 1.12), (x, 0.47, 0.6))
    BONES[f'BackLeg_Lower.{side}'] = (f'BackLeg_Upper.{side}', (x, 0.47, 0.6), (x, 0.5, 0.2))
    BONES[f'BackHoof.{side}'] = (f'BackLeg_Lower.{side}', (x, 0.5, 0.2), (x, 0.5, 0.0))

LEGS = {  # klíč: (přední/zadní, strana, x, y)
    'FL.L': ('Front', 'L', 0.2, -0.5), 'FL.R': ('Front', 'R', -0.2, -0.5),
    'BL.L': ('Back', 'L', 0.2, 0.5), 'BL.R': ('Back', 'R', -0.2, 0.5),
}
def leg_bones(k):
    fb, s, _, _ = LEGS[k]
    return f'{fb}Leg_Upper.{s}', f'{fb}Leg_Lower.{s}', f'{fb}Hoof.{s}'
def ctrl_name(k):
    fb, s, _, _ = LEGS[k]
    return f'IK_{fb}Hoof.{s}'

def V(t): return Vector(t)

def ctx(obj=None, sel=None):
    """temp_override s oknem a 3D view (MCP běží bez kontextu)"""
    wm = bpy.context.window_manager
    win = wm.windows[0]
    area = next((a for a in win.screen.areas if a.type == 'VIEW_3D'), win.screen.areas[0])
    region = next((r for r in area.regions if r.type == 'WINDOW'), None)
    kw = dict(window=win, screen=win.screen, area=area, region=region,
              view_layer=bpy.context.view_layer, scene=bpy.context.scene)
    if obj is not None:
        kw.update(active_object=obj, object=obj)
    if sel is not None:
        kw.update(selected_objects=sel, selected_editable_objects=sel)
    return bpy.context.temp_override(**kw)

def mode(obj, m):
    with ctx(obj):
        bpy.ops.object.mode_set(mode=m)

# ---------------------------------------------------------------- kostra
def roll_z(d, wing=False):
    if wing:
        return Vector((0, 0, 1))
    z = X.cross(d)
    return z.normalized() if z.length > 1e-6 else Vector((0, 0, 1))

def build_rig(name='KunRig', ik=False, wings=None):
    """wings: dict {'Wing.L': (head, tail), 'Wing.R': (...)} nebo None"""
    scn = bpy.context.scene
    data = bpy.data.armatures.new(name)
    obj = bpy.data.objects.new(name, data)
    scn.collection.objects.link(obj)
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    mode(obj, 'EDIT')
    eb = data.edit_bones
    allb = dict(BONES)
    if wings:
        for n, (h, t) in wings.items():
            allb[n] = ('Chest', h, t)
    for n, (p, h, t) in allb.items():
        b = eb.new(n)
        b.head = V(h); b.tail = V(t)
        b.align_roll(roll_z((V(t) - V(h)).normalized(), wing=n.startswith('Wing')))
    for n, (p, h, t) in allb.items():
        if p:
            eb[n].parent = eb[p]
            eb[n].use_connect = (V(BONES[p][2]) - V(h)).length < 1e-5 if p in BONES else False
    if ik:
        for k in LEGS:
            up, lo, hoof = leg_bones(k)
            c = eb.new(ctrl_name(k))
            c.head = eb[hoof].head.copy(); c.tail = eb[hoof].tail.copy(); c.roll = eb[hoof].roll
            c.parent = eb['Root']; c.use_deform = False
    mode(obj, 'OBJECT')
    for pb in obj.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    if ik:
        for k in LEGS:
            up, lo, hoof = leg_bones(k)
            c = obj.pose.bones[lo].constraints.new('IK')
            c.target = obj; c.subtarget = ctrl_name(k); c.chain_count = 2
            c.use_stretch = False
            for n in (up, lo):
                pb = obj.pose.bones[n]
                pb.lock_ik_y = True; pb.lock_ik_z = (n == lo)
            cr = obj.pose.bones[hoof].constraints.new('COPY_ROTATION')
            cr.target = obj; cr.subtarget = ctrl_name(k)
    data.display_type = 'STICK'
    obj.show_in_front = True
    return obj

def remove_ik(obj):
    for pb in obj.pose.bones:
        for c in list(pb.constraints):
            pb.constraints.remove(c)
        pb.lock_ik_y = False; pb.lock_ik_z = False
    bpy.context.view_layer.objects.active = obj
    mode(obj, 'EDIT')
    for k in LEGS:
        b = obj.data.edit_bones.get(ctrl_name(k))
        if b: obj.data.edit_bones.remove(b)
    mode(obj, 'OBJECT')

# ---------------------------------------------------------------- váhy
def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (p - (a + ab * t)).length

def idw(p, names, power=6):
    ws = {}
    for n in names:
        d = seg_dist(p, V(BONES[n][1]), V(BONES[n][2]))
        ws[n] = 1.0 / max(d, 1e-4) ** power
    s = sum(ws.values())
    return {n: w / s for n, w in ws.items()}

HEAD_RING_Y = [-0.78, -1.04, -1.28, -1.5, -1.57]
HEAD_RING_Z = [2.2, 2.2, 2.06, 1.99, 1.98]
def head_zc(y):
    ys, zs = HEAD_RING_Y, HEAD_RING_Z
    if y >= ys[0]: return zs[0]
    for i in range(len(ys) - 1):
        if ys[i] >= y >= ys[i + 1]:
            k = (ys[i] - y) / (ys[i] - ys[i + 1])
            return zs[i] + (zs[i + 1] - zs[i]) * k
    return zs[-1]

def w_head(p):
    fy = max(0.0, min(1.0, (-1.18 - p.y) / 0.1))
    w = fy if p.z < head_zc(p.y) - 0.02 else 0.0
    if w <= 0: return {'Head': 1.0}
    if w >= 1: return {'Jaw': 1.0}
    return {'Head': 1 - w, 'Jaw': w}

TAIL_ROOT = Vector((0, 0.86, 1.42))
def w_tail(p):
    t = (p - TAIL_ROOT).length / 0.62
    def lerp2(a, b, k):
        k = max(0.0, min(1.0, k)); return {a: 1 - k, b: k}
    if t < 0.25: return {'Tail1': 1.0}
    if t < 0.4: return lerp2('Tail1', 'Tail2', (t - 0.25) / 0.15)
    if t < 0.6: return {'Tail2': 1.0}
    if t < 0.75: return lerp2('Tail2', 'Tail3', (t - 0.6) / 0.15)
    return {'Tail3': 1.0}

PART_TEMPLATES = [
    ('torso', 48, (0.0, 0.02, 1.25)), ('head', 40, (0.0, -1.19, 2.12)), ('neck', 24, (0.0, -0.64, 1.7)),
    ('leg FL.L', 32, (0.2, -0.5, 0.61)), ('leg FL.R', 32, (-0.2, -0.5, 0.61)),
    ('leg BL.L', 32, (0.2, 0.5, 0.63)), ('leg BL.R', 32, (-0.2, 0.5, 0.63)),
    ('hoof FL.L', 16, (0.2, -0.5, 0.095)), ('hoof FL.R', 16, (-0.2, -0.5, 0.095)),
    ('hoof BL.L', 16, (0.2, 0.5, 0.095)), ('hoof BL.R', 16, (-0.2, 0.5, 0.095)),
]
def part_fn(part):
    if part == 'torso': return lambda p: idw(p, ['Hips', 'Spine', 'Chest'])
    if part == 'neck': return lambda p: idw(p, ['Chest', 'Neck1', 'Neck2', 'Head'])
    if part == 'head': return w_head
    kind, k = part.split()
    up, lo, hoof = leg_bones(k)
    if kind == 'leg': return lambda p, up=up, lo=lo: idw(p, [up, lo])
    return lambda p, hoof=hoof: {hoof: 1.0}

def mesh_islands(me):
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table()
    seen = set(); isl = []
    for v in bm.verts:
        if v.index in seen: continue
        stack = [v]; comp = []; seen.add(v.index)
        while stack:
            x = stack.pop(); comp.append(x.index)
            for e in x.link_edges:
                y = e.other_vert(x)
                if y.index not in seen:
                    seen.add(y.index); stack.append(y)
        isl.append(sorted(comp))
    bm.free()
    return isl

def bbox_c(pts):
    mn = Vector([min(p[i] for p in pts) for i in range(3)])
    mx = Vector([max(p[i] for p in pts) for i in range(3)])
    return (mn + mx) / 2, mn, mx

def find_parts(obj):
    me = obj.data; mw = obj.matrix_world
    parts = {}
    for isl in mesh_islands(me):
        pts = [mw @ me.vertices[i].co for i in isl]
        c, mn, mx = bbox_c(pts)
        for name, n, tc in PART_TEMPLATES:
            if len(isl) == n and (c - V(tc)).length < 0.05 and name not in parts:
                parts[name] = isl
                break
    # BVH pro každý díl
    out = {}
    for name, isl in parts.items():
        s = set(isl)
        verts = [mw @ v.co for v in me.vertices]
        polys = [list(p.vertices) for p in me.polygons if p.vertices[0] in s]
        out[name] = (isl, BVHTree.FromPolygons(verts, polys))
    return out

EAR_C = {'Ear.L': Vector((0.135, -0.86, 2.535)), 'Ear.R': Vector((-0.135, -0.86, 2.535))}

def compute_weights(obj, parts, wings=False, overrides=None, log=None):
    """parts = find_parts(hlavní mesh). Vrací {vertex: {kost: váha}}"""
    me = obj.data; mw = obj.matrix_world
    W = {}
    part_vs = {}
    for name, (isl, bvh) in parts.items():
        for i in isl: part_vs[i] = name
    is_main = len(part_vs) > 0 and obj.get('_main', False)
    for isl in mesh_islands(me):
        pts = {i: mw @ me.vertices[i].co for i in isl}
        c, mn, mx = bbox_c(list(pts.values()))
        # hlavní díly
        pname = None
        if is_main:
            for name, (pisl, bvh) in parts.items():
                if pisl[0] == isl[0]:
                    pname = name; break
        if pname:
            f = part_fn(pname)
            for i, p in pts.items(): W[i] = f(p)
            continue
        tag = None; mode = None
        if overrides:
            for test, bone in overrides:
                if test(c, mn, mx, len(isl)):
                    tag = bone; mode = 'rigid'; break
        if tag is None:
            for en, ec in EAR_C.items():
                if len(isl) <= 12 and (c - ec).length < 0.06:
                    tag = en; mode = 'rigid'
            if tag is None and wings and abs(c.x) > 0.3 and c.z > 1.4:
                tag = 'Wing.L' if c.x > 0 else 'Wing.R'; mode = 'rigid'
            if tag is None and c.y > 0.85 and min(seg_dist(c, V(BONES[t][1]), V(BONES[t][2])) for t in ('Tail1', 'Tail2', 'Tail3')) < 0.35:
                mode = 'tail'
        if mode == 'rigid':
            for i in pts: W[i] = {tag: 1.0}
            if log is not None: log.append((len(isl), tuple(round(a, 2) for a in c), tag))
            continue
        if mode == 'tail':
            for i, p in pts.items(): W[i] = w_tail(p)
            if log is not None: log.append((len(isl), tuple(round(a, 2) for a in c), 'tail~'))
            continue
        # připojení k nejbližšímu dílu
        cands = list(parts.keys())
        if mx.z > 0.95:
            cands = [n for n in cands if not (n.startswith('leg') or n.startswith('hoof'))]
        best = None
        for n in cands:
            bvh = parts[n][1]
            d = min(bvh.find_nearest(p)[3] for p in pts.values())
            if best is None or d < best[1]: best = (n, d)
        n = best[0]
        # volně plovoucí kus (aura) → trup
        if best[1] > 0.15 and 'torso' in parts:
            n = 'torso'
        dn = min(parts['neck'][1].find_nearest(p)[3] for p in pts.values()) if 'neck' in parts else 9
        # šála/šátek kolem krku → Neck1
        if n in ('torso', 'neck') and (mx.x - mn.x) > 0.45 and mn.x < -0.1 and mx.x > 0.1 and 1.3 < c.z < 2.1 and -1.0 < c.y < -0.35 and dn < 0.12:
            for i in pts: W[i] = {'Neck1': 1.0}
            if log is not None: log.append((len(isl), tuple(round(a, 2) for a in c), 'scarf:Neck1'))
            continue
        # hříva: čepel u krku → váhy krku po vertexech (Neck1/Neck2)
        if n in ('torso', 'neck') and len(isl) >= 8 and c.z > 1.4 and (mx.x - mn.x) < 0.45:
            if dn < 0.12:
                f = part_fn('neck')
                for i, p in pts.items(): W[i] = f(p)
                if log is not None: log.append((len(isl), tuple(round(a, 2) for a in c), 'mane~'))
                continue
        bvh = parts[n][1]; f = part_fn(n)
        dmax = max(bvh.find_nearest(p)[3] for p in pts.values())
        if dmax < 0.04:
            for i, p in pts.items(): W[i] = f(p)
            if log is not None: log.append((len(isl), tuple(round(a, 2) for a in c), f'{n}~'))
        else:
            acc = {}
            for p in pts.values():
                for b, w in f(p).items(): acc[b] = acc.get(b, 0) + w
            b = max(acc, key=acc.get)
            for i in pts: W[i] = {b: 1.0}
            if log is not None: log.append((len(isl), tuple(round(a, 2) for a in c), f'{n}:{b}'))
    return W

def apply_weights(obj, arm, W, maxinf=4):
    obj.vertex_groups.clear()
    deform = [b.name for b in arm.data.bones if b.use_deform]
    vg = {n: obj.vertex_groups.new(name=n) for n in deform}
    for i, ws in W.items():
        top = sorted(ws.items(), key=lambda kv: -kv[1])[:min(3, maxinf)]
        top = [(b, w) for b, w in top if w > 0.005]
        s = sum(w for b, w in top)
        for b, w in top:
            vg[b].add([i], w / s, 'REPLACE')
    for m in list(obj.modifiers):
        if m.type == 'ARMATURE': obj.modifiers.remove(m)
    mod = obj.modifiers.new('Armature', 'ARMATURE')
    mod.object = arm
    obj.parent = arm
    obj.matrix_parent_inverse = arm.matrix_world.inverted()

def skin_horse(main, glows, arm, wings=False, overrides=None):
    main['_main'] = True
    parts = find_parts(main)
    log = []
    W = compute_weights(main, parts, wings, overrides, log)
    apply_weights(main, arm, W)
    for g in glows:
        g['_main'] = False
        Wg = compute_weights(g, parts, wings, overrides, log)
        apply_weights(g, arm, Wg)
    del main['_main']
    for g in glows:
        if '_main' in g: del g['_main']
    return parts, log

# ---------------------------------------------------------------- animace – pomocné
def ss(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def bump(t, a, b):
    if t <= a or t >= b: return 0.0
    return math.sin(math.pi * (t - a) / (b - a)) ** 2
def K(keys, f):
    """keys: [(frame, value)], plynulé (smoothstep) mezi klíči"""
    if f <= keys[0][0]: return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f0 <= f <= f1:
            return v0 + (v1 - v0) * ss((f - f0) / (f1 - f0))
    return keys[-1][1]
def S(t): return math.sin(2 * math.pi * t)
def C(t): return math.cos(2 * math.pi * t)

HOOF_H = 0.2
def hoof_comp(rx_deg):
    th = math.radians(rx_deg)
    return max(0.0, 0.135 * abs(math.sin(th)) + HOOF_H * math.cos(th) - HOOF_H)

def leg_cycle(t, td, beta, stride, lift, flip):
    """vrací (dy, dz, rx) kopyta – běžící pás (země jede do +Y)"""
    u = (t - td) % 1.0
    if u < beta:
        s = u / beta
        dy = stride * (s - 0.5); dz = 0.0; rx = 0.0
        if s > 0.8:
            k = (s - 0.8) / 0.2
            rx = 18 * k * k
    else:
        s = (u - beta) / (1 - beta)
        e = ss(s)
        dy = stride * (0.5 - e)
        dz = lift * math.sin(math.pi * min(1.0, s * 1.1)) if s < 1 / 1.1 else 0.0
        rx = 18 * (1 - ss(s * 4)) + flip * math.sin(math.pi * s) ** 1.2 * (1 if s < 1 else 0)
    dz += hoof_comp(rx)
    return dy, dz, rx

# Póza = {kost: {'loc': (dx,dy,dz) světový posun, 'rot': (rx,ry,rz) ve stupních}} + 'IK': {noha: (dy,dz,rx)}
IDLE_HIPS_DZ = -0.012
def pose_idle0():
    return {'Hips': {'loc': (0, 0, IDLE_HIPS_DZ)}}

def a_idle(f, N=120):
    P = {}
    br = 0.5 - 0.5 * C(2 * f / N)
    P['Hips'] = {'loc': (0, 0, IDLE_HIPS_DZ - 0.022 * br), 'rot': (0.6 * br, 0, 0)}
    P['Spine'] = {'rot': (-0.8 * br, 0, 0)}
    P['Chest'] = {'rot': (-0.6 * br, 0, 0)}
    def sw(f, a, b, amp, n=2.0):
        if f <= a or f >= b: return 0.0
        x = (f - a) / (b - a)
        return amp * math.sin(2 * math.pi * n * x) * math.sin(math.pi * x)
    P['Tail1'] = {'rot': (4 * bump(f, 25, 70), 0, sw(f, 25, 65, 24))}
    P['Tail2'] = {'rot': (0, 0, sw(f, 28, 68, 26))}
    P['Tail3'] = {'rot': (0, 0, sw(f, 31, 71, 30))}
    P['Ear.R'] = {'rot': (-38 * bump(f, 78, 85) - 30 * bump(f, 87, 94), 0, 0)}
    P['Ear.L'] = {'rot': (-6 * bump(f, 40, 60), 0, 0)}
    P['Neck1'] = {'rot': (7 * bump(f, 95, 117), 0, 3 * bump(f, 5, 45))}
    P['Neck2'] = {'rot': (3 * bump(f, 97, 117), 0, 2 * bump(f, 8, 45))}
    P['Head'] = {'rot': (9 * bump(f, 98, 115) - 3 * bump(f, 40, 70), 0, 4 * bump(f, 10, 45))}
    return P

def a_walk(f, N=30):
    t = f / N
    P = {}
    P['Hips'] = {'loc': (0, 0, -0.045 - 0.022 * (0.5 - 0.5 * C(2 * t))),
                 'rot': (1.5 * S(2 * t + 0.1), 2.5 * S(t), 2.0 * S(t))}
    P['Spine'] = {'rot': (0.8 * S(2 * t), 0, -1.5 * S(t))}
    P['Chest'] = {'rot': (1.0 * S(2 * t + 0.2), -1.5 * S(t), -1.0 * S(t))}
    P['Neck1'] = {'rot': (4 + 6 * S(2 * t + 0.15), 0, 1.5 * S(t + 0.1))}
    P['Neck2'] = {'rot': (2.5 * S(2 * t + 0.25), 0, 0)}
    P['Head'] = {'rot': (-3 + 5 * S(2 * t + 0.35), 0, 0)}
    P['Ear.L'] = {'rot': (-6 + 5 * S(t), 0, 0)}
    P['Ear.R'] = {'rot': (-6 + 5 * S(t + 0.5), 0, 0)}
    P['Tail1'] = {'rot': (12 + 3 * S(2 * t), 0, 10 * S(t))}
    P['Tail2'] = {'rot': (5, 0, 11 * S(t - 0.12))}
    P['Tail3'] = {'rot': (4, 0, 13 * S(t - 0.25))}
    td = {'BL.L': 0.0, 'FL.L': 0.25, 'BL.R': 0.5, 'FL.R': 0.75}
    P['IK'] = {}
    for k, d in td.items():
        front = k.startswith('F')
        P['IK'][k] = leg_cycle(t, d, 0.68, 0.46, 0.18 if front else 0.15, 70 if front else 45)
    return P

def a_gallop(f, N=18):
    t = f / N
    P = {}
    P['Hips'] = {'loc': (0, 0, -0.1 + 0.085 * C(t - 0.85)),
                 'rot': (-9 * S(t + 0.05), 0, 0)}
    P['Spine'] = {'rot': (6 * S(t - 0.1), 0, 0)}
    P['Chest'] = {'rot': (-6 * S(t - 0.25), 0, 0)}
    P['Neck1'] = {'rot': (10 + 11 * S(t + 0.1), 0, 0)}
    P['Neck2'] = {'rot': (5 * S(t), 0, 0)}
    P['Head'] = {'rot': (-8 - 8 * S(t + 0.15), 0, 0)}
    P['Ear.L'] = {'rot': (-32 + 6 * S(t), 0, 0)}
    P['Ear.R'] = {'rot': (-32 + 6 * S(t + 0.1), 0, 0)}
    P['Jaw'] = {'rot': (4 + 3 * S(t), 0, 0)}
    P['Tail1'] = {'rot': (48 + 8 * S(t), 0, 5 * S(t))}
    P['Tail2'] = {'rot': (14 + 12 * S(t - 0.15), 0, 6 * S(t - 0.15))}
    P['Tail3'] = {'rot': (10 + 16 * S(t - 0.3), 0, 8 * S(t - 0.3))}
    td = {'BL.L': 0.0, 'BL.R': 0.1, 'FL.L': 0.32, 'FL.R': 0.42}
    P['IK'] = {}
    for k, d in td.items():
        front = k.startswith('F')
        P['IK'][k] = leg_cycle(t, d, 0.32, 0.8, 0.36 if front else 0.3, 105 if front else 65)
    return P

def a_eat(f, N=90):
    L = K([(0, 0), (38, 0), (52, 1), (68, 1), (84, 0), (90, 0)], f)
    def mix(a, b): return a + (b - a) * L
    P = {}
    nib = 0.5 - 0.5 * C(f / 15) if L < 0.5 else 0.0
    P['Hips'] = {'loc': (0, 0, mix(-0.03, -0.015)), 'rot': (mix(4, 1.5), 0, 0)}
    P['Spine'] = {'rot': (mix(2, 0.5), 0, 0)}
    P['Chest'] = {'rot': (mix(2, 0), 0, 0)}
    P['Neck1'] = {'rot': (mix(84, 30), 0, mix(0, 4 * bump(f, 52, 68)))}
    P['Neck2'] = {'rot': (mix(25, 8), 0, 0)}
    P['Head'] = {'rot': (mix(-36 - 4 * nib * (1 - L), -12), 0, mix(0, 6 * bump(f, 54, 68)))}
    P['Jaw'] = {'rot': (10 * (0.5 - 0.5 * C(f / 10)), 0, 0)}
    P['Ear.L'] = {'rot': (-5 - 18 * bump(f, 56, 63), 0, 0)}
    P['Ear.R'] = {'rot': (-5 - 10 * bump(f, 20, 26), 0, 0)}
    def sw(f, a, b, amp):
        if f <= a or f >= b: return 0.0
        x = (f - a) / (b - a); return amp * math.sin(4 * math.pi * x) * math.sin(math.pi * x)
    P['Tail1'] = {'rot': (3, 0, sw(f, 8, 40, 18))}
    P['Tail2'] = {'rot': (0, 0, sw(f, 11, 43, 20))}
    P['Tail3'] = {'rot': (0, 0, sw(f, 14, 46, 22))}
    P['IK'] = {'FL.L': (-0.16, 0, 0), 'FL.R': (0.02, 0, 0), 'BL.L': (0, 0, 0), 'BL.R': (0.04, 0, 0)}
    return P

def a_happy(f, N=45):
    P = {}
    P['Hips'] = {'loc': (0, 0, K([(0, IDLE_HIPS_DZ), (5, -0.15), (10, 0.34), (15, -0.17), (19, -0.02),
                                  (26, -0.05), (31, -0.05), (35, -0.13), (39, 0.0), (45, IDLE_HIPS_DZ)], f)),
                 'rot': (K([(0, 0), (5, 3), (10, -6), (15, 4), (19, 0), (26, -38), (31, -36), (35, 5),
                            (39, -2), (45, 0)], f), 0, 0)}
    P['Spine'] = {'rot': (K([(0, 0), (5, 4), (10, -4), (15, 6), (19, 0), (35, 6), (39, 0), (45, 0)], f), 0, 0)}
    P['Chest'] = {'rot': (K([(0, 0), (5, 2), (10, -3), (15, 4), (19, 0), (26, -6), (31, -6), (35, 4), (39, 0), (45, 0)], f), 0, 0)}
    P['Neck1'] = {'rot': (K([(0, 0), (5, 10), (10, -15), (15, 10), (19, 0), (26, 22), (31, 22), (35, -5),
                             (38, 16), (41, -8), (43, 5), (45, 0)], f), 0, 0)}
    P['Neck2'] = {'rot': (K([(0, 0), (10, -6), (15, 4), (19, 0), (26, 6), (31, 6), (36, 0), (45, 0)], f), 0, 0)}
    P['Head'] = {'rot': (K([(0, 0), (10, -10), (15, 8), (19, 0), (26, 10), (31, 10), (36, 0),
                            (38, 12), (41, -6), (43, 3), (45, 0)], f), 0, 0)}
    P['Jaw'] = {'rot': (K([(0, 0), (22, 0), (25, 16), (31, 16), (34, 0), (45, 0)], f), 0, 0)}
    ear = K([(0, 0), (7, 16), (32, 16), (40, 0), (45, 0)], f)
    P['Ear.L'] = {'rot': (ear, 0, 0)}
    P['Ear.R'] = {'rot': (ear, 0, 0)}
    wag = 16 * math.sin(2 * math.pi * f / 8) * bump(f, 3, 43)
    P['Tail1'] = {'rot': (K([(0, 0), (8, 35), (31, 40), (40, 8), (45, 0)], f), 0, wag)}
    P['Tail2'] = {'rot': (K([(0, 0), (8, 10), (31, 12), (40, 0), (45, 0)], f), 0, wag * 0.8)}
    P['Tail3'] = {'rot': (0, 0, wag * 0.6)}
    paw = 0.07 * math.sin(2 * math.pi * (f - 22) / 5) * bump(f, 21, 33)
    fz = K([(0, 0), (6, 0), (10, 0.32), (14, 0), (19, 0), (25, 0.5), (31, 0.5), (34.5, 0.06), (35.5, 0), (45, 0)], f)
    fy = K([(0, 0), (19, 0), (25, -0.12), (31, -0.12), (35, 0), (45, 0)], f)
    frx = K([(0, 0), (6, 0), (10, 75), (14, 0), (19, 0), (24, 95), (32, 95), (35, 0), (45, 0)], f)
    bz = K([(0, 0), (6, 0), (10, 0.3), (14, 0), (45, 0)], f)
    brx = K([(0, 0), (6, 0), (10, 50), (14, 0), (45, 0)], f)
    P['IK'] = {}
    for k in LEGS:
        if k.startswith('F'):
            pz = paw if k == 'FL.L' else -paw
            rx = frx; P['IK'][k] = (fy, max(0.0, fz + pz) + hoof_comp(rx), rx)
        else:
            P['IK'][k] = (0.0, bz + hoof_comp(brx), brx)
    return P

def a_scared(f, N=30):
    P = {}
    P['Hips'] = {'loc': (0, K([(0, 0), (4, 0.18), (18, 0.18), (27, 0), (30, 0)], f),
                         K([(0, IDLE_HIPS_DZ), (3, -0.09), (8, -0.06), (18, -0.06), (26, 0.0), (30, IDLE_HIPS_DZ)], f)),
                 'rot': (K([(0, 0), (3, -10), (8, -6), (18, -6), (26, 0), (30, 0)], f), 0, 0)}
    P['Spine'] = {'rot': (K([(0, 0), (3, 4), (18, 3), (26, 0), (30, 0)], f), 0, 0)}
    trem = 1.8 * math.sin(2 * math.pi * f / 3) * bump(f, 4, 19)
    P['Neck1'] = {'rot': (K([(0, 0), (3, -25), (18, -22), (26, 0), (30, 0)], f), 0, trem)}
    P['Neck2'] = {'rot': (K([(0, 0), (3, -10), (18, -8), (26, 0), (30, 0)], f), 0, 0)}
    P['Head'] = {'rot': (K([(0, 0), (3, -12), (18, -10), (26, 0), (30, 0)], f) + trem, 0, 0)}
    P['Jaw'] = {'rot': (K([(0, 0), (2, 12), (6, 0), (30, 0)], f), 0, 0)}
    ear = K([(0, 0), (2, -62), (18, -55), (26, 0), (30, 0)], f)
    P['Ear.L'] = {'rot': (ear, 0, 0)}
    P['Ear.R'] = {'rot': (ear, 0, 0)}
    P['Tail1'] = {'rot': (K([(0, 0), (3, 32), (18, 26), (26, 0), (30, 0)], f), 0, 0)}
    P['Tail2'] = {'rot': (K([(0, 0), (4, 10), (18, 8), (26, 0), (30, 0)], f), 0, 0)}
    def step(f, a, b, c, d, dist, h):
        dy = K([(0, 0), (a, 0), (b, dist), (c, dist), (d, 0), (30, 0)], f)
        dz = h * (bump(f, a, b) ** 0.5 if a < f < b else 0) + h * (bump(f, c, d) ** 0.5 if c < f < d else 0)
        rx = 50 * (bump(f, a, b) + bump(f, c, d))
        return (dy, dz + hoof_comp(rx), rx)
    P['IK'] = {'FL.L': (0.0, 0.0, 0.0),
               'FL.R': step(f, 4, 9, 20, 25, 0.16, 0.12),
               'BL.L': step(f, 2, 7, 21, 26, 0.16, 0.1),
               'BL.R': (0.0, 0.0, 0.0)}
    return P

def a_lie(f, N=90):
    P = {}
    br = S(2 * f / N)
    P['Hips'] = {'loc': (0, 0, -0.79 + 0.012 * br), 'rot': (0, 2.5, 0)}
    P['Spine'] = {'rot': (1.5 * br, 0, 0)}
    P['Chest'] = {'rot': (-1.0 * br, 0, 0)}
    P['Neck1'] = {'rot': (22 + 2 * S(f / N), 0, 4)}
    P['Neck2'] = {'rot': (6, 0, 2)}
    P['Head'] = {'rot': (-12 + 2.5 * S(f / N + 0.2), 0, 3)}
    P['Ear.L'] = {'rot': (-12 - 26 * bump(f, 40, 47), 0, 0)}
    P['Ear.R'] = {'rot': (-12, 0, 0)}
    def sw(f, a, b, amp):
        if f <= a or f >= b: return 0.0
        x = (f - a) / (b - a); return amp * math.sin(2 * math.pi * x) * math.sin(math.pi * x)
    P['Tail1'] = {'rot': (55, 0, 6 + sw(f, 55, 75, 20))}
    P['Tail2'] = {'rot': (-10, 0, sw(f, 57, 77, 22))}
    P['Tail3'] = {'rot': (-15, 0, sw(f, 59, 79, 24))}
    # nohy pod sebou (absolutní cíle kopyt = posun od klidu)
    P['IK'] = {'FL.L': (-0.1, -0.05, 92), 'FL.R': (-0.1, -0.05, 92),
               'BL.L': (-0.07, -0.05, 92), 'BL.R': (-0.07, -0.05, 92)}
    return P

ACTIONS = [  # jméno, délka, funkce, smyčka
    ('Idle', 120, a_idle, True), ('Walk', 30, a_walk, True), ('Gallop', 18, a_gallop, True),
    ('Eat', 90, a_eat, True), ('Happy', 45, a_happy, False), ('Scared', 30, a_scared, False),
    ('Lie', 90, a_lie, True),
]

WING_FLAP = {
    'Idle': lambda f: 9 * math.sin(2 * math.pi * f / 60),
    'Walk': lambda f: 11 * math.sin(2 * math.pi * f / 15),
    'Gallop': lambda f: 38 * math.sin(2 * math.pi * f / 6),
    'Eat': lambda f: 6 * math.sin(2 * math.pi * f / 45),
    'Happy': lambda f: 38 * math.sin(2 * math.pi * f / 6) * min(1.0, f / 4.0, (45 - f) / 6.0),
    'Scared': lambda f: 32 * math.sin(2 * math.pi * f / 4) * bump(f, 0, 22),
    'Lie': lambda f: 4 * math.sin(2 * math.pi * f / 45),
}

# ---------------------------------------------------------------- klíčování a zapečení
def _world_to_local(bone, d):
    return bone.matrix_local.to_3x3().inverted() @ Vector(d)

def apply_pose(arm, P):
    pbs = arm.pose.bones
    for pb in pbs:
        pb.location = (0, 0, 0)
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.scale = (1, 1, 1)
    for n, v in P.items():
        if n == 'IK': continue
        pb = pbs.get(n)
        if pb is None: continue
        if 'loc' in v: pb.location = _world_to_local(pb.bone, v['loc'])
        if 'rot' in v:
            pb.rotation_quaternion = Euler([math.radians(a) for a in v['rot']], 'XYZ').to_quaternion()
    for k, (dy, dz, rx) in P.get('IK', {}).items():
        pb = pbs.get(ctrl_name(k))
        if pb is None: continue
        pb.location = _world_to_local(pb.bone, (0, dy, dz))
        pb.rotation_quaternion = Euler((math.radians(rx), 0, 0), 'XYZ').to_quaternion()

def ensure_anim(arm):
    if arm.animation_data is None: arm.animation_data_create()

def author_and_bake(arm, name, N, fn, extra=None):
    """Nakreslí póry přes IK a zapeče je na deformační kosti do akce `name` (jen loc+rot)."""
    scn = bpy.context.scene
    ensure_anim(arm)
    arm.animation_data.action = None
    deform = [pb for pb in arm.pose.bones if pb.bone.use_deform]
    samples = []
    for f in range(N + 1):
        apply_pose(arm, fn(f))
        bpy.context.view_layer.update()
        row = []
        for pb in deform:
            m = arm.convert_space(pose_bone=pb, matrix=pb.matrix, from_space='POSE', to_space='LOCAL')
            row.append((m.to_translation(), m.to_quaternion()))
        samples.append(row)
    old = bpy.data.actions.get(name)
    if old: bpy.data.actions.remove(old)
    act = bpy.data.actions.new(name)
    act.use_fake_user = True
    arm.animation_data.action = act
    # které kosti mají posun
    moving = set()
    for j, pb in enumerate(deform):
        if max(s[j][0].length for s in samples) > 1e-4: moving.add(j)
    prevq = {}
    for f, row in enumerate(samples):
        for j, pb in enumerate(deform):
            loc, q = row[j]
            if j in prevq and prevq[j].dot(q) < 0: q = -q
            prevq[j] = q
            pb.location = loc if j in moving else Vector((0, 0, 0))
            pb.rotation_quaternion = q
            if j in moving: pb.keyframe_insert('location', frame=f, group=pb.name)
            pb.keyframe_insert('rotation_quaternion', frame=f, group=pb.name)
    if extra:
        extra(arm, act, N)
    act.use_frame_range = True
    act.frame_range = (0, N)
    act.use_cyclic = False
    return act

def add_wings(arm, act, N, fn):
    for n in ('Wing.L', 'Wing.R'):
        pb = arm.pose.bones.get(n)
        if pb is None: continue
        for f in range(N + 1):
            pb.rotation_quaternion = Euler((math.radians(fn(f)), 0, 0), 'XYZ').to_quaternion()
            pb.keyframe_insert('rotation_quaternion', frame=f, group=n)

# ---------------------------------------------------------------- export
def select_only(objs):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]

def export_fbx(path, objs, anim=False, frames=None):
    select_only(objs)
    scn = bpy.context.scene
    if frames:
        scn.frame_start, scn.frame_end = frames
    with ctx(objs[0], objs):
      bpy.ops.export_scene.fbx(
        filepath=path, use_selection=True, object_types={'ARMATURE', 'MESH'},
        apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', bake_space_transform=False,
        axis_forward='-Z', axis_up='Y', global_scale=1.0,
        mesh_smooth_type='FACE', use_triangles=True, colors_type='SRGB', prioritize_active_color=True,
        use_mesh_modifiers=False, add_leaf_bones=False, use_armature_deform_only=True,
        primary_bone_axis='Y', secondary_bone_axis='X', armature_nodetype='NULL',
        bake_anim=anim, bake_anim_use_all_bones=True, bake_anim_use_nla_strips=False,
        bake_anim_use_all_actions=False, bake_anim_force_startend_keying=True,
        bake_anim_step=1.0, bake_anim_simplify_factor=0.0,
        path_mode='COPY', embed_textures=False)


# ---------------------------------------------------------------- náhledy
def setup_preview(focus=(0, 0, 1.3), ortho=4.6, res=(960, 720), side=True, cam_loc=None):
    scn = bpy.context.scene
    scn.render.engine = 'BLENDER_WORKBENCH'
    scn.view_settings.view_transform = 'Standard'
    sh = scn.display.shading
    sh.light = 'STUDIO'; sh.color_type = 'VERTEX'
    sh.show_shadows = True; sh.shadow_intensity = 0.35
    sh.show_cavity = False; sh.show_object_outline = True
    if scn.world is None:
        scn.world = bpy.data.worlds.new('NahledWorld')
    scn.world.color = (0.62, 0.78, 0.92)
    scn.render.resolution_x, scn.render.resolution_y = res
    scn.render.resolution_percentage = 100
    scn.render.film_transparent = False
    # země
    g = bpy.data.objects.get('_Zem')
    if g is None:
        me = bpy.data.meshes.new('_Zem')
        s = 30
        me.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)])
        col = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER')
        for d in col.data: d.color = (0.45, 0.62, 0.32, 1)
        g = bpy.data.objects.new('_Zem', me)
        scn.collection.objects.link(g)
    cam = bpy.data.objects.get('_Kamera')
    if cam is None:
        cd = bpy.data.cameras.new('_Kamera')
        cam = bpy.data.objects.new('_Kamera', cd)
        scn.collection.objects.link(cam)
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = ortho
    fx, fy, fz = focus
    if cam_loc is None:
        cam.location = (fx + 12, fy, fz)
    else:
        cam.location = cam_loc
    d = Vector(focus) - cam.location
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.clip_end = 200
    scn.camera = cam
    for o in scn.objects:
        if o.type in ('CAMERA', 'LIGHT') and not o.name.startswith('_'):
            o.hide_render = True
    return cam

def render_video(path, f0, f1):
    scn = bpy.context.scene
    st = scn.render.image_settings
    try:
        st.media_type = 'VIDEO'
    except Exception:
        pass
    st.file_format = 'FFMPEG'
    scn.render.ffmpeg.format = 'MPEG4'
    scn.render.ffmpeg.codec = 'H264'
    scn.render.ffmpeg.constant_rate_factor = 'HIGH'
    scn.render.ffmpeg.audio_codec = 'NONE'
    scn.render.filepath = path
    scn.frame_start, scn.frame_end = f0, f1
    with ctx():
        bpy.ops.render.render(animation=True)

def render_still(path, frame):
    scn = bpy.context.scene
    st = scn.render.image_settings
    try:
        st.media_type = 'IMAGE'
    except Exception:
        pass
    st.file_format = 'PNG'
    scn.frame_set(frame)
    scn.render.filepath = path
    with ctx():
        bpy.ops.render.render(write_still=True)

def make_cyclic(act):
    for fc in iter_fcurves(act):
        if not any(m.type == 'CYCLES' for m in fc.modifiers):
            fc.modifiers.new('CYCLES')

def iter_fcurves(act):
    try:
        return list(act.fcurves)
    except Exception:
        pass
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                out.extend(cb.fcurves)
    return out

# ---------------------------------------------------------------- dávka koní
WINGS_22 = {'Wing.L': ((0.3, -0.2, 1.5), (0.72, 0.05, 1.85)),
            'Wing.R': ((-0.3, -0.2, 1.5), (-0.72, 0.05, 1.85))}
BASE = r"C:/Users/filip/Downloads/RV4-setup/RV4/projects/horse/Assets/3D modely"

def rig_horse_file(stem, overrides=None, save=True):
    """stem např. '02-cerny' → Kone-rig/kun-02-cerny-rig.blend + export-rig/kun-02-cerny-rig.fbx"""
    bpy.ops.wm.open_mainfile(filepath=f"{BASE}/Kone/{stem}.blend")
    scn = bpy.context.scene
    scn.render.fps = FPS; scn.render.fps_base = 1.0
    meshes = [o for o in scn.objects if o.type == 'MESH']
    glows = [o for o in meshes if o.name.endswith('_Glow')]
    main = [o for o in meshes if not o.name.endswith('_Glow')][0]
    wings = WINGS_22 if stem.startswith('22') else None
    arm = build_rig('KunRig', ik=False, wings=wings)
    parts, log = skin_horse(main, glows, arm, wings=bool(wings), overrides=overrides)
    missing = [n for n, _, _ in PART_TEMPLATES if n not in parts]
    scn.frame_start, scn.frame_end = 0, 0
    if save:
        bpy.ops.wm.save_as_mainfile(filepath=f"{BASE}/Kone-rig/kun-{stem}-rig.blend", copy=True)
        export_fbx(f"{BASE}/export-rig/kun-{stem}-rig.fbx", [arm, main] + glows, anim=False, frames=(0, 0))
    return arm, main, glows, log, missing

OVERRIDES = {
    '07-plavy': [(lambda c, mn, mx, n: n in (8, 12) and c.z > 1.4 and -0.6 < c.y < -0.2, 'Neck1')],
    '10-piskovy': [(lambda c, mn, mx, n: n in (9, 16) and abs(c.x) < 0.05 and -1.05 < c.y < -0.55 and 1.2 < c.z < 1.65, 'Neck1')],
    '16-snehovy': [(lambda c, mn, mx, n: (n == 16 and abs(c.x) < 0.05 and abs(c.y + 0.63) < 0.05 and abs(c.z - 1.61) < 0.05)
                    or (n in (8, 12) and abs(c.x - 0.24) < 0.03 and abs(c.y + 0.85) < 0.03 and 1.15 < c.z < 1.42), 'Neck1')],
}
