"""Assemble plusieurs PDF (recto, verso…) en un seul PDF imprimeur et écrit TrimBox/BleedBox.
(pdfunite perd la TrimBox : utiliser ce script à la place.)
Usage : python3 assembler.py sortie.pdf recto.pdf verso.pdf [--fond-perdu 3]"""
import sys, pikepdf
args = sys.argv[1:]; bp = 3.0
if '--fond-perdu' in args: i = args.index('--fond-perdu'); bp = float(args[i+1]); del args[i:i+2]
out, src = args[0], args[1:]; b = bp * 72 / 25.4
pdf = pikepdf.new()
for f in src: pdf.pages.extend(pikepdf.open(f).pages)
for pg in pdf.pages:
    W, H = float(pg.MediaBox[2]), float(pg.MediaBox[3])
    pg.TrimBox = pikepdf.Array([b, b, W - b, H - b]); pg.BleedBox = pikepdf.Array([0, 0, W, H])
pdf.save(out); print(out, len(pdf.pages), 'page(s)')
