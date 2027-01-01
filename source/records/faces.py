# Mascot expressions: lifts the eyes and mouth off the original face, then draws new ones in the same dark tube style.
import numpy as np,cv2,base64,io,json,sys
from PIL import Image,ImageFilter
SRC=Image.open('/tmp/w/mascot_orig.webp').convert('RGBA')
X0,Y0,PW,PH=430,120,222,180
a=np.asarray(SRC.convert('RGB'))[Y0:Y0+PH,X0:X0+PW].copy()
yy,xx=np.mgrid[0:PH,0:PW]
lum=a.astype(float).mean(-1)
# --- clean plate
m=np.zeros((PH,PW),np.uint8)
def reg(x0,y0,x1,y1):
    s=np.zeros_like(m,bool);s[y0-Y0:y1-Y0,x0-X0:x1-X0]=1;return s
sat=a.max(-1).astype(int)-a.min(-1)
eyes=(reg(466,160,534,204)|reg(586,162,638,206))
clean=a.astype(float).copy()
# white bar: every row takes the bar's own tone from the empty middle, eased across its width
bar=lambda y:clean[y,(548-X0):(580-X0)].mean(0)
L=lambda y:468+ (0 if y<150 else 0)
for y in range(156-Y0,210-Y0):
    mid=bar(y)
    for x in range(466-X0,536-X0):
        k=(x+X0-470)
        if k<0:continue
        ref=clean[150-Y0+3,x];r0=clean[150-Y0+3,(548-X0):(580-X0)].mean(0)
        clean[y,x]=mid*(ref/r0) if ref.mean()>150 else mid
    for x in range(584-X0,626-X0):
        ref=clean[150-Y0+4,x];r0=clean[150-Y0+4,(548-X0):(580-X0)].mean(0)
        clean[y,x]=mid*(ref/r0) if ref.mean()>150 else mid
u8=lambda z:np.clip(z,0,255).astype(np.uint8)
mk=np.zeros((PH,PW),np.uint8)
mk[158-Y0:210-Y0,622-X0:640-X0]=255      # right eye tip over the side of the bar
mk[172-Y0:202-Y0,462-X0:472-X0]=255      # left eye tip at the bar's edge
mk[238-Y0:270-Y0,520-X0:584-X0]=255      # mouth
plate=cv2.inpaint(u8(clean),mk,5,cv2.INPAINT_TELEA)
# the bar's right edge, drawn straight again
S=4
def tube(img,paths,r,shadow=True):
    """paths: list of point lists in mascot pixels; soft dark tubes, lit from above"""
    yy,xx=np.mgrid[0:PH*S,0:PW*S]/S;d=np.full((PH*S,PW*S),1e9);ny=np.zeros_like(d)
    for p in paths:
        p=[(q[0]-X0,q[1]-Y0) for q in p]
        for (x1,y1),(x2,y2) in zip(p,p[1:]):
            dx,dy=x2-x1,y2-y1;t=np.clip(((xx-x1)*dx+(yy-y1)*dy)/(dx*dx+dy*dy+1e-9),0,1)
            ex,ey=xx-(x1+t*dx),yy-(y1+t*dy);q=np.hypot(ex,ey);c=q<d;d[c]=q[c];ny[c]=ey[c]
    al=np.clip((r-d)*S/1.6+.5,0,1);k=np.clip(ny/r,-1,1)
    top,mid,bot=np.array([84,98,142.]),np.array([48,58,96.]),np.array([30,37,66.])
    col=np.where(k[...,None]<0,mid+(top-mid)*(-k[...,None])**1.6,mid+(bot-mid)*k[...,None])
    dn=lambda z:cv2.resize(z,(PW,PH),interpolation=cv2.INTER_AREA)
    A=dn(al)[...,None];C=dn(col*al[...,None])
    if shadow:
        sh=cv2.GaussianBlur(np.roll(dn(al),4,0),(0,0),3.2)[...,None]*.32;img=img*(1-sh)+np.array([20,40,110.])*sh
    return img*(1-A)+C
def disc(img,cx,cy,rx,ry,col,soft=1.6):
    d=np.hypot((xx+X0-cx)/rx,(yy+Y0-cy)/ry);al=np.clip((1-d)*min(rx,ry)/soft+.5,0,1)[...,None];return img*(1-al)+np.array(col,float)*al
arc=lambda cx,cy,rx,ry,a0,a1,n=26:[(cx+rx*np.cos(np.radians(t)),cy+ry*np.sin(np.radians(t))) for t in np.linspace(a0,a1,n)]
P=plate.astype(float);EL,ER=(500,184),(607,186)
out={}
out['blink']=tube(tube(P,[arc(*EL,24,5,160,20),arc(ER[0],ER[1],19,5,160,20)],6),[arc(552,247,23,14,155,25)],5.2)
w=tube(P,[arc(*EL,14,17,0,360,40),arc(ER[0],ER[1],12,17,0,360,40)],6)
for cx,cy in(EL,ER):w=disc(w,cx,cy,15 if cx<550 else 13,18,(44,54,90));w=disc(w,cx-4,cy-7,5,6,(240,246,255))
w=disc(w,552,254,12,14,(26,33,62));w=disc(w,552,260,7,6,(70,110,200),3);out['wow']=w
o=tube(P,[[(484,170),(512,184),(484,199)],[(621,171),(596,185),(621,200)]],6.4)
o=tube(o,[[(528,254),(537,247),(546,255),(556,247),(566,255),(576,248)]],5);out['ouch']=o
# laugh keeps the original eyes and opens the mouth
g=a.astype(float).copy();keep=np.zeros((PH,PW,1));keep[:216-Y0]=1;g=g*keep+P*(1-keep)
yy2=yy+Y0;xx2=xx+X0
d=np.maximum(np.hypot((xx2-552)/27,(yy2-243)/27)-1,-(yy2-243)/27);al=np.clip(-d*27/1.6+.5,0,1)[...,None]
g=g*(1-al)+np.array([26,33,62.])*al
t=np.clip((1-np.hypot((xx2-552)/17,(yy2-266)/11))*11/2+.5,0,1)[...,None]*al;g=g*(1-t)+np.array([92,140,236.])*t
g=tube(g,[arc(552,243,27,27,0,180)+[(525,243),(579,243)]],2.6,False);out['laugh']=g
# feather back into the original at the patch border
f=np.clip(np.minimum.reduce([xx,yy,PW-1-xx,PH-1-yy])/8,0,1)[...,None]
def b64(im,q):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
art={'box':[X0/1000,Y0/1073,PW/1000,PH/1073]};sheet=Image.new('RGB',(PW*3+20,PH*2+10))
for i,(n,z) in enumerate([('plate',P)]+list(out.items())):
    z=u8(z*f+a*(1-f));im=Image.fromarray(z);sheet.paste(im,((i%3)*(PW+10),(i//3)*(PH+10)))
    if n!='plate':art[n]=b64(im,90)
b=io.BytesIO();SRC.save(b,'WEBP',quality=90,method=6,exact=True);art['base']='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
open('/tmp/site/mascot-art.js','w').write('// Mascot picture and expressions, inlined so the page can animate them. Made by source/faces.py.\nwindow.MASCOT='+json.dumps(art)+';\n')
sheet.resize((sheet.width*2,sheet.height*2),3).save('/tmp/w/s/faces.png');print(len(open('/tmp/site/mascot-art.js').read())//1024,'KB')
