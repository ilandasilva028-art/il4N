"""Contrôle « imprimeur » d'un PDF : format, fond perdu, TrimBox, polices, images, QR codes.
Usage : python3 verif_print.py fichier.pdf [--fini 148x210] [--fond-perdu 3] [--qr URL_attendue] [--fixer sortie.pdf]
Dépendances : poppler-utils (pdfinfo, pdffonts, pdfimages, pdftoppm), opencv-python-headless, pikepdf (pour --fixer)."""
import argparse, subprocess, re, tempfile, glob, os, sys
a = argparse.ArgumentParser(); a.add_argument('pdf'); a.add_argument('--fini', default='148x210')
a.add_argument('--fond-perdu', type=float, default=3); a.add_argument('--qr'); a.add_argument('--fixer')
o = a.parse_args(); MM = 72 / 25.4; ok = True
def run(*c): return subprocess.run(c, capture_output=True, text=True).stdout
def bad(m):
    global ok; ok = False; print('  ✗', m)
def warn(m): print('  ⚠', m)
fw, fh = map(float, o.fini.lower().split('x')); bp = o.fond_perdu
info = run('pdfinfo', '-box', o.pdf); print('== Format')
w, h = map(float, re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', info).groups())
pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
print(f'  {pages} page(s), {w/MM:.1f} × {h/MM:.1f} mm (attendu {fw+2*bp:.0f} × {fh+2*bp:.0f})')
if abs(w/MM - (fw + 2*bp)) > .5 or abs(h/MM - (fh + 2*bp)) > .5: bad('format ou fond perdu incorrect')
t = re.search(r'TrimBox:\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)', info)
tb = list(map(float, t.groups())) if t else None
if not tb or abs(tb[0] - bp*MM) > 1: bad('TrimBox non renseignée (format fini inconnu de l\'imprimeur) → utiliser --fixer')
else: print('  TrimBox OK')
print('== Polices'); f = run('pdffonts', o.pdf).splitlines()[2:]
nonemb = [l.split()[0] for l in f if ' no ' in l.split('  ')[-1] or re.search(r'\s+no\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$', l)]
t3 = [l.split()[0] for l in f if 'Type 3' in l]
print(f'  {len(f)} police(s)'); 
if nonemb: bad('polices non incorporées : ' + ', '.join(nonemb))
if t3: bad('polices Type 3 (rendu dégradé) : ' + ', '.join(t3))
print('== Images'); im = run('pdfimages', '-list', o.pdf).splitlines()[2:]
cs = {l.split()[5] for l in im if len(l.split()) > 5}
low = [l for l in im if len(l.split()) > 13 and int(l.split()[3]) * int(l.split()[4]) > 40000 and float(l.split()[12]) < 200]
print(f'  {len(im)} image(s), espaces couleur : {", ".join(sorted(cs)) or "-"}')
for l in low: warn(f'à regarder (normal si c\'est un dégradé flou) : image ({l.split()[12]} ppp) page {l.split()[0]}')
print('== QR codes')
try:
    import cv2
    d = tempfile.mkdtemp(); subprocess.run(['pdftoppm', '-r', '300', '-png', o.pdf, d + '/p'])
    for p in sorted(glob.glob(d + '/p*.png')):
        txt = cv2.QRCodeDetector().detectAndDecode(cv2.imread(p))[0]
        if txt: print(f'  {os.path.basename(p)} → {txt}')
        if txt and o.qr and txt != o.qr: bad(f'QR inattendu : {txt}')
except ImportError: print('  (opencv absent : QR non vérifié)')
if o.fixer:
    import pikepdf
    pdf = pikepdf.open(o.pdf, allow_overwriting_input=True)
    for pg in pdf.pages:
        W, H = float(pg.MediaBox[2]), float(pg.MediaBox[3]); b = bp * MM
        pg.TrimBox = pikepdf.Array([b, b, W - b, H - b]); pg.BleedBox = pikepdf.Array([0, 0, W, H])
    pdf.save(o.fixer); print('== TrimBox/BleedBox écrites dans', o.fixer)
print('\nRÉSULTAT :', 'CONFORME ✓' if ok else 'À CORRIGER ✗'); sys.exit(0 if ok else 1)
