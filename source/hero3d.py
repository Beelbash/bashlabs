# Renders: the hero wall of blocks (wide, tall) and the tumbling boxes (cube, brick).
import bpy,sys,math,random,os
from mathutils import Vector
what=sys.argv[1];scale=float(sys.argv[2]) if len(sys.argv)>2 else 1
part=[int(v) for v in sys.argv[3].split('/')] if len(sys.argv)>3 else [0,1]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True
S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.cycles.max_bounces=4
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
def mat(n,c,r=.38):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
def box(loc,dim,m,bev=.055):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=dim;bpy.ops.object.transform_apply(scale=True);o.location=loc
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4
    for f in o.data.polygons:f.use_smooth=True
    o.modifiers.new('n','WEIGHTED_NORMAL');o.data.materials.append(m);return o
def area(loc,tgt,size,e,c):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cam(loc,tgt,lens,rx,ry):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.camera=o
    S.render.resolution_x=int(rx*scale);S.render.resolution_y=int(ry*scale)
def go(n):S.render.filepath=f'renders/{n}.png';bpy.ops.render.render(write_still=True)
os.makedirs('r',exist_ok=True)
if what in('wide','tall'):
    random.seed(11);S.cycles.samples=64
    bg.inputs[0].default_value=(.8,.88,1,1);bg.inputs[1].default_value=.55
    M=mat('m',(.8,.8,.8),.6)
    hw,hh=(8,5) if what=='wide' else (3.4,6.6)      # half size of the view, in block rows
    smooth=lambda a,b,v:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-a)/(b-a))))
    z=-hh-1
    while z<hh+1:
        x=-hw-2-random.random()*2
        while x<hw+2:
            wd=random.choice([.95,.95,1.5,2.4,2.4]);cx,cz=x+wd/2,z+.5
            # calm behind the headline and under the mascot, deeper towards the edges
            if what=='wide':k=smooth(3.0,8.2,abs(cx))*(1-.75*smooth(1.2,4.6,-cz))
            else:k=.6*smooth(1.7,3.2,abs(cx))+.55*smooth(3.2,6.4,cz)+.2*smooth(3.4,6.4,-cz)
            d=.06+k*random.choice([0,.4,1,1.9,2.8])+random.random()*.05
            box((cx,-d/2,cz),(wd-.012,d+.4,.988),M,.03);x+=wd
        z+=1
    D=22;cam((0,-D,0),(0,0,0),36*D/(2*hh),hw*300,hh*300)
    area((-13,-13,13),(0,0,0),4,2500,(1,1,1));area((0,-20,1),(0,0,0),16,620,(1,1,1))
    go('wall-'+what)
else:
    S.cycles.samples=48;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
    bg.inputs[0].default_value=(.56,.71,1,1);bg.inputs[1].default_value=.75
    blue=what=='cube';m=mat('b',(.016,.10,.86),.3) if blue else mat('w',(.89,.91,1))
    o=box((0,0,0),(1,1,1) if blue else (1.75,1,1),m,.06)
    n,turn=(24,90) if blue else (40,180);r=1.74 if blue else 2.46
    area((-7,-8,11),(0,0,0),5,1500,(1,.99,.97));area((8,-7,5),(0,0,0),6,300,(.75,.86,1))
    D=15;p=200 if blue else 280;cam((-6,-D*.87,4.6),(0,0,0),36*15.1/r,p,p)
    for i in range(part[0],n,part[1]):
        o.rotation_euler=(0,math.radians(turn*i/n),0);go(f'{what}-{i:02d}')
