"""La maison Garcin : chaque menuiserie est un groupe .it qui s'ouvre (classe .ouv)."""
A = lambda k: ''.join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items())
P = lambda d, f='none', **k: f'<path d="{d}" fill="{f}"{A(k)}/>'
R = lambda x, y, w, h, f, **k: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"{A(k)}/>'
E = lambda x, y, a, b, f, **k: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"{A(k)}/>'
T = lambda d, c, w, **k: P(d, 'none', stroke=c, stroke_width=w, stroke_linecap='round', stroke_linejoin='round', **k)
G = lambda s, t='', c='', st='': '<g' + (f' class="{c}"' if c else '') + (f' transform="{t}"' if t else '') + (f' style="{st}"' if st else '') + f'>{s}</g>'
RAL, MUR, MUR2, PI, PI2, TO, TO2, INT, INT2, VER, ARB, ARB2, HER, HER2, TER, TER2 = [f'var(--{v})' for v in 'r mur mur2 pi pi2 to to2 int int2 ver arb arb2 her her2 ter ter2'.split()]
N = '#0b1016'
BL = '#00a1e4'
clips = []


def clip(i, x, y, w, h):
    clips.append(f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>')
    return f'url(#{i})'


def dans(i, x, y, w, h, s): return f'<g clip-path="{clip(i, x, y, w, h)}">{s}</g>'
DEPL = dict(porte=(-163, 0), garage=(188, 0), fenetre=(-36, 12), moustiquaire=(-38, 12))
SERRE = dict(baie='translate(51.700 0) scale(.94 1)', store='translate(51.700 0) scale(.94 1)')


def item(k, s):
    if k in DEPL:
        s = G(s, f'translate({DEPL[k][0]} {DEPL[k][1]})')
    if k in SERRE:
        s = G(s, SERRE[k])
    return f'<g class="it" id="it-{k}" data-k="{k}">{s}</g>'


def encadre(x, y, w, h):
    """appui et tableau, sobres"""
    return R(x - 5, y - 5, w + 10, h + 5, PI) + R(x - 9, y + h, w + 18, 6, PI2)


def piece(i, x, y, w, h, s=''):
    return dans(i, x, y, w, h, R(x, y, w, h, INT) + R(x, y + h * .72, w, h * .28, INT2) + s)


def vitre(x, y, w, h, o='.5'):
    return R(x, y, w, h, VER, opacity=o) + P(f'M{x} {y + h * .62:.0f}L{x + w} {y + h * .1:.0f}v{h * .2:.0f}L{x} {y + h * .82:.0f}Z', '#fff', opacity='.35')


def battant(x, y, w, h, b=5, croix=True):
    """un vantail vitré"""
    s = vitre(x + b, y + b, w - 2 * b, h - 2 * b) + P(f'M{x} {y}h{w}v{h}h-{w}ZM{x + b} {y + b}v{h - 2 * b}h{w - 2 * b}v-{h - 2 * b}Z', RAL, fill_rule='evenodd')
    return s + (R(x + b, y + h * .5 - 1.5, w - 2 * b, 3, RAL) if croix else '')


def lames(x, y, w, h, pas=8, c='#000'):
    return ''.join(R(x, y + i * pas, w, 1.6, c, opacity='.28') + R(x, y + i * pas + 1.6, w, 1.2, '#fff', opacity='.16') for i in range(int(h // pas) + 1))


def volets():
    s, x, y, w, h = '', 505, 240, 56, 96
    s += encadre(x, y, w, h) + piece('c1', x, y, w, h, P(f'M{x} {y}h18q-2 52-14 96h-4ZM{x + w} {y}h-18q2 52 14 96h4Z', '#fff', opacity='.85') + E(533, 262, 9, 6, BL) + R(532, 240, 2, 18, N)) + battant(x, y, 28, h, 4) + battant(x + 28, y, 28, h, 4)
    v = lambda a: R(a, y, 28, h, RAL) + ''.join(R(a + 4 + i * 7, y + 3, 1.4, h - 6, '#000', opacity='.3') for i in range(4)) + R(a + 1, y + 14, 26, 6, '#000', opacity='.22') + R(a + 1, y + h - 22, 26, 6, '#000', opacity='.22') + P(f'M{a + 2} {y + h - 24}L{a + 22} {y + 21}h5L{a + 7} {y + h - 24}Z', '#000', opacity='.16')
    s += G(v(x), c='vg') + G(v(x + 28), c='vd')
    s = G(s, 'translate(67 12)') + '|'
    x = 610
    s += encadre(x, y, w, h) + piece('c2', x, y, w, h, R(616, 292, 44, 6, '#a8703f') + R(620, 270, 6, 22, BL) + R(627, 274, 5, 18, '#e2574c') + R(633, 268, 7, 24, '#f3c14b') + R(641, 272, 5, 20, '#4c7d6a') + E(652, 284, 6, 8, '#6f8f3c')) + battant(x, y, w, h, 5)
    s += dans('c3', x, y, w, h, G(R(x, y - 8, w, h + 8, RAL) + lames(x, y - 6, w, h, 7) + R(x, y + h - 6, w, 6, '#000', opacity='.3'), c='vr')) + R(x - 3, y - 7, w + 6, 10, RAL) + R(x - 3, y, w + 6, 3, '#000', opacity='.3')
    a, b = s.split('|')
    return item('volets', a + G(b, 'translate(-222 12)'))


def chat(x, y):
    return G(P('M0 0q-3-22 12-24 2-14 12-12l2-7 6 5h7l6-5 2 9q6 12-6 17 6 8 4 17Z', '#2a2622') + E(27, -28, 1.8, 2.4, '#f3c14b') + E(37, -28, 1.8, 2.4, '#f3c14b') + P('M31-24h3l-1.500 2Z', '#e8909c') + G(T('M2-2q-16 2-14 14 0 8 7 8', '#2a2622', 5), c='queue'), f'translate({x} {y}) scale(.82)')


def fenetre():
    x, y, w, h = 700, 240, 56, 96
    s = encadre(x, y, w, h) + piece('c4', x, y, w, h, R(704, 252, 20, 16, '#fff') + P('M706 266l6-8 4 5 3-3 4 6Z', BL) + P(f'M{x + w} {y}h-14q0 40 10 96h4Z', '#fff', opacity='.8'))
    s += chat(704, 336)
    return item('fenetre', s + G(battant(x, y, 28, h, 4), c='fg') + G(battant(x + 28, y, 28, h, 4) + R(x + 29, y + 46, 2.5, 13, '#d9dee2', rx=1), c='fd') + R(x - 2, y - 2, w + 4, 3, RAL) + R(x - 2, y + h - 1, w + 4, 3, RAL))


def moustiquaire():
    x, y, w, h = 790, 240, 56, 96
    s = encadre(x, y, w, h) + piece('c5', x, y, w, h, R(800, 312, 38, 24, '#fff') + R(800, 306, 38, 8, BL) + E(819, 268, 11, 11, '#f3c14b', opacity='.8'))
    s += R(x, y, w, 4, RAL) + R(x, y, 4, h, RAL) + R(x + w - 4, y, 4, h, RAL)
    fil = ''.join(R(x + 4 + i * 4, y + 6, .8, h - 8, N, opacity='.42') for i in range(12)) + ''.join(R(x + 4, y + 8 + i * 4, w - 8, .8, N, opacity='.42') for i in range(22))
    s += dans('c6', x, y, w, h, G(R(x + 4, y + 4, w - 8, h - 6, '#fff', opacity='.28') + fil + R(x + 2, y + h - 6, w - 4, 5, RAL), c='mq')) + R(x - 2, y - 5, w + 4, 9, RAL)
    m = E(0, 0, 4, 2.2, N) + T('M-3 1l-3 6M0 2v6M3 1l3 6M4 0l5 3', N, 1) + E(-2, -5, 5, 2.4, '#fff', opacity='.8', transform='rotate(-24)') + E(3, -5, 5, 2.4, '#fff', opacity='.8', transform='rotate(24)')
    return item('moustiquaire', s + G(G(m, c='mst'), 'translate(866 268)'))


def porte():
    x, y, w, h = 500, 414, 82, 154
    s = encadre(x, y, w, h - 7) + piece('c7', x, y, w, h, R(510, 440, 26, 34, BL) + R(513, 443, 20, 28, '#fff') + P('M515 469l7-10 5 6 3-4 3 8Z', '#6f8f3c') + R(546, 500, 26, 5, '#a8703f') + R(549, 505, 3, 46, '#8a5a30') + R(566, 505, 3, 46, '#8a5a30') + P('M552 500q-2-22 7-26 9 4 7 26Z', '#6f8f3c') + P('M553 500h12l-2-9h-8Z', '#e2574c') + P('M508 568l14-30h44l12 30Z', '#e2574c', opacity='.75'))
    f = R(x, y, w, h, RAL) + R(x + 7, y + 8, w - 14, h - 14, '#000', opacity='.1') + ''.join(R(x + 9, y + 28 + i * 27, w - 18, 2.6, '#dfe5e9') for i in range(5)) + R(x + w - 14, y + 74, 4, 30, '#dfe5e9', rx=2) + E(x + w - 12, y + 112, 2.6, 2.6, '#dfe5e9')
    s += G(f, c='pt') + P(f'M{x - 5} {y - 5}h{w + 10}v{h + 5}h-5v-{h}h-{w}v{h}h-5Z', RAL)
    s += R(x - 16, 568, w + 32, 9, PI2) + P(f'M{x + 8} 568h{w - 16}l4 6h-{w - 8}Z', '#8a6b45')
    s += R(480, 390, 122, 8, TO) + R(468, 446, 9, 16, N, rx=2) + E(472, 460, 5, 6, '#ffe19a', **{'class': 'lam'})
    return item('porte', s)


def store():
    s = ''
    n, a, b, a2, b2 = 10, 640, 856, 622, 874
    for i in range(n):
        f = BL if i % 2 == 0 else '#fff'
        x0, x1 = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        X0, X1 = a2 + (b2 - a2) * i / n, a2 + (b2 - a2) * (i + 1) / n
        s += P(f'M{x0:.1f} 390L{x1:.1f} 390L{X1:.1f} 434L{X0:.1f} 434Z', f) + P(f'M{X0:.1f} 434H{X1:.1f}v9a{(X1 - X0) / 2:.1f} 7 0 0 1-{X1 - X0:.1f} 0Z', f) + P(f'M{X0:.1f} 434H{X1:.1f}v9a{(X1 - X0) / 2:.1f} 7 0 0 1-{X1 - X0:.1f} 0Z', '#000', opacity='.12')
    s = P('M650 446h196v26H650Z', N, opacity='.16') + s + R(a2, 432, b2 - a2, 4, RAL)
    return item('store', G(s, c='sb') + R(634, 382, 228, 11, RAL, rx=4) + R(634, 389, 228, 4, '#000', opacity='.25', rx=2))


def baie():
    x, y, w, h = 648, 408, 200, 160
    d = R(660, 512, 92, 26, BL, rx=7) + R(660, 494, 92, 26, '#0b83bb', rx=7) + R(664, 536, 6, 12, N) + R(742, 536, 6, 12, N) + R(676, 500, 22, 20, '#f3c14b', rx=4, transform='rotate(-8 687 510)')
    d += T('M806 548V446', '#8a5a30', 4) + P('M788 446h36l-8-24h-20Z', '#f3c14b') + E(806, 550, 14, 4, '#8a5a30') + R(686, 428, 46, 34, '#fff') + P('M690 458l14-18 9 10 7-6 9 14Z', '#c8623a') + P('M660 552h120l12 16H648Z', '#e9c9a6')
    s = encadre(x, y, w, h - 7) + piece('c8', x, y, w, h, d)
    v = lambda a: battant(a, y, 102, h, 6, False)
    s += dans('c9', x, y, w, h, G(v(746), c='bf') + G(v(648) + R(740, 474, 4, 30, '#dfe5e9', rx=2), c='bm'))
    return item('baie', s + P(f'M{x - 5} {y - 5}h{w + 10}v{h + 5}h-5v-{h}h-{w}v{h}h-5Z', RAL) + R(x - 14, 568, w + 28, 7, PI2))


def garage():
    x, y, w, h = 312, 430, 136, 138
    v = R(318, 446, 34, 24, '#8a5a30') + ''.join(T(f'M{322 + i * 8} 450v14', '#dfe5e9', 2.4) for i in range(4)) + R(404, 446, 38, 5, '#8a5a30') + R(408, 434, 8, 12, BL) + R(420, 436, 12, 10, '#e2574c')
    v += E(380, 562, 58, 6, '#000', opacity='.25') + R(334, 546, 16, 18, N, rx=4) + R(410, 546, 16, 18, N, rx=4) + P('M328 556v-34q0-8 8-10l8-34q2-8 10-8h52q8 0 10 8l8 34q8 2 8 10v34Z', '#fff') + P('M350 508l6-28q1-4 5-4h38q4 0 5 4l6 28Z', '#294252') + P('M362 508l10-32h10l-10 32Z', '#fff', opacity='.3')
    v += P('M328 530h104v9H328Z', BL) + E(341, 524, 8, 6, '#ffe19a') + E(419, 524, 8, 6, '#ffe19a') + R(360, 541, 40, 9, '#d9dee2', rx=2) + P('M368 526v-8l6-5 4 3 4-3 8 6h-4v7Z', N)
    s = encadre(x, y, w, h - 7) + piece('c10', x, y, w, h, v)
    d = R(x, y, w, h, RAL) + ''.join(R(x, y + i * 27.6, w, 2, '#000', opacity='.35') + R(x, y + i * 27.6 + 2, w, 1.2, '#fff', opacity='.2') + R(x + 6, y + i * 27.6 + 13, w - 12, 1.4, '#000', opacity='.14') for i in range(5)) + ''.join(R(x + 14 + i * 29, y + 34, 20, 13, VER, opacity='.75', rx=2) for i in range(4)) + R(x + 62, y + 122, 12, 4, '#dfe5e9')
    return item('garage', s + dans('c11', x, y, w, h, G(d, c='gg')) + P(f'M{x - 4} {y - 4}h{w + 8}v{h + 4}h-4v-{h}h-{w}v{h}h-4Z', RAL))


def portail():
    chien = G(P('M0 0v-20q-2-14 12-14h24q10 0 10 12v22h-7v-14H13V0Z', '#c98a4b') + P('M38-30q-4-16 8-18 14-2 16 8l8 3q0 9-10 9-2 6-12 5Z', '#c98a4b') + P('M43-46q-8 2-7 16 7 2 9-8Z', '#7d4f26') + E(52, -40, 1.8, 2, N) + E(69, -36, 2.6, 2.2, N) + T('M58-31q3 6 7 1', '#e2574c', 3) + R(40, -28, 12, 3, BL) + G(T('M2-30q-10-4-10-16', '#c98a4b', 5), c='queue'), 'translate(112 566)')
    f = R(53, 442, 186, 5, RAL) + R(53, 556, 186, 5, RAL) + R(53, 442, 5, 119, RAL) + R(234, 442, 5, 119, RAL) + ''.join(R(56, 453 + i * 10.4, 180, 6, RAL) for i in range(10)) + P('M104 446h84l-20 112h-44Z', RAL) + P('M104 446h84l-20 112h-44Z', '#000', opacity='.16') + ''.join(R(112, 456 + i * 10.4, 68, 1.2, '#fff', opacity='.14') for i in range(8))
    pil = lambda x: R(x, 424, 26, 146, MUR) + R(x + 17, 424, 9, 146, MUR2) + P(f'M{x - 5} 424h36l-6-10H{x + 1}Z', PI2)
    return item('portail', R(53, 440, 186, 130, '#000', opacity='0') + chien + G(f, c='po') + pil(28) + pil(238) + R(246, 462, 9, 16, N, rx=2) + E(250.500, 467, 2, 2, BL))


def veranda():
    x, y = 886, 412
    s = P('M880 374h224l22 38H866Z', VER, opacity='.75') + piece('c12', x, y, 226, 156, T('M944 412v30', N, 2) + P('M928 458q0-16 16-16t16 16Z', BL) + E(944, 459, 6, 4, '#ffe19a') + P('M900 530h40v24h-40Z', '#a8703f') + P('M896 516q0-10 10-10h28q10 0 10 10v18h-48Z', '#f3c14b') + R(903, 554, 4, 14, '#8a5a30') + R(934, 554, 4, 14, '#8a5a30') + R(1036, 536, 40, 32, '#c8623a') + R(1032, 530, 48, 9, '#d97a50') + G(''.join(P(f'M0 0Q{a} {b} {c} {d}Q{a * .3:.0f} {d * .4:.0f} 0 0Z', '#5f8a3e' if i % 2 else '#7da552') for i, (a, b, c, d) in enumerate(((-44, -20, -46, -62), (-20, -50, -14, -92), (20, -60, 22, -88), (46, -30, 46, -58), (-50, 4, -58, -24), (48, 6, 56, -20)))), 'translate(1056 532)', 'plt'))
    s += ''.join(P(f'M{880 + i * 56} 374L{866 + i * 65} 412h4L{884 + i * 56} 374Z', RAL) for i in range(5)) + R(876, 370, 232, 6, RAL) + R(862, 408, 268, 9, RAL) + R(862, 415, 268, 3, '#000', opacity='.25')
    v = lambda a: battant(a, 418, 57, 150, 5, True)
    s += dans('c13', x, 412, 226, 158, v(886) + v(1055) + G(v(942), c='v1') + G(v(998), c='v2')) + R(882, 416, 6, 152, RAL) + R(1110, 416, 6, 152, RAL) + R(876, 568, 246, 7, PI2)
    return item('veranda', s)


def pergola():
    s = ''.join(P(f'M{1182 + i * 44} 452L{1170 + i * 50} 568h34L{1204 + i * 44} 452Z', '#fff3b8', opacity='.55') for i in range(4))
    s = G(s, c='ray')
    s += R(1184, 446, 7, 122, RAL) + R(1372, 446, 7, 122, RAL) + P('M1184 446h195v5h-195Z', RAL)
    lm = ''
    n = 11
    for i in range(n):
        a, b = 1162 + 236 * i / n, 1162 + 236 * (i + 1) / n
        c, d = 1188 + 187 * i / n, 1188 + 187 * (i + 1) / n
        lm += G(P(f'M{a:.1f} 416H{b:.1f}L{d:.1f} 447H{c:.1f}Z', '#f2f5f6') + P(f'M{b - 4:.1f} 416h4L{d:.1f} 447h-3Z', '#000', opacity='.25'), c='lm')
    s += P('M1162 416h236l-23 31h-187Z', 'var(--trou)') + lm
    s += T('M1200 566v-28M1216 566v-34M1240 566v-28', N, 3) + P('M1196 540h26v-34h6v38h-32Z', BL) + R(1238, 516, 88, 6, '#a8703f') + T('M1250 522l-4 45M1314 522l4 45', '#8a5a30', 4) + P('M1368 540h-26v-34h-6v38h32Z', BL) + T('M1366 566v-26M1348 566v-34', N, 3) + P('M1272 516q-2-12 4-14v-8h8v8q6 2 4 14Z', '#e2574c') + E(1298, 512, 9, 5, '#f3c14b') + P('M1254 516v-12h8v12Z', '#fff', opacity='.85')
    s += R(1152, 402, 256, 15, RAL) + R(1152, 413, 256, 4, '#000', opacity='.25') + R(1154, 416, 12, 154, RAL) + R(1394, 416, 12, 154, RAL) + R(1162, 416, 4, 154, '#000', opacity='.2') + R(1402, 416, 4, 154, '#000', opacity='.2')
    s += G(''.join(E(1180 + i * 25, 418, 4, 2.6, '#ffe19a') for i in range(9)), c='led')
    return item('pergola', s)


def cypres(x, y, h): return P(f'M{x} {y - h}q{h * .16:.0f} {h * .45:.0f} {h * .11:.0f} {h * .9:.0f}q-{h * .11:.0f} {h * .16:.0f}-{h * .22:.0f} 0q-{h * .05:.0f}-{h * .45:.0f} {h * .11:.0f}-{h * .9:.0f}Z', ARB) + P(f'M{x} {y - h}q{h * .16:.0f} {h * .45:.0f} {h * .11:.0f} {h * .9:.0f}q-{h * .05:.0f} {h * .09:.0f}-{h * .11:.0f} {h * .08:.0f}Z', ARB2)


def lavande(x, y, k=1):
    s = ''.join(T(f'M0 0Q{a * .4:.0f}-14 {a}-{24 + abs(9 - abs(a)) * .6:.0f}', '#7d9150', 1.6) + G(E(0, -3, 2.6, 7, '#7b6bd0'), f'translate({a} -{24 + abs(9 - abs(a)) * .6:.0f}) rotate({a * 1.2:.0f})') for a in (-22, -15, -9, -3, 3, 9, 15, 22))
    return G(s, f'translate({x} {y}) scale({k})')


def olivier(x, y, k=1):
    s = R(-14, -26, 28, 26, '#c8623a', rx=3) + R(-17, -30, 34, 7, '#d97a50', rx=2) + T('M0-28q-3-22 2-38M1-46l-10-12M2-50l11-10', '#7a5c3c', 5) + ''.join(E(a, b, c, d, e) for a, b, c, d, e in ((-14, -72, 15, 12, '#7f9563'), (14, -74, 16, 13, '#7f9563'), (0, -86, 20, 14, '#97ab78'), (-8, -80, 9, 7, '#adbf8f')))
    return G(s, f'translate({x} {y}) scale({k})')


TOIT = ('M279 570V276L506 110L594 174', 'M478 570V272L692 114L900 267')


def decor():
    """leur logo en grand : double toit noir, murs blancs"""
    s = G(E(0, 0, 46, 46, 'var(--astre)') + E(0, 0, 62, 62, 'var(--astre)', opacity='.25'), 'translate(896 72)', 'astre')
    s += G(P('M40 0q4-22 28-20 10-20 34-12 22-8 30 12 22 0 22 20Z', '#fff', opacity='var(--nu)'), 'translate(712 52) scale(.6)', 'nua')
    s += G(''.join(E(x, y, r, r, '#fff') for x, y, r in ((470, 60, 1.8), (560, 60, 1.4), (640, 40, 2), (760, 50, 1.6), (850, 130, 1.8), (420, 110, 1.6), (930, 210, 1.4), (1030, 60, 1.8), (1180, 30, 1.6), (1300, 80, 2), (1390, 210, 1.6), (230, 340, 1.6), (60, 350, 1.8))), c='eto')
    s += P('M0 402q70-34 150-26 90-30 190 10v200H0ZM820 470L1010 340q40-22 62-20l40 14q60 10 130 40l198 34v180H820Z', 'var(--mt)') + P('M1010 340q40-22 62-20l40 14 30 9-28 10-22-9-28 14-20-12-34 16Z', 'var(--mt2)')
    s += P('M0 500q90-46 190-28 60-20 130 6v100H0ZM820 520q120-60 260-34 150-44 360 10v80H820Z', ARB, opacity='.28')
    s += cypres(20, 566, 190) + cypres(1140, 566, 128) + cypres(1426, 568, 176)
    s += R(0, 566, 1440, 100, HER) + P('M0 604q380-26 760-6t680-8v76H0Z', HER2) + P('M44 570h204l30 96H-6ZM486 570h164l44 96H480Z', TER) + R(276, 568, 874, 26, TER) + R(1130, 568, 310, 26, TER2) + ''.join(R(312 + i * 60, 568, 2, 26, TER2) for i in range(14)) + ''.join(R(1130 + i * 52, 568, 2, 26, TER) for i in range(6)) + R(276, 592, 1164, 3, PI2)
    s += G(P('M279 570V276L506 110L594 174L692 114L874 248V570Z', MUR) + R(862, 240, 12, 330, MUR2) + P('M296 556h165v14H296ZM495 556h379v14H495Z', MUR2), c='murs')
    s += G(R(673, 170, 38, 38, RAL) + ''.join(R(677 + a * 17, 174 + b * 17, 13, 13, VER) for a in (0, 1) for b in (0, 1)), c='murs')
    return s


def toit():
    return '<g id="toit" class="toit">' + ''.join(f'<path pathLength="1" d="{d}"/>' for d in TOIT) + '</g>'


def avant():
    s = olivier(648, 578, .8) + ''.join(lavande(x, y, k) for x, y, k in ((262, 586, 1), (286, 594, .9), (454, 600, .8), (888, 610, 1.1), (916, 616, 1), (944, 612, 1.15), (1000, 640, 1.2), (380, 650, 1.3), (416, 656, 1.1), (1180, 630, 1.1), (1212, 636, 1), (1420, 612, 1), (14, 610, 1.1)))
    return s


# leurs couleurs : bleu #00a1e4, noir, gris, blanc. Rien d'autre.
CHARTE = {'a8703f': '5d6b76', '8a5a30': '3a454e', '8a6b45': '3a454e', 'e2574c': '00a1e4', 'f3c14b': 'ffffff', 'ffe19a': 'ffffff', 'ffd84d': 'ffffff', 'd97a50': '3a454e', 'c8623a': '262626', '6f8f3c': '0b5f86', '5f8a3e': '0b5f86', '7da552': '2b8fbc', '4c7d6a': '0b5f86', 'c98a4b': '5d6b76', '7d4f26': '262626', 'e9c9a6': 'ffffff', 'fff3b8': 'ffffff', '2a2622': '0b1016', 'e8909c': '5d6b76', '7f9563': '0b5f86', '97ab78': '2b8fbc', 'adbf8f': '6cc4ea', '7a5c3c': '3a454e', '7b6bd0': '00a1e4', '7d9150': '0b5f86', '294252': '262626'}


def charte(s):
    for a, b in CHARTE.items():
        s = s.replace('#' + a, '#' + b)
    return s


ORDRE = ['portail', 'garage', 'porte', 'volets', 'fenetre', 'moustiquaire', 'baie', 'store', 'veranda', 'pergola']
CADRES = dict(portail=(20, 405, 254, 172), garage=(486, 414, 164, 160), porte=(313, 380, 130, 196), volets=(541, 238, 124, 124), fenetre=(650, 238, 84, 124), moustiquaire=(738, 238, 108, 124), baie=(632, 396, 232, 180), store=(610, 372, 276, 110), veranda=(856, 362, 280, 214), pergola=(1142, 392, 276, 184))
PINS = dict(portail=(146, 420), garage=(568, 420), porte=(378, 492), volets=(600, 244), fenetre=(692, 244), moustiquaire=(780, 244), baie=(748, 508), store=(748, 372), veranda=(998, 392), pergola=(1280, 390))


def scene():
    m = dict(portail=portail, garage=garage, porte=porte, volets=volets, fenetre=fenetre, moustiquaire=moustiquaire, baie=baie, store=store, veranda=veranda, pergola=pergola)
    c = decor() + toit() + G(''.join(m[k]() for k in ORDRE), c='pose') + avant()
    pins = ''.join(f'<g class="pin" data-k="{k}" transform="translate({x} {y})"><circle r="17" fill="#fff" opacity=".35" class="ond"/><circle r="11" fill="#fff"/><path class="plu" d="M-5 0H5M0-5V5" stroke="#0b1016" stroke-width="2.600" stroke-linecap="round"/><path class="coc" d="M-5 0l3.500 4L5-4" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/></g>' for k, (x, y) in PINS.items())
    return f'<svg class="maison" viewBox="0 0 1440 660" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>{"".join(clips)}</defs>{charte(c)}{pins}</svg>'
