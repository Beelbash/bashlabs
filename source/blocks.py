import bpy,sys,math
from mathutils import Vector
what=sys.argv[1]; scale=float(sys.argv[2]) if len(sys.argv)>2 else 1
# x0,z0,w  (units of one row height), measured from the logo
B=[(0,4,2.4),(2.4,3,.92),(0,2,2.4),(2.4,1,.92),(.88,0,1.52),(-.95,0,.95)]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=96;S.cycles.use_denoising=True
S.render.film_transparent=True;S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
S.cycles.max_bounces=5
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.56,.71,1,1);bg.inputs[1].default_value=.62
def mat(n,c,r=.38):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
W=mat('w',(.89,.91,1));U=mat('b',(.016,.10,.86),.3);G=mat('g',(.42,.66,1),.9)
def box(x,z,wd,m,y=0,d=1,h=1,s=1,ox=0,oy=0,oz=0,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object
    g=.0
    o.scale=(wd*s,d*s,h*s);bpy.ops.object.transform_apply(scale=True)
    o.location=(ox+(x+wd/2)*s,oy+y,oz+(z+h/2)*s)
    b=o.modifiers.new('b','BEVEL');b.width=.055*s;b.segments=5
    for f in o.data.polygons:f.use_smooth=True
    o.modifiers.new('n','WEIGHTED_NORMAL')
    if rot:o.rotation_euler=rot
    o.data.materials.append(m);return o
bpy.ops.mesh.primitive_plane_add(size=80);g=bpy.context.object;g.data.materials.append(G)
def area(loc,tgt,size,e,c):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-7,-8,11),(1.2,0,2),5,1500,(1,.99,.97));area((8,-7,5),(1.2,0,2),6,260,(.75,.86,1))
def cam(loc,tgt,lens,rx,ry):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.camera=o
    S.render.resolution_x=int(rx*scale);S.render.resolution_y=int(ry*scale)
def go(n):S.render.filepath=f'renders/{n}.png';bpy.ops.render.render(write_still=True)
if what in('layers','full'):
    cam((-2.6,-15,5.1),(1.75,0,2.35),88,1700,1200)
    obs=[box(x,z,wd,U if i==5 else W) for i,(x,z,wd) in enumerate(B)]
    if what=='full':
        g.is_shadow_catcher=True;go('full')
    else:
        g.is_shadow_catcher=True
        for o in obs:o.visible_camera=False
        go('shadow')
        g.is_shadow_catcher=False;g.visible_camera=False
        for i,o in enumerate(obs):
            for q in obs:q.hide_render=q is not o
            o.visible_camera=True
            for n,m in(('w',W),('b',U)):
                o.data.materials[0]=m;go(f'{n}{i}')
            o.visible_camera=False
elif what[0]=='t':
    g.hide_render=True
    g.is_shadow_catcher=True
    cam((-4.2,-19,6.6),(3.3,0,2.05),66,1000,900)
    L={'B':(3.35,[(x,z,w_,1,i==5) for i,(x,z,w_) in enumerate(B)]),
       'I':(.98,[(0,0,.98,2.96,0),(0,3,.98,2,0)]),
       'U':(3,[(0,1.02,.95,3.98,0),(2.05,1.02,.95,3.98,0),(0,0,3,1,0)]),
       'A':(3,[(0,4.02,3,.98,0),(0,0,.95,4,0),(2.05,0,.95,4,0),(.97,1.7,1.06,.95,1)]),
       'H':(3,[(0,0,.95,5,0),(2.05,0,.95,5,0),(.97,2,1.06,.95,1)])}
    # tua2: the second UA on the team page carries its blue block at the foot of the U
    if what=='tua2':L['U']=(3,[(0,1.02,.95,3.98,0),(2.05,1.02,.95,3.98,0),(0,0,.95,1,1),(.97,0,2.03,1,0)]);L['A']=(3,L['A'][1][:3]+[(.97,1.7,1.06,.95,0)])
    w1=what[1:].rstrip('2').upper();tot=sum(L[c][0] for c in w1)+.75;x0=3.3-tot/2+(.45 if w1[0]=='B' else 0)
    for c in w1:
        for (x,z,wd,h,bl) in L[c][1]:box(x,z,wd,U if bl else W,h=h,ox=x0)
        x0+=L[c][0]+.75
    go(what)
else:
    g.is_shadow_catcher=True
    T={'p1':((1.25,0,.55),105),'p2':((1.3,-.1,.0),88),'p3':((1.3,0,1.75),82),'p4':((.6,0,1.75),66)}[what]
    cam((-6,-13.5,7.2) if what!='p4' else (-2.5,-15,6),T[0],T[1],1000,760)
    def logo(s,ox,oy):
        for i,(x,z,wd) in enumerate(B):box(x,z,wd,U if i==5 else W,s=s,ox=ox,oy=oy)
    if what=='p1':
        box(-.5,0,1.5,U,h=1.5,d=1.5,ox=1)
        # a magnifying glass studying the block
        c0=Vector((2.05,-1.5,1.35));face=(Vector((-6,-13.5,7.2))-c0).to_track_quat('Z','Y')
        NV=mat('nv',(.010,.018,.062),.35)
        bpy.ops.mesh.primitive_torus_add(major_radius=.78,minor_radius=.13,major_segments=72,minor_segments=20,location=c0,rotation=face.to_euler());o=bpy.context.object;o.data.materials.append(W)
        for f in o.data.polygons:f.use_smooth=True
        dn=face@Vector((.62,-.78,0));bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.15,depth=1.15,location=c0+dn*1.42,rotation=dn.to_track_quat('Z','Y').to_euler());o=bpy.context.object;o.data.materials.append(NV);b=o.modifiers.new('b','BEVEL');b.width=.06;b.segments=5;b.limit_method='ANGLE'
        for f in o.data.polygons:f.use_smooth=True
    if what=='p2':
        # the pieces laid out flat on the floor, in plan
        for i,(x,z,wd) in enumerate(B):
            box(x*1.12,0,wd,U if i==5 else W,d=.92,h=.34,oy=(z-2)*1.08,ox=.05)
    if what=='p3':logo(.82,.1,0)
    if what=='p4':logo(.32,-2.9,0);logo(.56,-.75,0);logo(.88,2.25,0)
    go(what)
