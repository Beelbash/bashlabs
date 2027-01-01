# 3D icons that show what each card is about: python icons.py name name ...
import bpy,sys,math
names=sys.argv[1:]
sys.argv=['x','p1']
exec(open('blocks.py').read().split("if what in('layers','full'):")[0])
g.hide_render=True;S.cycles.samples=72
N=mat('n',(.010,.018,.062),.35);L=mat('l',(.33,.56,1),.4);U.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.012,.11,.86,1)
GL=mat('gl',(.55,.76,1),.1);GL.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.45
def shape(loops,m,y=0,d=.4,b=.05,at=(0,0),rot=0,inset=1):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max(d/2-b,0);c.bevel_depth=b;c.bevel_resolution=4;c.offset=-b*inset
    for pts in loops:
        s=c.splines.new('POLY');s.points.add(len(pts)-1);s.use_cyclic_u=True
        for p,(x,z) in zip(s.points,pts):p.co=(x,z,0,1)
    o=bpy.data.objects.new('c',c);S.collection.objects.link(o)
    from mathutils import Matrix
    o.matrix_world=Matrix.Translation((at[0],y,at[1]))@Matrix.Rotation(math.radians(-rot),4,'Y')@Matrix.Rotation(math.pi/2,4,'X')
    c.materials.append(m);return o
def rr(w,h,r,cx=0,cz=0):
    P=[]
    for sx,sz,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(9):
            a=math.radians(a0+i*11.25);P.append((cx+sx*(w/2-r)+r*math.cos(a),cz+sz*(h/2-r)+r*math.sin(a)))
    return P
def ring(r,n=64,cx=0,cz=0):return [(cx+r*math.cos(2*math.pi*i/n),cz+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def bar(w,h,m,x=0,z=0,y=0,d=.4,r=.1,rot=0,b=.05):return shape([rr(w,h,r)],m,y,d,b,(x,z),rot)
def line(a,b_,t,m,y=0,d=.35):
    dx,dz=b_[0]-a[0],b_[1]-a[1];return bar(math.hypot(dx,dz)+t,t,m,(a[0]+b_[0])/2,(a[1]+b_[1])/2,y,d,t*.3,math.degrees(math.atan2(dz,dx)))
def star(r,k=.13,n=14,cx=0,cz=0):
    # four-point star with curved sides
    P=[]
    for q in range(4):
        a=q*math.pi/2;p0=(math.cos(a)*r,math.sin(a)*r);p2=(math.cos(a+math.pi/2)*r,math.sin(a+math.pi/2)*r);c=(math.cos(a+math.pi/4)*r*k,math.sin(a+math.pi/4)*r*k)
        for i in range(n):
            t=.035+i/(n-1)*.93;P.append((cx+(1-t)**2*p0[0]+2*t*(1-t)*c[0]+t*t*p2[0],cz+(1-t)**2*p0[1]+2*t*(1-t)*c[1]+t*t*p2[1]))
    return P
def solid(o,m):
    for f in o.data.polygons:f.use_smooth=True
    o.data.materials.append(m);return o
def strategy():
    for i,h in enumerate((.95,1.75,2.55)):bar(1.24,h,W,-1.35+i*1.3,-2+h/2,0,1.5,.08)
    bar(.17,1.95,N,1.02,1.42,-.05,.17,.05);shape([[(0,.62),(1.25,.12),(0,-.4)]],U,-.05,.26,.05,(1.08,1.75))
def design():
    bar(3.9,3.2,W,-.1,.25,0,.5,.28);bar(3.3,.2,L,-.1,1.42,-.3,.14,.08);bar(1.45,1.45,L,-1.0,.25,-.3,.18,.14)
    bar(1.5,.24,N,.8,.8,-.3,.14,.1);bar(1.1,.24,L,.6,.35,-.3,.14,.1);bar(1.5,.5,U,.8,-.3,-.34,.26,.16)
    shape([[(0,0),(0,-2.05),(.5,-1.6),(.85,-2.35),(1.25,-2.17),(.92,-1.43),(1.55,-1.38)]],N,-.95,.36,.07,(.75,-.15))
def web():
    bar(4,3.4,N,0,0,0,.5,.3);bar(4.1,.82,W,0,1.32,-.08,.72,.28)
    for i in range(3):shape([ring(.13,24)],U if i==0 else L,-.48,.12,.03,(-1.5+i*.42,1.32))
    for s in(-1,1):
        line((s*.75,.42),(s*1.35,-.35),.3,W,-.4);line((s*1.35,-.35),(s*.75,-1.12),.3,W,-.385)
    line((-.24,-1.15),(.24,.45),.3,U,-.42)
def brand():
    bar(2.5,3.3,L,-.75,.05,.55,.3,.26,22);bar(2.5,3.3,U,-.25,.1,.2,.3,.26,9);bar(2.6,3.4,W,.45,-.05,-.18,.34,.26,-6)
    B2=[(0,4,2.4),(2.4,3,.92),(0,2,2.4),(2.4,1,.92),(.88,0,1.52),(-.95,0,.95)];s=.42;a=math.radians(-6)
    for i,(x,z,w) in enumerate(B2):
        px=(x+w/2-1.19)*s;pz=(z+.5-2.5)*s;bar(w*s,s,U if i==5 else N,.45+px*math.cos(a)-pz*math.sin(a),-.05+px*math.sin(a)+pz*math.cos(a),-.45,.24,.03,-6,.03)
def motion():
    bar(3.9,2.5,W,0,-.75,0,.6,.24);shape([[(-.55,.75),(.85,0),(-.55,-.75)]],U,-.45,.36,.09,(-.05,-.75))
    def arm(z,rot,ox,oz,flip):
        a=math.radians(rot);bar(3.9,.66,N,ox,oz,0,.6,.12,rot)
        for i in range(4):
            t=-1.4+i*.95;sk=.2*flip;c=[(t-.22+sk,.27),(t+.22+sk,.27),(t+.22-sk,-.27),(t-.22-sk,-.27)];shape([c],W,-.33,.12,.02,(ox,oz),rot)
    arm(0,0,0,.86,1);arm(0,14,.06,1.98,-1)
def ai():
    bar(3,3,W,0,0,0,.6,.34)
    for i in(-.85,0,.85):
        for s in(-1,1):bar(.3,.75,N,i,s*1.72,.05,.28,.07);bar(.75,.3,N,s*1.72,i,.05,.28,.07)
    shape([star(1.38,.2)],U,-.45,.4,.035,inset=0);
    shape([star(.45,.2)],L,-.45,.26,.03,(.95,.98),inset=0)
def idea():
    # the glass is one turned profile, so the round part flows into the neck
    pr=[(1.34*math.sin(math.radians(a)),.62+1.34*math.cos(math.radians(a))) for a in range(0,121,5)];e=pr[-1]
    for i in range(1,13):
        t=i/12;p1=(e[0]-.27,e[1]-.47);p2=(.62,-.72);p3=(.6,-1.08);pr.append(((1-t)**3*e[0]+3*t*(1-t)**2*p1[0]+3*t*t*(1-t)*p2[0]+t**3*p3[0],(1-t)**3*e[1]+3*t*(1-t)**2*p1[1]+3*t*t*(1-t)*p2[1]+t**3*p3[1]))
    K=64;V=[(r*math.cos(2*math.pi*k/K),r*math.sin(2*math.pi*k/K),z) for r,z in pr for k in range(K)];F=[(i*K+k,(i+1)*K+k,(i+1)*K+(k+1)%K,i*K+(k+1)%K) for i in range(len(pr)-1) for k in range(K)]
    me=bpy.data.meshes.new('b');me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new('b',me);S.collection.objects.link(o);solid(o,U)
    for i,(r,m) in enumerate(((.68,W),(.66,W),(.42,N))):
        bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=.32,location=(0,0,-1.22-i*.36));o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.09;b.segments=5;b.limit_method='ANGLE';solid(o,m)
    for a in(0,45,90,135,180):
        x,z=math.cos(math.radians(a)),math.sin(math.radians(a));bar(.5,.24,L,x*1.95,.62+z*1.78,0,.24,.09,a)
def clarity():
    a=math.radians(-45);line((.95,-.75),(1.95,-1.75),.62,N,0,.62)
    shape([ring(1.62),ring(1.18)[::-1]],U,0,.6,.1,(-.3,.42));shape([ring(1.25)],L,.1,.1,.02,(-.3,.42));bar(1.05,.44,W,-.42,.66,-.12,.3,.06);bar(.44,.44,U,-.72,.16,-.12,.3,.06);bar(.44,.44,W,-.06,.16,-.12,.3,.06)
def craft():
    r=bar(4.6,1.05,W,0,0,.32,.3,.12,45)
    a=math.radians(45)
    for i in range(9):
        t=-1.9+i*.475;h=.5 if i%2==0 else .3;n=.46-h/2;bar(.1,h,N,t*math.cos(a)-n*math.sin(a),t*math.sin(a)+n*math.cos(a),.13,.1,.02,45,.02)
    a=math.radians(-45);P=lambda t:(t*math.cos(a),t*math.sin(a))
    bar(2.7,.8,U,*P(-.05),-.35,.62,.08,-45);bar(.42,.8,W,*P(-1.65),-.35,.62,.06,-45);bar(.5,.8,L,*P(-2.05),-.35,.62,.16,-45)
    shape([[(0,.4),(.55,.19),(.55,-.19),(0,-.4)]],W,-.35,.5,.04,P(1.32),-45);shape([[(0,.2),(.42,0),(0,-.2)]],N,-.35,.34,.03,P(1.86),-45)
def works():
    P=[];n=8
    for i in range(n):
        for da,r in((-15,1.55),(-10.5,2.05),(10.5,2.05),(15,1.55)):
            q=math.radians(i*360/n+da);P.append((r*math.cos(q),r*math.sin(q)))
    shape([P],U,0,.7,.08);shape([ring(1.18)],W,-.36,.3,.07);line((-.5,-.02),(-.12,-.4),.28,N,-.6,.24);line((-.12,-.4),(.55,.4),.28,N,-.585,.24)
def quote():
    for i,m in enumerate((W,U)):
        x=-1.95+i*2.1;shape([[(0,-1.3),(0,.2),(.75,1.45),(1.55,1.45),(1.05,.3),(1.75,.3),(1.75,-1.3)]],m,0,.8,.1,(x,-.05))
def phone():
    # a handset: a curved grip with an ear piece and a mouth piece
    n=24;R,r=2.35,1.62;c=(-1.35,0)
    q=[math.radians(-58+116*i/n) for i in range(n+1)];P=[(c[0]+R*math.cos(a),R*math.sin(a)) for a in q]+[(c[0]+r*math.cos(a),r*math.sin(a)) for a in q[::-1]]
    rot=lambda x,z,d=-48:(x*math.cos(math.radians(d))+z*math.sin(math.radians(d))*-1,x*math.sin(math.radians(d))+z*math.cos(math.radians(d)))
    # turned so that it leans like a call icon
    d=-135;shape([[rot(x,z,d) for x,z in P]],U,0,.8,.12)
    for k in(-1,1):
        x,z=rot(-.42,k*1.78,d);bar(1.3,.98,U,x,z,-.05,1.0,.24,d);x,z=rot(-1.12,k*1.78,d);bar(.3,.98,W,x,z,-.05,1.0,.12,d)
    for i,w in enumerate((.75,1.35)):
        q=[math.radians(20+50*j/12) for j in range(13)];P=[(w*math.cos(a)+w*.0,w*math.sin(a)) for a in q]+[((w-.26)*math.cos(a),(w-.26)*math.sin(a)) for a in q[::-1]];shape([[(x+.35,z+.45) for x,z in P]],L if i else N,-.05,.34,.05)
def pin():
    bar(3.3,.5,W,0,-1.95,0,2.3,.14);bar(1.5,.16,L,0,-1.64,-.1,1.1,.05)
    R=1.42;cz=.72;t=-1.62;a0=math.asin(R/(cz-t));P=[(R*math.cos(a),cz+R*math.sin(a)) for a in [-a0+(math.pi+2*a0)*i/48 for i in range(49)]]+[(-.06,t),(.06,t)]
    shape([P],U,0,.8,.13);shape([ring(.62,48,0,cz)],W,-.44,.26,.07)
def ball(x,y,z,r,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=(x,y,z));solid(bpy.context.object,m)
def body(x,y,k,m,z=0):
    # a simple person: a round head over a rounded shoulder shape
    ball(x,y-.02,z+.98*k,.56*k,m);r=.26*k;P=[(.92*k*math.cos(a),.98*k*math.sin(a)) for a in [math.pi*i/24 for i in range(25)]]
    P+=[(-.92*k+r+r*math.cos(a),-.12*k-r*(-1)*0+r*math.sin(a)) for a in [math.pi+math.pi/2*i/6 for i in range(7)]]+[(.92*k-r+r*math.cos(a),-.12*k+r*math.sin(a)) for a in [-math.pi/2+math.pi/2*i/6 for i in range(7)]]
    shape([[(px,pz-.92*k+z) for px,pz in P]],m,y,.8*k,.14*k,(x,0))
def people():
    # the four of us, one in blue
    body(-.95,1.1,1.05,N,1.0);body(1.0,1.1,1.05,L,1.0)
    body(-1.35,-.4,1.15,W,-.75);body(.95,-.6,1.25,U,-.75)
def joined():
    # two blocks that lock into each other
    def knob(cx,cz,r,a0,a1,n=18):return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    a=[(-2.15,-1.35),(0,-1.35)]+knob(.38,0,.56,-132,132)+[(0,1.35),(-2.15,1.35)]
    b=[(.1,-1.35),(2.25,-1.35),(2.25,1.35),(.1,1.35)]+knob(.38,0,.66,128,-128)
    shape([a],U,0,.9,.1);shape([b],W,.02,.9,.1)
    line((-1.62,.55),(-1.62,-.55),.01,L,0) if 0 else None
    shape([[(0,0),(0,-.95),(.25,-.72),(.42,-1.08),(.62,-.98),(.45,-.64),(.76,-.62)]],W,-.52,.2,.04,(-1.55,.5))
    for q in(-1,1):line((1.45+q*.2,.42),(1.45+q*.48,0),.17,N,-.5,.2);line((1.45+q*.48,0),(1.45+q*.2,-.42),.17,N,-.49,.2)
def target():
    for i,(r,m) in enumerate(((1.95,W),(1.42,U),(.92,W),(.42,U))):shape([ring(r)],m,-.16*i,.5,.08,(-.2,-.1))
    line((0,.1),(1.75,1.85),.22,N,-1.0,.22);shape([[(0,0),(.1,.75),(.62,1.27),(.62,.62),(1.27,.62),(.75,.1)]],L,-1.0,.2,.04,(1.35,1.45))
def money():
    for x,n,m in((-1.5,2,W),(0,4,L),(1.5,6,U)):
        for i in range(n):
            bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.72,depth=.46,location=(x,0,-1.75+i*.5));o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.1;b.segments=5;b.limit_method='ANGLE';solid(o,m)
    line((-1.9,.35),(-.45,1.35),.2,N,-.1,.2);shape([[(0,.42),(.72,0),(0,-.42)]],N,-.1,.24,.05,(-.5,1.45),34)
def grow():
    # launched, and still being improved: a rocket inside a turning arrow
    q=[math.radians(118+284*i/56) for i in range(57)];P=[(2.1*math.cos(a),2.1*math.sin(a)) for a in q]+[(1.66*math.cos(a),1.66*math.sin(a)) for a in q[::-1]];shape([P],W,0,.5,.09)
    e=q[-1];shape([[(0,.68),(.92,0),(0,-.68)]],U,-.02,.56,.07,(1.88*math.cos(e),1.88*math.sin(e)),math.degrees(e)+90)
    B=[(0,1.35),(.34,.9),(.48,.3),(.42,-.55),(-.42,-.55),(-.48,.3),(-.34,.9)];shape([B],U,-.3,.6,.12,(-.05,-.1),-28)
    shape([ring(.2)],W,-.68,.14,.04,(-.05+.3*math.sin(math.radians(28)),-.1+.3*math.cos(math.radians(28))))
    a=math.radians(-28)
    for s in(-1,1):shape([[(0,.45),(s*.42,-.25),(0,-.1)][::s]],N,-.25,.3,.04,(-.05+s*.4*math.cos(a)+.45*math.sin(a),-.1+s*.4*math.sin(a)-.45*math.cos(a)),-28)
    bar(.34,.42,L,-.05+.85*math.sin(a),-.1-.85*math.cos(a),-.28,.3,.1,-28)
cam((-5.2,-19,5.4),(0,0,0),95,384,384)
S.camera.data.lens=122
for n in names:
    for o in list(bpy.data.objects):
        if o.type in('MESH','CURVE') and o is not g:bpy.data.objects.remove(o)
    globals()[n]();go('ic-'+n)
