# tint the floor shadows blue and save the four pictures as p1..p4: python scpost.py [sheet only]
import sys
from PIL import Image
import numpy as np
c = Image.new('RGB', (1640, 1300), 'white')
for i, n in enumerate(('discover', 'design', 'build', 'scale')):
    raw = np.array(Image.open(f'renders/sc-{n}.png').convert('RGBA')).astype(np.float32) / 255
    al = raw[..., 3:]
    sh = np.clip((.30 - raw[..., :3].max(2, keepdims=True)) / .2, 0, 1) * np.clip((.98 - al) / .06, 0, 1)
    out = raw.copy(); out[..., :3] = raw[..., :3] * (1 - sh) + np.array([.10, .29, .72]) * sh; out[..., 3:] = al * (1 - .42 * sh)
    # floor shadows fade out before the picture's sides, so neighbours join cleanly
    x = np.linspace(0, 1, raw.shape[1])[None, :, None]; e = np.clip(np.minimum(x, 1 - x) / .16, 0, 1); e = e * e * (3 - 2 * e)
    out[..., 3:] = np.where(al < .97, out[..., 3:] * e, out[..., 3:])
    im = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), 'RGBA')
    if len(sys.argv) < 2: im.save(f'../img/p{i + 1}.webp', quality=88)
    t = im.resize((800, 608)); b = Image.new('RGBA', t.size, (180, 211, 255, 255)); b.alpha_composite(t); b = b.crop((0, 48, 800, 560)); c.paste(b.convert('RGB'), (i % 2 * 820, i // 2 * 530))
    c.paste(b.convert('RGB').resize((165, 106), Image.LANCZOS), (i * 180, 1080))
c.save('renders/SC.png')
