import os
from io import BytesIO
from PIL import Image, ImageOps
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
D = '/tmp/claude-0/s/644115421627/scratchpad/garcin/'
os.makedirs(D + 'img', exist_ok=True)
os.makedirs(D + 'polices', exist_ok=True)


def photo(src, nom, cx, cy, larg):
    """recadrage 4:5 ; cx, cy = centre, larg = largeur (fractions)"""
    m = ImageOps.exif_transpose(Image.open(D + 'web/' + src)).convert('RGB')
    w = m.width * larg
    h = w * 5 / 4
    if h > m.height:
        h = m.height
        w = h * 4 / 5
    x = min(max(m.width * cx - w / 2, 0), m.width - w)
    y = min(max(m.height * cy - h / 2, 0), m.height - h)
    m.crop((int(x), int(y), int(x + w), int(y + h))).resize((440, 550), Image.LANCZOS).save(D + f'img/{nom}.webp', quality=66, method=6)
    print(nom, os.path.getsize(D + f'img/{nom}.webp') // 1024, 'Ko')


photo('20250718_103459-scaled.jpg', 'pergola', .58, .5, .6)
photo('20260425_103138-scaled.jpg', 'portail', .42, .5, .6)
photo('IMG_4296-scaled.jpg', 'store', .5, .45, 1)
photo('homeextended11.png', 'porte0', .5, .5, 1)
photo('homeextended8.png', 'porte1', .5, .5, 1)
l = Image.open(D + 'web/Capture-logoblctransp.png')
l = l.crop(l.getbbox())
l = l.resize((354, round(354 * l.height / l.width)), Image.LANCZOS)
l.save(D + 'img/logo.webp', quality=80, method=6)
print('logo', l.size, os.path.getsize(D + 'img/logo.webp'))
U = list(range(0x20, 0x7f)) + list(range(0xa0, 0x100)) + [0x152, 0x153, 0x2019, 0x2026, 0x20ac, 0x2212, 0xd7, 0xab, 0xbb, 0x2713]
for nom, lim in (('large', dict(wght=800, wdth=125)), ('archivo', dict(wght=(400, 700), wdth=100))):
    f = TTFont(D + 'dl/a/package/files/archivo-latin-standard-normal.woff2')
    f = instancer.instantiateVariableFont(f, lim)
    b = BytesIO()
    f.flavor = None
    f.save(b)
    b.seek(0)
    f = TTFont(b)
    o = subset.Options()
    o.layout_features = ['kern', 'liga', 'mark', 'ccmp']
    s = subset.Subsetter(o)
    s.populate(unicodes=U)
    s.subset(f)
    f.flavor = 'woff2'
    f.save(D + f'polices/{nom}.woff2')
    print(nom, os.path.getsize(D + f'polices/{nom}.woff2') // 1024, 'Ko')
