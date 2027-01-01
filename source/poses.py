# crop the poses and their blocks for the site: python poses.py
from PIL import Image
FILE={'jump':'jumping','lift':'lifting','peek':'peeking','relax':'relaxing','nap':'sleeping'}
D={'jump':720,'lift':640,'peek':760,'relax':520,'nap':900}
for k,w in D.items():
    im=Image.open(f'../brand/mascot-poses/bash-labs-mascot-{FILE[k]}.png').convert('RGBA');bb=im.getchannel('A').point(lambda a:255*(a>8)).getbbox();im=im.crop(bb);im=im.resize((w,round(im.height*w/im.width)),1000 and Image.LANCZOS);im.save(f'../img/pose-{k}.webp',quality=86,method=6,alpha_quality=95);print(k,bb,im.size)
for k,w in(('slab',760),('bench',760)):
    im=Image.open(f'renders/{k}.png').convert('RGBA');im=im.crop(im.getchannel('A').point(lambda a:255*(a>8)).getbbox());im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);im.save(f'../img/{k}.webp',quality=88,method=6);print(k,im.size)
# the peeking pose: below the line it rests on, only the fingers stay, so it can hook over an edge
import numpy as np
im=Image.open('../brand/mascot-poses/bash-labs-mascot-peeking.png').convert('RGBA');a=np.array(im).astype(int)
low=a[657:];hand=(low[...,2]-low[...,0]>95);low[...,3]=np.where(hand,low[...,3],0);a[657:]=low
im=Image.fromarray(a.astype('uint8')).crop((40,40,1048,692)).resize((760,492),Image.LANCZOS);im.save('../img/pose-peek.webp',quality=88,method=6,alpha_quality=95)
