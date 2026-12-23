"""Turns the raw renders into the site's pictures.  python3 render/assets.py raw docs"""
import sys, os, json
from PIL import Image, ImageEnhance
import numpy as np
raw, out = sys.argv[1], sys.argv[2]
os.makedirs(out + '/img', exist_ok=True)
def backdrop(w, h):
    """mostly white, with a breath of blue at one corner and pink at the other"""
    y, x = np.mgrid[0:h, 0:w].astype(float); x /= w; y /= h
    blob = lambda cx, cy, r: np.exp(-(((x - cx) ** 2 + ((y - cy) * h / w) ** 2) / r ** 2))
    b, p = blob(.1, .12, .45) * .8, blob(.92, .9, .45) * .75
    img = 255. * (1 - b - p)[..., None] + np.array([208, 229, 255.]) * b[..., None] + np.array([255, 216, 233.]) * p[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
for n in ['teeth_c', 'teeth_n', 'teeth_w', 'teeth_a', 'teeth_aw']:
    p = f'{raw}/{n}.png'
    if not os.path.exists(p): print('missing', n); continue
    fg = Image.open(p).convert('RGBA'); bg = backdrop(*fg.size); bg.alpha_composite(fg); bg.convert('RGB').save(f'{out}/img/{n}.jpg', quality=88, optimize=True, progressive=True)
for n, size in (('hero', 900), ('hero2', 440)):
    p = f'{raw}/{n}.png'
    if not os.path.exists(p): print('missing', n); continue
    Image.open(p).convert('RGBA').resize((size, size), Image.LANCZOS).save(f"{out}/img/{'molar' if n == 'hero' else 'molar2'}.webp", quality=90, method=6)
if os.path.exists(f'{raw}/clinic.png'):
    room = ImageEnhance.Color(ImageEnhance.Contrast(Image.open(f'{raw}/clinic.png').convert('RGB')).enhance(1.14)).enhance(1.12)      # a little more depth than the raw render
    room.save(f'{out}/img/clinic.jpg', quality=87, optimize=True, progressive=True)
    open(f'{out}/data.js', 'w').write('// made by render/assets.py: where each hotspot sits on the picture of the room\nconst TOUR = ' + json.dumps(json.load(open(f'{raw}/clinic.json'))) + ';\n')
else: print('missing clinic')
print(sorted(os.listdir(out + '/img')))
