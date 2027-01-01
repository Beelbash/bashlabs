import numpy as np,glob,os
from PIL import Image
O='/tmp/site/img/';T='/tmp/claude-tool-results/';D=glob.glob(T+'*/')[0]
f=lambda k:Image.open(glob.glob(D+f'*{k}.jpg')[0]).convert('RGB')
# project shots: two captured halves joined at x=960
def join(a,b,w,h,n,pad=0):
    c=Image.new('RGB',(w,h));c.paste(f(a).crop((0,0,980,h)),(0,0));c.paste(f(b).crop((20,0,w-960,h)),(980,0))
    c=c.crop((3,3,w-3,h-3)).resize((1600,round(1600*(h-6)/(w-6))),3);c.save(O+n+'.webp',quality=84);print(n,c.size)
join('0989f44d','41450fa9',1898,909,'ipacio')
join('35580b0e','902749a7',1910,905,'ledgersync')
join('18a6dd37','1a025232',1898,902,'stackx')
join('51520160','0b144e55',1916,1002,'bookify')
join('767b6155','c94beec8',1906,904,'capy7')
join('5d9d837e','071a06df',1899,908,'skuidpay')
f('88005669').crop((0,0,806,1008)).save(O+'bashir.webp',quality=86)
m=Image.open('/mnt/project-files/brand/bash-labs-mascot.png');m.crop((55,34,1385,1461)).resize((1000,1073),1).save(O+'mascot.webp',quality=88)
# logos: exact alpha from the white and black captures
w=np.array(f('78e4a156')).astype(np.float32);b=np.array(f('152d3f84')).astype(np.float32)
al=np.clip(1-(w-b).mean(2)/255,0,1);lum=(b@[.3,.59,.11])/255/np.maximum(al,.05)
for i,n in enumerate('ledgersync skuidpay stackx capy7 bookify ipacio kadsubeb lgcare washpro patcoms'.split()):
    x,y=(i%2)*500,(i//2)*200;s=np.s_[y:y+200,x:x+500];A=al[s].copy();L=np.clip(lum[s],0,1)
    if n in('bookify','stackx'):A=A*np.clip(.45+.65*L,0,1)
    elif n=='lgcare':A=A*np.clip((1-L)*1.7,0,1);A[(np.arange(200)<34)|(np.arange(200)>166)]=0;A[:,:60]=0;A[:,440:]=0
    else:A=A*np.clip((1-L)*1.55,0,1)
    A[A<.06]=0
    im=np.zeros((200,500,4),np.uint8);im[...,:3]=(12,28,63);im[...,3]=A*255
    I=Image.fromarray(im,'RGBA');I=I.crop(I.getchannel('A').point(lambda v:255*(v>40)).getbbox());I.save(O+f'logo-{n}.webp',lossless=True);print(n,I.size)
# 3D blocks: crop to common box, tint the shadows blue
R='/tmp/w/r/'
def tint(a):
    a=a.astype(np.float32)/255;al=a[...,3:];sh=np.clip((.30-a[...,:3].max(2,keepdims=True))/.2,0,1)
    a[...,:3]=a[...,:3]*(1-sh)+np.array([.10,.29,.72])*sh;a[...,3:]=al*(1-.42*sh);return (np.clip(a,0,1)*255).astype(np.uint8)
def bb(*n):
    B=[Image.open(R+x+'.png').getchannel('A').point(lambda v:255*(v>3)).getbbox() for x in n];return min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),max(b[3] for b in B)
print('blocks',bb(*['w%d'%i for i in range(6)]),'shadow',bb('shadow'))
for i in range(6): print(i,bb('w%d'%i))
for n in ['p1','p2','p3','p4','shadow']:
    I=Image.fromarray(tint(np.array(Image.open(R+n+'.png'))),'RGBA');I.save(f'/tmp/w/r/t_{n}.png');I.save(O+n+'.webp',quality=88)
for i in range(6):
    for c in 'wb':Image.open(R+f'{c}{i}.png').save(O+f'{c}{i}.webp',quality=90)
c=Image.new('RGB',(2000,1700),(190,218,255))
F=Image.open(R+'t_shadow.png')
for i in [1,3,4,0,2,5][::1]:F.alpha_composite(Image.open(R+('b' if i==5 else 'w')+f'{i}.png'))
c.paste(F.resize((1000,706)),(0,0),F.resize((1000,706)))
for i in range(4):
    p=Image.open(R+f't_p{i+1}.png').resize((500,380));c.paste(p,(1000+(i%2)*500,(i//2)*380),p)
x=y=0
for i,g in enumerate(sorted(glob.glob(O+'logo-*'))):
    p=Image.open(g);c.paste(p,(20+(i%4)*500,800+(i//4)*180),p)
M=Image.open(O+'mascot.webp').resize((330,354));c.paste(M,(1300,1300),M)
c.save('/tmp/w/sheet.png')
