# crop the rendered icons for the site: python ic2.py
from PIL import Image
for n in 'strategy design web brand motion ai idea clarity craft works quote phone pin people joined target money grow'.split():
    m = Image.open(f'renders/ic-{n}.png').convert('RGBA')
    m = m.crop(m.getchannel('A').point(lambda a: 255 * (a > 8)).getbbox())
    s = max(m.size)
    q = Image.new('RGBA', (s, s))
    q.paste(m, ((s - m.width) // 2, (s - m.height) // 2))
    q.resize((216, 216), Image.LANCZOS).save(f'../img/ic-{n}.webp', quality=88, method=6, alpha_quality=95)
