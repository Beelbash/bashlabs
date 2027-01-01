# the four "Think big. Make it real." pictures: python scenes.py scale name ...
import sys
SC = float(sys.argv[1]); todo = sys.argv[2:]
sys.argv = ['x']
exec(open('icons.py').read().split("cam((-5.2,-19,5.4)")[0])
g.hide_render = False; g.location.z = -2.02; g.is_shadow_catcher = True
S.cycles.samples = 80

def mv(before, at, rot=0, s=1):
    # move, turn and size everything made since `before` as one piece
    e = bpy.data.objects.new('e', None); S.collection.objects.link(e)
    for o in bpy.data.objects:
        if o not in before and o is not e and o.parent is None: o.parent = e
    e.location = at; e.rotation_euler = (0, math.radians(rot), 0); e.scale = (s, s, s)
def gear(R=2.05, r=1.55):
    P = []
    for i in range(8):
        for da, q in ((-15, r), (-10.5, R), (10.5, R), (15, r)):
            a = math.radians(i * 45 + da); P.append((q * math.cos(a), q * math.sin(a)))
    return P

def discover():
    # research notes, with the glass over the real problem
    bar(3.5, 3.95, W, -.75, -.02, .25, .36, .24)
    bar(1.7, .26, N, -1.35, 1.42, .04, .14, .1); bar(2.6, .17, L, -.9, .98, .04, .12, .07); bar(2.1, .17, L, -1.15, .64, .04, .12, .07)
    for x, h in ((-2.02, .7), (-1.52, 1.15), (-1.02, .85)): bar(.34, h, L, x, -1.6 + h / 2, .04, .16, .07)
    line((1.92, -1.28), (2.46, -1.77), .44, N, -.72, .4)
    shape([ring(1.32, cx=.82, cz=-.2), ring(.97, cx=.82, cz=-.2)[::-1]], U, -.75, .5, .09)
    shape([ring(1.02, cx=.82, cz=-.2)], W, -.68, .1, .02)
    bar(.3, .78, U, .82, .02, -.86, .24, .12); shape([ring(.18, cx=.82, cz=-.68)], U, -.86, .24, .05)
def design():
    # a screen being laid out: one piece still in the air, and the pencil at work
    bar(4.7, 3.5, W, -.35, -.25, .3, .42, .28); bar(4.6, .14, L, -.35, 1.02, .07, .08, .03)
    for i in range(3): shape([ring(.12, 24)], U if i == 0 else L, .04, .1, .03, (-2.3 + i * .36, 1.27))
    bar(1.75, 1.95, L, -1.55, -.35, .05, .16, .14)
    bar(1.7, .26, N, .4, .5, .05, .14, .1); bar(1.3, .2, L, .2, .08, .05, .12, .08); bar(1.5, .2, L, .3, -.26, .05, .12, .08)
    bar(1.75, .58, U, .55, -1.02, -.55, .34, .16, 7)
    b = set(bpy.data.objects)
    bar(2.3, .8, U, -.45, 0, 0, .62, .08); bar(.36, .8, W, -1.75, 0, 0, .62, .06); bar(.42, .8, L, -2.12, 0, 0, .62, .16)
    shape([[(0, .4), (.6, .17), (.6, -.17), (0, -.4)]], W, 0, .5, .04, (.68, 0)); shape([[(0, .18), (.42, 0), (0, -.18)]], N, 0, .32, .03, (1.26, 0))
    mv(b, (2.12, -1.0, .32), 126, .8)
def build():
    # code on the screen, and the gear that has passed its test
    bar(4.8, 3.7, N, -.35, -.15, .3, .5, .3); bar(4.9, .72, W, -.35, 1.38, .22, .7, .26)
    for i in range(3): shape([ring(.13, 24)], U if i == 0 else L, -.16, .12, .03, (-2.3 + i * .4, 1.38))
    for z, x, bits in ((.62, 0, ((.9, U), (1.3, W))), (.17, .45, ((1.2, L), (.7, W))), (-.28, .45, ((.6, W), (1.0, U))), (-.73, .45, ((1.4, L),)), (-1.18, 0, ((.8, U), (.5, W)))):
        x0 = -2.3 + x
        for w, m in bits: bar(w, .23, m, x0 + w / 2, z, .0, .16, .1); x0 += w + .18
    b = set(bpy.data.objects)
    shape([gear()], U, 0, .8, .08); shape([ring(1.18)], W, -.42, .3, .07); line((-.5, -.02), (-.12, -.4), .3, N, -.66, .24); line((-.12, -.4), (.55, .4), .3, N, -.645, .24)
    mv(b, (1.75, -.85, -.82), 0, .58)
def grow():
    # growth, and the launch
    for i, h in enumerate((.75, 1.35, 2.0)): bar(.95, h, W, -2.35 + i * 1.08, -2 + h / 2, .1, 1.0, .08)
    b = set(bpy.data.objects)
    K = 64
    def turned(pr, m):
        V = [(r * math.cos(2 * math.pi * k / K), r * math.sin(2 * math.pi * k / K), z) for r, z in pr for k in range(K)]
        F = [(i * K + (k + 1) % K, (i + 1) * K + (k + 1) % K, (i + 1) * K + k, i * K + k) for i in range(len(pr) - 1) for k in range(K)]
        me = bpy.data.meshes.new('t'); me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('t', me); S.collection.objects.link(o); solid(o, m); n = o.modifiers.new('n', 'WEIGHTED_NORMAL')
    R = lambda z: .62 * (1 - ((z - -.1) / 1.95) ** 2) ** .62 if z > -.1 else .62 - .2 * ((-.1 - z) / 1.1) ** 2
    zs = [-1.2 + i * .1 for i in range(21)]
    turned([(0, -1.2)] + [(R(z), z) for z in zs], W)
    turned([(R(.8) + .012, .8)] + [(R(.8 + i * .0525) + (.012 if i < 19 else 0), .8 + i * .0525) for i in range(1, 20)] + [(0, 1.85)], U)
    turned([(0, -1.42), (.36, -1.42), (.42, -1.36), (.42, -1.14)], N)
    shape([ring(.34)], N, -.58, .14, .05, (0, .28)); shape([ring(.23)], L, -.66, .12, .04, (0, .28))
    for s in (-1, 1): shape([[(s * .5, -.25), (s * 1.12, -1.05), (s * 1.12, -1.6), (s * .4, -1.12)][::s]], U, 0, .24, .06)
    shape([[(-.1, -.5), (.1, -.5), (.1, -1.5), (-.1, -1.5)]], U, -.62, .3, .05)
    turned([(.3, -1.5), (.36, -1.72), (.26, -2.05), (.1, -2.35), (0, -2.45)], L)
    mv(b, (1.5, -.5, .55), 28, .98)

OFF = {'discover': .1, 'design': .12, 'build': -.12, 'scale': 0}
for n in todo:
    cam((-5.2 + OFF[n], -19, 5.4), (OFF[n], 0, -.12), 111, 1000 * SC, 760 * SC)
    for o in list(bpy.data.objects):
        if o.type in ('MESH', 'CURVE', 'EMPTY') and o is not g: bpy.data.objects.remove(o)
    globals()[{'scale':'grow'}.get(n,n)](); go('sc-' + n)
