"""Décors de Noël originaux (il4n Studio) : flocon et branche de houx en SVG vectoriel."""
import math
def flocon(col, out, ep=3):
    br = ''
    for k in range(6):
        a = math.radians(k * 60); ux, uy = math.sin(a), -math.cos(a)
        def pt(r, da=0):
            b = a + math.radians(da); return 100 + math.sin(b) * r, 100 - math.cos(b) * r
        x, y = pt(88); br += f'M100,100 L{x:.1f},{y:.1f} '
        for r, l in ((38, 22), (62, 16)):
            cx, cy = pt(r)
            for s in (-1, 1):
                b = a + s * math.radians(42); br += f'M{cx:.1f},{cy:.1f} l{math.sin(b)*l:.1f},{-math.cos(b)*l:.1f} '
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><path d="{br}" fill="none" stroke="{col}" stroke-width="{ep}" stroke-linecap="round"/><circle cx="100" cy="100" r="7" fill="none" stroke="{col}" stroke-width="{ep}"/></svg>')

def feuille_houx(cx, cy, ang, L, w):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    pts = []
    n = 4  # pointes de chaque côté
    for s in (1, -1):
        cote = []
        for i in range(n * 2 + 1):
            t = i / (n * 2); larg = math.sin(math.pi * t) * w * (1.25 if i % 2 else .78)
            cote.append((cx + ux * L * t + s * nx * larg, cy + uy * L * t + s * ny * larg))
        pts += cote if s == 1 else cote[::-1]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'
    nerv = f'M{cx:.1f},{cy:.1f} L{cx+ux*L*.92:.1f},{cy+uy*L*.92:.1f}'
    return d, nerv

def houx(out, vert='#1f4a33', vert2='#2f6b45', rouge='#c0262f'):
    g = ''
    for (ang, L, w, c) in [(-160, 120, 34, vert), (-25, 130, 36, vert2), (-95, 105, 30, vert)]:
        d, n = feuille_houx(150, 120, ang, L, w)
        g += f'<path d="{d}" fill="{c}"/><path d="{n}" stroke="#a9c99e" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    for (x, y, r) in [(150, 124, 15), (172, 132, 13), (138, 142, 13), (162, 150, 11)]:
        g += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{rouge}"/><circle cx="{x - r*.35:.1f}" cy="{y - r*.35:.1f}" r="{r*.28:.1f}" fill="#e8737a"/>'
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 220">{g}</svg>')

flocon('#ffffff', 'flocon_blanc.svg'); flocon('#c9ddc1', 'flocon_menthe.svg'); flocon('#d9a7a9', 'flocon_rose.svg')
houx('houx.svg'); print('ok')
