# pack the trimmed frames of arm3d.py and small box sheets into mascot-arm.js
import json,io,base64,os,numpy as np
from PIL import Image
M=json.load(open('/tmp/w/arm3/meta.json'));n=len(M['grip']);X0,Y0=520,-60;fr=[];W=2560
items=[]
for l in 'ab':
    for i in range(n):
        f=f'/tmp/w/arm3/{l}{i:03d}.png' if 0 else f'/tmp/w/arm3/{l}{i:02d}.png'
        if not os.path.exists(f):continue
        im=Image.open(f).convert('RGBA');a=np.array(im);al=a[...,3].astype(float);a[...,3]=np.where(al<250,np.clip((al-9)*250/241,0,250),al).astype(np.uint8);a[a[...,3]<3]=0
        if l=='b':                                                    # only the part that can lie over the box
            g=M['grip'][i];q=np.radians(g[2]-90);k_=im.width/680;yy,xx=np.mgrid[0:im.height,0:im.width];a[np.hypot(xx/k_+X0-g[0]-75*np.cos(q),yy/k_+Y0-g[1]-75*np.sin(q))>140]=0
        im=Image.fromarray(a).resize((int(im.width*.87),int(im.height*.87)),Image.LANCZOS);b=im.getbbox()
        if b:items.append((l,i,im.crop(b),b));K=680/im.width
items.sort(key=lambda t:-t[2].height);x=y=h=0;pos=[]
for l,i,im,b in items:
    if x+im.width+4>W:x=0;y+=h+4;h=0
    pos.append((l,i,im,b,x,y));x+=im.width+4;h=max(h,im.height)
H=y+h;S=Image.new('RGBA',(W,H));A=[None]*n;B=[None]*n
for l,i,im,b,x,y in pos:
    S.paste(im,(x,y));(A if l=='a' else B)[i]=[x,y,im.width,im.height,round(X0+b[0]*K,1),round(Y0+b[1]*K,1)]
# even colour behind the cut-out edges keeps the file small
z=Image.new('RGB',S.size,(60,70,110));z.paste(S,(0,0),S);S=Image.fromarray(np.dstack([np.array(z),np.array(S)[...,3]]))
def u(im,q):
    o=io.BytesIO();im.save(o,'WEBP',quality=q,alpha_quality=60,method=6);return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
d=dict(clips=M['clips'],grip=M['grip'],k=round(K,4),w=W,h=H,a=A,b=B,sheet=u(S,66))
for k,w in(('cube',900),('brick',1360)):
    im=Image.open(f'/tmp/site/img/toss-{k}.webp').convert('RGBA');d[k]=u(im.resize((w,im.height*w//im.width),Image.LANCZOS),80)
open('/tmp/site/mascot-arm.js','w').write('// The catching arm, every frame of it, made by source/arm3d.py and arm3post.py; and small pictures of the boxes it holds.\nwindow.MASCOT_ARM='+json.dumps(d)+';\n')
t=open('/tmp/w/mascot-art.pre5.js').read();h_,js=t.split('window.MASCOT=');a=json.loads(js.strip().rstrip(';'))
for k in('sleeve','open','spine','hw','openBox','shade'):a.pop(k,None)
open('/tmp/site/mascot-art.js','w').write(h_+'window.MASCOT='+json.dumps(a)+';\n')
print(W,H,[(k,len(d[k])//1024) for k in('sheet','cube','brick')],os.path.getsize('/tmp/site/mascot-art.js')//1024)
