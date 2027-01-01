# Splits the mascot's right arm off the picture: a body without it, the sleeve unrolled into a straight strip,
# the open hand, the typing hand, and its mirror for the other hand on the keyboard. Run after faces.py.
import numpy as np,cv2,io,json,base64
from PIL import Image
SRC=Image.open('/tmp/w/mascot_orig.webp').convert('RGBA');A=np.asarray(SRC).astype(np.float32);IH,IW=A.shape[:2]
def poly(p,s=8):
    m=np.zeros((IH*2,IW*2),np.uint8);cv2.fillPoly(m,[np.int32(np.array(p,float)*2*s)],255,cv2.LINE_AA,3);return cv2.resize(m,(IW,IH),interpolation=cv2.INTER_AREA).astype(np.float32)/255
arm=poly([(604,374),(608.5,382.5),(616,387.5),(623,397),(628,408),(631,420),(633,429),(720,425.6),(760,427.2),(830,424),(880,424),(880,90),(700,90),(690,290),(655,330)])
cuff=poly([(690,90),(880,90),(880,262),(812.5,247),(806,247.5),(775,240),(748,229.5),(742,226),(690,222)])
body=A.copy();body[...,3]*=1-arm
b=body[...,3];b[(b<40)&(arm>.02)]=0
# sleeve, unrolled
P=np.array([(590,445),(632,420),(668,397),(705,372),(735,341),(753,304),(768,268),(778,236)],float)
def spline(P,n):
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for t in np.linspace(0,len(P)-1-1e-6,n):
        i=int(t);f=t-i;a,b,c,d=Q[i:i+4];o.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    return np.array(o)
L,HW,K=300,62,2
C=spline(P,L*K);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];Nn=np.stack([T[:,1],-T[:,0]],1)   # towards the inner side
v=(np.arange(HW*2*K)+.5)/K-HW
mx=(C[:,0][None]+Nn[:,0][None]*-v[:,None]).astype(np.float32);my=(C[:,1][None]+Nn[:,1][None]*-v[:,None]).astype(np.float32)
only=A.copy();only[...,3]*=arm*(1-cuff)
S=cv2.remap(only,mx,my,cv2.INTER_CUBIC);ok=(S[...,3]>250);ok=cv2.erode(ok.astype(np.uint8),np.ones((7,7)))>0
half=np.interp(np.linspace(0,7,L*K),[0,1,2,3,4,5,6,7],[30,41,48,50,50,49,41,39])
rgb=S[...,:3].copy();hid=(my>420)|(mx<632)                           # what the screen and chest covered
Vv=v[:,None]*np.ones((1,L*K));al=np.clip(S[...,3]/255,0,1)
cap=np.clip((half[None]-np.abs(Vv))*K*.7+.5,0,1);al=np.where(hid,cap,al)
# colour under covered parts: nearest seen pixel in the same row of the strip, then softened
for r in range(rgb.shape[0]):
    g=np.where(ok[r]&~hid[r])[0]
    if len(g)<4:continue
    x=np.arange(L*K);j=np.searchsorted(g,x).clip(0,len(g)-1);bad=~ok[r]|hid[r];rgb[r,bad]=rgb[r,g[j]][bad]
for c in range(rgb.shape[1]):                                          # edges: nearest seen pixel straight across the sleeve
    g=np.where(ok[:,c])[0]
    if len(g)<40:continue
    x=np.arange(rgb.shape[0]);j=np.searchsorted(g,x).clip(0,len(g)-1);bad=~ok[:,c]&~hid[:,c];rgb[bad,c]=S[g[j],c,:3][bad]
soft=cv2.GaussianBlur(rgb,(0,0),7);bad=cv2.GaussianBlur((hid&(np.arange(L*K)[None]<L*K*.7)).astype(np.float32),(0,0),5)[...,None];rgb=rgb*(1-bad)+soft*bad
# the shoulder end takes the hoodie's lighter tone, so arm and body read as one piece of cloth
u=np.linspace(0,1,L*K)[None,:,None];g=1+.62*(1-np.clip(u/.5,0,1))**1.3*(1-.45*np.clip((Vv[...,None]+10)/60,0,1));rgb=rgb*g
strip=np.dstack([rgb,al*255])
# hands
def crop(z,x0,y0,x1,y1,k=2):return cv2.resize(z[y0:y1,x0:x1],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
op=A.copy();op[...,3]*=cuff;openh=crop(op,722,104,864,256);shade=crop(op,712,94,874,266);shade[...,3]=cv2.GaussianBlur(shade[...,3],(0,0),7)*np.clip((250-np.linspace(0,344,344))/110,0,1)[:,None];shade[...,:3]=(6,14,60)
G=[448,594,592,682]
blue=(A[...,2]-A[...,0]);m=((blue>62)).astype(np.uint8)
zone=np.zeros_like(m);cv2.fillPoly(zone,[np.int32([(456,625),(462,609),(475,601),(500,599),(535,603),(565,612),(583,627),(588,638),(586,668),(560,670),(540,667),(515,654),(470,656),(458,645)])],1)
m&=zone;n,lab,st,_=cv2.connectedComponentsWithStats(m);m=(lab==1+st[1:,4].argmax()).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
al2=cv2.resize(m[G[1]:G[3],G[0]:G[2]].astype(np.float32),None,fx=4,fy=4,interpolation=cv2.INTER_LINEAR);al2=(cv2.GaussianBlur(al2,(0,0),7)>.55).astype(np.float32)
al2=cv2.resize(cv2.GaussianBlur(al2,(0,0),1.6),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
q=A[...,:3].copy();inn=cv2.erode(m,np.ones((3,3),np.uint8))
# spread hand colours outwards so no keyboard shows at the edge
w=inn[...,None].astype(np.float32);num=cv2.GaussianBlur(q*w,(0,0),2);den=cv2.GaussianBlur(w,(0,0),2)
den=den if den.ndim==3 else den[...,None];q=q*w+(num/np.maximum(den,1e-3))*(1-w)
grip=np.dstack([crop(q,*[G[0],G[1],G[2],G[3]]),al2*255])
# the typing hand comes off the picture too, moved a little left so the other hand fits beside it; the lower end of the screen glow
# is shortened, and what was behind both is painted in
bg=body[...,:3].copy();yy,xx=np.mgrid[0:IH,0:IW].astype(np.float32)
UPB=48;SL=.27
glow=poly([(566,556),(548,614),(556,618),(596,614),(612,556)]);corner=bg[596:618,545:606].copy()
hand=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9),np.uint8)).astype(np.float32),(0,0),1.2)
row=np.stack([np.interp(np.arange(IH),np.arange(552,598),cv2.GaussianBlur(body[552:598,530:547,c].mean(1,keepdims=True),(0,0),4)[:,0]) for c in range(3)],1)
base=row[:,None]*(1-np.clip((xx[...,None]-544)/90,0,1)*.45)*(1-np.clip((540-xx[...,None])/60,0,1)*.25)          # hoodie
base=base*(1-np.clip((yy[...,None]-606)/52,0,1)*.8)
base=base*(1-np.clip((yy[...,None]-655)/8,0,1))+np.array([20,21,24.])*np.clip((yy[...,None]-655)/8,0,1)
side=np.clip((xx-472)/14,0,1);cover=np.maximum(glow,hand*side)[...,None];bg=bg*(1-cover)+base*cover
old=hand*(1-side);old=old[...,None];bg=bg*(1-old)+np.array([26,28,42.])*old
# rounded lower corner of the glow, copied up along its slant
ox,oy=int(round(UPB*SL)),-UPB
cm=np.zeros((IH,IW),np.float32);cm[596+oy:618+oy,545+ox:606+ox]=1
shape=poly([(566.5,556),(556,597),(555.5,606),(558,610.5),(563,612.8),(597,609.5),(612,556)]);sh2=np.roll(shape,(oy,ox),(0,1))*(yy>=596+oy)*(yy<618+oy)
src=np.roll(body[...,:3],(oy,ox),(0,1));k3=sh2[...,None];bg=bg*(1-k3)+src*k3
lid=poly([(617,540),(630.2,491),(635,486),(760,482),(760,700),(574.2,706),(573.8,700)])
front=np.dstack([body[...,:3],lid*255]);bg=bg*(1-lid[...,None])+body[...,:3]*lid[...,None]
# feather the seam where the arm meets the chest
ins=cv2.distanceTransform((arm<.5).astype(np.uint8),cv2.DIST_L2,5);seam=poly([(600,392),(640,392),(640,424),(600,424)]);seam=cv2.GaussianBlur(seam,(0,0),3)
fe=np.clip(ins/15,0,1);fe=fe*fe*(3-2*fe)
body=np.dstack([bg,body[...,3]*(1-seam*(1-fe))])
MOVE=20
trim=cv2.resize(np.roll(hand,0,1)[G[1]:G[3],G[0]:G[2]],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
left=grip.copy();sf=np.zeros_like(left[...,3]);sf[:,MOVE*2:]=left[:,MOVE*2:,3];ed=np.where(np.arange(left.shape[1])[None]<120,np.roll((al2>.5).astype(np.float32),MOVE*2,1),1)
ed=cv2.GaussianBlur(ed,(0,0),1.2);left[...,3]*=ed;nn,ll,ss,_=cv2.connectedComponentsWithStats((left[...,3]>20).astype(np.uint8));left[...,3]*=(ll==1+ss[1:,4].argmax())
right=grip[:,::-1].copy()
def pad(z,n=16):return cv2.copyMakeBorder(z,n,n,n,n,cv2.BORDER_CONSTANT,value=(0,0,0,0))
left=pad(left,16);right=pad(right,16)
im=lambda z:Image.fromarray(np.clip(z,0,255).astype(np.uint8),'RGBA')
def b64(z,q=92):
    b=io.BytesIO();im(z).save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
f='/tmp/site/mascot-art.js';t=open(f).read();head,js=t.split('window.MASCOT=');art=json.loads(js.strip().rstrip(';'))
bb=io.BytesIO();im(body).save(bb,'WEBP',quality=90,method=6);art['base']='data:image/webp;base64,'+base64.b64encode(bb.getvalue()).decode()
[art.pop(x,None) for x in('grip','gripBox')]
art.update(sleeve=b64(strip),open=b64(openh),left=b64(left),shade=b64(shade,70),right=b64(right),front=b64(front),spine=P.tolist(),hw=HW,openBox=[722,104,142,152],leftBox=[G[0]-8-MOVE,G[1]-8,G[2]-G[0]+16,G[3]-G[1]+16])
open(f,'w').write(head+'window.MASCOT='+json.dumps(art)+';\n')
W=Image.new('RGBA',(1300,1000),(200,255,200,255))
for z,p in((strip,(0,0)),(openh,(650,0)),(left,(960,0)),(right,(960,440))):W.alpha_composite(im(z),p)
W.alpha_composite(im(body).crop((420,480,720,720)).resize((900,720),3),(0,270));W.convert('RGB').save('s/parts.png');print(len(open(f).read())//1024,'KB')
