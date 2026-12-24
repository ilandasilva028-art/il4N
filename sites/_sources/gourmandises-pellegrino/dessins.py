import math, random

random.seed(4)
P = lambda d, f='none', **k: f'<path d="{d}" fill="{f}"' + ''.join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()) + '/>'
E = lambda x, y, a, b, f, **k: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"' + ''.join(f' {n.replace("_", "-")}="{v}"' for n, v in k.items()) + '/>'
T = lambda d, c, w, **k: P(d, 'none', stroke=c, stroke_width=w, stroke_linecap='round', stroke_linejoin='round', **k)
G = lambda s, t='': f'<g transform="{t}">{s}</g>'


def feston(cx, cy, r, n, b, k=1):
    """rond festonné (n dents, bosse b, aplatissement k)"""
    p = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * k * math.sin(2 * math.pi * i / n)) for i in range(n)]
    d = f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(n):
        a = 2 * math.pi * (i + .5) / n
        q = p[(i + 1) % n]
        d += f'Q{cx + (r + b) * math.cos(a):.1f} {cy + (r + b) * k * math.sin(a):.1f} {q[0]:.1f} {q[1]:.1f}'
    return d + 'Z'


# ---------- les 8 pièces, dans un carré de 120, posées sur y=112 ----------
def sable():
    s = P(feston(62, 63, 47, 14, 12), '#a8692a') + P(feston(60, 59, 47, 14, 12), '#edbb6c')
    s += P(feston(60, 59, 38, 14, 8), '#f6cf8b') + E(60, 59, 21, 21, '#edbb6c') + E(60, 59, 17, 17, '#c22f4c') + E(60, 59, 17, 17, '#8f1a36', opacity='.35') + E(59, 57, 14.5, 14, '#d13d59')
    s += T('M50 53q4-7 11-7', '#ffc9cf', 3.4)
    for i in range(26):
        a, r = random.uniform(0, 6.28), random.uniform(25, 45)
        s += E(round(60 + r * math.cos(a), 1), round(59 + r * math.sin(a), 1), 1.5, 1.2, '#fff6e2')
    return s


def navette():
    s = P('M4 68Q28 34 62 36q36 0 54 28-20 34-56 34Q26 98 4 68Z', '#a8692a') + P('M4 64Q28 30 62 32q36 0 54 28-20 34-56 34Q26 94 4 64Z', '#e2a24e')
    s += P('M12 62Q34 38 62 38q30 0 46 20-22-10-46-10-28 0-50 14Z', '#f3c579')
    s += P('M24 66q18-14 38-14 22 0 36 12-16 10-36 10-22 0-38-8Z', '#8a5220') + P('M30 66q14-9 32-9 18 0 30 8-14 6-30 6-18 0-32-5Z', '#f7dca6')
    s += T('M20 78q16 10 40 10M84 84q12-4 20-12', '#c5832f', 3)
    return s


def croquant():
    s = P('M10 40Q14 24 32 26l66 10q14 3 13 17l-4 28q-3 13-17 12L22 84Q8 81 9 68Z', '#8f531f') + P('M10 36Q14 20 32 22l66 10q14 3 13 17l-4 24q-3 13-17 12L22 78Q8 75 9 62Z', '#d9964a')
    s += P('M18 38q3-9 14-8l64 10q8 1 7 10l-1 5Q98 47 90 46L30 38q-8-1-12 6Z', '#eab76d')
    for x, y, r in ((34, 52, -25), (56, 44, 20), (58, 66, -8), (80, 56, 35), (32, 68, 15), (90, 72, -20)):
        s += G(P('M-13 0Q-6-8 13 0-6 8-13 0Z', '#7a4218') + P('M-10 0Q-4-5.500 10 0-4 5.500-10 0Z', '#fff0d2') + T('M-6 0H6', '#e3c79a', 1.4), f'translate({x} {y}) rotate({r})')
    s += ''.join(E(x, y, 1.6, 1.3, '#8f531f') for x, y in ((46, 58), (70, 48), (72, 74), (22, 56), (98, 60), (45, 74)))
    return s


def cookie():
    d = 'M58 12Q80 8 94 24q16 14 14 36 0 24-18 36-16 14-38 10-24-2-34-22Q8 66 14 46 22 16 58 12Z'
    s = G(P(d, '#8f531f'), 'translate(1 5)') + P(d, '#d99a52') + P('M56 18q20-4 33 10 14 12 13 30-8-22-26-28-24-10-52 8 8-18 32-20Z', '#eab878')
    s += T('M34 84q12 10 26 8M88 78q8-8 9-18M46 32l8 6M70 92l4-8', '#b97934', 3)
    for x, y, w, h, r in ((40, 44, 20, 15, 12), (70, 36, 18, 14, -18), (84, 62, 17, 14, 30), (58, 66, 22, 16, -8), (34, 72, 16, 12, 24), (72, 88, 16, 12, -12), (54, 92, 11, 9, 10)):
        s += G(f'<rect x="{-w / 2}" y="{-h / 2 + 2}" width="{w}" height="{h}" rx="4" fill="#2c140c"/><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="#5a2c1a"/>' + T(f'M{-w / 2 + 4} {-h / 2 + 4}h{w / 2.6:.1f}', '#9a5b3c', 2.4), f'translate({x} {y}) rotate({r})')
    return s


def framboise(x, y, k=1):
    b = ''.join(E(a, c, 5.6, 5.4, f) + E(a - 1.4, c - 1.8, 1.7, 1.3, '#f3a3b0') for a, c, f in ((-8, 0, '#a81f42'), (0, -3, '#c93257'), (8, 0, '#a81f42'), (-5, 7, '#c93257'), (5, 7, '#b52a4e'), (0, 12, '#a81f42')))
    return G(b + P('M-9-6q5-3 9 0 4-3 9 0-4 5-9 3-5 2-9-3Z', '#6f8f3c'), f'translate({x} {y}) scale({k})')


def cupcake():
    s = P('M26 62h68l-9 46q-1 5-6 5H41q-5 0-6-5Z', '#7d4a2e') + P('M26 62h62l-8 51H41q-5 0-6-5Z', '#c98a63')
    s += ''.join(T(f'M{34 + i * 10.4:.1f} 66L{40 + i * 8:.1f} 110', '#9d6442', 3) for i in range(6)) + ''.join(T(f'M{38 + i * 10.4:.1f} 66L{43.5 + i * 8:.1f} 110', '#e7b491', 2) for i in range(5))
    s += P('M18 60q-4-16 12-20-2-14 14-16 2-14 18-18 14 4 14 18 16 2 13 16 16 4 13 20-6 10-20 7-10 6-22 1-12 5-22-1-14 3-20-7Z', '#e88ba0')
    s += P('M84 40q8 14-10 22-16 4-34 2 24 8 40 3 16 3 22-7 3-16-13-20Z', '#c9607c', opacity='.8')
    s += T('M28 46q30 12 58-4M40 30q20 8 38-4', '#c9607c', 3.4) + T('M26 54q2-6 8-7M40 28q3-3 7-3M54 14q3-4 7-5', '#fbd3da', 4)
    s += ''.join(G(f'<rect x="-3.500" y="-1.200" width="7" height="2.400" rx="1.200" fill="{c}"/>', f'translate({x} {y}) rotate({r})') for x, y, r, c in ((38, 52, 20, '#fff'), (56, 58, -30, '#f1c744'), (72, 52, 50, '#fff'), (50, 38, 10, '#f1c744'), (68, 33, -20, '#fff'), (84, 58, 15, '#f1c744')))
    return s + framboise(61, 9, .95)


def citron():
    s = P('M12 60l22-22q3-3 8-3h58q10 0 11 10l3 46q0 8-8 8H20q-9 0-9-9Z', '#b87726')
    s += P('M12 62q18-12 38 0l2 34q0 4-5 4H20q-9 0-9-9Z', '#f6d98d') + P('M50 62l24-24h26q10 0 11 10l3 43q0 8-8 8H50Z', '#d6953b') + P('M12 62q18-12 38 0v7q-18-11-38 1Z', '#c98631')
    s += ''.join(E(x, y, 2, 1.6, '#e2b75c') for x, y in ((22, 78), (32, 84), (40, 76), (26, 92), (42, 92), (18, 86)))
    s += P('M9 58q3-6 24-23 4-3 9-3h58q11 0 12 11 1 14-5 14t-7-6q-6 0-6 9t-7 9-7-10q-7 0-7 6t-6 6-6-8q-6-4-10 2-4 9-9 2-6-6-13-4-6 4-10 0-6 8-10 3-3-4 0-8Z', '#fffaf0')
    s += P('M42 37h56q7 0 9 7-6-3-14-3H46q-10 0-24 14 8-14 20-18Z', '#fff') + T('M58 43h30', '#e9ddc6', 3)
    r = E(0, 0, 13, 12, '#e8b21f') + E(0, 0, 11, 10, '#fff3b0') + E(0, 0, 9.4, 8.4, '#f7d44a') + ''.join(T(f'M0 0L{9.4 * math.cos(a):.1f} {8.4 * math.sin(a):.1f}', '#fff3b0', 1.5) for a in [i * math.pi / 4 for i in range(8)])
    return s + G(r, 'translate(76 28) rotate(-14)') + G(r, 'translate(54 32) rotate(10) scale(.8)')


def fraise(x, y, k=1, r=0):
    return G(P('M-10-4Q-12-12 0-11 12-12 10-4 8 9 0 13-8 9-10-4Z', '#a51c34') + P('M-9-5Q-10-11 0-10 9-11 8-5 4 7-1 10-7 6-9-5Z', '#d5354a') + ''.join(E(a, b, 1, 1.3, '#ffd88a') for a, b in ((-4, -4), (2, -5), (-2, 1), (4, 0), (0, 6))) + P('M-9-9q5-5 9-1 4-4 9 1-5 4-9 1-4 3-9-1Z', '#6f8f3c'), f'translate({x} {y}) rotate({r}) scale({k})')


def choco():
    s = P('M8 50v44q0 18 52 18t52-18V50Z', '#6b3420') + P('M84 60v49q28-4 28-15V50q0 6-28 10Z', '#4c2213')
    s += P('M8 72q0 14 52 14t52-14v9q0 14-52 14T8 81Z', '#f0c9a0') + P('M84 84q28-4 28-12v9q0 9-28 12Z', '#d9a87a')
    s += E(60, 48, 52, 19, '#2f150d')
    s += P('M8 48q0 14 6 15v9q0 6 5 6t5-6v-4q5 3 10 4v13q0 6 5 6t5-6V74q7 1 11 1v5q0 6 5 6t5-6v-5l10-1v10q0 6 5 6t5-6V71q6-1 10-3v2q0 5 4 5t4-5v-7q9-5 9-15Z', '#2f150d')
    s += E(60, 45, 47, 15, '#47210f') + T('M22 42q12-9 34-10', '#8a5335', 4) + T('M17 62v7M39 72v10M75 74v8', '#7a452c', 3)
    return s + fraise(38, 38, .95, -18) + fraise(82, 38, .95, 16) + fraise(60, 44, 1.05, 4) + fraise(60, 28, 1.05, -6) + P('M44 26q-8-6-5-14 9 3 9 12ZM76 26q8-7 4-14-9 4-8 12Z', '#7d9b48')


def tarte():
    s = P('M4 62q2 34 56 40 54-6 56-40Z', '#a8692a') + ''.join(P(f'M{6 + i * 9.9:.1f} 64q5-3 9.900 0l{(5 - i) * 1.6 - .8:.1f} {30 - abs(5 - i) * 3.4:.1f}q-4 3-8 0Z', '#d9964a' if i % 2 else '#eab76d') for i in range(11))
    s += P(feston(60, 58, 53, 22, 7, .47), '#eab76d') + P(feston(60, 57, 48, 22, 6, .45), '#c5832f') + E(60, 57, 46, 19, '#fbe6ac')
    r = []
    for n, a, b in ((11, 37, 13.5), (6, 19, 6.500), (1, 0, 0)):
        for i in range(n):
            t = 2 * math.pi * i / n + n
            r.append((60 + a * math.cos(t), 54 + b * math.sin(t), math.cos(t) * 28))
    for x, y, t in sorted(r, key=lambda q: q[1]):
        s += G(P('M-9 5Q-10-9 0-13 10-9 9 5 0 11-9 5Z', '#a51c34') + P('M-7.500 4Q-8-8 0-11.500 8-8 7.500 4 0 8-7.500 4Z', '#dd4055') + P('M-3 3Q-3-4 0-7 3-4 3 3Z', '#fbb9b5') + T('M-5-3q1-4 3-5', '#ffd5d3', 1.8), f'translate({x:.1f} {y:.1f}) rotate({t:.0f})')
    return s + G(P('M0 0q-9-2-11-10 9 0 11 10ZM0 0q1-9 9-12 1 9-9 12Z', '#7d9b48') + T('M0 0l-7-6M0 0l5-7', '#54702b', 1.2), 'translate(60 44)')


PIECES = dict(sable=sable, navette=navette, croquant=croquant, cookie=cookie, cupcake=cupcake, citron=citron, choco=choco, tarte=tarte)
SYMBOLES = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + ''.join(f'<symbol id="{k}" viewBox="-4 -8 128 128">{f()}</symbol>' for k, f in PIECES.items()) + '</svg>'
U = lambda i, x, y, w, r=0: f'<use href="#{i}" x="{x}" y="{y}" width="{w}" height="{w}"' + (f' transform="rotate({r} {x + w / 2} {y + w / 2})"' if r else '') + '/>'

# ---------- les présentoirs, 280 x 200, posés sur y=200 ----------
CU, CUL, CUD = '#c98a63', '#eec2a0', '#8a5638'


def pied(y, l, h=None):
    """présentoir en cuivre : plateau à y, demi-largeur l"""
    return P(f'M126 {y + 8}q14 8 28 0l-5 {182 - y - 8}q16 4 24 10 4 5-2 8h-62q-6-3-2-8 8-6 24-10Z', CU) + P(f'M144 {y + 10}l10-2-5 {182 - y - 8}q16 4 24 10 4 5-2 8h-24q-2-60-3-{190 - y}Z', CUD, opacity='.55') + P(f'M{140 - l} {y}h{2 * l}q-2 13-14 13H{154 - l}q-12 0-14-13Z', CU) + P(f'M{140 - l} {y}h{2 * l}l-1 5H{141 - l}Z', CUL)


def verre(d, e=''):
    return P(d, '#ffffff', opacity='.2') + T(d, '#ffffff', 3.5, opacity='.85') + e


def ombre(l): return E(140, 198, l, 5, '#1a1412', opacity='.18')


def presentoir(k):
    if k == 'sable':
        c = U('sable', 78, 104, 66, -10) + U('sable', 136, 106, 66, 14) + U('sable', 106, 66, 66, 4) + U('sable', 108, 116, 66)
        return ombre(100) + P('M46 178h188q-3 18-20 18H66q-17 0-20-18Z', CU) + P('M46 178h188l-1 6H47Z', CUL) + c + verre('M62 178V110q0-78 78-78t78 78v68Z', E(140, 25, 9, 9, CU) + T('M80 112q2-44 36-58', '#fff', 7, opacity='.75') + T('M78 136v14', '#fff', 7, opacity='.75'))
    if k == 'navette':
        b = P('M36 146h208l-18 46q-2 6-9 6H63q-7 0-9-6Z', '#b98246') + ''.join(T(f'M{44 + i * 4} {158 + i * 11}H{236 - i * 4}', '#8f5d2b', 3) for i in range(4)) + ''.join(T(f'M{56 + i * 21} 148l{(4 - i) * 2.4:.0f} 48', '#d6a468', 5) for i in range(9)) + P('M30 140h220q6 0 6 6t-6 6H30q-6 0-6-6t6-6Z', '#d6a468') + T('M34 143h212', '#ecc792', 2.5)
        n = U('navette', 40, 76, 84, -8) + U('navette', 158, 76, 84, 8) + U('navette', 98, 80, 88) + U('navette', 64, 46, 84, 6) + U('navette', 130, 48, 84, -9) + U('navette', 98, 20, 84, 3)
        return ombre(112) + n + P('M50 142q20-10 30-2 24-12 40 0 20-12 40 0 24-10 34 0 20-8 36 2Z', '#fffaf0') + b
    if k == 'croquant':
        c = U('croquant', 82, 118, 76, 8) + U('croquant', 124, 116, 76, -12) + U('croquant', 90, 82, 76, -14) + U('croquant', 122, 80, 74, 20) + U('croquant', 98, 50, 74, 80)
        return ombre(84) + P('M74 74q0-16 14-18h104q14 2 14 18v106q0 16-16 16H90q-16 0-16-16Z', '#ffffff', opacity='.25') + c + verre('M74 74q0-16 14-18h104q14 2 14 18v106q0 16-16 16H90q-16 0-16-16Z', T('M88 78v74', '#fff', 7, opacity='.7')) + P('M84 40h112q7 0 7 8t-7 8H84q-7 0-7-8t7-8Z', CU) + P('M84 40h112q5 0 6 5H78q1-5 6-5Z', CUL) + E(140, 32, 12, 9, CU) + P('M104 128h72v34h-72Z', '#fffaf0') + T('M110 134h60v22h-60Z', CU, 1.6) + T('M120 145h40', '#1a1412', 3)
    if k == 'cookie':
        s = ''
        for i in range(5):
            y, d = 176 - i * 19, (-3, 4, -1, 5, 0)[i]
            s += f'<rect x="{52 + d}" y="{y - 1}" width="112" height="20" rx="10" fill="#8f531f"/><rect x="{52 + d}" y="{y - 3}" width="112" height="17" rx="8.500" fill="#d99a52"/>' + ''.join(f'<rect x="{62 + d + q}" y="{y + 2}" width="{w}" height="7" rx="3" fill="#47210f"/>' for q, w in ((4 + i * 3, 13), (34, 10), (58 - i * 2, 14), (82, 9)))
        s += T('M104 80q-4 60 0 116M50 142h116', '#f6ead6', 3.5) + P('M106 92q-24-22-30-6-2 12 28 8ZM106 92q24-22 30-6 2 12-28 8Z', 'none', stroke='#f6ead6', stroke_width=3.5) + T('M104 94l-14 18M108 94l16 16', '#f6ead6', 3.5)
        return ombre(110) + s + U('cookie', 134, 96, 106, 10)
    if k == 'cupcake':
        return ombre(70) + pied(136, 118) + U('cupcake', 36, 63, 78, -3) + U('cupcake', 166, 63, 78, 3) + U('cupcake', 94, 48, 92)
    if k == 'citron':
        l = lambda x, y, r: G(E(0, 0, 24, 17, '#e8b21f') + P('M20-6q9 0 12 5-4 7-12 7Z', '#e8b21f') + E(-3, -3, 18, 11, '#f7d44a') + T('M-14-7q6-5 14-5', '#fff3b0', 4), f'translate({x} {y}) rotate({r})')
        return ombre(116) + P('M22 180h236q7 0 7 8t-7 9H22q-7 0-7-9t7-8Z', '#9b6a3c') + P('M22 180h236q5 0 6 5H16q1-5 6-5Z', '#c99560') + U('citron', 38, 30, 164) + l(222, 164, -8) + P('M196 150q-2-18 16-24 4 16-8 26Z', '#7d9b48')
    if k == 'choco':
        return ombre(70) + pied(150, 104) + U('choco', 58, -8, 164)
    if k == 'tarte':
        return ombre(70) + pied(146, 110) + U('tarte', 48, -10, 184)


# ---------- les villages de la tournée, 220 x 170 ----------
def cypres(x, y, h): return P(f'M{x} {y - h}q{h * .17:.0f} {h * .45:.0f} {h * .12:.0f} {h * .85:.0f}q-{h * .12:.0f} {h * .2:.0f}-{h * .24:.0f} 0q-{h * .05:.0f}-{h * .4:.0f} {h * .12:.0f}-{h * .85:.0f}Z', '#3f5a36') + P(f'M{x} {y - h}q{h * .17:.0f} {h * .45:.0f} {h * .12:.0f} {h * .85:.0f}q-{h * .06:.0f} {h * .1:.0f}-{h * .12:.0f} {h * .06:.0f}Z', '#2d4427')
def maison(x, y, w, h, m='#ecd2a4', t='#b8623f'): return P(f'M{x} {y - h}h{w}v{h}h-{w}Z', m) + P(f'M{x + w * .7:.0f} {y - h}h{w * .3:.0f}v{h}h-{w * .3:.0f}Z', '#00000018') + P(f'M{x - 4} {y - h}l{w / 2 + 4:.0f}-{w * .28:.0f} {w / 2 + 4:.0f} {w * .28:.0f}Z', t) + P(f'M{x + w * .28:.0f} {y - h * .72:.0f}h{w * .2:.0f}v{h * .24:.0f}h-{w * .2:.0f}Z', '#5d7f8c')


def ville(k):
    ciel, sol, s = '#f8dfae', '#a9b36b', ''
    if k == 'vaison':
        s = E(170, 34, 15, 15, '#fff3c9') + P('M0 96q40-52 78-50l34 4q36 10 60 46Z', '#b79a63') + P('M62 46V22h9v-6h7v6h8v-6h7v6h9v26Z', '#8f7648') + maison(26, 84, 24, 22) + maison(50, 72, 22, 24, '#f3e0b8') + maison(110, 78, 26, 24) + maison(136, 90, 24, 22, '#f3e0b8')
        s += P('M0 138h220v32H0Z', '#7fb0b2') + T('M20 154h30M120 158h40M176 148h24', '#cfe6e2', 3) + P('M0 98q110-20 220 0v42h-34q-4-34-76-34T34 140H0Z', '#d9bb84') + P('M34 140q4-34 76-34t76 34h-10q-8-24-66-24t-66 24Z', '#b08f58') + T('M0 98q110-20 220 0', '#efd9ab', 6)
        return ciel, '#7fb0b2', s
    if k == 'velleron':
        s = ''.join(E(x, y, 1.6, 1.6, '#fff3c9') for x, y in ((20, 20), (52, 38), (92, 16), (130, 34), (168, 14), (204, 40), (188, 62))) + P('M182 20q-14 4-12 18 4 12 18 10-18 8-26-8-4-18 20-20Z', '#fff3c9')
        s += P('M96 60h30v80H96Z', '#54607a') + P('M92 60l19-26 19 26Z', '#3a4259') + T('M111 34V22M106 27h10', '#3a4259', 3) + P('M104 72q7-10 14 0v16h-14Z', '#ffd98a') + maison(40, 140, 52, 48, '#5f6b87', '#3a4259') + maison(130, 140, 54, 56, '#5f6b87', '#3a4259')
        s += P('M34 118h152v52H34Z', '#6b3b24') + P('M34 118h152v7H34Z', '#c98a63') + ''.join(P(f'M{28 + i * 20.5:.1f} 88h20.500v18q-10 10-20.500 0Z', '#f6ead6' if i % 2 else '#c98a63') for i in range(8)) + ''.join(E(48 + i * 21, 114, 8, 5, c) for i, c in enumerate(('#e2a24e', '#c93257', '#f1c744', '#6b3420', '#e88ba0', '#e2a24e', '#d99a52')))
        s += T('M0 66q55 26 110 8 60 20 110-10', '#f6ead6', 1.6) + ''.join(E(x, y, 4, 5, '#ffe19a') for x, y in ((22, 77), (52, 83), (84, 82), (128, 80), (160, 83), (196, 73)))
        return '#27304a', '#1d2438', s
    if k == 'remy':
        s = P('M0 112l28-34 18 14 30-44 26 30 24-22 34 36 24-20 36 36v20H0Z', '#c9c2b0') + P('M76 48l26 30 8 20-24-14ZM126 56l34 36-10 8Z', '#a9a28f')
        s += P('M34 86h72v64H34Z', '#e6cb94') + P('M54 150v-26q16-24 32 0v26Z', '#8a734a') + P('M30 80h80v9H30Z', '#cdac70') + T('M42 96v50M98 96v50', '#cdac70', 5)
        s += P('M134 116h44v34h-44Z', '#e6cb94') + P('M138 84h36v32h-36Z', '#d9bb84') + P('M144 116V98q6-9 12 0v18ZM159 116V98q5-8 10 0v18Z', '#8a734a') + P('M131 112h50v6h-50ZM135 80h42v6h-42Z', '#cdac70') + T('M145 80V62M153 80V60M161 80V60M168 80V62', '#e6cb94', 5) + P('M138 62q18-24 37 0Z', '#cdac70')
        return '#fbe3bd', '#b7bd74', s + cypres(120, 152, 74) + cypres(198, 154, 92) + cypres(16, 154, 82)
    if k == 'nyons':
        s = P('M0 110q50-40 110-30 60-22 110 16v50H0Z', '#a7b98a') + P('M126 60h44v84h-44Z', '#e6cb94') + P('M156 60h14v84h-14Z', '#cdac70') + P('M122 58h52v6h-52Z', '#b08f58') + ''.join(P(f'M{x} {y}v-12q5-8 10 0v12Z', '#7a6238') for y in (88, 118) for x in (132, 146)) + P('M134 58l14-34 14 34Z', '#d9bb84') + P('M143 44q5-7 10 0v10h-10Z', '#7a6238') + E(148, 18, 4, 7, '#cdac70')
        a = T('M0 0q-4-22 4-38M2-18q-14-6-18-18M3-24q14-4 18-18', '#7a5c3c', 8) + ''.join(E(x, y, a_, b, c) for x, y, a_, b, c in ((-16, -46, 22, 17, '#7c9160'), (20, -50, 24, 18, '#7c9160'), (2, -62, 28, 20, '#93a873'), (-24, -56, 14, 11, '#93a873'), (30, -60, 14, 11, '#a5b985'))) + ''.join(E(x, y, 2.6, 3.4, '#38351f') for x, y in ((-20, -40), (-6, -50), (12, -44), (24, -52), (4, -66), (-26, -54)))
        return '#fdeccb', '#c3b36a', s + G(a, 'translate(56 154) scale(1.15)') + G(a, 'translate(196 156) scale(.72)')
    if k == 'uzes':
        s = maison(0, 146, 44, 50) + maison(38, 146, 40, 66, '#f3e0b8') + maison(144, 146, 42, 58) + maison(182, 146, 44, 46, '#f3e0b8')
        for i in range(6):
            w, y = 25 - i * 1.6, 146 - i * 19
            s += P(f'M{110 - w:.1f} {y}v-17h{2 * w:.1f}v17Z', '#ecd2a4') + P(f'M{110 + w * .45:.1f} {y}v-17h{w * .55:.1f}v17Z', '#cfae75') + P(f'M{108 - w:.1f} {y - 17}h{2 * w + 4:.1f}v-3h-{2 * w + 4:.1f}Z', '#b8935a') + ''.join(P(f'M{110 + x:.1f} {y - 2}v-8q4-6 8 0v8Z', '#7a6238') for x in (-w * .7, -4, w * .7 - 8))
        return '#f7d9b0', '#c9a267', s + P('M90 30l20-14 20 14Z', '#b8623f') + T('M110 16V6', '#7a6238', 2.5)
    if k == 'isle':
        s = maison(0, 104, 56, 60) + maison(54, 104, 48, 48, '#f3e0b8') + maison(168, 104, 56, 58, '#f0c9a0') + P('M0 100h220v12H0Z', '#d9bb84') + P('M0 112h220v58H0Z', '#5fa39b') + T('M8 128h34M170 130h40M20 156h40M150 158h34', '#bfe3da', 3)
        r = ''.join(T(f'M0 0L{44 * math.cos(a):.1f} {44 * math.sin(a):.1f}', '#6b4a2c', 4) + G('<rect x="36" y="-8" width="17" height="16" rx="2" fill="#7f9a48"/><rect x="36" y="2" width="17" height="6" rx="2" fill="#5c7534"/>', f'rotate({math.degrees(a):.0f})') for a in [i * math.pi / 5 for i in range(10)])
        s += f'<g transform="translate(130 104)"><g class="roue">{r}<circle r="42" fill="none" stroke="#6b4a2c" stroke-width="5"/><circle r="22" fill="none" stroke="#6b4a2c" stroke-width="4"/><circle r="8" fill="#4c321c"/></g></g>' + P('M72 134q58-10 118 0v36H72Z', '#5fa39b', opacity='.82') + T('M96 140q34-7 68 0M88 152h30M140 152h30', '#dff3ee', 3)
        return '#d5e6d4', '#5fa39b', s


def village(k):
    c, sol, s = ville(k)
    return f'<svg viewBox="0 0 220 170" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 0h220v170H0z" fill="{c}"/><path d="M0 144h220v26H0z" fill="{sol}"/>{s}</svg>'


if __name__ == '__main__':
    h = '<body style="margin:0;background:#f4c9b0">' + SYMBOLES + '<div style="display:grid;grid-template-columns:repeat(8,170px)">' + ''.join(f'<svg viewBox="0 0 120 120" width="170"><use href="#{k}"/></svg>' for k in PIECES) + '</div><div style="display:grid;grid-template-columns:repeat(4,340px);gap:10px">' + ''.join(f'<svg viewBox="0 0 280 204" width="340">{presentoir(k)}</svg>' for k in PIECES) + '</div><div style="display:grid;grid-template-columns:repeat(6,226px);height:180px">' + ''.join(village(k) for k in ('vaison', 'velleron', 'remy', 'nyons', 'uzes', 'isle')) + '</div>'
    open('/tmp/dessins.html', 'w').write(h)
