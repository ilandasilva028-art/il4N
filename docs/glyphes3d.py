# glyphes3d.py police.woff2 sortie.js [largeur] [graisse] : contours des lettres pour le texte en vrai relief (three.js)
import sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
f = TTFont(sys.argv[1]); ax = {a.axisTag for a in f['fvar'].axes} if 'fvar' in f else set(); lim = {}
if 'wdth' in ax: lim['wdth'] = float(sys.argv[3])
if 'wght' in ax: lim['wght'] = float(sys.argv[4])
if lim: f = instantiateVariableFont(f, {**{a: None for a in ax if a not in lim}, **lim})
gs, cm = f.getGlyphSet(), f.getBestCmap(); G = {}
for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ÉÈÊÀÇÔéèêàçôùû€.,:!?'’-+%/":
    if ord(c) not in cm: print('absent', c); continue
    p = DecomposingRecordingPen(gs); g = gs[cm[ord(c)]]; g.draw(p); K = {'moveTo': 'm', 'lineTo': 'l', 'qCurveTo': 'q', 'curveTo': 'c3', 'closePath': 'c'}; G[c] = [round(g.width), [[K[o], *[round(v) for q in a for v in q]] for o, a in p.value]]
open(sys.argv[2], 'w').write(f"export const U={f['head'].unitsPerEm}, G={json.dumps(G, ensure_ascii=False, separators=(',', ':'))};\n"); print(len(G), 'lettres')
