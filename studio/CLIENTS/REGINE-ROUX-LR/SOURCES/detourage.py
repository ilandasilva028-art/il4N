"""Détourage des photos produits LR (fond blanc) : remplissage depuis les bords, tolérance serrée, bord adouci.
Usage : python3 detourage.py <entrée.jpg> <sortie.png>"""
import sys
from PIL import Image, ImageFilter, ImageChops
import numpy as np
from collections import deque
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(int)
h, w, _ = a.shape
blanc = (a.min(axis=2) >= 255)
fond = np.zeros((h, w), bool); q = deque()
for x in range(w):
    for y in (0, h-1):
        if blanc[y, x]: fond[y, x] = True; q.append((y, x))
for y in range(h):
    for x in (0, w-1):
        if blanc[y, x] and not fond[y, x]: fond[y, x] = True; q.append((y, x))
while q:
    y, x = q.popleft()
    for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
        ny, nx = y+dy, x+dx
        if 0 <= ny < h and 0 <= nx < w and blanc[ny, nx] and not fond[ny, nx]:
            fond[ny, nx] = True; q.append((ny, nx))
from scipy import ndimage
clair = a.min(axis=2) >= 236
for _ in range(4):  # absorbe la frange blanche JPEG le long du contour
    fond = fond | (ndimage.binary_dilation(fond) & clair)
objet = ~fond
etiq, n = ndimage.label(objet)
if n > 1:  # --seul : garde l'objet principal (retire pastilles détachées)
    tailles = ndimage.sum(objet, etiq, range(1, n + 1))
    garde = [1 + int(tailles.argmax())] if '--seul' in sys.argv else list(1 + np.where(tailles > 0.4 * tailles.max())[0])
    objet = np.isin(etiq, garde)
objet = ndimage.binary_fill_holes(objet)
alpha = Image.fromarray((objet * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.7))
out = im.convert('RGBA'); out.putalpha(alpha)
out = out.crop(out.getbbox()); out.save(sys.argv[2]); print(sys.argv[2], out.size)
