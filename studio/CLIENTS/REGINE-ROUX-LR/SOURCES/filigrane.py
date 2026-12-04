"""Filigrane rouge transparent « MAQUETTE » + basse définition, pour envoyer un aperçu inutilisable.
Usage : python3 filigrane.py <entrée.png> <sortie.jpg> [largeur_max=1000]"""
import sys
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]; lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
im = Image.open(src).convert('RGB'); im.thumbnail((lmax, lmax * 2))
W, H = im.size
F = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
calque = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(calque)
petit = ImageFont.truetype(F, max(18, W // 22)); texte = 'MAQUETTE · il4n Studio · '
tw = d.textlength(texte, font=petit); pas = int(petit.size * 2.6)
for i, y in enumerate(range(0, H * 2, pas)):
    x = -(i % 2) * tw / 2
    while x < W * 2:
        d.text((x, y), texte, font=petit, fill=(220, 30, 30, 70)); x += tw
calque = calque.rotate(32, resample=Image.BICUBIC).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
# grand bandeau central
g = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
gros = ImageFont.truetype(F, W // 6); t = 'MAQUETTE'
bw = dg.textlength(t, font=gros); dg.text(((W * 2 - bw) / 2, H - gros.size / 2), t, font=gros, fill=(220, 30, 30, 115))
dg.text(((W * 2 - dg.textlength('Non utilisable · propriété il4n Studio', font=petit)) / 2, H + gros.size * 1.1), 'Non utilisable · propriété il4n Studio', font=petit, fill=(220, 30, 30, 140))
g = g.rotate(32, resample=Image.BICUBIC).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
res = Image.alpha_composite(Image.alpha_composite(im.convert('RGBA'), calque), g).convert('RGB')
res.save(out, quality=72, dpi=(72, 72)); print(out, res.size)
