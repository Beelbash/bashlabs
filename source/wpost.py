# tint the floor shadows, fade them at the edges, save ws-*.webp and made.webp
from PIL import Image
import numpy as np,os
for n,tint in dict(ipacio=(.10,.29,.72),ledgersync=(.10,.29,.72),stackx=(.10,.29,.72),bookify=(.02,.07,.32),capy7=(.10,.29,.72),skuidpay=(.10,.29,.72),made=(.01,.02,.06)).items():
    f=f'renders/ws-{n}.png'
    raw=np.array(Image.open(f).convert('RGBA')).astype(np.float32)/255;al=raw[...,3:];h,w=al.shape[:2]
    sh=np.clip((.30-raw[...,:3].max(2,keepdims=True))/.2,0,1)*np.clip((.98-al)/.06,0,1)
    out=raw.copy();out[...,:3]=raw[...,:3]*(1-sh)+np.array(tint)*sh;out[...,3:]=al*(1-(.42 if n not in('bookify','made') else .2)*sh)
    x=np.linspace(0,1,w)[None,:,None];y=np.linspace(0,1,h)[:,None,None];st=lambda e:np.clip(e,0,1)**2*(3-2*np.clip(e,0,1))
    e=st(np.minimum(x,1-x)/.1)*st((1-y)/.14)*st(y/.1);out[...,3:]=np.where(al<.97,out[...,3:]*e,out[...,3:])
    im=Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8),'RGBA')
    if n=='made': im=im.crop((int(w*.02),int(h*.05),int(w*.83),int(h*.86)))
    im.save(f'../img/{"made" if n=="made" else "ws-"+n}.webp',quality=86)
    print(n,im.size,im.getbbox(),os.path.getsize(f'../img/{"made" if n=="made" else "ws-"+n}.webp'))
