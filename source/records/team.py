# Team frames: tight, shadow-free initials, plus the portrait and a mascot stand-in on the block wall.
import sys
from PIL import Image,ImageFilter
O='/tmp/site/img/'
for k in('tbi','tua','tau','tuh'):
    a=Image.open(f'/tmp/w/r/{k}.png').convert('RGBA');a=a.crop(a.getbbox());a.thumbnail((520,520),3)
    a.save(O+k+'.webp',quality=88,method=6);print(k,a.size)
wall=Image.open('/tmp/w/out/hero-wide.webp').convert('RGB')
m=Image.open('/mnt/project-files/brand/bash-labs-mascot.png').convert('RGBA');print('mascot',m.size)
# head and shoulders of the mascot
m=m.crop(m.getbbox());w,h=m.size
for i,x in enumerate((1560,120,1500)):
    bg=wall.crop((x,120,x+840,120+1000)).resize((840,1000))
    if i==1:bg=bg.transpose(Image.FLIP_LEFT_RIGHT)
    s=2.02;fig=m.resize((int(840*s*.8),int(840*s*.8*h/w)),3)
    bg.paste(fig,(int(420-fig.width*.50),270),fig);bg.save(O+f'soon{i+1}.webp',quality=86,method=6)
b=Image.open(O+'bashir.webp').convert('RGB');W,H=b.size;print('bashir',b.size)
