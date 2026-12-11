#!/usr/bin/env python3
"""Aperçu « fil Instagram » pour présenter un post au client.
Usage : python3 apercu_feed.py post.jpg "Nom du compte" [sortie.jpg] [--legende "texte"]
Aperçu seulement (pas une capture réelle) : à n'envoyer qu'avec l'accord d'Ilan."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
a = [x for x in sys.argv[1:] if not x.startswith('--')]
img, nom = a[0], a[1]
out = a[2] if len(a) > 2 else os.path.splitext(img)[0] + '_feed.jpg'
leg = sys.argv[sys.argv.index('--legende') + 1] if '--legende' in sys.argv else ''
if leg and leg in a: a.remove(leg)
F = os.path.join(os.path.dirname(__file__), '..', 'fonts')
B = ImageFont.truetype(os.path.join(F, 'Inter-700.ttf'), 30); R = ImageFont.truetype(os.path.join(F, 'Inter-500.ttf'), 28)
p = Image.open(img).convert('RGB'); w = 1000; p = p.resize((w, round(p.height * w / p.width)))
H = 110 + p.height + 150 + (90 if leg else 0)
fond = Image.new('RGB', (1160, H + 120), '#e8e6e1'); d = ImageDraw.Draw(fond)
d.rounded_rectangle((20, 20, 1140, H + 100), 60, fill='#ffffff')
d.ellipse((60, 52, 112, 104), fill='#111018'); d.text((130, 64), nom, font=B, fill='#111')
d.text((1060, 56), '···', font=B, fill='#111')
fond.paste(p, (80, 130))
y = 130 + p.height + 24
[d.ellipse((80+i*70, y+4, 114+i*70, y+38), outline='#111', width=4) for i in range(3)]; d.text((80, y + 60), "Aperçu · exemple de mise en page", font=R, fill='#777')
if leg: d.text((80, y + 100), leg[:70], font=R, fill='#111')
fond.save(out, quality=90); print(out)
