# The mascot's catching arm as a real 3D model: a sleeve that bends only at the shoulder and elbow, a cuff, and a hand whose
# fingers close over the front of a box. Renders every frame of reach, catch, throw and return.
# python arm3d.py scale all | python arm3d.py scale 0 12 30 ...   (1 unit = 100 picture pixels; the shoulder is at 600,440)
import bpy, sys, math, json
import numpy as np
from mathutils import Vector
SC = float(sys.argv[1]); pick = sys.argv[2:]
LU, LF = 1.38, 1.5
# time, upper arm (angle on screen, lean towards the viewer), forearm (same), hand angle, grip (0 open, 1 closed)
REST = (52, 10, 70, 30, -84, .5); HOLD = (-18, 6, -66, 12, -74)
CLIPS = {
 'reach': (30, .50, [(0, *REST), (.42, 26, 12, -8, 66, -78, .3), (1, *HOLD, .12)]),
 'close': (7, .11, [(0, *HOLD, .12), (1, *HOLD, 1)]),
 'wind': (22, .36, [(0, *HOLD, 1), (1, -21, -2, -83, -8, -93, 1)]),
 'throw': (15, .24, [(0, -21, -2, -83, -8, -93, 1), (.5, -17, 14, -42, 26, -46, .9), (.62, -15, 16, -28, 28, -28, .25), (1, -10, 18, -6, 26, 2, .1)]),
 'back': (38, .64, [(0, -10, 18, -6, 26, 2, .1), (.38, 10, 14, -36, 50, -50, .4), (.68, 32, 12, -6, 70, -80, .5), (1, *REST)]),
}
def curve(keys, t):
    T = [k[0] for k in keys]; K = np.array([k[1:] for k in keys], float); n = len(T)
    M = np.zeros_like(K)
    for i in range(1, n - 1): M[i] = (K[i + 1] - K[i - 1]) / (T[i + 1] - T[i - 1])
    # no overshoot where a value turns round
    for i in range(1, n - 1): M[i][(K[i + 1] - K[i]) * (K[i] - K[i - 1]) <= 0] = 0
    i = min(n - 2, max(0, int(np.searchsorted(T, t, 'right')) - 1)); h = T[i + 1] - T[i]; u = (t - T[i]) / h
    return (2*u**3-3*u*u+1)*K[i] + (u**3-2*u*u+u)*h*M[i] + (3*u*u-2*u**3)*K[i+1] + (u**3-u*u)*h*M[i+1]
frames = []; clips = {}
for n, (c, secs, keys) in CLIPS.items():
    clips[n] = [len(frames), c, secs]
    for j in range(c): frames.append((n, j / (c - 1), curve(keys, j / (c - 1))))
def way(th, ph):
    a, p = math.radians(th), math.radians(ph); return Vector((math.cos(a) * math.cos(p), -math.sin(p), -math.sin(a) * math.cos(p)))
BOX = 1.5; SEAT = .62                       # height of a held cube, and where its base sits above the wrist
def solve(v):
    e = way(v[0], v[1]) * LU; w = e + way(v[2], v[3]) * LF; return e, w
def px(p): return [round(600 + p.x * 100, 1), round(440 - p.z * 100, 1)]
meta = {'clips': clips, 'grip': []}
for n, t, v in frames:
    e, w = solve(v); a = math.radians(v[4]); u = Vector((math.cos(a), 0, -math.sin(a))); meta['grip'].append([*px(w + u * SEAT), round(v[4] + 90, 1)])

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = 40; S.cycles.use_denoising = True; S.cycles.max_bounces = 4
S.render.film_transparent = True; S.view_settings.view_transform = 'Standard'; S.render.image_settings.color_mode = 'RGBA'
wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (.42, .55, 1, 1); bg.inputs[1].default_value = .55
def mat(n, c, r, sheen=0):
    m = bpy.data.materials.new(n); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r; p.inputs['Sheen Weight'].default_value = sheen; return m
CLOTH = mat('cloth', (.040, .046, .085), .85, .25); DARK = mat('dark', (.016, .019, .040), .85, .1); TRIM = mat('trim', (.03, .17, .80), .4); SKIN = mat('skin', (.020, .105, .46), .42)
def area(loc, size, e, c):
    l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = e; l.color = c; o = bpy.data.objects.new('a', l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector((1.5, 0, .5)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
area((-2.5, -6, 6), 3.5, 620, (1, .98, .96)); area((6, -3, 2), 4, 170, (.6, .76, 1))
X0, X1, Y0, Y1 = 520, 1200, -60, 720
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.sensor_fit = 'VERTICAL'; c.ortho_scale = (Y1 - Y0) / 100; cam = bpy.data.objects.new('c', c); S.collection.objects.link(cam); S.camera = cam
cam.location = ((X0 + X1) / 200 - 6, -20, 4.4 - (Y0 + Y1) / 200); cam.rotation_euler = (math.pi / 2, 0, 0)
S.render.resolution_x = round((X1 - X0) * SC); S.render.resolution_y = round((Y1 - Y0) * SC)
def tube(pts, m):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 14; cu.use_fill_caps = True
    s = cu.splines.new('POLY'); s.points.add(len(pts) - 1)
    for q, (p, r) in zip(s.points, pts): q.co = (*p, 1); q.radius = r
    o = bpy.data.objects.new('t', cu); S.collection.objects.link(o); cu.materials.append(m); s.use_smooth = True; return o
def blob(balls, m, vox=.032, it=7):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12); b = bpy.context.object; me = b.data
    V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); F = [tuple(p.vertices) for p in me.polygons]; n = len(V)
    bpy.data.objects.remove(b); vs = np.vstack([V * r + np.array(p) for p, r in balls]); fs = [tuple(i + n * k for i in f) for k in range(len(balls)) for f in F]
    me = bpy.data.meshes.new('h'); me.from_pydata(vs.tolist(), [], fs); o = bpy.data.objects.new('h', me); S.collection.objects.link(o); me.materials.append(m)
    q = o.modifiers.new('r', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = vox; q.use_smooth_shade = True; q = o.modifiers.new('s', 'SMOOTH'); q.factor = .5; q.iterations = it; return o
def chain(P, R, n=9):
    o = []
    for (a, b), (r, s) in zip(zip(P, P[1:]), zip(R, R[1:])):
        for i in range(n): t = i / n; o.append((a.lerp(b, t), r + (s - r) * t))
    return o + [(P[-1], R[-1])]
def spline(P, n=10):
    Q = [P[0] * 2 - P[1], *P, P[-1] * 2 - P[-2]]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c_, d = Q[i-1:i+3]
        for j in range(n):
            f = j / n; o.append(.5 * ((2*b) + (c_-a)*f + (2*a-5*b+4*c_-d)*f*f + (3*b-a-3*c_+d)*f**3))
    return o + [P[-1]]
def build(v):
    e, w = solve(v); up, fo = way(v[0], v[1]), way(v[2], v[3]); g = v[5]
    # sleeve: two straight parts with one rounded elbow
    k = .44; a, b = e - up * k, e + fo * k; cuff = w - fo * .36; P = [(up * -.42, .40), (up * -.1, .47)]
    P += [(up * (LU - k) * t, .50 + .01 * math.sin(t * 3)) for t in (.25, .5, .75)]
    for i in range(13): t = i / 12; P.append((a * (1-t)**2 + e * 2*t*(1-t) + b * t*t, .505 - .035 * t))
    for t in (.3, .6, .85): P.append((b.lerp(cuff, t), .47 - .075 * t))
    P += [(cuff, .385)]
    tube(P, CLOTH)
    tube([(cuff - fo * .005, .36), (cuff, .402), (cuff + fo * .03, .412), (cuff + fo * .055, .402), (cuff + fo * .06, .36)], TRIM)
    tube([(cuff + fo * .05, .34), (cuff + fo * .07, .378), (cuff + fo * .22, .366), (cuff + fo * .29, .345), (cuff + fo * .31, .30)], DARK)
    # hand: u runs from the wrist to the box, r across, f towards the viewer
    an = math.radians(v[4]); u = Vector((math.cos(an), 0, -math.sin(an))); r = Vector((math.sin(an) * -1, 0, -math.cos(an))) ; f = Vector((0, -1, 0))
    at = lambda R, U, Fw: w + r * R + u * U + f * Fw
    mix = lambda A, B: [p.lerp(q, g) for p, q in zip(A, B)]
    B = chain([w - fo * .12, at(0, .10, .05)], [.25, .27]) + chain([at(0, .12, .02), at(0, .34, .16)], [.28, .33])
    for s in (-1, 1): B += chain([at(s * .16, .16, .05), at(s * .24, .42, .26)], [.22, .21])
    for i, R in enumerate((-.39, -.13, .13, .38)):
        L = (.93, 1.06, 1.0, .84)[i]
        op = [at(R * .8, .34, .22), at(R * 1.12, .62, .42), at(R * 1.22, .62 + .40 * L, .56), at(R * 1.26, .62 + .76 * L, .58)]
        cl = [at(R * .85, .30, .30), at(R * 1.0, .48, .80), at(R * 1.02, .74 + .12 * L, .94), at(R * .98, .74 + .46 * L, .86)]
        Q = spline(mix(op, cl)); rad = np.linspace(.145, .118, len(Q)); B += [(q, x) for q, x in zip(Q, rad)]
    op = [at(-.18, .18, .12), at(-.46, .34, .28), at(-.70, .56, .36), at(-.84, .80, .38)]
    cl = [at(-.18, .18, .12), at(-.52, .32, .34), at(-.76, .60, .52), at(-.70, .94, .62)]
    Q = spline(mix(op, cl)); B += [(q, x) for q, x in zip(Q, np.linspace(.17, .125, len(Q)))]
    blob(B, SKIN)
    return w + u * (SEAT + BOX / 2), an
if __name__ == '__main__':
    todo = range(len(frames)) if pick == ['all'] else [int(x) for x in pick]
    json.dump(meta, open('/tmp/w/arm3/meta.json', 'w')); G = bpy.data.materials.new('box')
    for i in todo:
        for o in list(bpy.data.objects):
            if o.type in ('MESH', 'CURVE'): bpy.data.objects.remove(o)
        n, t, v = frames[i]; mid, an = build(v); c.clip_end = 100
        S.render.filepath = f'/tmp/w/arm3/a{i:02d}.png'; bpy.ops.render.render(write_still=True)
        if (n == 'reach' and t > .55) or n in ('close', 'wind') or (n == 'throw' and t < .8):
            # what is nearer than the middle of the box, and the shadow the fingers leave on it
            bpy.ops.mesh.primitive_cube_add(size=BOX, location=mid + Vector((0, 0, 0))); b = bpy.context.object; b.rotation_euler = (0, an + math.pi / 2, 0); b.is_shadow_catcher = True
            if n in ('reach',): bpy.data.objects.remove(b)
            c.clip_end = 20.0
            S.render.filepath = f'/tmp/w/arm3/b{i:02d}.png'; bpy.ops.render.render(write_still=True)
