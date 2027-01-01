# Crops the team photos to one frame shape, with headroom for the 3D initials. Faces are not altered.
from PIL import Image,ImageFilter
U='/mnt/user-data/uploads/';O='/tmp/site/img/'
# name: file, left, top, width (a negative top extends the plain backdrop upwards)
for n,(f,x,y,w) in {'usman':('b55c0fe6-image.png',80,-28,250),'ubaid':('3ead0d14-image.png',92,-90,868),'umar':('762ce744-image.png',0,-190,1254),'bashir-team':('95c138c1-image.png',0,-112,512)}.items():
    a=Image.open(U+f).convert('RGB');W,H=a.size;h=round(w*1.06);k=max(0,-y)
    c=Image.new('RGB',(W,H+k));c.paste(a,(0,k))
    if k:c.paste(a.crop((0,0,W,max(2,k//12))).resize((W,k),3).filter(ImageFilter.GaussianBlur(max(1,k/8))),(0,0))
    y0=max(0,y)
    c=c.crop((x,y0,x+w,y0+h)).resize((680,720),3)
    if w<300:c=c.filter(ImageFilter.UnsharpMask(3,60,2))
    c.save(O+n+'.webp',quality=88,method=6);print(n,(W,H),'->',c.size)
