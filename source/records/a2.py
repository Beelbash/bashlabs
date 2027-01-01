import glob
from PIL import Image
D=glob.glob('/tmp/claude-tool-results/*/')[0];f=lambda k:Image.open(glob.glob(D+f'*{k}.jpg')[0]).convert('RGB')
w,b=f('78e4a156'),f('152d3f84');O='/tmp/site/img/'
s=Image.new('RGB',(700,120),'grey')
for i,(n,src,bx,bg) in enumerate([('ipacio',w,(566,442,602,554),'#FFFFFF'),('ledgersync',w,(32,48,128,148),'#FFFFFF'),('stackx',b,(76,250,206,348),'#000000'),('bookify',b,(18,430,92,540),'#000000'),('capy7',w,(904,249,982,312),'#FFFFFF'),('skuidpay',w,(518,52,626,142),'#FFFFFF')]):
    c=src.crop(bx);k=84/max(c.size);c=c.resize((round(c.width*k),round(c.height*k)),3)
    t=Image.new('RGB',(112,112),bg);t.paste(c,((112-c.width)//2,(112-c.height)//2));t.save(O+f'mark-{n}.webp',quality=90);s.paste(t,(4+i*116,4))
s.save('s/m.png')
for n,k,bx in [('cube-blue','b5',(340,841,558,1094)),('block-white','w4',(672,811,994,1061))]:
    Image.open(f'r/{k}.png').crop(bx).save(O+n+'.webp',quality=90)
