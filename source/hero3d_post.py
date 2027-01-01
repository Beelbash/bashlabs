# Grades the grey wall render into the site's sky blues and lets it dissolve behind the headline and mascot.
import numpy as np,sys,glob
from PIL import Image
O=sys.argv[1]
def hexv(h):return np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
for n,size in(('wide',(2400,1500)),('tall',(1020,1980))):
    g=np.asarray(Image.open(f'renders/wall-{n}.png').convert('L').resize(size,3),float)/255
    H,W=g.shape;y,x=np.mgrid[0:H,0:W];u=x/W*2-1;v=y/H
    sky=np.stack([np.interp(v,[0,.45,1],[hexv(a)[c] for a in('#BFE0FF','#B2D2FF','#BEDDFF')]) for c in range(3)],-1)
    ramp=[(0,'#5E8BE8'),(.45,'#7FA9F4'),(.7,'#A3C6FD'),(.86,'#BCDBFF'),(1,'#E9F6FF')]
    wall=np.stack([np.interp(g,[p for p,_ in ramp],[hexv(h)[c] for _,h in ramp]) for c in range(3)],-1)
    if n=='wide':m=sm(.30,.80,np.hypot(u,(v-.42)*.55))*(1-.55*sm(.72,1,v))
    else:m=np.maximum(1.0*sm(.55,1.05,np.abs(u))*(1-sm(.1,.3,v)*.55),0)+.55*(1-sm(.0,.13,v));m=np.clip(m,0,.9)
    # soft light from the upper left, cooler on the right like the poster
    glow=np.exp(-((u+.75)**2/.5+(v-.0)**2/.35))[...,None]*.35;cool=np.exp(-((u-.95)**2/.35+(v-.1)**2/.5))[...,None]*.30
    o=sky+(wall-sky)*m[...,None];o=o+(hexv('#E6F6FF')-o)*glow;o=o+(hexv('#86A9EE')-o)*cool
    rng=np.random.default_rng(1);o+=rng.normal(0,.8,(H,W,1))
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(f'{O}/hero-{n}.webp',quality=82,method=6)
for n,cols in(('cube',6),('brick',8)):
    f=sorted(glob.glob(f'renders/{n}-??.png'))
    if len(f) not in(24,40):print(n,'only',len(f));continue
    im=[Image.open(a) for a in f];s=im[0].width;c=Image.new('RGBA',(s*cols,s*(len(f)//cols)))
    for i,a in enumerate(im):c.paste(a,(i%cols*s,i//cols*s))
    c.save(f'{O}/toss-{n}.webp',quality=86,method=6);print(n,c.size,[a.getbbox() for a in im][:4],min(a.getbbox()[0] for a in im),max(a.getbbox()[2] for a in im))
