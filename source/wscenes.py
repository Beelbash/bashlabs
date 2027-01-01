# one 3D scene per project, holding its real screen and an object that says what it does:
# python wscenes.py scale name ...
import sys
A0 = sys.argv[1:]; sys.argv = ['x', A0[0]]
SMP = 40 if float(A0[0]) < .9 else 48
src = open('scenes.py').read().split("def discover():")[0]
sys.argv = ['x', A0[0]] ; exec(src); todo = A0[1:]
def turned(pr, m, K=72):
    V = [(r * math.cos(2 * math.pi * k / K), r * math.sin(2 * math.pi * k / K), z) for r, z in pr for k in range(K)]
    F = [(i * K + k, i * K + (k + 1) % K, (i + 1) * K + (k + 1) % K, (i + 1) * K + k) for i in range(len(pr) - 1) for k in range(K)]
    me = bpy.data.meshes.new('t'); me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('t', me); S.collection.objects.link(o); solid(o, m); o.modifiers.new('n', 'WEIGHTED_NORMAL'); return o
def puck(r, h, m, at, b=.05):
    o = turned([(0, 0), (r - b, 0), (r - b * .3, b * .3), (r, b), (r, h - b), (r - b * .3, h - b * .3), (r - b, h), (0, h)], m); o.location = at; return o
def block(w, d, h, m, at, rz=0, b=.09):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (w, d, h); bpy.ops.object.transform_apply(scale=True)
    q = o.modifiers.new('b', 'BEVEL'); q.width = b; q.segments = 6; solid(o, m); o.modifiers.new('n', 'WEIGHTED_NORMAL'); o.location = (at[0], at[1], at[2] + h / 2); o.rotation_euler = (0, 0, math.radians(rz)); return o
def paper(img, w, h):
    # the screenshot, lit from behind so it keeps its own colours, with a little of the room's light on top
    m = bpy.data.materials.new('pic'); m.use_nodes = True; t = m.node_tree; n = t.nodes; p = n['Principled BSDF']
    co = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); tx = n.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(img); tx.extension = 'EXTEND'; tx.interpolation = 'Cubic'
    iw, ih = tx.image.size; s = ih / iw * w; mp.inputs['Scale'].default_value = (1 / w, 1 / s, 1); mp.inputs['Location'].default_value = (.5, 1 - h / 2 / s, 0)
    t.links.new(co.outputs['Object'], mp.inputs['Vector']); t.links.new(mp.outputs['Vector'], tx.inputs['Vector'])
    dim = n.new('ShaderNodeMix'); dim.data_type = 'RGBA'; dim.inputs[0].default_value = .82; dim.inputs[7].default_value = (0, 0, 0, 1)
    t.links.new(tx.outputs['Color'], dim.inputs[6]); t.links.new(dim.outputs[2], p.inputs['Base Color'])
    t.links.new(tx.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = .84; p.inputs['Roughness'].default_value = .6; p.inputs['Specular IOR Level'].default_value = .1
    return m
SW, SH = 5.7, 2.72
def screen(k, x=-.5, body=W, dots=True):
    H_ = SH + .78; z = -2.02 + H_ / 2 + .02
    bar(SW + .36, H_, body, x, z, .3, .5, .24)
    top = z + H_ / 2
    for i in range(3): shape([ring(.1, 24)], U if i == 0 else L, .04, .08, .025, (x - SW / 2 + .12 + i * .29, top - .3))
    bar(1.9, .2, L, x + .1, top - .3, .05, .06, .1, b=.02)
    shape([rr(SW, SH, .12)], paper(f'screens/tex-{k}.png', SW, SH), .03, .05, .008, (x, z - H_ / 2 + .18 + SH / 2))
def tick(m, s=1, at=(0, 0), y=-.5, d=.24, t=.3):
    P = lambda x, z: (at[0] + x * s, at[1] + z * s)
    line(P(-.5, -.02), P(-.12, -.4), t * s, m, y, d); line(P(-.12, -.4), P(.55, .4), t * s, m, y + .012, d)
def ipacio():
    # books that add up: growing stacks of coins
    screen('ipacio')
    for x, y, n, m in ((1.62, -1.5, 3, W), (2.5, -1.15, 6, U), (3.28, -1.7, 2, W)):
        for i in range(n): puck(.44, .2, L if (i == n - 1 and m is W) else m, (x + .03 * ((i * 7) % 3 - 1), y + .02 * ((i * 5) % 3 - 1), -2.02 + i * .212))
    b = set(bpy.data.objects); shape([ring(.55)], N, 0, .2, .05); shape([ring(.4)], W, -.1, .08, .02); [bar(.12, h, U, x, -.22 + h / 2, -.17, .08, .03, b=.02) for x, h in ((-.17, .2), (0, .32), (.17, .46))]
    mv(b, (2.52, -1.15, -.16), 12, .95)
def ledgersync():
    # two sides kept in step: arrows running round a checked entry
    screen('ledgersync')
    b = set(bpy.data.objects)
    def arc(a0, a1, m):
        R, r = 1.5, 1.02; n = 30; a = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]; q = (R + r) / 2; e = a[-1]; t = (-math.sin(e), math.cos(e)); u = (math.cos(e), math.sin(e))
        P = [(R * math.cos(x), R * math.sin(x)) for x in a] + [((R + .3) * u[0], (R + .3) * u[1]), (q * u[0] + .82 * t[0], q * u[1] + .82 * t[1]), ((r - .3) * u[0], (r - .3) * u[1])] + [(r * math.cos(x), r * math.sin(x)) for x in reversed(a)]
        shape([P], m, 0, .46, .06)
    arc(20, 155, U); arc(200, 335, N); shape([ring(.78)], W, 0, .4, .07); tick(U, .8, (0, 0), -.28, .2)
    mv(b, (2.45, -1.1, -.93), 0, .72)
def stackx():
    # a stack, literally
    screen('stackx')
    for i, (m, r) in enumerate(((N, 8), (W, 24), (U, 40), (W, 56))): block(1.62 - i * .1, 1.62 - i * .1, .36, m, (2.55, -1.3, -2.02 + i * .375), r, .1)
def bookify():
    # the till: a receipt coming out of the printer, and the card that paid
    screen('bookify')
    block(1.7, 1.25, 1.0, N, (2.45, -1.25, -2.02), 0, .16); block(1.25, .3, .1, L, (2.45, -1.25, -1.05), 0, .04)
    b = set(bpy.data.objects); w, h = 1.0, 1.75; zz = [(-w / 2, 0), (w / 2, 0), (w / 2, h)] + [(w / 2 - w * i / 10, h + (.09 if i % 2 else 0)) for i in range(1, 10)] + [(-w / 2, h)]
    shape([zz], W, 0, .07, .015); bar(.5, .11, N, -.13, 1.45, -.05, .04, .03, b=.01)
    for i in range(3): bar(.42, .08, L, -.17, 1.18 - i * .2, -.05, .04, .03, b=.01); bar(.18, .08, L, .29, 1.18 - i * .2, -.05, .04, .03, b=.01)
    bar(.72, .2, U, 0, .5, -.05, .05, .05, b=.015); mv(b, (2.45, -1.22, -1.06), 0, 1)
    for i in range(3): shape([ring(.085, 24)], U if i == 0 else L, -1.9, .06, .02, (2.05 + i * .28, -1.66))
    b = set(bpy.data.objects); bar(1.25, .8, W, 0, 0, 0, .09, .1, b=.03); bar(1.25, .18, N, 0, .17, -.05, .03, .01, b=.005); bar(.26, .18, L, -.38, -.18, -.06, .03, .03, b=.01); mv(b, (1.12, -1.75, -1.5), 14, .95)
def capy7():
    # the fleet
    screen('capy7')
    b = set(bpy.data.objects)
    bar(2.25, 1.5, W, -.45, .52, 0, 1.15, .1, b=.06); bar(1.5, .2, U, -.45, .62, -.58, .06, .04, b=.02); bar(.9, .14, L, -.75, .28, -.58, .06, .04, b=.02)
    shape([[(.8, -.3), (2.0, -.3), (2.0, .32), (1.72, .5), (1.5, 1.08), (.8, 1.08)]], U, 0, 1.1, .08)
    shape([[(1.05, .46), (1.62, .46), (1.42, .92), (1.05, .92)]], L, -.56, .06, .02); bar(3.5, .2, N, .25, -.32, 0, .95, .06); bar(.1, .2, W, 1.98, .02, -.35, .16, .03, b=.02)
    for x in (-1.1, -.42, 1.42):
        for y in (-.47, .47): shape([ring(.37)], N, y, .28, .07, (x, -.46)); shape([ring(.17)], W, y - .13, .08, .02, (x, -.46))
    mv(b, (1.98, -1.5, -1.35), 0, .8)
def skuidpay():
    # payment confirmed, on the merchant's phone
    screen('skuidpay')
    b = set(bpy.data.objects)
    bar(1.5, 2.75, N, 0, 0, 0, .26, .26, b=.08); bar(1.28, 2.5, W, 0, 0, -.12, .06, .17, b=.02); bar(.4, .09, N, 0, 1.12, -.16, .04, .04, b=.01)
    shape([ring(.43)], U, -.2, .16, .05, (0, .38)); tick(W, .5, (0, .38), -.31, .1); bar(.85, .15, N, 0, -.32, -.17, .05, .06, b=.015); bar(.6, .11, L, 0, -.58, -.17, .05, .05, b=.015); bar(1.0, .28, U, 0, -.98, -.18, .08, .1, b=.02)
    mv(b, (2.35, -1.1, -.62), 7, .98)
    for i in range(3): puck(.4, .19, U if i != 1 else L, (3.42, -1.55 + .03 * i, -2.02 + i * .2))
def made():
    # an idea on the left, the product it turned into on the right
    src = open('icons.py').read(); b = set(bpy.data.objects); idea(); mv(b, (-3.1, 0, -.1), -8, .86)
    for i in range(3): block(.42 + i * .1, .42 + i * .1, .42 + i * .1, (L, W, U)[i], (-1.25 + i * .78, -.5, -2.02), 12)
    b = set(bpy.data.objects); bar(3.5, 2.7, W, 0, 0, .3, .4, .22); bar(3.4, .1, L, 0, .92, .08, .06, .02, b=.01)
    for i in range(3): shape([ring(.085, 24)], U if i == 0 else L, .07, .08, .02, (-1.48 + i * .26, 1.13))
    bar(1.3, 1.5, L, -.85, -.08, .07, .12, .1); shape([star(.5, .2)], W, -.02, .12, .02, (-.85, -.08), inset=0); bar(1.3, .22, N, .78, .5, .07, .1, .08); bar(1.05, .15, L, .65, .15, .07, .1, .06); bar(1.2, .15, L, .72, -.12, .07, .1, .06); bar(1.15, .4, U, .7, -.62, .05, .16, .12)
    mv(b, (2.75, .2, -.6), 0, 1)
    b = set(bpy.data.objects); bar(1.05, 1.95, N, 0, 0, 0, .22, .2, b=.06); bar(.89, 1.76, W, 0, 0, -.1, .05, .13, b=.02); bar(.66, .6, U, 0, .4, -.14, .06, .08, b=.02); bar(.66, .12, N, 0, -.1, -.14, .05, .05, b=.015); bar(.5, .1, L, -.08, -.32, -.14, .05, .04, b=.015)
    mv(b, (4.55, -1.0, -1.0), 0, 1)

S.cycles.samples = SMP
for n in todo:
    for o in list(bpy.data.objects):
        if o.type in ('MESH', 'CURVE', 'EMPTY') and o is not g: bpy.data.objects.remove(o)
    if n == 'made': cam((-4.2, -19, 5.0), (.6, 0, -.25), 100, 1500 * SC, 760 * SC)
    else: cam((-4.6, -19, 4.6), (.16, 0, -.42), 128, 1320 * SC, 840 * SC)
    globals()[n](); go('ws-' + n)
