"""Dessine des plants d'aloe en trait (SVG original, il4n Studio). Usage : python3 aloe_svg.py <couleur> <sortie.svg>"""
import math, sys
col, out = sys.argv[1], sys.argv[2]
W, H = 600, 700
def feuille(cx, cy, ang, L, w, courbe):
    a = math.radians(ang); ux, uy = math.sin(a), -math.cos(a); nx, ny = -uy, ux
    tip = (cx + ux * L + nx * courbe, cy + uy * L + ny * courbe)
    bl = (cx - nx * w, cy - ny * w); br = (cx + nx * w, cy + ny * w)
    c1 = (cx + ux * L * .45 - nx * w * 1.25 + nx * courbe * .3, cy + uy * L * .45 - ny * w * 1.25 + ny * courbe * .3)
    c2 = (cx + ux * L * .45 + nx * w * 1.25 + nx * courbe * .3, cy + uy * L * .45 + ny * w * 1.25 + ny * courbe * .3)
    p = f'M{bl[0]:.1f},{bl[1]:.1f} Q{c1[0]:.1f},{c1[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} Q{c2[0]:.1f},{c2[1]:.1f} {br[0]:.1f},{br[1]:.1f}'
    mid = f'M{cx:.1f},{cy:.1f} Q{cx + ux * L * .5 + nx * courbe * .35:.1f},{cy + uy * L * .5 + ny * courbe * .35:.1f} {tip[0] - ux * L * .12:.1f},{tip[1] - uy * L * .12:.1f}'
    dents = ''
    for k in range(1, 7):  # petites épines sur le bord gauche
        t = k / 8; bx = (1-t)**2*bl[0] + 2*(1-t)*t*c1[0] + t*t*tip[0]; by = (1-t)**2*bl[1] + 2*(1-t)*t*c1[1] + t*t*tip[1]
        dents += f'M{bx:.1f},{by:.1f} l{-nx*7 + ux*5:.1f},{-ny*7 + uy*5:.1f} '
    return f'<path d="{p}"/><path d="{mid}" stroke-width="1.6"/><path d="{dents}" stroke-width="1.6"/>'
g = ''
base = (300, 690)
for ang, L, w, c in [(-58, 330, 22, -40), (-34, 430, 26, -30), (-12, 560, 30, -18), (8, 600, 30, 14), (28, 470, 27, 30), (50, 360, 23, 42), (-22, 250, 18, -10), (18, 280, 19, 12)]:
    g += feuille(*base, ang, L, w * 1.9, c * 1.6)
open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><g fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{g}</g></svg>')
print(out)
