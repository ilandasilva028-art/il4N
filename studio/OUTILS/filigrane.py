"""Filigrane rouge transparent « IL4N STUDIO » + « MAQUETTE » + basse définition, pour envoyer un aperçu inutilisable.
Usage : python3 filigrane.py <entrée.png> <sortie.jpg> [largeur_max=1000]"""
import sys
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]; lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
im = Image.open(src).convert('RGB'); im.thumbnail((lmax, lmax * 2))
W, H = im.size
import os
F = next(p for p in ["/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../CLIENTS/IL4N-STUDIO/CARTES-VISITE/SOURCES/fonts/Inter-800.ttf")] if os.path.exists(p))
calque = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(calque)
petit = ImageFont.truetype(F, max(18, W // 22)); texte = 'IL4N STUDIO · MAQUETTE · '
tw = d.textlength(texte, font=petit); pas = int(petit.size * 2.6)
for i, y in enumerate(range(0, H * 2, pas)):
    x = -(i % 2) * tw / 2
    while x < W * 2:
        d.text((x, y), texte, font=petit, fill=(220, 30, 30, 70)); x += tw
calque = calque.rotate(32, resample=Image.BICUBIC).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
# grand bandeau central
g = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
gros = ImageFont.truetype(F, W // 7); t = 'IL4N STUDIO'
bw = dg.textlength(t, font=gros); dg.text(((W * 2 - bw) / 2, H - gros.size / 2), t, font=gros, fill=(220, 30, 30, 62))
dg.text(((W * 2 - dg.textlength('Maquette · non utilisable', font=petit)) / 2, H + gros.size * 1.1), 'Maquette · non utilisable', font=petit, fill=(220, 30, 30, 75))
g = g.rotate(32, resample=Image.BICUBIC).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
res = Image.alpha_composite(im.convert('RGBA'), g).convert('RGB')  # un seul filigrane central, discret
res.save(out, quality=72, dpi=(72, 72)); print(out, res.size)
