# cut the Muse sun/moon sheet (flat #00FF00) into img/ui_sun2.webp and img/ui_moon2.webp
import numpy as np
from PIL import Image
a = np.asarray(Image.open('sheet.png').convert('RGB')).astype(np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
alpha = 1 - np.clip((g - np.maximum(r, b) - 40) / 120, 0, 1)
a[..., 1] = np.minimum(g, np.maximum(r, b) + (g - np.maximum(r, b)) * alpha)   # remove green spill on the edge
im = Image.fromarray(np.dstack([a, alpha * 255]).astype(np.uint8), 'RGBA')
w = im.width // 2
for name, half in (('sun', im.crop((0, 0, w, im.height))), ('moon', im.crop((w, 0, im.width, im.height)))):
    half = half.crop(half.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
    half.thumbnail((400, 400), Image.LANCZOS)
    half.save(f'../../img/ui_{name}2.webp', quality=90)
    print(name, half.size)
