# The fold-out map of the seven tours: cut and glued coloured paper, a road of masking tape, the covers and the rosettes.
#   python bake/tourmap.py [out=public/img] [scale=1]      makes tour_map.webp, tour_road.webp, tour_cover.webp, tour_rose.webp
# One panel is P wide and H high; src/tours.js holds the same stops (as parts of a panel), so photos lie on the road.
import bpy, sys, math, random, os
from mathutils import Matrix, Vector
OUT = sys.argv[1] if len(sys.argv) > 1 else 'public/img'; K = float(sys.argv[2]) if len(sys.argv) > 2 else 1; ONLY = os.environ.get('ONLY', 'map,road,cover,rose').split(',')
P, H, N = 4.4, 10.0, 7; STOPS = [(.36, .80), (.64, .615), (.36, .43), (.64, .245)]   # from the top of a panel; every second panel is driven upwards
R = random.Random(7); sc = bpy.context.scene

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); global sc; sc = bpy.context.scene; MATS.clear()
MATS = {}
def rgb(h): return [((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (1, 3, 5)] + [1]
def paper(col, kind='sugar'):
    k = (col, kind)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(col + kind); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']; b.inputs['Roughness'].default_value = .93 if kind != 'tape' else .62; b.inputs['Specular IOR Level'].default_value = .18 if kind != 'tape' else .4
    t = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = {'sugar': 26, 'kraft': 14, 'tape': 40}[kind]; a.inputs['Detail'].default_value = 9; a.inputs['Roughness'].default_value = .72; l.new(t.outputs['Object'], a.inputs['Vector'])
    big = n.new('ShaderNodeTexNoise'); big.inputs['Scale'].default_value = 1.1; big.inputs['Detail'].default_value = 3; l.new(t.outputs['Object'], big.inputs['Vector'])
    f = n.new('ShaderNodeMapping'); f.inputs['Scale'].default_value = {'sugar': (30, 95, 40), 'kraft': (9, 130, 40), 'tape': (3, 60, 3)}[kind]; l.new(t.outputs['Object'], f.inputs['Vector']); fi = n.new('ShaderNodeTexNoise'); fi.inputs['Scale'].default_value = 1; fi.inputs['Detail'].default_value = 5; l.new(f.outputs['Vector'], fi.inputs['Vector'])
    mx = n.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = .55; l.new(a.outputs['Fac'], mx.inputs[0]); l.new(fi.outputs['Fac'], mx.inputs[2]); ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .5; l.new(big.outputs['Fac'], ad.inputs[0]); l.new(mx.outputs['Value'], ad.inputs[2])
    r = n.new('ShaderNodeValToRGB'); c = rgb(col); d = {'sugar': .13, 'kraft': .24, 'tape': .10}[kind]; r.color_ramp.elements[0].position = .72; r.color_ramp.elements[1].position = 1.0; r.color_ramp.elements[0].color = [x * (1 - d) for x in c[:3]] + [1]; r.color_ramp.elements[1].color = [min(1, x * (1 + d)) for x in c[:3]] + [1]; l.new(ad.outputs['Value'], r.inputs['Fac']); l.new(r.outputs['Color'], b.inputs['Base Color'])
    bu = n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = {'sugar': .34, 'kraft': .3, 'tape': .5}[kind]; bu.inputs['Distance'].default_value = .02; l.new(mx.outputs['Value'], bu.inputs['Height']); l.new(bu.outputs['Normal'], b.inputs['Normal'])
    MATS[k] = m; return m
def glow(col, s=1.6):
    k = (col, 'glow%g' % s)
    if k in MATS: return MATS[k]
    m = paper(col).copy(); m.name = col + 'g'; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = rgb(col); b.inputs['Emission Strength'].default_value = s * .22; MATS[k] = m; return m

cur = None; lev = 0
def lift(d): global lev; lev += d
def cut(pts, col, z=None, kind='sugar', jit=.012, hole=None, tilt=.25, glowing=0, grp=None, thick=.012):
    """One piece of paper, cut out by hand: points in the panel's own coordinates."""
    global lev
    if z is None: lev += .022; z = lev
    c = bpy.data.curves.new('cut', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = thick; c.bevel_depth = .003; c.bevel_resolution = 0
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    for q in [pts] + (hole or []):
        s = c.splines.new('POLY'); s.points.add(len(q) - 1); s.use_cyclic_u = True
        for i, p in enumerate(q): s.points[i].co = (p[0] - cx + R.uniform(-jit, jit), p[1] - cy + R.uniform(-jit, jit), 0, 1)
    o = bpy.data.objects.new('cut', c); o.data.materials.append(glow(col, glowing) if glowing else paper(col, kind)); sc.collection.objects.link(o); o.location = (cx, cy, z)
    w = max(p[0] for p in pts) - min(p[0] for p in pts); h = max(p[1] for p in pts) - min(p[1] for p in pts); t = math.radians(tilt) * min(1, 1.2 / max(w, h)); o.rotation_euler = (R.uniform(-t, t), R.uniform(-t, t), 0); o.parent = grp or cur; return o
def box(x, y, w, h, col, a=0, **k):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return cut([(x + u * c - v * s, y + u * s + v * c) for u, v in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))], col, **k)
def ring(x, y, r, n=15, ry=None, a0=0, a1=360, j=.02):
    e = 0 if a1 - a0 == 360 else 1; return [(x + r * (1 + R.uniform(-j, j)) * math.cos(math.radians(a0 + (a1 - a0) * i / (n - e))), y + (ry or r) * (1 + R.uniform(-j, j)) * math.sin(math.radians(a0 + (a1 - a0) * i / (n - e)))) for i in range(n)]
def disc(x, y, r, col, n=15, **k): return cut(ring(x, y, r, n, k.pop('ry', None)), col, **k)
def cloud(x, y, w, col, **k):
    q = []
    for i, (dx, r) in enumerate(((-.36, .17), (-.12, .25), (.14, .22), (.37, .15))): q += [(x + (dx + r * math.cos(t)) * w, y + (r * math.sin(t)) * w * 1.35) for t in [math.pi * (1 - (j + .6) / 6) for j in range(6)]]
    q += [(x + w * .5, y - w * .03), (x - w * .5, y - w * .03)]; return cut(q, col, **k)
def hill(y0, amp, col, ph=0, base=0, f=1.0, **k): return cut([(-.0, base)] + [(P * i / 22, y0 + amp * math.sin(ph + f * math.pi * 2 * i / 22)) for i in range(23)] + [(P, base)], col, tilt=0, **k)
def star(x, y, r, col, n=5, r2=.42, a=90, **k): return cut([(x + (r if i % 2 == 0 else r * r2) * math.cos(math.radians(a + 180 * i / n)), y + (r if i % 2 == 0 else r * r2) * math.sin(math.radians(a + 180 * i / n))) for i in range(2 * n)], col, **k)
def window(x, y, w, h, lit='#ffd36b', frame='#f1e2c0', on=2.2):
    box(x, y, w + .16, h + .16, frame); box(x, y, w, h, lit, glowing=on); box(x, y, .055, h + .02, frame); box(x, y + h * .06, w + .02, .055, frame); box(x, y - h / 2 - .1, w + .3, .1, frame)
def panel(i, base):
    global cur, lev
    e = bpy.data.objects.new('p%d' % i, None); sc.collection.objects.link(e); a = math.radians(2.1) * (1 if i % 2 == 0 else -1); ez = 0 if i % 2 == 0 else P * math.sin(math.radians(2.1)); e.location = (i * P * math.cos(a), 0, ez); e.rotation_euler = (0, -a, 0); cur = e; lev = .02
    cut([(0, -.0), (P, .0), (P, H), (0, H)], base, z=0, jit=.006, tilt=0, thick=.02)

def art():
    # 1. The house, seen as if the front were open
    panel(0, '#1f3350'); star(.42, 9.35, .13, '#f6dc8a', glowing=1); star(4.05, 8.75, .1, '#f6dc8a', glowing=1); star(3.72, 9.62, .08, '#f6dc8a', glowing=1)
    cloud(3.75, 9.05, 1.0, '#dfe3df'); box(.78, 8.6, .52, 1.5, '#8d3527'); box(.78, 9.36, .68, .16, '#6f281e')
    cut([(.26, -.0), (4.16, -.0), (4.16, 8.0), (.26, 8.0)], '#bf6a45', tilt=0)
    for r in range(4):   # shingles
        y = 7.72 + r * .46; hw = 2.2 - r * .5; n = max(2, round(hw * 2 / .46)); w = hw * 2 / n; q = [(2.2 - hw, y + .62)]
        for k in range(n): q += [(2.2 - hw + w * (k + (1 - math.cos(t)) / 2), y - .17 * math.sin(t)) for t in [math.pi * j / 6 for j in range(7)]]
        cut(q + [(2.2 + hw, y + .62)] if r < 3 else q + [(2.2 + .42, y + .74), (2.2 - .42, y + .74)], ['#a5352a', '#b53d2e', '#a5352a', '#b53d2e'][r])
    for y in (5.98, 4.12, 2.28): box(2.21, y, 3.94, .11, '#8f4a30')
    window(3.62, 6.95, .62, .8); window(.8, 5.1, .62, .8, lit='#ffe39a'); window(3.62, 3.2, .62, .8, lit='#ffc05a')
    box(3.62, 6.3, .74, .16, '#6d7f45'); [disc(3.62 + d, 6.42, .09, c, n=9) for d, c in ((-.24, '#e2503f'), (0, '#f3e6cb'), (.22, '#e8a92c'))]
    box(.86, .78, .92, 1.56, '#f1e2c0'); box(.86, .74, .74, 1.42, '#2c7a74'); window(.86, 1.12, .3, .3, lit='#ffd36b'); disc(1.1, .62, .055, '#e8a92c', n=9)
    hill(.2, .05, '#5d7a45', ph=1); [cut([(x - .06, .2), (x + .07, .2), (x + R.uniform(-.09, .09), .2 + R.uniform(.16, .3))], '#7c9a55') for x in (.15, 1.55, 1.75, 2.2, 3.1, 3.3, 4.15)]
    # 2. Around the house: the garden at the bottom, the street at the top
    panel(1, '#17324a'); disc(3.55, 9.1, .52, '#f7eecb', n=20, glowing=1.2); disc(3.76, 9.2, .43, '#17324a', n=18)
    [star(x, y, r, '#f6dc8a', glowing=1) for x, y, r in ((.5, 9.5, .1), (1.6, 9.2, .07), (2.55, 9.65, .08), (4.1, 8.1, .07))]
    for x, w, h, c, rf in ((.55, .95, 1.0, '#7c5470', '#47324f'), (1.55, .9, 1.35, '#4f7a86', '#2b4a58'), (2.62, 1.0, 1.05, '#a86a4a', '#6d3a2e'), (3.75, 1.05, 1.2, '#8a8f5a', '#4d5534')):
        box(x, 7.0 + h / 2, w, h + .4, c); cut([(x - w * .64, 7.0 + h), (x + w * .64, 7.0 + h), (x, 7.0 + h + .72)], rf); box(x + .02, 7.0 + h * .62, .26, .3, '#ffd36b', glowing=2); box(x - .26, 7.0 + h * .2, .2, .26, '#ffd36b', glowing=1.4)
    box(P / 2, 6.68, P - .0, .74, '#46505c', tilt=0); [box(.4 + k * .74, 6.68, .4, .07, '#e9dcb8') for k in range(6)]
    disc(.62, 5.75, .62, '#ffe8a0', n=20, glowing=.7); box(.62, 5.0, .09, 1.7, '#22303a'); cut([(.4, 5.82), (.84, 5.82), (.74, 6.12), (.5, 6.12)], '#22303a'); disc(.62, 5.76, .15, '#fff3c4', n=12, glowing=3)
    hill(5.0, .16, '#2f6a4d', ph=.4); hill(3.6, .2, '#3d7f52', ph=2.4)
    box(3.72, 4.15, 1.16, .92, '#a5714a'); cut([(3.02, 4.55), (4.4, 4.55), (4.22, 5.0), (3.2, 5.0)], '#6d3a2e'); box(3.72, 4.0, .86, .6, '#e9dcb8'); [box(3.72, 3.8 + k * .15, .84, .035, '#a5714a') for k in range(4)]
    [cut([(x - .1, 2.72), (x + .1, 2.72), (x + .1, 3.42), (x, 3.58), (x - .1, 3.42)], '#f1e8d2') for x in [.16 + k * .255 for k in range(17)]]; box(P / 2, 3.22, P, .08, '#ddd0b2', tilt=0); box(P / 2, 2.9, P, .08, '#ddd0b2', tilt=0)
    hill(2.62, .12, '#5b9455', ph=1.2); hill(1.2, .16, '#74a75c', ph=3.6)
    box(.62, 2.3, .22, 1.5, '#6b4a32'); [disc(.62 + dx, 3.2 + dy, r, c, n=13) for dx, dy, r, c in ((-.3, 0, .42, '#2f6a45'), (.32, .1, .42, '#36774c'), (0, .42, .48, '#418a55'), (.05, .02, .34, '#4f9a5c'))]; [disc(.62 + dx, 3.2 + dy, .07, '#d8483a', n=8) for dx, dy in ((-.3, .1), (.2, .45), (.32, -.05), (-.02, .15))]
    for x, y, c in ((3.75, 1.15, '#e2503f'), (4.1, .8, '#f5c04a'), (3.45, .62, '#f3e6cb'), (.35, .75, '#e58aa0'), (.75, .42, '#f5c04a')):
        box(x, y - .28, .05, .5, '#2f6a45'); [disc(x + .12 * math.cos(t), y + .12 * math.sin(t), .085, c, n=8) for t in [k * math.pi * .4 for k in range(5)]]; disc(x, y, .07, '#8a5a2c', n=8)
    # 3. A night out in town
    panel(2, '#2a1f4a'); [star(x, y, r, '#f6dc8a', glowing=1) for x, y, r in ((.35, 9.55, .09), (1.3, 9.3, .06), (3.3, 9.6, .07), (4.05, 9.2, .1), (2.3, 8.9, .05))]
    def tower(x, w, h, c, lit, y0=0, seed=1):
        q = random.Random(seed); box(x, y0 + h / 2, w, h, c); nx = max(2, round(w / .3)); ny = int((h - .3) / .42)
        for a in range(nx):
            for b in range(ny):
                if q.random() < .62: box(x - w / 2 + w * (a + .5) / nx, y0 + h - .32 - b * .42, .13, .2, lit if q.random() < .8 else '#8fd8e8', glowing=1.7, jit=.006, z=lev + .02)
        lift(.022)
    tower(.5, .9, 8.3, '#3f3170', '#ffcf5a', seed=3); tower(1.5, 1.0, 7.4, '#4a3a80', '#ffcf5a', seed=5); tower(2.55, .95, 8.7, '#3b2c68', '#ffcf5a', seed=9); tower(3.75, 1.2, 7.7, '#4a3a80', '#ffcf5a', seed=12); box(2.55, 9.2, .06, .7, '#3b2c68'); disc(2.55, 9.55, .07, '#ff5a4a', n=9, glowing=5)
    tower(1.0, 1.7, 5.4, '#5b3f7c', '#ffb84a', seed=21); tower(3.2, 1.9, 5.0, '#563a78', '#ffb84a', seed=22)
    # signs: pin, popcorn, washing machine, a slice
    disc(3.72, 7.9, .5, '#e2503f', n=18, glowing=.8); cut([(3.72 + a * .26, 7.52 + b * .78) for a, b in ((-.42, 0), (.42, 0), (.62, .3), (.42, .55), (.24, .66), (.3, .84), (.14, 1), (-.14, 1), (-.3, .84), (-.24, .66), (-.42, .55), (-.62, .3))], '#fff6e0', glowing=1.2); box(3.72, 8.02, .16, .05, '#e2503f')
    box(.68, 6.1, .86, .98, '#f1e8d2'); disc(.68, 6.0, .32, '#2c7a74', n=16); disc(.68, 6.0, .23, '#8fd8e8', n=14, glowing=1); box(.68, 6.48, .62, .1, '#c8372a')
    cut([(3.42, 3.78), (4.02, 3.78), (4.14, 4.6), (3.3, 4.6)], '#f6ead2'); [cut([(3.42 + k * .24 - .0, 3.78), (3.42 + k * .24 + .12, 3.78), (3.3 + k * .335 + .17, 4.6), (3.3 + k * .335, 4.6)], '#d8483a') for k in range(3)]; [disc(3.36 + k * .15, 4.68 + (.1 if k % 2 else 0), .13, '#fff0c0', n=8) for k in range(6)]
    cut([(.22, 2.86), (1.18, 2.86), (.7, 1.66)], '#f5b93f', glowing=.7); cut([(.16, 2.8), (1.24, 2.8), (1.2, 3.02), (.2, 3.02)], '#a8622e'); [disc(x, y, .1, '#c8372a', n=9) for x, y in ((.55, 2.55), (.88, 2.6), (.7, 2.18))]
    box(P / 2, .72, P, 1.0, '#33323f', tilt=0); [box(.3 + k * .72, .72, .4, .07, '#e9dcb8') for k in range(7)]; box(P / 2, .13, P, .27, '#5d5a6b', tilt=0)
    for x in [3.62]: box(x, .98, .95, .26, '#f0b437'); cut([(x - .3, 1.1), (x + .3, 1.1), (x + .2, 1.36), (x - .2, 1.36)], '#f0b437'); box(x, 1.22, .36, .15, '#cfe7ea'); [disc(x + d, .86, .11, '#1b1614', n=11) for d in (-.28, .28)]; box(x, 1.42, .2, .08, '#fff3c4', glowing=3)
    for y0, y1, n in ((8.55, 8.25, 9), (3.35, 3.2, 9)):
        pts = [(P * k / n, y0 + (y1 - y0) * k / n - .22 * math.sin(math.pi * ((k * 3 / n) % 1))) for k in range(n + 1)]
        for a, b in zip(pts, pts[1:]): d = Vector((b[0] - a[0], b[1] - a[1])); box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, d.length, .025, '#120d20', a=math.degrees(math.atan2(d.y, d.x)), jit=.002)
        [disc(a[0], a[1] - .09, .075, ['#ffcf5a', '#ff7a5a', '#8fd8e8'][k % 3], n=9, glowing=3) for k, a in enumerate(pts[1:-1])]
    # 4. Far from home: down there the city, up there the morning
    panel(3, '#233a63')
    for y, c in ((3.0, '#3c4a7c'), (4.6, '#6a5488'), (6.0, '#a8627c'), (7.2, '#d97f62'), (8.2, '#eda35a')): hill(y, .14, c, ph=y * 2, base=y - 2.2, f=1.3)
    cut([(0, 7.9)] + [(P, 7.9), (P, H), (0, H)], '#f4c468', tilt=0)
    for k in range(13):   # rays
        a = math.radians(4 + k * 14.3); w = .055; r = 2.5 if k % 2 == 0 else 1.9; cut([(3.3 + .7 * math.cos(a - w), 8.55 + .7 * math.sin(a - w)), (3.3 + .7 * math.cos(a + w), 8.55 + .7 * math.sin(a + w)), (3.3 + r * math.cos(a + w * .8), min(H - .03, 8.55 + r * math.sin(a + w * .8))), (3.3 + r * math.cos(a - w * .8), min(H - .03, 8.55 + r * math.sin(a - w * .8)))], '#f9dc8e', glowing=.5) if 3.3 + r * math.cos(a) < P - .02 else None
    disc(3.3, 8.55, .72, '#fff0b8', n=24, glowing=1.4); disc(3.3, 8.55, .55, '#ffd35f', n=22, glowing=1)
    cut([(0, 7.0)] + [(P * i / 22, 8.05 + .42 * math.sin(.6 + i * .33)) for i in range(23)] + [(P, 7.0)], '#7f5a7e', tilt=0); cut([(0, 6.3)] + [(P * i / 22, 7.35 + .34 * math.sin(2.6 + i * .4)) for i in range(23)] + [(P, 6.3)], '#5d4a78', tilt=0)
    cloud(.7, 9.0, 1.0, '#fff1d6'); cloud(.62, 6.3, 1.0, '#f3dcd0'); cloud(3.9, 5.2, .9, '#e6cfd6')
    G = [(-.62, .0), (-.5, .1), (.3, .12), (.62, .02), (.66, -.06), (.3, -.12), (-.5, -.08)]   # the plane
    def at(L, x, y, a, s=1): c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); return [(x + s * (u * c - v * q), y + s * (u * q + v * c)) for u, v in L]
    cut(at([(-.66, .02), (-.48, .02), (-.56, .36), (-.7, .36)], 3.62, 6.6, 24), '#c8372a'); cut(at(G, 3.62, 6.6, 24), '#f6f1e2'); cut(at([(-.12, 0), (.16, 0), (-.16, -.5), (-.3, -.5)], 3.62, 6.6, 24), '#dcd6c4'); [disc(*at([(-.3 + k * .16, .03)], 3.62, 6.6, 24)[0], .035, '#3c5a86', n=8, jit=.002) for k in range(4)]; [box(*at([(-.95 - k * .3, -.02 - k * k * .02)], 3.62, 6.6, 24)[0], .17, .045, '#f6f1e2', a=24 + k * 5) for k in range(3)]
    box(3.7, 3.35, 1.2, .72, '#e4d8bc'); [box(3.22 + k * .24, 3.35, .11, .6, '#fff8e6') for k in range(5)]; cut([(3.0, 3.72), (4.38, 3.72), (3.7, 4.12)], '#efe4ca'); box(3.7, 2.98, 1.34, .13, '#cfc2a2')
    box(.72, 4.55, 1.05, .95, '#2c7a74'); cut([(.12, 4.95), (1.32, 4.95), (1.24, 5.22), (.2, 5.22)], '#e8a92c'); [cut([(.12 + k * .4, 4.95), (.32 + k * .4, 4.95), (.33 + k * .37, 5.22), (.2 + k * .37, 5.22)], '#c8372a') for k in range(3)]; box(.52, 4.42, .4, .46, '#ffe08a', glowing=1.6); box(1.0, 4.36, .28, .58, '#f1e2c0'); disc(.46, 4.36, .1, '#8d5a3c', n=9); disc(.46, 4.5, .07, '#8d5a3c', n=9)
    hill(2.55, .12, '#33507a', ph=1.8); hill(1.5, .1, '#2a4168', ph=4.2)
    for x, w, h in ((.35, .5, 1.3), (.85, .42, .95), (1.32, .46, 1.5), (3.0, .5, 1.0), (3.5, .44, 1.45), (4.0, .5, 1.1)): box(x, .4 + h / 2, w, h, '#1d2c4a'); [box(x + a, .4 + h - .22 - b * .3, .09, .13, '#ffcf5a', glowing=2, jit=.004) for a in (-.11, .11) for b in range(int(h / .34)) if R.random() < .75]
    hill(.52, .05, '#182540', ph=.6)

    # 5. Around town, a bright morning
    panel(4, '#8fc7dc'); disc(.62, 9.05, .46, '#ffe08a', n=22, glowing=1); cloud(2.6, 9.35, 1.1, '#f7f4e8'); cloud(3.9, 8.75, .9, '#f7f4e8'); cloud(.9, 8.1, .8, '#eef2ea')
    hill(7.0, .16, '#8fb98a', ph=1.1, base=4.6); hill(6.5, .12, '#74a75c', ph=3.0, base=4.6)
    box(3.35, 7.0, 1.9, 1.5, '#b9553c'); box(3.35, 7.2, .72, 2.1, '#c96a4c'); cut([(2.9, 8.2), (3.8, 8.2), (3.35, 8.85)], '#5b3a35'); disc(3.35, 7.92, .21, '#f6ead2', n=16); box(3.35, 7.98, .035, .15, '#22303a'); box(3.39, 7.92, .12, .035, '#22303a'); box(3.35, 9.05, .04, .55, '#22303a'); cut([(3.37, 9.3), (3.8, 9.2), (3.37, 9.05)], '#e8a92c')
    [window(x, 7.0, .3, .5, lit='#cfe7ea', on=.4) for x in (2.68, 4.02)]; box(3.35, 6.6, .36, .66, '#2c7a74')
    box(.85, 5.6, 1.45, 1.7, '#e4d8bc'); cut([(.05, 6.45), (1.65, 6.45), (.85, 7.0)], '#cfc2a2'); [box(.3 + k * .275, 5.6, .13, 1.45, '#fff8e6') for k in range(5)]; box(.85, 4.8, 1.7, .16, '#cfc2a2')   # the library
    for k, c in enumerate(('#c8372a', '#2c7a74', '#e8a92c', '#33507a')): box(.36 + k * .3, 7.18 + (k % 2) * .05, .24, .46 + (k % 2) * .1, c, a=(-4, 2, 0, 7)[k])
    hill(4.75, .06, '#5b9455', ph=.4); box(3.5, 4.1, 1.5, 1.5, '#f0c9a6'); box(3.5, 4.98, 1.62, .22, '#a5574a'); window(3.2, 3.95, .7, .62, lit='#ffd98a', on=1.2); box(4.0, 3.75, .32, .8, '#a5574a')   # the bakery
    [cut([(2.72 + k * .26, 4.72), (2.98 + k * .26, 4.72), (3.0 + k * .28, 4.34), (2.86 + k * .28, 4.26), (2.72 + k * .28, 4.34)], '#c8372a' if k % 2 else '#fff6e0') for k in range(6)]; cut(ring(3.5, 5.42, .42, 18, ry=.25), '#c98544'); [box(3.3 + k * .2, 5.45, .05, .24, '#e9bd7c', a=-20) for k in range(3)]
    box(P / 2, 2.95, P, .62, '#5b6570', tilt=0); [box(.35 + k * .72, 2.95, .4, .07, '#e9dcb8') for k in range(7)]; box(P / 2, 2.55, P, .14, '#cfc8b8', tilt=0)
    box(P / 2, 1.3, P, 2.5, '#e9e2cf', tilt=0); cut(ring(2.2, 1.12, 2.0, 30, ry=.92, j=.006), '#f7f4e8', tilt=0); cut(ring(2.2, 1.12, 1.84, 30, ry=.8, j=.006), '#3fa7bd', tilt=0); [cut([(.75 + j * .5, .72 + k * .34), (1.0 + j * .5, .8 + k * .34), (1.25 + j * .5, .72 + k * .34), (1.0 + j * .5, .76 + k * .34)], '#a9dde4') for k in range(3) for j in range(6)]
    cut(ring(3.55, 1.3, .27, 18), '#c8372a', hole=[ring(3.55, 1.3, .13, 14)[::-1]]); disc(.82, 1.42, .16, '#f5c04a', n=12); disc(.96, 1.58, .1, '#f5c04a', n=10); cut([(1.03, 1.61), (1.17, 1.57), (1.03, 1.53)], '#e2703f')
    # 6. The fair, dusk
    panel(5, '#3a2350'); hill(6.4, .1, '#7a3a68', ph=.6, base=3.2); [star(x, y, r, '#f6dc8a', glowing=1) for x, y, r in ((.4, 9.6, .08), (1.5, 9.3, .06), (4.05, 9.55, .09), (.35, 8.2, .06))]
    X, Y, W = 2.75, 7.5, 1.45   # the big wheel
    cut([(X - .1, Y), (X + .1, Y), (X + .95, 4.9), (X + .75, 4.9)], '#241532'); cut([(X - .1, Y), (X + .1, Y), (X - .75, 4.9), (X - .95, 4.9)], '#241532')
    cut(ring(X, Y, W, 36, j=.004), '#e8a92c', hole=[ring(X, Y, W - .1, 36, j=.004)[::-1]]); [box(X, Y, .05, 2 * W - .1, '#d9923a', a=k * 30) for k in range(6)]; disc(X, Y, .22, '#fff0c4', n=16, glowing=2)
    for k in range(12): a = math.radians(15 + k * 30); x, y = X + W * math.cos(a), Y + W * math.sin(a); disc(x, y - .13, .17, ('#e2503f', '#3fa7bd', '#f3e6cb')[k % 3], n=12); disc(x, y + .03, .05, '#ffcf5a', n=8, glowing=4)
    def tent(x, y, w, h, c, d='#fff6e0'):
        n = 6; [cut([(x - w / 2 + w * k / n, y), (x - w / 2 + w * (k + 1) / n, y), (x - w * .46 + w * .92 * (k + 1) / n, y + h * .55), (x - w * .46 + w * .92 * k / n, y + h * .55)], c if k % 2 else d) for k in range(n)]
        [cut([(x - w * .56 + w * 1.12 * k / n, y + h * .5), (x - w * .56 + w * 1.12 * (k + .5) / n, y + h * .43), (x - w * .56 + w * 1.12 * (k + 1) / n, y + h * .5), (x, y + h)], d if k % 2 else c) for k in range(n)]; box(x, y + h + .16, .035, .4, '#241532'); cut([(x + .02, y + h + .36), (x + .34, y + h + .26), (x + .02, y + h + .16)], '#ffcf5a', glowing=1)
    q = [(P * k / 24, 5.15 + .62 * math.sin(k * .72)) for k in range(25)]   # the roller coaster
    [box(x, (y + 3.6) / 2, .05, y - 3.6, '#8d5a7c') for x, y in q[::2]]
    for a, b in zip(q, q[1:]): d = Vector((b[0] - a[0], b[1] - a[1])); box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, d.length + .05, .1, '#f3e6cb', a=math.degrees(math.atan2(d.y, d.x)), jit=.003)
    hill(3.6, .08, '#4d2c58', ph=2); tent(.95, 2.5, 1.7, 1.7, '#c8372a'); tent(3.55, 1.9, 1.5, 1.5, '#2c7a74'); hill(1.7, .1, '#3a2347', ph=4)
    for x, y, c in ((.45, 1.75, '#e2503f'), (.72, 2.0, '#f5c04a'), (.95, 1.7, '#3fa7bd')): disc(x, y, .19, c, n=14, ry=.23); cut([(x, y - .22), (x + .012, y - .22), (.71, .75), (.69, .75)], '#f3e6cb', jit=.001)
    box(P / 2, .42, P, .85, '#2a1836', tilt=0); [disc(.2 + k * .4, .95 - .12 * math.sin(math.pi * ((k * .25) % 1)), .06, ('#ffcf5a', '#ff7a5a', '#8fd8e8')[k % 3], n=9, glowing=3) for k in range(11)]
    # 7. Holidays: the mountains, the sea, the beach
    panel(6, '#f2a765'); hill(8.6, .1, '#f6c27a', ph=.8, base=6.0); disc(.95, 8.7, .55, '#fff0b8', n=24, glowing=1.3); cloud(3.4, 9.3, 1.1, '#fbe3c4'); cloud(2.0, 8.9, .7, '#fbe3c4')
    for x, w, h, c in ((3.5, 2.6, 2.5, '#6d6a92'), (1.7, 2.6, 1.9, '#837aa0'), (.3, 2.0, 1.5, '#6d6a92')): cut([(x - w / 2, 6.1), (x + w / 2, 6.1), (x + .06, 6.1 + h), (x - .08, 6.1 + h)], c); cut([(x - w * .135, 6.1 + h * .74), (x - w * .05, 6.1 + h * .66), (x + .02, 6.1 + h * .75), (x + w * .07, 6.1 + h * .65), (x + w * .14, 6.1 + h * .74), (x + .06, 6.1 + h), (x - .08, 6.1 + h)], '#fff8ea')
    hill(6.35, .1, '#4d7f63', ph=2.4, base=4.6); [cut([(x - .2, 5.95 + d), (x + .2, 5.95 + d), (x, 6.75 + d)], '#2f5f50') for x, d in ((.4, 0), (.72, .1), (3.1, .08), (3.45, -.05), (3.8, .1), (4.15, 0))]
    hill(5.7, .03, '#2f8fa6', ph=.4, base=2.5); hill(4.9, .05, '#3aa3b5', ph=2, base=2.5, f=2); hill(4.1, .06, '#56bcc4', ph=4, base=2.2, f=2); hill(3.35, .07, '#a9e0dc', ph=1, base=2.0, f=2)
    cut([(3.0, 4.75), (4.1, 4.75), (3.95, 4.45), (3.18, 4.45)], '#c8372a'); box(3.55, 5.3, .04, 1.1, '#5b3a35'); cut([(3.6, 4.85), (4.12, 4.88), (3.6, 5.8)], '#fff8ea'); cut([(3.5, 4.88), (3.08, 4.9), (3.5, 5.6)], '#f3dcb0')
    hill(3.1, .09, '#efd49a', ph=1.4, f=1.4); hill(1.3, .08, '#e3bf7e', ph=3.2)
    cut([(.42, 1.4), (.6, 1.4), (.78, 2.9), (.98, 3.9), (.86, 3.94), (.62, 2.95)], '#8a5f3c')   # a palm tree
    for a in (165, 205, 130, 85, 45, 5, -30):
        t = math.radians(a); cut([(.92, 3.92), (.92 + .5 * math.cos(t) - .13 * math.sin(t), 3.92 + .5 * math.sin(t) + .16), (.92 + 1.0 * math.cos(t), 3.92 + .9 * math.sin(t) - .16), (.92 + .5 * math.cos(t) + .1 * math.sin(t), 3.92 + .5 * math.sin(t) - .06)], '#2f7a4d' if a % 2 else '#3f9058')
    box(3.6, 1.55, .05, 1.3, '#f6ead2', a=8); [cut([(2.78 + k * .27, 2.1 + .03 * k), (3.05 + k * .27, 2.13 + .03 * k), (3.5, 2.75)], '#c8372a' if k % 2 else '#fff6e0') for k in range(6)]; disc(3.5, 2.76, .05, '#c8372a', n=8)
    disc(.6, .8, .26, '#f6ead2', n=16); cut([(.6, .8), (.6, 1.06), (.8, .97)], '#e2503f'); cut([(.6, .8), (.85, .75), (.75, .6)], '#3fa7bd'); cut([(.6, .8), (.45, .6), (.36, .74)], '#e8a92c'); star(1.35, .42, .17, '#e2703f')

def flat():   # the stack of paper stays under the tape
    for e in [o for o in sc.objects if o.type == 'EMPTY']:
        L = [o for o in sc.objects if o.parent == e]; top = max(o.location.z for o in L)
        for o in L: o.location.z *= min(1, .56 / top)
def road():
    global cur, lev
    pts = []
    for i in range(N):
        q = [(i * P + a * P, b * H) for a, b in STOPS]; q = q if i % 2 == 0 else q[::-1]; pts += q
    pts = [(pts[0][0] - .2, H - .55)] + pts + [(pts[-1][0] + .1, .7)]
    dense = []
    for i in range(len(pts) - 1):
        a, b = pts[max(0, i - 1)], pts[i]; c, d = pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for k in range(40):
            t = k / 40; dense.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    dense.append(pts[-1]); L = [0]
    for a, b in zip(dense, dense[1:]): L.append(L[-1] + math.dist(a, b))
    def at(s):
        for i in range(len(L) - 1):
            if L[i + 1] >= s: t = (s - L[i]) / (L[i + 1] - L[i]); return [dense[i][j] + (dense[i + 1][j] - dense[i][j]) * t for j in (0, 1)]
        return dense[-1]
    cur = None; w = .27; s = 0; k = 0
    def zat(x): i = min(N - 1, max(0, int(x / P))); u = x - i * P; t = math.sin(math.radians(2.1)); return (u if i % 2 == 0 else P - u) * t
    while s < L[-1] - .2:   # short straight strips, each laid over the last one, as you do it with real tape
        a, b = Vector(at(s)), Vector(at(min(L[-1], s + .74))); d = (b - a).normalized(); n = Vector((-d.y, d.x)); a -= d * .16; b += d * .1; m = (a + b) / 2; pl = []; hz = zat(m.x) + .68 + .004 * (k % 3)
        for e, sg in ((a, -1), (b, 1)): pl.append([e + n * (w * v * sg) + d * R.uniform(-.035, .035) for v in (1, .6, .2, -.2, -.6, -1)])
        cut([tuple(p) for p in pl[0]] + [tuple(p) for p in pl[1]], '#e6d3a0', z=hz + .012, kind='tape', jit=.004, tilt=.0, thick=.005); s += .74; k += 1
    s = .3
    while s < L[-1] - .3: a, b = Vector(at(s)), Vector(at(s + .2)); d = b - a; box((a.x + b.x) / 2, (a.y + b.y) / 2, d.length, .05, '#5b4326', a=math.degrees(math.atan2(d.y, d.x)), z=zat(a.x) + .715, jit=.008, tilt=0, thick=.002); s += .52

def light(size):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.72, .8, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .42
    for loc, e, s, c in (((-size * .45, size * .75, size * .8), 9.5, size * .16, (1, .86, .68)), ((size * .7, size * .1, size * .9), 1.6, size * .5, (.75, .85, 1))):
        d = bpy.data.lights.new('l', 'AREA'); d.energy = e * size * size; d.size = s; d.color = c; o = bpy.data.objects.new('l', d); sc.collection.objects.link(o); ct = Vector((CX, H / 2, 0)); o.location = ct + Vector(loc); o.rotation_euler = (ct - o.location).to_track_quat('-Z', 'Y').to_euler()
def shoot(name, x0, x1, y0, y1, px, spp=44, q=86):
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = max(x1 - x0, y1 - y0); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, 30); sc.camera = o; r = sc.render; r.engine = 'CYCLES'; r.resolution_x = round(px * K); r.resolution_y = round(px * K * (y1 - y0) / (x1 - x0)); r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.view_settings.view_transform = 'Standard'; r.filepath = '/tmp/map/' + name + '.png'; bpy.ops.render.render(write_still=True)
    from PIL import Image; im = Image.open(r.filepath).convert('RGBA'); im.save(OUT + '/' + name + '.webp', quality=q, method=6, alpha_quality=80); print(name, im.size, os.path.getsize(OUT + '/' + name + '.webp') // 1024, 'KB', flush=True)

os.makedirs('/tmp/map', exist_ok=True); CX = N * P / 2; WX = N * P * math.cos(math.radians(2.1))
if 'map' in ONLY: reset(); R.seed(7); art(); flat(); light(16); shoot('tour_map', 0, WX, 0, H, 4025)
if 'road' in ONLY: reset(); R.seed(7); art(); flat(); R.seed(3); road(); light(16); shoot('tour_road', 0, WX, 0, H, 4025)

def cover():   # brown paper folded over a tour that is not open yet
    global cur, lev
    for i in range(N - 1):
        x0 = i * (P + .3); e = bpy.data.objects.new('c%d' % i, None); sc.collection.objects.link(e); e.location = (x0, 0, 0); cur = e; lev = .02
        cut([(0, 0), (P, 0), (P, H), (0, H)], '#b08250', z=0, kind='kraft', jit=.012, tilt=0, thick=.02); box(P / 2, H - .16, P, .32, '#a37545', kind='kraft', tilt=0)
        D, M, L = '#7d5a38', '#946b43', '#d9bd8c'
        if i == 0:
            disc(3.2, 5.0, .62, L, n=20, kind='kraft'); disc(3.45, 5.12, .52, '#b08250', n=18, kind='kraft'); hill(2.2, .16, M, ph=.5, kind='kraft'); box(1.35, 2.9, 1.7, 1.5, D, kind='kraft'); cut([(.3, 3.6), (2.4, 3.6), (1.35, 4.7)], '#6b4a2e', kind='kraft'); [box(1.35 + d, 3.0, .36, .46, '#f0cf7d', glowing=.7) for d in (-.42, .42)]
            box(3.4, 2.7, .2, 1.6, D, kind='kraft'); [disc(3.4 + a, 3.6 + b, r, M, n=13, kind='kraft') for a, b, r in ((-.32, 0, .46), (.34, .05, .44), (0, .45, .5))]
            hill(1.5, .12, D, ph=2.2, kind='kraft'); [cut([(x - .1, .7), (x + .1, .7), (x + .1, 1.5), (x, 1.68), (x - .1, 1.5)], L, kind='kraft') for x in [.2 + k * .267 for k in range(16)]]; [box(P / 2, y, P, .08, L, kind='kraft', tilt=0) for y in (.9, 1.3)]
        if i == 1:
            [star(x, y, r, L, kind='kraft') for x, y, r in ((.6, 5.6, .14), (3.7, 5.9, .12), (2.5, 5.2, .09))]
            for x, w, h, c in ((.55, .95, 3.5, M), (1.6, 1.0, 4.4, D), (2.7, 1.05, 3.2, M), (3.8, 1.15, 4.0, D), (1.05, 1.2, 2.3, '#6b4a2e'), (3.2, 1.5, 2.0, '#6b4a2e')):
                box(x, h / 2, w, h, c, kind='kraft'); z = lev + .02
                for a in range(3):
                    for b in range(int(h / .5)):
                        if R.random() < .5: box(x + (a - 1) * w * .28, h - .35 - b * .5, .15, .22, '#f0cf7d', z=z, glowing=.7, jit=.006)
                lift(.022)
        if i == 2:
            cut(ring(2.2, 2.0, 1.75, 40, j=.006), M, kind='kraft'); [cut(ring(2.2, 2.0, r, 40, ry=1.75, j=.004), D, kind='kraft', hole=[ring(2.2, 2.0, r - .06, 40, ry=1.69, j=.004)[::-1]]) for r in (.7, 1.3)]; [box(2.2, 2.0 + y, 2 * math.sqrt(1.75 ** 2 - y * y), .06, D, kind='kraft', tilt=0) for y in (-.9, 0, .9)]
            q = lambda L_: [(2.3 + 1.35 * (u * .906 - v * .423), 4.6 + 1.35 * (u * .423 + v * .906)) for u, v in L_]
            cut(q([(-.66, .02), (-.44, .02), (-.56, .4), (-.72, .4)]), '#6b4a2e', kind='kraft'); cut(q([(-.62, .0), (-.5, .12), (.3, .14), (.62, .02), (.66, -.06), (.3, -.14), (-.5, -.1)]), L, kind='kraft'); cut(q([(-.12, 0), (.2, 0), (-.16, -.62), (-.34, -.62)]), '#c7a873', kind='kraft'); [box(*q([(-1.0 - k * .27, -.03 - k * k * .03)])[0], .2, .055, L, a=25 + k * 6, kind='kraft') for k in range(3)]

        if i == 3:   # town: a school, a loaf, waves
            box(3.0, 3.6, 1.9, 1.6, M, kind='kraft'); box(3.0, 3.9, .7, 2.2, D, kind='kraft'); cut([(2.55, 5.0), (3.45, 5.0), (3.0, 5.6)], '#6b4a2e', kind='kraft'); disc(3.0, 4.55, .22, '#f0cf7d', n=16, glowing=.7); [box(3.0 + d, 3.6, .32, .5, '#f0cf7d', glowing=.7) for d in (-.66, .66)]
            cut(ring(1.1, 3.5, .72, 22, ry=.42), L, kind='kraft'); [box(.75 + k * .34, 3.55, .08, .42, D, a=-20, kind='kraft') for k in range(3)]
            [hill(1.0 + k * .55, .1, c, ph=k * 1.7, base=.4, f=3, kind='kraft') for k, c in ((2, M), (1, D), (0, '#6b4a2e'))]
        if i == 4:   # the fair
            cut([(2.1, 4.0), (2.3, 4.0), (3.3, .8), (3.1, .8)], '#6b4a2e', kind='kraft'); cut([(2.1, 4.0), (2.3, 4.0), (1.3, .8), (1.1, .8)], '#6b4a2e', kind='kraft'); cut(ring(2.2, 4.0, 1.6, 40, j=.004), D, kind='kraft', hole=[ring(2.2, 4.0, 1.47, 40, j=.004)[::-1]]); [box(2.2, 4.0, .06, 3.0, D, a=k * 30, kind='kraft') for k in range(6)]; [disc(2.2 + 1.55 * math.cos(math.radians(15 + k * 30)), 3.88 + 1.55 * math.sin(math.radians(15 + k * 30)), .19, L if k % 2 else '#f0cf7d', n=12, kind='kraft') for k in range(12)]; hill(.95, .08, M, ph=2, kind='kraft')
        if i == 5:   # the sea
            disc(3.2, 5.4, .5, L, n=22, kind='kraft'); [hill(2.6 - k * .5, .09, c, ph=k * 1.9, base=.3, f=2.5, kind='kraft') for k, c in ((0, M), (1, D), (2, '#6b4a2e'))]
            cut([(1.2, 3.1), (3.2, 3.1), (2.9, 2.5), (1.5, 2.5)], '#6b4a2e', kind='kraft'); box(2.2, 4.1, .07, 2.0, D, kind='kraft'); cut([(2.3, 3.3), (3.15, 3.35), (2.3, 5.0)], L, kind='kraft'); cut([(2.1, 3.35), (1.4, 3.4), (2.1, 4.6)], '#c7a873', kind='kraft')

def rosette(x, c1, c2, c3):
    n = 34; V, F = [], []
    for ri, r in enumerate((.36, 1.0)):
        for k in range(2 * n): a = math.pi * k / n; rr = r * (1 + (.012 if ri and k % 2 else 0)); V.append((rr * math.cos(a), rr * math.sin(a), (.17 if k % 2 else .02) * (1 if ri else .8) + .1))
    for k in range(2 * n): j = (k + 1) % (2 * n); F.append((k, j, 2 * n + j, 2 * n + k))
    m = bpy.data.meshes.new('r'); m.from_pydata(V, [], F); o = bpy.data.objects.new('r', m); m.materials.append(paper(c1)); sc.collection.objects.link(o); o.location = (x, 1.75, .1)
    global cur; cur = None
    for sg, a in ((-1, -14), (1, 12)):
        t = math.radians(a); q = [(-.24, 0), (.24, 0), (.24, -1.62), (0, -1.4), (-.24, -1.62)]; cut([(x + sg * .24 + u * math.cos(t) - v * math.sin(t), 1.6 + u * math.sin(t) + v * math.cos(t)) for u, v in q], c2, z=.04 + .03 * (sg > 0), tilt=1.5)
    cut(ring(x, 1.75, .66, 30, j=.004), c2, z=.34, tilt=0); cut(ring(x, 1.75, .57, 30, j=.004), c3, z=.37, tilt=0)
if 'cover' in ONLY: reset(); R.seed(11); cover(); CX = (N - 1) * (P + .3) / 2; light(14); shoot('tour_cover', 0, (N - 1) * (P + .3) - .3, 0, H, 3022, spp=40)
if 'rose' in ONLY:
    reset(); R.seed(5); [rosette(1.1 + k * 2.2, *c) for k, c in enumerate((('#e8a92c', '#c8372a', '#fff0c4'), ('#b9c6cf', '#2c7a74', '#f4f6f4'), ('#c27a45', '#33507a', '#f6e4cc'), ('#e6d3a0', '#8a6a44', '#fff6e0')))]; H, CX = 3.0, 4.4; light(8); shoot('tour_rose', 0, 8.8, 0, 3.0, 1000, spp=40)
