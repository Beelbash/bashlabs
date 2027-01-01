# the Discover picture: tint the floor shadow blue, leave the solid navy handle alone
from PIL import Image
import numpy as np
raw = np.array(Image.open('/tmp/w/r/p1.png').convert('RGBA')).astype(np.float32) / 255
al = raw[..., 3:]
sh = np.clip((.30 - raw[..., :3].max(2, keepdims=True)) / .2, 0, 1) * np.clip((.98 - al) / .06, 0, 1)
out = raw.copy()
out[..., :3] = raw[..., :3] * (1 - sh) + np.array([.10, .29, .72]) * sh
out[..., 3:] = al * (1 - .42 * sh)
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), 'RGBA').save('/tmp/site/img/p1.webp', quality=88)
