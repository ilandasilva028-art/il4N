# Musiques originales des vidéos clientes (aucun son protégé). usage : score.py DSP FILM STYLE   (barbier | cour | jardin | dominos | corbeille | rideau | paysage | taille | garcin | rendezvous | chocolats | signal | demitour | noel25 | noeltable | sitepay | eclats)
import math, sys, re, json, os, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import soundfile as sf
R, ST = sys.argv[2], sys.argv[3]; J = open(R + '/voix.js').read(); V = json.loads(re.search(r'V = (.*);', J).group(1)); MO = json.loads(re.search(r'MOTS = (.*);', J).group(1)); D = json.load(open(R + '/film.json'))['duration']; T = [v[0] for v in V]
seed(7); r = np.random.default_rng(7); b = Bus(D, 60); w = Bus(D, 60); tt = lambda s: np.arange(int(SR * s)) / SR; h = lambda m, d: next((t for q, t in MO if q.startswith(m)), d)
def put(B, x, t, g, p=0):
    if t < 0: x = x[int(-t * SR):]; t = 0
    n = int((D - t) * SR) - 10
    if n > 200 and len(x): B.add(x[:n] * np.clip(np.arange(len(x[:n]))[::-1] / 400, 0, 1), t, g, p)
def orgue(f, s): q = tt(s); v = 1 + .004 * np.sin(TAU * 5.6 * q); return sum(a * np.sin(TAU * f * k * np.cumsum(v) / SR) for k, a in ((1, .6), (2, .35), (3, .22), (4, .1))) * np.clip(q / .01, 0, 1) * np.exp(-q * 1.2) * np.clip((s - q) / .04, 0, 1)
TAU = 2 * np.pi
def lerp_(a, b, k): return a + (b - a) * k
def basse(f, s): q = tt(s); return np.tanh(2 * np.sin(TAU * f * q) * np.exp(-q * 1.5)) * np.clip(q / .008, 0, 1) * np.clip((s - q) / .05, 0, 1)
def pince(f, s=.9, bri=5): q = tt(s); return sum(np.sin(TAU * f * k * q + .3 * k) / k ** 1.3 * np.exp(-q * (bri * .6 + k * bri * .45)) for k in range(1, 8)) * np.clip(q / .002, 0, 1)
def piano(f, s=2.2): q = tt(s); return sum(np.sin(TAU * f * k * (1 + .0004 * k * k) * q) / k ** 1.7 * np.exp(-q * (1.3 + .7 * k)) for k in range(1, 7)) * np.clip(q / .004, 0, 1)
def cordes(f, s): q = tt(s); y = sum(2 * ((f * (1 + d) * q + d * 90) % 1) - 1 for d in (-.004, 0, .005)) / 3; return filt(y, 'lp', min(2600, f * 5)) * np.clip(q / .7, 0, 1) * np.clip((s - q) / .6, 0, 1)
def pop(t, f=520, v=.2): q = tt(.13); put(w, np.sin(TAU * (f * q + f * 2 * q * q)) * np.exp(-q * 34), t, v)
def cl(f, L=1.3): q = tt(L); return sum(a * np.sin(TAU * f * k * q) * np.exp(-q * e) for k, a, e in ((1, 1, 4), (2.76, .3, 8), (5.4, .1, 14)))
def grain(t, d, bande, v, p=0): n = int(SR * d); put(w, filt(r.standard_normal(n), 'bp', bande) * np.sin(np.linspace(0, np.pi, n)), t, v, p)
def boum(t, v=.6, f=85): q = tt(1.1); put(w, np.sin(TAU * (f * q - f * .28 * q * q)) * np.exp(-q * 4), t, v)
if ST == 'barbier':   # soul / hip-hop : batterie qui balance, basse ronde, orgue ; tout part à « Suivez la spirale »
    P = 60 / 96; I = T[1]; CH = [('D2', ['F3', 'A3', 'C4', 'E4']), ('G1', ['F3', 'B3', 'D4', 'E4']), ('C2', ['E3', 'G3', 'B3', 'D4']), ('A1', ['G3', 'C#4', 'E4', 'A4'])]
    for m in range(-2, 12):
        t0 = I + m * 2 * P; ba, ns = CH[m % 4]; pl = m >= 0
        if t0 > D - 1.2: break
        for k, g in ((0, .3), (1.5, .2), (2.66, .0)) if pl else ((0, .22),):
            for n in ns: put(b, orgue(hz(n), P * (.9 if k else 1.3)), t0 + k * P, g * .5, (ns.index(n) - 1.5) * .3)
        for k, o in ((0, 1), (.75, 1), (1.5, 1.5), (1.83, 2)): put(b, basse(hz(ba) * o * (1 if hz(ba) > 50 else 1), P * .55), t0 + k * P, .5 if pl else .0)
        if pl:
            for k in (0, .83, 1.16): put(b, kick(), t0 + k * P, .8 if k != .83 else .5)
            for k in (.5, 1.5): put(b, clap(True), t0 + k * P * 1 + (P * .0), .30)
            for k in range(8): put(b, hat(), t0 + (k * .25 + (.05 if k % 2 else 0)) * P, .16 if k % 2 == 0 else .09, .25)
        else:
            for k in (0, .5, 1, 1.5): put(b, clap(True), t0 + k * P, .10); put(b, hat(), t0 + k * P + P * .25, .08)
    for i, t in enumerate(T[1:]): put(w, whoosh(.6, 300, 3600), t - .4, .34, (-.5, .5)[i % 2]); pop(t + .15, 360, .2)
    for k in range(4): grain(.02 + k * .35, .05, (3500, 9000), .26, .5 - k * .3); grain(.08 + k * .35, .035, (5000, 12000), .22, .5 - k * .3)      # accroche : premiers coups de ciseaux
    for k in range(6): grain(T[2] + .15 + k * .33, .05, (3500, 9000), .22); grain(T[2] + .21 + k * .33, .035, (5000, 12000), .20)          # ciseaux
    for k in range(5): grain(T[3] + .25 + k * .22, .14, (1800, 5200), .12, .3)                                                                  # peigne
    put(w, cl(2900, .7), T[4] + .38, .16); grain(T[4] + .7, .35, (2500, 7000), .16); grain(T[4] + 1.2, .4, (2200, 6500), .14)                   # rasoir
    for t in T[2:5]: boum(t + .1, .35); put(w, cl(1320), t + .55, .13)
    boum(T[5] + .3, .5); put(w, cl(1760), T[5] + .5, .16); put(b, orgue(hz('D4'), 1.4), D - 1.5, .2)
elif ST == 'cour':    # piano seul et retenu, puis cordes, puis la cour entière
    P = 60 / 84; I = h('toute', T[3] + .6); U = T[2] + .3; CH = [('A2', ['A3', 'C4', 'E4']), ('F2', ['A3', 'C4', 'F4']), ('C3', ['G3', 'C4', 'E4']), ('G2', ['G3', 'B3', 'D4'])]; n0 = -int(np.ceil(I / (4 * P)))
    for m in range(n0, 8):
        t0 = I + m * 4 * P; pl = m >= 0; mi = t0 > T[2] - .5; ba, ns = CH[m % 4]
        if t0 > D - .8: break
        put(b, piano(hz(ba)), t0, .5)
        for k in range(8):
            t = t0 + k * P / 2
            if k % 2 and not (mi or pl): continue
            n = ns[(k * 2 if pl else k // 2) % 3]; put(b, piano(hz(n) * (2 if (k in (3, 6) and (mi or pl)) else 1)), t, (.42 if pl else .30) * (1 if k % 4 == 0 else .75), (-.3, .3)[k % 2])
        if pl or mi:
            for n in ns: put(b, cordes(hz(n), 4 * P + .5), t0, .26 if pl else .12, (ns.index(n) - 1) * .5)
        if pl:
            for k in range(4): put(b, kick(), t0 + k * P, .46); put(b, clap(True), t0 + (k + .5) * P, .16 if k % 2 else .08); put(b, hat(), t0 + (k + .5) * P, .1)
            put(b, basse(hz(ba) / (1 if hz(ba) < 70 else 2), 1.8 * P), t0, .30); put(b, basse(hz(ba) / (1 if hz(ba) < 70 else 2), 1.4 * P), t0 + 2 * P, .26)
    grain(0, 1.6, (200, 700), .05); put(w, whoosh(.7, 1200, 300), T[1] - .45, .16)
    put(w, whoosh(.5, 400, 2600), U - .15, .30); pop(U + .1, 420, .2); put(w, cl(880, 1.8), U + .95, .22); put(w, cl(1319, 1.8), U + 1.07, .16)
    for t in (T[3], T[3] + .12): put(w, whoosh(.35, 500, 2600), t - .1, .2); pop(t + .1, 480, .16)
    for i in range(19): t = I - .12 + .04 * i; pop(t, 380 + 26 * i, .10); put(w, whoosh(.22, 700, 3000), t - .05, .06, r.uniform(-.8, .8))
    for i in range(16): grain(I + .25 + i * .055, .04, (300, 1400), .09, r.uniform(-.6, .6))                                                      # petits pas
    boum(I, .5); put(w, whoosh(1., 300, 4200), I - .6, .25)
    for i, k in enumerate(('écouter', 'soutenir', 'agir')): t = h(k, T[4] + i * .7); put(w, cl((784, 988, 1319)[i], 1.8), t, .22); put(w, whoosh(.45, 400, 3000), t - .25, .22); boum(t, .3)
    put(w, whoosh(.8, 3400, 300), T[5] - .3, .22); boum(T[5] + .25, .4); put(w, cl(1047, 1.8), T[5] + .5, .16)
    for n in ('C3', 'G3', 'E4', 'C5'): put(b, piano(hz(n), 1.6), D - 1.6, .4)
elif ST == 'dominos':   # ska / marimba sautillant qui trébuche, silence sur STOP, puis repart en majeur
    P = 60 / 132; S0, R0 = T[4], T[4] + .55; CH = [('C2', ['E4', 'G4', 'C5']), ('A1', ['E4', 'A4', 'C5']), ('F2', ['F4', 'A4', 'C5']), ('G2', ['D4', 'G4', 'B4'])]; MI = [('A2', ['C4', 'E4', 'A4']), ('E2', ['B3', 'E4', 'G#4'])]
    def bloc_(t, f, v, p=0): q = tt(.35); put(b, (np.sin(TAU * f * q) + .5 * np.sin(TAU * f * 3.93 * q) * np.exp(-q * 30)) * np.exp(-q * 11), t, v, p)
    k = 0
    while k * P / 2 < S0 - .1:
        t = k * P / 2; ba, ns = MI[(k // 8) % 2]; bloc_(t, hz(ns[(0, 1, 2, 1)[k % 4]]) * (2 if k % 8 > 5 else 1), .34, (-.4, .4)[k % 2]); bloc_(t + P / 4, hz(ns[2]), .14)
        if k % 2 == 0: put(b, basse(hz(ba) * (1 if k % 4 == 0 else 1.5), P * .7), t, .45); put(b, kick(), t, .6)
        else: put(b, clap(True), t, .22)
        put(b, hat(), t, .10, .3); k += 1
    k = 0
    while R0 + k * P / 2 < D - .7:
        t = R0 + k * P / 2; ba, ns = CH[(k // 8) % 4]; bloc_(t, hz(ns[(0, 2, 1, 2)[k % 4]]) * (2 if k % 8 in (3, 6) else 1), .36, (-.4, .4)[k % 2])
        if k % 2: [put(b, pince(hz(n), .22, 9), t, .22, .2) for n in ns]; put(b, clap(True), t, .24)
        else: put(b, basse(hz(ba) * (2 if hz(ba) < 60 else 1) * (1 if k % 4 == 0 else 1.5), P * .8), t, .46); put(b, kick(), t, .7)
        put(b, hat(), t + P / 4, .10, .3); k += 1
    def clac(t, h, v): q = tt(.12); put(w, np.sin(TAU * (1500 - 900 * h) * q) * np.exp(-q * (70 - 30 * h)) + .4 * r.standard_normal(len(q)) * np.exp(-q * 160), t, v, r.uniform(-.4, .4))
    A = [(0, .08), (3, h('horaire', .9)), (9, T[1] + .35), (15, T[2] + .3), (21, T[3] + .42)]
    for (i0, t0), (i1, t1) in zip(A, A[1:]):
        for i in range(i0, i1): clac(lerp_(t0, t1, (i - i0) / (i1 - i0)) + .2, i / 21, .26 + .16 * i / 21)
    boum(T[3] + .8, .9, 70); boum(T[2] + .55, .4); put(w, whoosh(.5, 3000, 200), S0 - .35, .3); q = tt(.5); put(w, sum(np.sign(np.sin(TAU * f * q)) for f in (311, 370)) * .3 * np.exp(-q * 7), S0 + .02, .35)
    put(w, whoosh(.9, 300, 4500), S0 + .2, .34)
    for i in range(22): clac(S0 + .4 + i * .038, 1 - i / 21, .2)
    for i, k in enumerate(('horaires', 'photos', 'téléphone')): t = h(k, T[5] + .2 + i * .7); put(w, cl((1047, 1319, 1568)[i], 1.), t, .22); put(w, whoosh(.35, 500, 3000), t - .3, .2)
    t = h('vérifiez', T[5] + 2); put(w, whoosh(1., 300, 4200), t - .1, .3); [put(w, cl(f, 1.6), t + .7 + .08 * i, .16) for i, f in enumerate((1047, 1319, 1568, 2093))]; pop(T[6], 420, .25); pop(T[7], 560, .25)
elif ST == 'corbeille':   # funk de cuisine : basse slap, clavinet, papier froissé
    P = 60 / 112; I = h('recommence', T[5] + .6); CH = [('E1', ['D4', 'G4', 'B4']), ('A1', ['C#4', 'G4', 'A4']), ('G1', ['D4', 'F4', 'B4']), ('B1', ['D#4', 'A4', 'B4'])]
    def clav(f, s=.16): q = tt(s); return filt(np.sign(np.sin(TAU * f * q)) + .5 * np.sin(TAU * f * 2 * q), 'bp', (400, 4200)) * np.exp(-q * 16)
    n0 = -int(np.ceil(I / (4 * P)))
    for m in range(n0, 9):
        t0 = I + m * 4 * P; pl = m >= 0; ba, ns = CH[m % 4 if pl else 0]
        if t0 > D - .8: break
        for k, o, g in ((0, 1, 1), (.75, 2, .7), (1.5, 1, .8), (1.75, 1.5, .6), (2.5, 2, .8), (3, 1.2, .7), (3.5, 1.5, .8)): put(b, basse(hz(ba) * 2 * o, P * .45), t0 + k * P, .5 * g * (1 if pl else .8))
        for k in (0.5, 1.25, 1.75, 2.5, 3.25, 3.75):
            for n in ns: put(b, clav(hz(n)), t0 + k * P, .13 if pl else .06, .35)
        for k in (0, 1.75, 2.5): put(b, kick(), t0 + k * P, .72 if pl else .5)
        for k in (1, 3): put(b, clap(True), t0 + k * P, .3 if pl else .16)
        for k in range(16): put(b, hat(), t0 + k * P / 4, (.13, .05, .09, .05)[k % 4], -.3)
        if pl:
            for n in ns: put(b, orgue(hz(n), 1.6 * P), t0, .10, -.3)
    J = T[1] - .12
    for i in range(26): grain(J - .68 + i * .026 + r.uniform(0, .01), r.uniform(.02, .06), (1800, 9000), r.uniform(.12, .34), r.uniform(-.3, .3))
    put(w, whoosh(.55, 900, 2600), J, .3); boum(J + .62, .55, 120); [grain(J + .62 + i * .05, .05, (1500, 7000), .22 - .05 * i) for i in range(4)]
    for k in (2, 3, 4): put(w, whoosh(.4, 700, 2800), T[k] - .38, .24, (-.6, .6, -.3)[k - 2]); boum(T[k] + .04, .5, 130); grain(T[k] + .04, .12, (1500, 7500), .28)
    for i in range(14): grain(T[5] + .15 + i * .035, .03, (900, 4000), .05 + .012 * i, (-.4, .4)[i % 2])
    q = tt(.45); put(w, np.sin(TAU * (160 * q + 700 * q * q)) * np.exp(-q * 5), I - .02, .45)
    for i in range(20): grain(I + .25 + i * .03, .05, (1600, 8500), .26 * (1 - i / 24), r.uniform(-.3, .3))
    pr = [t for q_, t in MO if q_.startswith('prix')]; L6 = V[6][1] - T[6]
    for i, t in enumerate((h('titre', T[6]), h('image', T[6] + .36 * L6), pr[-1] if pr else T[6] + .72 * L6)): put(w, cl((880, 1109, 1319)[i], 1.1), t, .2); boum(t, .35, 150); pop(t, 520 + 120 * i, .18)
    G = h('garder', T[7] + 1) - .1; put(w, whoosh(.8, 300, 3800), G - .75, .3); boum(G + .02, .6, 160); q = tt(.05); [put(w, np.sin(TAU * 2300 * q) * np.exp(-q * 90), G + .03 + .09 * i, .3) for i in (0, 1)]; [put(w, cl(f, 1.4), G + .1 + .06 * i, .14) for i, f in enumerate((1319, 1661, 1976))]; pop(T[8], 520, .25)
elif ST == 'rideau':   # synthwave douce : bourdon et horloge, silence, puis néons et arpège
    P = 60 / 100; N = h('non', T[2] + .75); I = T[3]; CH = [('A1', ['A3', 'C4', 'E4', 'G4']), ('F1', ['A3', 'C4', 'F4', 'G4']), ('C2', ['G3', 'C4', 'E4', 'B4']), ('G1', ['G3', 'B3', 'D4', 'A4'])]
    def syn(f, s, cut=2200): q = tt(s); y = sum(2 * ((f * (1 + d) * q) % 1) - 1 for d in (-.005, .004)); return filt(y, 'lp', cut) * np.clip(q / .01, 0, 1) * np.exp(-q * 2.5 / s) * np.clip((s - q) / .03, 0, 1)
    for n in ('A2', 'E3', 'A3', 'C4'): put(b, cordes(hz(n), N + .3), 0, .16, r.uniform(-.4, .4))
    for k in range(int(N / (P / 2))): put(b, basse(hz('A1') * (1 if k % 4 else 1), P * .4), k * P / 2, .34 if k % 2 == 0 else .2); put(b, hat(), k * P / 2, .1, .3)
    n0 = 0
    for m in range(0, 9):
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]
        if t0 > D - .8: break
        for n in ns: put(b, cordes(hz(n), 4 * P + .5), t0, .17, (ns.index(n) - 1.5) * .4)
        for k in range(16): put(b, syn(hz(ns[(0, 2, 1, 3)[k % 4]]) * (2 if k % 8 > 3 else 1), .2, 2600), t0 + k * P / 4, .15, (-.5, .5)[k % 2])
        for k in range(8): put(b, basse(hz(ba) * (1 if hz(ba) > 50 else 2), P * .45), t0 + k * P / 2, .36)
        for k in (0, 2): put(b, kick(), t0 + k * P, .75)
        for k in (1, 3): put(b, clap(False), t0 + k * P, .3)
        for k in range(8): put(b, hat(), t0 + (k + .5) * P / 2, .09, .3)
    B0, B1 = T[1] + .05, V[1][1] + .05; CHU = [.0] + [B0 + (B1 - B0) * i / 4 for i in range(5)]
    for j, t in enumerate(CHU):
        for i in range(9): grain(t + i * .025, .03, (700, 5200), .20, (-.7, -.4, -.1, .2, .5, .7)[j])
        boum(t + .25, .75, 95); put(w, filt(r.standard_normal(int(SR * .22)), 'bp', (250, 1700)) * np.exp(-tt(.22)[:int(SR * .22)] * 20), t + .25, .5)
    for i in range(12): grain(T[2] + .15 + i * .035, .03, (700, 4500), .14)
    for i in range(10): grain(N - .05 + i * .018, .03, (900, 6500), .22)
    boum(N + .12, .8, 110); [put(w, cl(f, 1.6), N + .1 + .04 * i, .18) for i, f in enumerate((880, 1109, 1319, 1760))]
    s_ = h('site', T[3] + 1.6) - .2; put(w, whoosh(1., 200, 3600), s_ - .25, .34); boum(s_ + .35, .5)
    L4 = V[4][1] - T[4]
    for i, (k, d) in enumerate((('prix', .2), ('horaires', L4 * .27), ('adresse', L4 * .5))): t = h(k, T[4] + d); q = tt(.4); put(w, filt(np.sign(np.sin(TAU * 110 * q)), 'bp', (900, 4000)) * (np.floor(q * 28) % 3 > 0) * np.exp(-q * 6), t - .05, .16); put(w, cl((988, 1175, 1480)[i], 1.1), t + .1, .17)
    m = h('minuit', T[4] + L4 * .86); [put(w, cl(440, 2.4), m + .0 + .42 * i, .24 - .06 * i) for i in range(3)]
    for i in range(2): q = tt(.6); put(w, filt(r.standard_normal(len(q)), 'bp', (180, 620)) * np.sin(np.pi * q / .6) ** 2, T[5] + .25 + .75 * i, .16)
    pop(T[6], 520, .24)
elif ST == 'paysage':   # folk de jardin : ukulélé, sifflet, claps ; vent sec avant, oiseaux après
    P = 60 / 118; I = h('déroule', T[1] + .4); CH = [('F2', ['A4', 'C5', 'F5']), ('D2', ['A4', 'D5', 'F5']), ('A#2', ['A#4', 'D5', 'F5']), ('C2', ['G4', 'C5', 'E5'])]; ME = ['C5', 'F5', 'A5', 'G5', 'F5', 'D5', 'C5', 'E5']
    def uke(t, ns, v, bas=False): [put(b, pince(hz(n) / 1.0, .45, 7), t + (.012 * i if not bas else .012 * (2 - i)), v, -.25 + .2 * i) for i, n in enumerate(ns)]
    def sif(f, s): q = tt(s); return np.sin(TAU * f * q + .012 * f / 5 * np.sin(TAU * 5.5 * q)) * np.clip(q / .05, 0, 1) * np.clip((s - q) / .06, 0, 1) + .03 * r.standard_normal(len(q)) * np.clip((s - q) / .06, 0, 1)
    q = tt(I); put(b, filt(r.standard_normal(len(q)), 'bp', (250, 900)) * (.5 + .5 * np.sin(TAU * .45 * q)), 0, .16); [put(b, pince(hz(n), 1.6, 3), t, .3) for n, t in (('D4', 0), ('A3', .55), ('F4', 1.1), ('D4', 1.65)) if t < I - .4]
    for m in range(0, 9):
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]
        if t0 > D - .7: break
        for k, dn, g in ((0, 0, .34), (1, 0, .3), (1.5, 1, .2), (2.5, 1, .2), (3, 0, .3), (3.5, 1, .22)): uke(t0 + k * P, ns, g, dn)
        put(b, basse(hz(ba) * (2 if hz(ba) < 70 else 1), P), t0, .4); put(b, basse(hz(ba) * (3 if hz(ba) < 70 else 1.5), P), t0 + 2 * P, .34)
        for k in range(4): put(b, kick(), t0 + k * P, .5); 
        for k in (1, 3): put(b, clap(True), t0 + k * P, .3); put(b, clap(True), t0 + k * P + .015, .14, .5)
        for k in range(8): put(b, hat(), t0 + k * P / 2, .07, .4)
        if m % 2 == 0 or m > 3: [put(b, sif(hz(ME[(k + m) % 8]), P * .85), t0 + k * P, .10, .15) for k in range(4)]
    for dt in (.14, 0, .26): put(w, whoosh(1.1, 250, 1800), I - .06 + dt, .24, dt * 3 - .4); boum(I - .2 + dt, .4, 100)
    for i in range(40): grain(I + i * .028, .05, (1800, 7000), .09, r.uniform(-.7, .7))
    TE, OM = T[3] - .05, h('ombre', T[4] + .3) - .35; qq = tt(.12); [put(w, np.sin(TAU * (520 + 45 * i) * qq) * np.exp(-qq * 45), TE + .12 + .055 * i, .3, -.3 + .06 * i) for i in range(9)]
    [pop(OM + .16 + .07 * i, 380 + 80 * i, .16) for i in range(6)]; grain(OM + .1, .6, (1500, 6000), .13)
    HA, HB = T[5] + .2, h('droite', T[5] + 1) + .25; q = tt(HB - HA + .3); put(w, filt(np.sign(np.sin(TAU * 92 * q)) + .5 * r.standard_normal(len(q)), 'bp', (300, 3800)) * (.6 + .4 * np.sign(np.sin(TAU * 24 * q))) * np.clip(q / .1, 0, 1) * np.clip((q[-1] - q) / .2, 0, 1), HA - .1, .13)
    S = T[6]; [put(w, cl((1047, 1175, 1319, 1568)[i % 4], .8), S + .5 + .045 * i, .06, r.uniform(-.6, .6)) for i in range(18)]; [boum(S + .3 + .12 * i, .3, 140) for i in range(4)]
    for j in range(7): t = I + 1.2 + j * 1.35; [put(w, np.sin(TAU * (3000 + 500 * i) * tt(.07) + 6 * np.sin(TAU * 30 * tt(.07))) * np.sin(np.pi * tt(.07) / .07), t + .1 * i, .05, r.uniform(-.8, .8)) for i in range(3) if t < S]
    pop(T[7], 520, .24); put(w, cl(1397, 1.4), h('demandez', T[7] + 1), .16)
elif ST == 'taille':   # bluegrass d'atelier : banjo qui roule, basse qui saute ; tronçonneuse, taille-haie, tondeuse, remorque
    P = 60 / 132; I = T[2] + .15; CH = [('G2', ['G4', 'B4', 'D5', 'G5']), ('C2', ['G4', 'C5', 'E5', 'G5']), ('G2', ['G4', 'B4', 'D5', 'G5']), ('D2', ['F#4', 'A4', 'D5', 'A5'])]; RO = [0, 2, 1, 3, 0, 2, 3, 1]
    def ban(n, v, t, p): put(b, pince(hz(n), .32, 10), t, v, p)
    def moteur(a, z, f, v, bande=(200, 3200), ouv=0): q = tt(z - a); y = np.sin(TAU * np.cumsum(f * (1 + .06 * np.sin(TAU * 2.3 * q)) + ouv * np.clip(q / .3, 0, 1)) / SR); put(w, filt(np.tanh(4 * y) + .5 * r.standard_normal(len(q)), 'bp', bande) * np.clip(q / .12, 0, 1) * np.clip((q[-1] - q) / .18, 0, 1), a, v)
    q = tt(I); put(b, filt(r.standard_normal(len(q)), 'bp', (300, 1100)) * (.5 + .5 * np.sin(TAU * .5 * q)), 0, .1)
    for k in range(int(I / (P * 2))): ban(('G4', 'A#4', 'D5', 'C5')[k % 4], .3, k * P * 2, 0); put(b, basse(hz('G2'), P), k * P * 2, .3)
    for m in range(0, 12):
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]
        if t0 > D - .7: break
        for k in range(16): ban(ns[RO[k % 8]], .24 if k % 4 else .36, t0 + k * P / 4, -.3 + .6 * (k % 2))
        for k in (0, 1, 2, 3): put(b, basse(hz(ba) * (2 if hz(ba) < 75 else 1) * (1 if k % 2 == 0 else .75), P * .8), t0 + k * P, .4); put(b, kick() if k % 2 == 0 else clap(True), t0 + k * P, .5 if k % 2 == 0 else .26)
        for k in range(8): put(b, hat(), t0 + k * P / 2, .08, .4)
    A, Z = T[3] + .12, T[4] - .3; tc = [A + (Z - A) * i / 5 for i in range(6)]
    moteur(I - .1, T[4] - .1, 96, .12, ouv=22)
    for i, t in enumerate(tc): grain(t, .05, (900, 6000), .34, (-.4, .4)[i > 2]); put(w, whoosh(.5, 300, 1500), t + .1, .16); boum(t + .72, .45, 105); [grain(t + .72 + .03 * j, .05, (1500, 7000), .14, r.uniform(-.6, .6)) for j in range(5)]
    HA, HB = T[4] + .1, T[5] - .25; moteur(HA - .15, HB + .3, 118, .11, (400, 4200)); [grain(HA + i * .045, .04, (2500, 8000), .13, r.uniform(-.6, .6)) for i in range(int((HB - HA) / .045))]
    TO = T[5]; moteur(TO - .1, TO + 1.35, 62, .16, (90, 1700), 10); [boum(TO - .15 + x, .28, 130) for x in (0, .14, .3)]
    RA = T[6]; boum(RA, .6, 80); put(w, whoosh(.8, 300, 3800), RA + .1, .3); [pop(RA + .5 + .07 * i, 330 + 60 * i, .16) for i in range(7)]; put(w, whoosh(.6, 200, 1500), T[7] - .4, .22)
    S = T[7]; [put(w, cl((784, 988, 1175, 1568)[i % 4], .8), S + .1 + .05 * i, .06, r.uniform(-.6, .6)) for i in range(16)]
    pop(T[8], 520, .24); put(w, cl(1568, 1.4), h('demandez', T[8] + 1.5), .16)
elif ST == 'rendezvous':   # swing manouche : piano seul et triste, puis la pompe démarre quand on la prépare ; éclair, pellicule, clap
    P = 60 / 138; I = T[3] + .12; CH = [('D2', ['D4', 'F4', 'A4', 'C5']), ('G2', ['D4', 'F4', 'B4', 'E5']), ('C2', ['E4', 'G4', 'B4', 'D5']), ('A2', ['C#4', 'G4', 'A4', 'E5'])]; ME = ['A5', 'F5', 'D5', 'E5', 'F5', 'B5', 'A5', 'G5', 'E5', 'G5', 'B5', 'D6', 'C#6', 'A5', 'G5', 'E5']
    for i, (n, t) in enumerate((('D4', 0), ('A4', .75), ('F4', 1.5), ('E4', 2.25), ('D4', 3.0), ('C4', 3.75), ('A3', 4.5))):
        if t < I - .5: put(b, piano(hz(n)), t, .42); put(b, cordes(hz(n) / 2, 1.1), t, .09)
    for k in range(int(I)): put(w, np.sin(TAU * 1900 * tt(.03)) * np.exp(-tt(.03) * 160), .5 + k, .12, -.4)      # l'horloge qui attend
    for m in range(0, 12):
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]
        if t0 > D - .8: break
        for k in range(4):
            for j, n in enumerate(ns[:3]): put(b, pince(hz(n), .16 if k % 2 else .3, 9), t0 + k * P + .008 * j, .26 if k % 2 else .15, -.3)
            put(b, basse(hz(ba) * (1 if k < 2 else 1.5) * (2 if hz(ba) < 75 else 1), P * .8), t0 + k * P, .4 if k % 2 == 0 else .16); put(b, hat(), t0 + k * P, .1, .4); put(b, hat(), t0 + k * P + P * .66, .06, .4)
        for k in range(4): put(b, pince(hz(ME[(m * 4 + k) % 16]), .55, 5), t0 + (k * P if k % 2 == 0 else (k - .34) * P), .24, .3)
        put(b, kick(), t0, .4); put(b, kick(), t0 + 2 * P, .34); [put(b, clap(True), t0 + k * P, .15) for k in (1, 3)]
    pa = T[2] - .15; [boum(pa + .17 + .35 * i, .22, 150) for i in range(4)]
    put(w, whoosh(1.0, 300, 4200), I - .1, .3); [put(w, cl((1047, 1319, 1568, 2093)[i % 4], .7), I + .3 + .06 * i, .08, r.uniform(-.6, .6)) for i in range(10)]; pop(I + .45, 520, .2)
    TE, PE = T[4] - .05, T[5] - .05; put(w, whoosh(.5, 300, 2600), TE - .1, .26); [pop(TE + .3 + .11 * i, 520 + 130 * i, .16) for i in range(3)]
    grain(PE + .2, .04, (900, 7000), .6); boum(PE + .2, .5, 190); [grain(PE + .35 + .05 * i, .018, (2500, 7000), .13, .4 * (-1) ** i) for i in range(22)]
    FO = h('foudre', T[6] + .9) - .02; put(w, whoosh(.6, 400, 6000), FO - .5, .3); q = tt(1.3); put(w, filt(r.standard_normal(len(q)), 'bp', (60, 2600)) * np.exp(-q * 4.2) * (1 + .5 * np.sin(TAU * 13 * q)), FO, .75); boum(FO, .9, 70); [put(w, cl((1175, 1480, 1760, 2349)[i % 4], 1.1), FO + .3 + .07 * i, .1, r.uniform(-.7, .7)) for i in range(12)]
    [boum(FO + .75 + .8 * i + j * .17, .4 - .1 * j, 75) for i in range(2) for j in range(2)]
    OC = h('occupe', T[7] + 1.3); put(w, whoosh(.4, 300, 2400), T[7] - .1, .2); [(pop(t, 700 + 140 * i, .2), put(w, cl(1568 + 200 * i, .6), t + .03, .1)) for i, t in enumerate((T[7] + .5, OC + .12, OC + .45))]
    pop(h('écrivez', T[8] + 1.4), 520, .24); put(w, cl(1760, 1.5), T[8], .14)
elif ST == 'chocolats':   # pizzicati, célesta et clarinette : une boîte à surprises
    P = 60 / 126; I = T[1]; CH = [('F2', ['A4', 'C5', 'F5']), ('D2', ['A4', 'D5', 'F5']), ('G2', ['A#4', 'D5', 'G5']), ('C2', ['G4', 'A#4', 'E5'])]; ME = ['C6', 'A5', 'F5', 'G5', 'A5', 'F6', 'E6', 'D6', 'D6', 'A#5', 'G5', 'A5', 'A#5', 'G6', 'E6', 'C6']
    def cel(f, s=1.1): q = tt(s); return (np.sin(TAU * f * q) + .35 * np.sin(TAU * f * 3.01 * q) * np.exp(-q * 9) + .18 * np.sin(TAU * f * 5.4 * q) * np.exp(-q * 22)) * np.exp(-q * 4.5) * np.clip(q / .002, 0, 1)
    def cla(f, s): q = tt(s); v = 1 + .004 * np.sin(TAU * 5 * q); y = sum(np.sin(TAU * f * k * np.cumsum(v) / SR) * a for k, a in ((1, 1), (3, .4), (5, .18), (7, .08))); return y * np.clip(q / .04, 0, 1) * np.clip((s - q) / .05, 0, 1)
    k = 0
    while k * P / 2 < I - .15: put(b, pince(hz(('C4', 'C5', 'E4', 'A#4')[k % 4]), .22, 10), k * P / 2, .3, (-.3, .3)[k % 2]); k += 1
    for m in range(0, 12):
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]; cal = T[8] - .3 < t0 < T[9] - .3
        if t0 > D - .8: break
        for k in range(4): put(b, basse(hz(ba) * (1 if k % 2 == 0 else 1.5) * (2 if hz(ba) < 75 else 1), P * .55), t0 + k * P, .36 if not cal else .16); [put(b, pince(hz(n), .2, 9), t0 + k * P + P / 2, .22, (-.4, 0, .4)[j]) for j, n in enumerate(ns)]
        for k in range(4): put(b, cel(hz(ME[(m * 4 + k) % 16])), t0 + k * P, .2, .3)
        if not cal: [put(b, hat(), t0 + k * P / 2, .07, .4) for k in range(8)]; put(b, kick(), t0, .44); put(b, kick(), t0 + 2 * P, .38); [put(b, clap(True), t0 + k * P, .18) for k in (1, 3)]
        if m % 2: put(b, cla(hz(ns[1]) , P * 1.4), t0, .07, -.3); put(b, cla(hz(ns[2]), P * 1.4), t0 + 2 * P, .07, -.3)
    t = 0
    while t < I - .3: boum(t + .22, .2, 210); grain(t + .22, .03, (600, 3500), .2); t += np.pi / 7
    put(w, whoosh(.9, 300, 5200), I - .2, .4); [put(w, cl((1397, 1760, 2093, 2637)[i % 4], .9), I + .15 + .05 * i, .08, r.uniform(-.7, .7)) for i in range(12)]
    CR = T[2]; [grain(CR + .05 + .025 * i, .03, (500, 6500), .5 - .06 * i, r.uniform(-.4, .4)) for i in range(7)]; boum(CR + .05, .5, 160)
    for i in range(4): t = T[3 + i] - .05; [grain(t + .03 * j, .03, (700, 6000), .32 - .05 * j, r.uniform(-.4, .4)) for j in range(4)]; put(w, whoosh(.5, 400, 3200), t - .3, .24); pop(t + .15, 420 + 90 * i, .24)
    [pop(T[3] + .3 + .06 * i, 600 + 90 * i, .1) for i in range(6)]; put(w, cl(2093, .9), T[4] + .35, .2); [grain(T[5] + .3 + .285 * i, .03, (3500, 9000), .3, .4) for i in range(3)]; q = tt(.7); put(w, filt(r.standard_normal(len(q)), 'bp', (1200, 5200)) * (np.sin(TAU * 27 * q) > 0) * np.exp(-q * 2.5), T[6] + .25, .26)
    U = h('unique', T[7] + .8) - .25; [put(w, whoosh(.5, 500, 3600), U + .07 * i, .15, -.6 + .4 * i) for i in range(4)]; put(w, cla(330, .3), T[8] + .1, .12); put(w, cla(392, .5), T[8] + .42, .12)
    put(w, whoosh(.6, 300, 5000), T[9] - .1, .3); [pop(T[9] + .28 + .12 * i, 420 + 110 * i, .2) for i in range(6)]; put(w, cl(2093, 1.4), T[9] + 1.0, .15); pop(T[10], 520, .24); put(w, cl(1760, 1.3), T[10] + .05, .14)
elif ST == 'signal':   # espace : sonar et nappe froide, puis disco spatiale quand la fusée part ; tout s'ouvre quand la planète s'allume
    P = 60 / 122; I = T[3] - .05; AL = h('s’allume', T[6] + .8) - .02; CH = [('A1', ['A3', 'C4', 'E4', 'G4']), ('F2', ['A3', 'C4', 'F4', 'E4']), ('C2', ['G3', 'C4', 'E4', 'B4']), ('G2', ['G3', 'B3', 'D4', 'A4'])]; AR = [0, 2, 1, 3, 2, 1, 3, 2]
    def the(f, s): q = tt(s); v = 1 + .012 * np.sin(TAU * 5.5 * q) * np.clip(q / .25, 0, 1); return np.sin(TAU * f * np.cumsum(v) / SR) * np.clip(q / .08, 0, 1) * np.clip((s - q) / .15, 0, 1)
    def scie(f, s): q = tt(s); return filt(sum(np.sin(TAU * f * k * d * q) / k for k in range(1, 9) for d in (1, 1.006)), 'lp', 2400) * np.clip(q / .01, 0, 1) * np.exp(-q * 5)
    for f, a in ((55, .16), (110.3, .1), (164.8, .06), (220.6, .04)): q = tt(I + .6); put(b, np.sin(TAU * f * q) * np.clip(q / .4, 0, 1) * np.clip((I + .6 - q) / .6, 0, 1), 0, a)
    for k in range(int(I / 1.2) + 1): q = tt(1.1); put(w, np.sin(TAU * 1240 * q) * np.exp(-q * 5) * np.clip(q / .003, 0, 1), .25 + 1.2 * k, .11, .3 * (-1) ** k)
    put(w, whoosh(1.5, 5200, 240), 0, .42); boum(.02, .4, 60)
    for m in range(0, 14):
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]; pl = t0 > AL - .3
        if t0 > D - .9: break
        for k in range(8): put(b, basse(hz(ba) * (2 if k % 2 else 1) * (2 if hz(ba) < 60 else 1), P * .42), t0 + k * P / 2, .3)
        for k in range(16): put(b, scie(hz(ns[AR[k % 8]]) * (2 if pl else 1), .3), t0 + k * P / 4, .05 if pl else .035, .5 * np.sin(k))
        for k in range(4): put(b, kick(), t0 + k * P, .46 if pl else .34); put(b, hat(), t0 + (k + .5) * P, .15, .3)
        for k in (1, 3): put(b, clap(True), t0 + k * P, .2)
        for n in ns[:3]: put(b, cordes(hz(n) * 2, 4 * P), t0, .05 if pl else .03)
        if pl: [put(b, the(hz(x) , l * P), t0 + d * P, .085, .2) for x, d, l in ((('E5', 0, 1.4), ('A5', 1.5, 1), ('G5', 2.5, 1.4)), (('F5', 0, 1.4), ('A5', 1.5, 1), ('C6', 2.5, 1.4)), (('B5', 0, 1.4), ('G5', 1.5, 1), ('E5', 2.5, 1.4)), (('D5', 0, 1.4), ('G5', 1.5, 1), ('B5', 2.5, 1.4)))[m % 4]]
    IN = h('introuvable', T[1] + .8); [put(w, np.sign(np.sin(TAU * f * tt(.17))) * np.clip((.17 - tt(.17)) / .02, 0, 1), IN - .03 + .2 * i, .09) for i, f in enumerate((233, 185))]; pop(.6, 700, .16); [grain(.75 + .07 * i, .016, (2500, 7000), .1) for i in range(8)]
    [put(w, whoosh(.9, 700 + 200 * i, 2600 + 300 * i), T[2] - .05 + .24 * i, .26, (.6, -.6, .6)[i]) for i in range(3)]
    PO = T[4] - .3; q = tt(PO - T[3] + .5); put(w, filt(r.standard_normal(len(q)), 'bp', (50, 900)) * np.clip(q / .1, 0, 1) * np.clip((q[-1] - q) / .4, 0, 1), T[3] - .1, .4); put(w, whoosh(.7, 200, 3800), T[3] - .1, .3); boum(PO, .7, 75); put(w, whoosh(.6, 1500, 250), PO, .22)
    [put(w, cl((880, 1175, 1568)[i % 3], .5), T[4] + .4 + .28 * i, .08, .4 * (-1) ** i) for i in range(6)]; pop(h('trouve', T[4] + 1) - .02, 560, .26)
    put(w, whoosh(.6, 300, 2800), T[5] - .1, .24); [grain(T[5] + .15 + .06 * i, .016, (2200, 6500), .12, .3 * (-1) ** i) for i in range(int((AL - T[5]) / .06) - 3)]; [pop(T[5] + .27 + .1 * i, 480 + 90 * i, .13) for i in range(5)]
    put(w, whoosh(.7, 250, 7000), AL - .62, .34); boum(AL, .95, 58); q = tt(1.1); put(w, filt(r.standard_normal(len(q)), 'hp', 3500) * np.exp(-q * 4), AL, .2); [put(w, cl((1319, 1760, 2093, 2637)[i % 4], 1.0), AL + .1 + .06 * i, .09, r.uniform(-.7, .7)) for i in range(14)]
    F = T[8] - .2; [(put(w, whoosh(.3, 500, 2600), T[7] - .06 + z * (F - T[7] + .06) / 2, .16), pop(T[7] + .1 + z * (F - T[7] + .06) / 2, 620 + 120 * i, .2)) for i, z in enumerate((.08, 1.0))]
    pop(h('écrivez', T[8] + .7), 520, .24); put(w, cl(1760, 1.5), T[8], .13); put(w, whoosh(.6, 240, 5200), D - .6, .34)
elif ST == 'demitour':   # poursuite : guitare surf et batterie ; tout s'arrête sur le demi-tour, repart quand la voiture revient
    P = 60 / 152; HA = "'A'" in open(R + '/variante.js').read(); ST_ = h('demi', T[0] + 1.3) - .04 if HA else h('fermé', T[0] + 1.5) - .06; RV = next((t for q_, t in MO if q_ == 'il' and t > T[3] + .3), T[3] + .9) - .1
    CH = [('E2', ['E4', 'G4', 'B4']), ('E2', ['E4', 'G4', 'B4']), ('C2', ['E4', 'G4', 'C5']), ('D2', ['F#4', 'A4', 'D5'])]; CM = [('G2', ['G4', 'B4', 'D5']), ('C2', ['G4', 'C5', 'E5']), ('D2', ['A4', 'D5', 'F#5']), ('G2', ['B4', 'D5', 'G5'])]
    def surf(f, s=.5): q = tt(s); tr = .55 + .45 * np.sin(TAU * 13 * q); return np.tanh(2.2 * pince(f, s, 4)) * tr
    def jeu(a, z, ch, g, mel):
        k = 0; n8 = int((z - a) / (P / 2))
        for k in range(n8):
            t = a + k * P / 2; m = (k // 8) % 4; ba, ns = ch[m]
            put(b, surf(hz(ns[(0, 1, 2, 1, 0, 2, 1, 2)[k % 8]]), .34), t, .17 * g, .35); put(b, basse(hz(ba) * (2 if hz(ba) < 60 else 1) * (1.5 if k % 4 == 3 else 1), P * .45), t, .36 * g)
            put(b, hat(), t, (.1, .17)[k % 2] * g, .3)
            if k % 4 == 0: put(b, kick(), t, .5 * g)
            if k % 4 == 2: put(b, clap(True), t, .26 * g)
            if mel and k % 2 == 0: put(b, surf(hz(ns[(2, 0, 1, 2)[(k // 2) % 4]]) * 2, .5), t, .13 * g, -.3)
    jeu(0, ST_ - .05, CH, 1, True)
    a = ST_ + .5   # après l'arrêt : basse sur la pointe des pieds, tic-tac d'horloge
    for k in range(int((RV - a) / P)): t = a + k * P; put(b, pince(hz(('E3', 'G3', 'A3', 'A#3')[k % 4]), .4, 6), t, .32, (-.2, .2)[k % 2]); put(w, filt(r.standard_normal(1200), 'bp', (2600, 6500)) * np.exp(-np.arange(1200) / 160), t, .17, (-.3, .3)[k % 2])
    jeu(RV + .02, D - .7, CM, 1, True); [put(b, surf(hz(n), 1.4), D - .7 + .03 * i, .2) for i, n in enumerate(('G3', 'D4', 'G4', 'B4'))]
    def pneu(t, d, v): q = tt(d); f = 1500 - 520 * q / d + 60 * np.sin(TAU * 27 * q); put(w, (np.tanh(2.5 * np.sin(TAU * np.cumsum(f) / SR)) * .5 + filt(r.standard_normal(len(q)), 'bp', (900, 3200)) * .8) * np.clip(q / .02, 0, 1) * np.clip((d - q) / .15, 0, 1), t, v)
    def moteur(t, d, f0, f1, v): q = tt(d); f = np.linspace(f0, f1, len(q)); put(w, filt(np.tanh(3 * np.sin(TAU * np.cumsum(f) / SR)), 'lp', 900) * np.clip(q / .08, 0, 1) * np.clip((d - q) / .15, 0, 1), t, v)
    def tut(t, v=.16): [put(w, filt(np.sign(np.sin(TAU * f * tt(.13))), 'lp', 2600) * np.clip((.13 - tt(.13)) / .02, 0, 1), t + d, v * .6) for f in (587, 740) for d in (0, .18)]
    if HA: moteur(0, ST_ - .1, 95, 210, .3); put(w, whoosh(.7, 300, 3600), .0, .2); pneu(ST_ - .22, .5, .3); boum(ST_ + .02, .6, 90); pop(ST_ + .02, 330, .3); pneu(ST_ + .34, .38, .22); moteur(ST_ + .55, .9, 110, 260, .3)
    else: tut(.05, .1); put(w, whoosh(.5, 5000, 400), 0, .3); pop(.35, 660, .2); put(w, whoosh(.35, 2600, 260), ST_ - .3, .3); boum(ST_, .85, 80); grain(ST_, .06, (500, 5000), .5)
    if HA: put(w, whoosh(.35, 2600, 260), T[1] - .25, .25); boum(T[1] + .04, .7, 90)
    [put(w, np.sign(np.sin(TAU * f * tt(.16))) * np.clip((.16 - tt(.16)) / .02, 0, 1), h('faux', T[1] + .8) + .17 * i, .06) for i, f in enumerate((220, 175))]
    [moteur(T[2] - .1 + .1 * i, 1.0, 100 + 25 * i, 230 + 30 * i, .16) for i in range(3)]; tut(T[2] + .55, .08)
    put(w, whoosh(.45, 500, 4200), T[3] + .1, .3); put(w, cl(1568, .9), T[3] + .45, .2); put(w, cl(2093, 1.1), T[3] + .53, .2); pneu(RV - .05, .42, .26); moteur(RV + .3, .8, 110, 240, .24); tut(RV + .55, .2); [put(w, cl((1319, 1568, 1976, 2349)[i % 4], .8), RV + .35 + .05 * i, .07, r.uniform(-.7, .7)) for i in range(10)]
    J_ = h('garde', T[4] + 1.1); put(w, whoosh(.4, 400, 3000), T[4] - .15, .25); pop(T[4] + .1, 480, .25); [(pop(J_ - .05 + i * (T[5] - J_) / 3, 620 + 130 * i, .24), grain(J_ - .05 + i * (T[5] - J_) / 3, .04, (1800, 6000), .3)) for i in (1, 2)]
    put(w, whoosh(.6, 300, 3600), T[5] - .25, .26); pop(h('écrivez', T[5] + 1) - .03, 560, .26); put(w, cl(1568, 1.3), h('écrivez', T[5] + 1), .13); tut(D - 1.0, .14)
elif ST == 'noel25':   # sonnerie affolée, silence, puis boîte à musique, contrebasse pincée et grelots (mélodie originale)
    P = 60 / 126; PO = h('posiez', T[0] + .6) + .06; J24 = h('vingt', T[1] + 1.1) - .1; NO = T[3] - .08; CT = h('écrivez', T[4] + .9) - .05
    def grelot(t, v): q = tt(.22); put(w, sum(np.sin(TAU * f * q + f) for f in (4186, 5274, 6272, 7459)) / 4 * np.exp(-q * 22) + filt(r.standard_normal(len(q)), 'hp', 7000) * np.exp(-q * 40) * .5, t, v, r.uniform(-.4, .4))
    def boite(n, t, v, pan=0): q = tt(1.1); f = hz(n); put(b, (np.sin(TAU * f * q) + .35 * np.sin(TAU * f * 3.01 * q) * np.exp(-q * 9) + .15 * np.sin(TAU * f * 5.4 * q) * np.exp(-q * 20)) * np.exp(-q * 4.2) * np.clip(q / .003, 0, 1), t, v, pan)
    for k in range(int((PO + .1) / .075)): f = (1319, 1568)[k // 2 % 2]; put(w, np.sin(TAU * f * tt(.06)) * np.clip((.06 - tt(.06)) / .015, 0, 1), k * .075, .11, (-.3, .3)[k % 2])
    [pop(.05 + .13 * i, 620 + 90 * (i % 5), .16) for i in range(int((PO + .2) / .13))]; q = tt(PO + .1); put(w, filt(np.tanh(3 * np.sin(TAU * 78 * q)), 'lp', 500) * (.55 + .45 * np.sign(np.sin(TAU * 6 * q))), 0, .16)
    put(w, whoosh(.5, 3600, 300), PO - .05, .26); boum(PO + .46, .4, 80); put(w, whoosh(.35, 900, 260), PO + .4, .2); [put(w, cl(f, 1.2), PO + .72 + .09 * i, .09) for i, f in enumerate((1568, 1319, 1047))]
    AC = [('C2', ['E4', 'G4', 'C5']), ('A1', ['E4', 'A4', 'C5']), ('F2', ['F4', 'A4', 'C5']), ('G2', ['D4', 'G4', 'B4'])]; ME = ['G5', 'E5', 'C5', 'E5', 'A5', 'G5', 'E5', 'C5', 'F5', 'A5', 'C6', 'A5', 'B5', 'G5', 'D5', 'G5']; a = PO + .75; k = 0
    while a + k * P / 2 < D - .9:
        t = a + k * P / 2; m = (k // 8) % 4; ba, ns = AC[m]; g = 1.0 if t > NO - .1 else .72
        if k % 2 == 0: boite(ME[(k // 2) % 16], t, .2 * g, .2); grelot(t, .1 * g)
        elif t > T[2]: grelot(t, .06 * g)
        if k % 4 == 0: put(b, pince(hz(ba) * 2, .5, 4), t, .42 * g)
        if k % 4 == 2: [put(b, pince(hz(n), .3, 6), t, .12 * g, (-.4, 0, .4)[i]) for i, n in enumerate(ns)]
        if t > NO and k % 4 == 0: put(b, kick(True), t, .3)
        if t > NO and k % 4 == 2: put(b, clap(True), t, .12)
        k += 1
    [boite(n, D - .85 + .05 * i, .22) for i, n in enumerate(('C4', 'G4', 'E5', 'C6'))]
    q = tt(T[2] - T[1]); put(b, filt(r.standard_normal(len(q)), 'bp', (250, 900)) * (.5 + .5 * np.sin(TAU * .7 * q)) * np.clip(q / .3, 0, 1) * np.clip((q[-1] - q) / .3, 0, 1), T[1], .06)
    for i in range(int((T[2] - J24) / .11)): put(w, filt(r.standard_normal(900), 'bp', (2600, 6500)) * np.exp(-np.arange(900) / 130), J24 + .11 * i, .12, (-.3, .3)[i % 2])
    put(w, whoosh(.45, 400, 2600), T[1] - .22, .2); [pop(T[2] - .1 + .09 * i, 420 + 110 * i, .24) for i in range(4)]; put(w, whoosh(.6, 400, 5200), NO - .15, .22); [put(w, cl((1047, 1319, 1568, 2093, 2637, 3136)[i], 1.3), NO + .1 * i, .1, -.5 + .2 * i) for i in range(6)]; put(w, cl(2093, 1.8), NO + .66, .2); put(w, cl(3136, 1.6), NO + .7, .14)
    put(w, whoosh(.45, 2400, 500), T[4] - .2, .18); pop(CT - .03, 560, .24); put(w, cl(1568, 1.3), CT, .12)
elif ST == 'noeltable':   # version adulte : vibrations sur le bois, puis piano feutré, cordes graves et feu de bougies (musique originale)
    P = 60 / 76; PO = h('posiez', T[0] + .6) + .02; J24 = h('vingt', T[1] + 1.1); NO = T[3] - .1; CT = h('écrivez', T[4] + .9)
    q = tt(PO + .02); put(w, filt(np.tanh(2.5 * np.sin(TAU * 118 * q)) + .25 * r.standard_normal(len(q)), 'bp', (90, 1100)) * np.clip((np.sin(TAU * 1.9 * q) + .25) * 9, 0, 1), 0, .3)
    [(put(w, cl(1480, .5), t, .06), put(w, cl(1865, .5), t + .07, .05)) for t in (.03, .24, .43)]
    put(w, whoosh(.42, 1500, 260), PO, .16); boum(PO + .43, .5, 72); grain(PO + .43, .05, (300, 2600), .5); grain(PO + .47, .12, (150, 900), .2)
    def feutre(n, t, v, pan=0): y = piano(hz(n), 2.8); put(b, filt(y, 'lp', 2300), t, v, pan); grain(t, .018, (500, 1800), v * .05, pan)
    a = PO + .55; AC = [('D2', ('D3', 'A3', 'F#4', 'A4')), ('B1', ('D3', 'F#3', 'D4', 'F#4')), ('G1', ('D3', 'G3', 'B3', 'D4')), ('A1', ('E3', 'A3', 'C#4', 'E4'))]; ME = {0: 'F#5', 3: 'E5', 4: 'D5', 7: 'A4', 8: 'B4', 11: 'D5', 12: 'E5', 14: 'C#5', 16: 'F#5', 18: 'A5', 20: 'F#5', 23: 'E5', 24: 'D5'}; k = 0
    while a + k * P / 2 < D - 1.2:
        t = a + k * P / 2 + r.uniform(-.008, .008); m = (k // 4) % 4; ba, ns = AC[m]
        if k % 4 == 0: feutre(ba, t, .34, -.15); put(b, cordes(hz(ns[0]), 4 * P / 2 + .9), t, .05, -.3); put(b, cordes(hz(ns[2]), 4 * P / 2 + .9), t, .035, .3)
        feutre(ns[k % 4], t, .15, (-.25, -.05, .15, .3)[k % 4])
        if k in ME: feutre(ME[k], t + .012, .24, .15)
        k += 1
    [feutre(n, D - 1.25 + .05 * i, .2) for i, n in enumerate(('D2', 'A3', 'D4', 'F#4', 'A4', 'D5'))]
    q = tt(D); fe = filt(r.standard_normal(len(q)), 'lp', 420) * .05; put(w, fe * np.clip((q - PO) / .8, 0, 1) * (1 - .7 * ((q > T[1]) & (q < T[2]))), 0, .5)
    for t in np.sort(r.uniform(T[2], D - .6, 26)): grain(t, r.uniform(.006, .02), (1400, 6000), r.uniform(.03, .1), r.uniform(-.5, .5))
    q = tt(T[2] - T[1] + .2); put(w, filt(r.standard_normal(len(q)), 'bp', (220, 700)) * (.6 + .4 * np.sin(TAU * .6 * q)) * np.clip(q / .3, 0, 1) * np.clip((q[-1] - q) / .3, 0, 1), T[1] - .1, .1)
    [grain(T[1] + .1 + .6 * i, .05, (1800, 5200), .1 * .6 ** i) for i in range(3)]; grain(J24 - .05, .02, (900, 3800), .5); boum(J24 - .04, .12, 140)
    put(w, cl(1976, 1.8), T[2] + .15, .07, -.3); put(w, cl(2217, 1.8), T[2] + .24, .06, .3)
    [(grain(NO + .11 * i, .09, (900, 5200), .16, -.4 + .16 * i), put(w, cl((1175, 1480, 1760, 2349, 2960, 3520)[i], 1.6), NO + .11 * i, .05, -.4 + .16 * i)) for i in range(6)]
    put(w, cl(1175, 1.6), CT, .07)
elif ST == 'sitepay':   # guitare pincée et main sur la caisse ; le terrain nu est presque vide, tout pousse avec le jardin, puis grillons le soir
    P = 60 / 104; JA = h('pousse', T[1] + 1.6) - .05; TR = h('trois', T[3] + .7); ME_ = h('même', T[3] + 1.7); CT = h('envoyez', T[4] + 1)
    AC = [('G1', ('G3', 'B3', 'D4', 'G4')), ('E1', ('G3', 'B3', 'E4', 'G4')), ('C2', ('G3', 'C4', 'E4', 'G4')), ('D2', ('F#3', 'A3', 'D4', 'F#4'))]; ME = {0: 'D5', 3: 'B4', 5: 'G4', 6: 'A4', 8: 'B4', 11: 'G4', 14: 'E4', 16: 'E5', 19: 'D5', 21: 'C5', 22: 'B4', 24: 'A4', 27: 'D5', 30: 'F#4'}; k = 0; a = JA - 4 * P * int(JA / (4 * P) + 1)
    while a + k * P / 2 < D - 1.0:
        t = a + k * P / 2 + (.022 if k % 2 else 0); m = (k // 8) % 4; ba, ns = AC[m]; pl = t > JA - .05; g = 1 if pl else .55
        if t >= 0:
            put(b, pince(hz(ns[(0, 2, 1, 3, 2, 1, 3, 2)[k % 8]]), .75, 4), t, .2 * g, (-.3, .3)[k % 2])
            if pl and k % 8 in (0, 5): put(b, pince(hz(ba) * 2, .7, 3), t, .5); boum(t, .2, 82)
            if pl and k % 4 == 2: put(b, clap(True), t, .1); grain(t, .05, (700, 3200), .16)
            if pl and k % 2: grain(t, .03, (5000, 11000), .06, .3)
            if pl and k % 32 in ME: put(b, pince(hz(ME[k % 32]) , .9, 3), t, .26, .1)
            if pl and k % 8 == 0: [put(b, cordes(hz(n), 4 * P + .8), t, .035, q) for n, q in ((ns[1], -.4), (ns[3], .4))]
        k += 1
    q = tt(D); so = np.clip((q - T[4] - .5) / .7, 0, 1); put(w, filt(r.standard_normal(len(q)), 'bp', (300, 1200)) * (.5 + .5 * np.sin(TAU * .23 * q)) * (1 - so), 0, .035)
    put(w, np.sin(TAU * 4300 * q) * (np.sin(TAU * 27 * q) > .2) * (np.sin(TAU * 1.7 * q) > -.2) * so, 0, .02, .4); put(w, np.sin(TAU * 3900 * q) * (np.sin(TAU * 23 * q + 1) > .2) * (np.sin(TAU * 1.3 * q + 2) > -.1) * so, 0, .016, -.5)
    def oiseau(t, v, p, f=3100):
        for i in range(4): q = tt(.09); put(w, np.sin(TAU * (f + 260 * i) * q + 9 * np.sin(TAU * 14 * q)) * np.sin(np.pi * q / .09), t + .11 * i, v, p)
    oiseau(JA + .35, .05, -.6); oiseau(T[2] + .9, .04, .6, 3500); oiseau(JA + .95, .035, .2, 2800)
    [grain(T[1] + .1 + .09 * i, .02, (1800, 5200), .07) for i in range(int((JA - T[1]) / .09))]; put(w, whoosh(max(.4, JA - T[1] + .3), 300, 3800), T[1] + .35, .2); [grain(JA - .5 + .07 * i, .09, (1200 + 160 * i, 5200), .13, -.6 + .1 * i) for i in range(12)]; [put(w, cl((784, 988, 1175, 1568)[i], 1.4), JA + .07 * i, .09, -.3 + .2 * i) for i in range(4)]
    put(w, whoosh(.45, 1600, 400), T[2] - .1, .18); [grain(T[2] + .6 + .11 * i, .03, (900, 2800), .07, -.4 + .07 * i) for i in range(12)]
    put(w, whoosh(.35, 500, 2400), T[3] - .16, .2); boum(T[3] + .25, .25, 110)
    [(pop(t, f, .22), grain(t, .015, (1500, 5000), .3)) for t, f in ((TR + .4, 620), (TR + .98, 740), (ME_ + .72, 880))]; put(w, cl(1568, 1.2), ME_ + .84, .14); put(w, cl(2349, 1.2), ME_ + .94, .1)
    put(w, whoosh(.5, 2200, 400), T[4] - .1, .16); pop(CT - .04, 560, .22); put(w, cl(1175, 1.4), CT, .12)
    [put(b, pince(hz(n), 1.6, 2), D - 1.0 + .04 * i, .3) for i, n in enumerate(('G2', 'D3', 'G3', 'B3', 'D4', 'G4'))]
    for x, f, q in ((h('oliviers', 99), 784, .4), (h('lavande', 99), 988, -.5), (h('piscine', 99), 1175, .3)):   # chaque plante nommée a sa note
        if x < D: put(w, cl(f, .9), x - .05, .13, q); pop(x, f * .6, .16)
    if h('piscine', 99) < D: [grain(h('piscine', 99) + .1 + .05 * i, .06, (600 + 90 * i, 2600), .06, .2) for i in range(6)]
elif ST in ('eclats', 'eclats3d'):   # verre suspendu, tic-tac de fils ; tout s'aligne : l'accord s'ouvre, puis basse et claps
    P = 60 / 108; g_ = lambda m, d, a: next((t for q, t in MO if q.startswith(m) and t >= a), d); MR = g_('des', T[0] + 1.4, 0); PAS = g_('pas', T[1] + 1.7, T[1] + .5); AL = g_('s', T[2] + 1.4, T[2] + .8); ME_ = g_('menu', T[3] + .6, T[3]); SI = g_('site', T[3] + 1.0, T[3]); CT = g_('écrivez', T[4] + 1.2, T[4]); VI = T[3] - .08
    ver = ('E5', 'B5', 'G5', 'D6', 'F#5', 'A5'); put(b, cordes(hz('E3'), AL + .4), 0, .05, -.3); put(b, cordes(hz('B3'), AL + .4), 0, .035, .3); put(b, np.sin(TAU * hz('E2') * tt(AL)) * np.clip((AL - tt(AL)) / .3, 0, 1), 0, .10)
    t, k = .02, 0
    while t < AL - .1: put(b, cl(hz(ver[(k * 5) % 6]), 1.1), t, .10 + .05 * (k % 3 == 0), (-.6, .5, -.2, .7)[k % 4]); grain(t + .13, .015, (3500, 9000), .07, .4); t += P * (.75, .5, 1, .75)[k % 4]; k += 1
    put(w, whoosh(1.1, 200, 2600), 0, .16); boum(.02, .3, 70); [put(w, cl(f, .9), MR + .05 * i, .10, (-.5, .5)[i % 2]) for i, f in enumerate((1319, 988, 1175, 784, 880))]; [pop(h(m, x), f, .2) for m, x, f in (('logo', T[1] + .3, 520), ('menu', T[1] + 1, 600))]; boum(PAS, .3, 62)
    put(w, whoosh(max(.5, AL - T[2] + .15), 180, 5200), T[2] - .05, .42); [put(w, cl(700 + 90 * i, .5), T[2] + .1 + (AL - T[2] - .15) * (i / 14) ** .7, .05 + .004 * i, -.7 + .1 * i) for i in range(14)]
    boum(AL, .55, 58); [put(b, cl(hz(q), 2.4), AL + .025 * i, .16, -.4 + .16 * i) for i, q in enumerate(('E4', 'B4', 'E5', 'G#5', 'B5', 'E6'))]
    [(put(w, cl(330 + 37 * (i % 7), .12), VI + .0042 * i + .24, .10, -.6 + 1.2 * r.random()), grain(VI + .0042 * i + .24, .014, (900, 4200), .22, -.5 + r.random())) for i in range(0, 50, 2)]; boum(VI + .30, .55, 74); put(w, whoosh(.35, 900, 5000), VI, .22)
    AC = [('E2', ('G#3', 'B3', 'E4')), ('C#2', ('G#3', 'C#4', 'E4')), ('A1', ('A3', 'C#4', 'E4')), ('B1', ('F#3', 'B3', 'D#4'))]; k = 0
    while VI + .3 + k * P / 2 < D - 1.0:
        t = VI + .3 + k * P / 2; ba, ns = AC[(k // 8) % 4]
        if k % 8 == 0: [put(b, cordes(hz(q), 4 * P + .5), t, .05, x) for q, x in zip(ns, (-.5, 0, .5))]
        if k % 8 in (0, 3, 6): put(b, pince(hz(ba) * 2, .6, 3), t, .55); boum(t, .3, 66)
        if k % 4 == 2: put(b, clap(True), t, .16)
        put(b, pince(hz(ns[(0, 2, 1, 2)[k % 4]]) * 2, .5, 4), t, .15, (-.4, .4)[k % 2]); grain(t, .02, (6000, 12000), .06, .3); k += 1
    [(put(w, whoosh(.3, 700, 3600), x - .1, .2), pop(x + .1, f, .25), put(w, cl(f * 2, .8), x + .1, .08)) for x, f in ((ME_, 660), (SI, 830))]; put(w, whoosh(.6, 3000, 300), T[4] - .25, .18); pop(CT, 700, .28); put(w, cl(1319, 1.3), CT + .04, .13)
    [put(b, pince(hz(q), 1.8, 2), D - 1.05 + .03 * i, .32) for i, q in enumerate(('E2', 'B2', 'E3', 'G#3', 'B3', 'E4'))]
    if ST == 'eclats3d':   # version plus nerveuse : explosion, objets qui filent, pouls grave sous le début, caisse en montée
        LO = g_('logo', T[1] + .3, T[1]); MN = g_('menu', T[1] + 1, T[1]); PA2 = g_('le', T[3] + 1.5, T[3] + .5)
        boum(MR, .75, 56); grain(MR, .5, (700, 7000), .30); put(w, whoosh(.8, 4200, 300), MR, .34); put(w, whoosh(.55, 300, 4200), MR - .55, .26)
        for x in (LO, MN, PAS): put(w, whoosh(.32, 500, 5200), x - .30, .30); boum(x, .42, 78); grain(x, .03, (1500, 7000), .22)
        t, k = MR, 0
        while t < AL - .25: boum(t, .26 if k % 2 == 0 else .15, 60); grain(t + P / 4, .02, (6000, 12000), .09, .3); grain(t + 3 * P / 4, .02, (6000, 12000), .07, -.3); put(b, pince(hz('E2'), .3, 4), t, .26); t += P / 2; k += 1
        for i in range(12): grain(AL - .9 + .9 * (i / 12) ** .7, .03, (1500, 6000), .05 + .014 * i)
        boum(AL, .5, 50); grain(AL, .7, (3000, 11000), .16); grain(VI + .3, .4, (2500, 9000), .16)
        put(w, whoosh(.9, 250, 3800), PA2 - .1, .30); [pop(PA2 + .1 + .12 * i, 560 + 110 * i, .22) for i in range(3)]; boum(PA2 + .48, .4, 66); put(w, whoosh(.45, 300, 5200), D - .45, .22)
        # la maquette : socle qui se pose, store qui claque, lampes qui grésillent, enseigne qui grince, réservation
        z = VI + .3; boum(z + .12, .4, 52); grain(z + .1, .12, (200, 1400), .22); [grain(z + .28 + .035 * i, .025, (900, 3600), .11, -.4) for i in range(9)]; grain(z + .62, .05, (500, 2600), .24, -.4)
        [(grain(z + .65 + .12 * i, .05, (3500, 9000), .12, -.4 + .4 * i), put(w, cl(1760 + 220 * i, .5), z + .8 + .12 * i, .05, -.4 + .4 * i)) for i in range(3)]
        q = tt(.35); put(w, np.sin(TAU * (900 * q + 160 * np.sin(TAU * 2.4 * q))) * np.sin(np.pi * q / .35), z + .75, .02, .6); [put(w, cl(f, 1.1), T[4] + .18 + .09 * i, .13, .1) for i, f in enumerate((1319, 1760))]
elif ST == 'erreur':   # enquête élégante : contrebasse en pizzicato, balais, vibraphone ; tic-tac du chrono, verdicts, plongée, et la fin renoue avec le début
    P = 60 / 116
    if len(T) == 7: T = [T[0], T[1], T[3], h('regarde', T[4] + .7), T[6]]; bi0 = V[4][0]   # version à deux voix : sept répliques
    else: bi0 = h('bien', T[2] + 1.5)
    pa_ = h('elle' if len(V) == 7 else 'parfaite', T[1] + 1.4); bi = bi0; te = h('téléphone', T[3] + .6); fe = h('fermé', T[3] + 1.5); al = h('mais' if len(V) == 7 else 'alors', T[3] + 2.2); ou = h('ouvert', T[3] + 3.2); ct = next((t for q, t in MO if q == 'elle' and t > T[4]), T[4] + 1.3)
    AC = [(('D2', 'F2', 'A2', 'G#2'), ('F4', 'A4', 'C5', 'E5')), (('G2', 'F2', 'E2', 'C#2'), ('F4', 'G4', 'B4', 'E5')), (('A#1', 'D2', 'F2', 'E2'), ('D4', 'F4', 'A4', 'C5')), (('A1', 'C#2', 'E2', 'G2'), ('C#4', 'G4', 'A#4', 'E5'))]; k = 0
    while k * P < D:
        t = k * P; ba, ns = AC[(k // 4) % 4]; sil = fe - .1 < t < al - .05; pl = t > T[1] - .1
        if not sil:
            put(b, pince(hz(ba[k % 4]) * 2, .55, 3), t, .52); put(b, basse(hz(ba[k % 4]), .3), t, .2)
            grain(t, .16, (2500, 8000), .05, -.2); grain(t + P * .66, .07, (4000, 10000), .06, .2)
            if k % 2: put(b, clap(True), t, .075 if pl else .04)
            if pl and k % 4 == 0: boum(t, .24, 66)
            if k % 8 in (2, 5): [put(b, cl(hz(n), 1.1), t + P * .66 * (k % 8 == 5) + .012 * i, .034, (-.4, .4)[i % 2]) for i, n in enumerate(ns)]
            if pl and k % 16 in (7, 14): [put(b, cl(hz(n) * 2, .8), t + i * P / 3, .035, .3) for i, n in enumerate(ns[1:])]
            if t > al and k % 4 == 0: [put(b, cordes(hz(n), 4 * P), t, .03, q) for n, q in zip(ns, (-.6, -.2, .2, .6))]
        k += 1
    n = int(fe); [(grain(fe - i, .012, (2400, 7000), .3, .15 * (-1) ** i), grain(fe - i + .5, .01, (1700, 5200), .13, -.15 * (-1) ** i)) for i in range(1, n + 1)]; [grain(fe - .1 * i, .01, (2600, 7600), .16) for i in range(1, 9)]
    for i, c in enumerate((T[1] + .02, T[2] + .02, te - .12, al + .1)): put(w, whoosh(.75, 260, 4200), c - .42, .3, (.4, -.4)[i % 2]); [grain(c + .03 * q, .012, (1500 + 160 * q, 6500), .1, -.4 + .08 * q) for q in range(10)]
    for c in (pa_, bi, ou): [put(w, cl(f, 1.2), c + .08 * i, .11, .15) for i, f in enumerate((1175, 1568))]; pop(c, 620, .2)
    boum(fe, .75, 58); q = tt(.5); [put(w, np.sign(np.sin(TAU * f * q)) * np.exp(-q * 7) * np.clip(q / .004, 0, 1), fe + g, .06) for f in (147, 156) for g in (0, .16)]; put(w, whoosh(.35, 3000, 200), fe - .3, .25)
    pop(ct - .3, 700, .24); put(w, whoosh(1.0, 180, 6200), D - 1.0, .5); [grain(D - .5 + .022 * i, .012, (1600 + 150 * i, 6500), .1) for i in range(16)]
elif ST == 'monsite':   # électro-funk claire : clavier mécanique, puis tout s'ouvre ; un trait de crayon par métier, six tuiles qui claquent
    P = 60 / 126; ho = T[1] - .04; fl, si, ca = h('flyer', T[2] + .3) - .1, h('site', T[2] + 1) - .1, h('carte', T[2] + 1.7) - .1; me = T[4] - .08; ec = h('écrivez', T[5] + 1.3) - .1; fi = T[5] - .16; af = h('affiches', T[4] + .6) - .06; af = af if af > T[4] else T[4] + .6; vi = h('vidéos', T[4] + 1.2) - .06
    AC = [('D2', ('F#4', 'A4', 'D5')), ('B1', ('F#4', 'B4', 'D5')), ('G1', ('G4', 'B4', 'E5')), ('A1', ('E4', 'A4', 'C#5'))]; a = ho - 16 * P; k = 0
    while a + k * P / 2 < D - .5:
        t = a + k * P / 2; ba, ns = AC[(k // 8) % 4]; pl = t > ho - .01
        if t >= 0:
            if not pl:
                if k % 2 == 0: boum(t, .14, 60)
                put(b, pince(hz(ns[k % 3]), .16, 12), t, .14, (-.4, .4)[k % 2])
            else:
                if k % 2 == 0: boum(t, .3, 62)
                if k % 4 == 2: put(b, clap(True), t, .17)
                put(b, basse(hz(ba) * (2, 2, 4, 2, 3, 2, 4, 3)[k % 8] / (1 if hz(ba) < 70 else 2), P * .36), t, .32); grain(t + P / 4, .018, (7500, 13000), .07, .3)
                if k % 8 in (1, 3, 6): [put(b, orgue(hz(n), P * .34), t, .085, q) for n, q in zip(ns, (-.5, 0, .5))]
                if k % 8 in (0, 3, 5): put(b, cl(hz(ns[(k // 3) % 3]) * 2, .5), t, .06, .4)
        k += 1
    for i in range(11): t = .04 + i * ((T[1] - .42) / 11); grain(t, .016, (1800, 6500), .55, -.5 + .1 * i); boum(t + .004, .16, 165); pop(t + .02, 420 + 46 * i, .07)
    put(w, whoosh(.45, 300, 6000), ho - .3, .4); boum(ho + .02, .85, 70); grain(ho + .02, .12, (500, 7000), .4); [put(w, cl(f, 1.4), ho + .06 + .06 * i, .12) for i, f in enumerate((1174, 1480, 1760, 2349))]; [grain(ho + .1 + .05 * i, .02, (1200, 6000), .16, .8 * math.sin(i * 3)) for i in range(11)]
    for i, c in enumerate((fl, si, ca)): put(w, whoosh(.3, 500, 4200), c - .16, .26, (-.5, .5, 0)[i]); pop(c + .1, 520 + 120 * i, .2); grain(c + .14, .04, (700, 4200), .4, (-.5, .5, 0)[i])
    c0 = T[3] + .12; pa = (me - .12 - c0) / 4; put(w, whoosh(.4, 300, 3000), T[3] - .35, .24)
    for i in range(4): put(w, whoosh(pa * .9, 1400, 6500), c0 + i * pa, .2, (-.4, .4)[i % 2]); [grain(c0 + i * pa + .022 * q, .02, (2400, 8000), .2, (-1, 1)[i % 2] * (.5 - q / 12)) for q in range(12)]; pop(c0 + (i + .5) * pa, 620 + 110 * i, .12)
    for i, c in enumerate((me, af, vi, vi + .22, vi + .36, vi + .5)): grain(c + .08, .03, (900, 5200), .5, (-.4, .4)[i % 2]); boum(c + .08, .3, 130); put(w, cl(1174 * 2 ** ((0, 4, 7, 9, 12, 16)[i] / 12), .8), c + .1, .1, (-.3, .3)[i % 2])
    put(w, whoosh(.6, 260, 5200), fi - .25, .36); boum(fi + .05, .55, 72); boum(ec + .04, .7, 68); [put(w, cl(f, 1.7), ec + .06 + .07 * i, .13) for i, f in enumerate((1174, 1480, 1760, 2349))]
elif ST == 'voeux':   # papeterie en fête : pizzicati, glockenspiel, claps ; chaque pli de papier claque, le timbre tamponne, le cachet scelle
    P = 60 / 124; so = T[2] - .12; bo = h('boutique', T[2] + .5) - .08; eq = h('équipe', T[2] + 1.3) - .08; no_ = h('nom', T[2] + 2) - .08; ga = h('garde', T[3] + .5) - .04; pr = h('quinze', T[4] + 1.4) - .06; ec = h('écrivez', T[5] + 1) - .1
    AC = [('C3', ('E4', 'G4', 'C5')), ('A2', ('E4', 'A4', 'C5')), ('F2', ('F4', 'A4', 'C5')), ('G2', ('D4', 'G4', 'B4'))]; a = so + .28 - 40 * P; k = 0
    while a + k * P / 2 < D - .5:
        t = a + k * P / 2; ba, ns = AC[(k // 8) % 4]; pl = t > so + .2
        if t >= 0 and not so - .1 < t < so + .2:
            if not pl:   # avant : tristounet, même note répétée comme les cartes
                if k % 2 == 0: put(b, pince(hz('A3'), .4, 6), t, .3); put(b, pince(hz('E4'), .3, 8), t + P / 4, .1, .3)
                if k % 8 == 0: put(b, basse(hz('A2'), .5), t, .3)
            else:
                if k % 2 == 0: boum(t, .3, 64); put(b, basse(hz(ba) * (2 if k % 4 else 1), P * .4), t, .36)
                else: [put(b, pince(hz(n), .3, 6), t + .006 * i, .15, -.3) for i, n in enumerate(ns)]
                if k % 4 == 2: put(b, clap(True), t, .15)
                grain(t + P / 4, .02, (6500, 12000), .06, .3); n = ns[(k * 2 + k // 3) % 3]
                if k % 8 in (0, 1, 3, 4, 6): put(b, cl(hz(n) * 2, .7), t, .085, .35)
                if k % 8 == 0: [put(b, cordes(hz(n), 4 * P), t, .03, q) for n, q in zip(ns, (-.5, 0, .5))]
        k += 1
    for i in range(24): t = .02 + i * (so - .3) / 24; grain(t, .035, (900, 5200), .26, .5 * math.sin(i * 2.1)); boum(t + .02, .09, 150)
    put(w, whoosh(.7, 300, 5200), so - .2, .42); [grain(so + .02 * q, .03, (1400 + 120 * q, 7000), .16, -.6 + .06 * q) for q in range(20)]
    for c, n in ((bo, 6), (eq, 3), (no_, 3)): [(grain(c + .055 * i, .028, (1100 + 260 * i, 5200), .4, (-.4, .4)[i % 2]), pop(c + .05 + .055 * i, 480 + 90 * i, .1)) for i in range(n)]; put(w, cl(1568, 1.1), c + .16, .1, .2)
    boum(ga, .5, 95); put(w, cl(1046, 1.5), ga, .16); put(w, cl(1568, 1.5), ga + .07, .12); put(w, whoosh(.5, 400, 3600), T[4] - .3, .25)
    boum(pr + .02, .8, 74); grain(pr + .02, .05, (500, 2800), .55); [put(w, cl(f, 1.3), pr + .1 + .07 * i, .13) for i, f in enumerate((1046, 1318, 1568, 2093))]; boum(pr + .26, .35, 120)
    put(w, whoosh(.6, 260, 3600), T[5] - .25, .3); grain(T[5] + .72, .09, (700, 4200), .4); boum(ec + .06, .75, 66); grain(ec + .06, .06, (300, 1800), .4); [put(w, cl(f, 1.6), ec + .14 + .08 * i, .12) for i, f in enumerate((1318, 1568, 2093))]
elif ST == 'coiffeur':   # disco chic de salon : basse ronde, claps, guitare qui gratte ; ciseaux, dents de peigne, lattes, horloge
    P = 60 / 112; tr_ = h('trois', T[0] + 1.2); dx = h('dix', T[1] + .6); ob = h('obligatoire', T[1] + 2.1); rd = h('rendez', T[2] + .9); fi = h('fiche', T[2] + 1.8); ho_ = h('horaires', T[3] + .6); jo = h('jours', T[3] + 1.6); ct = h('écrivez', T[4] + 1.1); CH = [T[1] - .12, T[2] - .12, T[3] - .12, T[4] - .08]
    AC = [('A1', ('C4', 'E4', 'G4')), ('D2', ('C4', 'F4', 'A4')), ('G1', ('B3', 'D4', 'F4')), ('C2', ('B3', 'E4', 'G4'))]; a = CH[0] - 4 * P * math.ceil(CH[0] / (4 * P)); k = 0
    while a + k * P / 2 < D - .9:
        t = a + k * P / 2; pl = t > CH[0] - .05; ba, ns = AC[(k // 8) % 4]
        if t >= 0:
            if k % 2 == 0: boum(t, .3 if pl else .16, 62)
            if pl and k % 4 == 2: put(b, clap(True), t, .17)
            put(b, basse(hz(ba) * (2 if k % 2 else 1), P * .42), t, .42 if pl else .16); grain(t + P / 4, .02, (6500, 12000), .07 if pl else .04, .3)
            if k % 8 in (1, 3, 6): [put(b, pince(hz(n), .28, 7), t + .008 * i, .13 if pl else .07, -.35) for i, n in enumerate(ns)]
            if pl and k % 8 == 0: [put(b, cordes(hz(n) * 2, 4 * P), t, .028, q) for n, q in zip(ns, (-.5, 0, .5))]
            if pl and k % 16 in (4, 7, 10, 14): put(b, cl(hz(ns[(k // 3) % 3]) * 2, .7), t, .07, .4)
        k += 1
    ci = lambda t, v: (grain(t, .05, (3200, 9000), v), grain(t + .055, .02, (5000, 12000), v * 1.2), put(w, cl(3900, .12), t + .055, v * .22))
    [ci(.12 + .45 * i, .2) for i in range(int(tr_ / .45))]; n = int((CH[0] - tr_) / .035); [grain(tr_ - .08 + .035 * i, .022, (900 + 45 * i, 3800 + 60 * i), .13, -.4 + .8 * i / n) for i in range(n)]; put(w, whoosh(max(.5, CH[0] - tr_), 260, 3200), tr_ - .1, .2)
    for i, c in enumerate(CH): put(w, whoosh(.55, 350, 5200), c - .34, .34, (.4, -.4)[i % 2]); [grain(c - .3 + .026 * q, .02, (1400 + 90 * q, 6500), .12, (-.7 + .07 * q) * (1, -1)[i % 2]) for q in range(20)]; boum(c + .04, .4, 64); [put(w, cl(f, 1.1), c + .16 + .05 * q, .07, .2) for q, f in enumerate((880, 1319, 1760))]
    pa = min(.12, (ob - dx) / 10); [(grain(dx - .06 + pa * i, .02, (1200, 5000), .3, -.3), pop(dx - .05 + pa * i, 420 + 48 * i, .16)) for i in range(10)]; boum(ob, .45, 70); put(w, cl(1319, 1.2), ob + .02, .13); put(w, cl(1976, 1.2), ob + .1, .11)
    pop(rd, 520, .26); grain(fi - .1, .02, (1500, 6000), .35); [put(w, cl(f, 1.2), fi + .2 + .09 * i, .13, .2) for i, f in enumerate((1175, 1568, 2093))]
    [grain(CH[2] + .25 + .055 * i, .012, (2600, 7500), .13, .3) for i in range(int(max(1, (ho_ + .9 - CH[2]) / .055)))]; put(w, cl(1047, 1.6), ho_ + 1.0, .13); put(w, whoosh(.3, 600, 3200), jo + .02, .2); boum(jo + .25, .35, 80)
    [pop(CH[3] + .2 + .13 * i, 480 + 110 * i, .24) for i in range(3)]; pop(ct, 700, .28); put(w, cl(1319, 1.3), ct + .04, .13); put(w, whoosh(.45, 3000, 400), D - .5, .2); [put(b, pince(hz(q), 1.6, 2), D - 1.0 + .03 * i, .3) for i, q in enumerate(('A2', 'E3', 'A3', 'C4', 'E4', 'G4'))]
elif ST == 'garcin':   # acoustique tranquille : guitare pincée, piano, cordes ; le mistral se tait quand on change tout
    P = 60 / 84; I = h('change', T[2] + .25); CH = [('C2', ['G3', 'C4', 'E4', 'B4']), ('A2', ['A3', 'C4', 'E4', 'G4']), ('F2', ['A3', 'C4', 'F4', 'G4']), ('G2', ['G3', 'B3', 'D4', 'A4'])]
    q = tt(I + .3); put(b, filt(r.standard_normal(len(q)), 'bp', (300, 1100)) * (.55 + .45 * np.sin(TAU * .8 * q + 1)) * np.clip((q[-1] - q) / .3, 0, 1), 0, .3); f = 900 + 260 * np.sin(TAU * .7 * q) + 90 * np.sin(TAU * 2.3 * q); put(w, np.sin(TAU * np.cumsum(f) / SR) * (.5 + .5 * np.sin(TAU * .8 * q)) * np.clip((q[-1] - q) / .3, 0, 1), 0, .07)
    [put(b, pince(hz(n), 1.8, 3), t, .24) for n, t in (('A3', .1), ('E4', 1.1), ('C4', 2.1), ('G3', 3.1)) if t < I - .4]
    for m in range(0, 7):
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]
        if t0 > D - .8: break
        for k, i in enumerate((0, 2, 1, 3, 2, 1, 3, 2)): put(b, pince(hz(ns[i]), 1.5, 3.5), t0 + k * P / 2 + (.018 if k % 2 else 0), .38 if k % 4 == 0 else .27, (-.35, .35)[k % 2])
        put(b, basse(hz(ba), 1.8 * P), t0, .3); put(b, basse(hz(ba) * 1.5, .9 * P), t0 + 2.5 * P, .2)
        for j, n in enumerate(ns[:3]): put(b, cordes(hz(n), 4 * P + .5), t0, .11, (j - 1) * .5)
        for k in (0, 2.5): put(b, piano(hz(ns[2 if k else 3]) * 2), t0 + k * P, .2, .2)
        if m: [put(b, hat(), t0 + k * P / 2, .05 + .03 * (k % 2), .3) for k in range(8)]; put(b, kick(), t0, .32); put(b, kick(), t0 + 2 * P, .26)
    k = 0
    while k * .302 < I - .1: t = k * .604; k += 1; (boum(t + .1, .28, 170), grain(t + .1, .04, (500, 3500), .3, .4)) if t < I - .1 else None
    put(w, whoosh(.9, 200, 4500), I - .35, .4); boum(I, .55, 75); [grain(I + .03 * i, .05, (500, 4500), .2, r.uniform(-.6, .6)) for i in range(8)]
    pf = [t for q_, t in MO if q_.startswith('porte')]; po = (pf[1] if len(pf) > 1 else T[4] + .2) + .12
    def pose(t, g=1): put(w, whoosh(.45, 500, 3400), t - .42, .26 * g); boum(t, .75 * g, 130); q = tt(.16); put(w, (np.sin(TAU * 1850 * q) + .6 * np.sin(TAU * 2790 * q)) * np.exp(-q * 45), t + .01, .34 * g); grain(t, .05, (900, 6000), .4 * g)
    for t in (T[3] + .22, T[3] + .54, po, T[5] + .25, T[5] + .41, T[6] + .25): pose(t, .6)
    [grain(T[6] + .3 + .035 * i, .035, (1500, 6500), .2, -.5 + .1 * i) for i in range(10)]; put(w, cl(1319, 1.8), T[7] + .3, .14); boum(T[8] - .05, .5); put(w, cl(1568, 1.6), T[8] + .1, .16); pop(T[9], 520, .25)
elif ST == 'cosmos':   # série « espace » : nappe profonde, pulsation grave, arpège de verre, cuivres graves aux grands moments ; les temps forts viennent de temps.json {but, frappes, balais, fin, touches}
    C = json.load(open(R + '/temps.json')); I = C['but']; P = 60 / C.get('bpm', 108); FI = C['fin']; CH = [('D2', ('A3', 'D4', 'F4', 'E5')), ('A#1', ('A#3', 'D4', 'F4', 'C5')), ('F2', ('A3', 'C4', 'F4', 'G4')), ('C2', ('G3', 'C4', 'E4', 'D5'))]; CH = [(q_[0], tuple(q_[1])) for q_ in C['accords']] if 'accords' in C else CH; AR = C.get('arpege', [0, 2, 3, 1, 2, 0, 3, 2])
    def cuivre(f, s): q = tt(s); y = sum(np.sin(TAU * f * k * d * q + k) / k ** .8 for k in range(1, 11) for d in (.996, 1, 1.005)); return np.tanh(filt(y, 'lp', 620) * .8) * np.clip(q / .03, 0, 1) * np.exp(-q * 1.5) * np.clip((s - q) / .2, 0, 1)
    def verre(f, s): q = tt(s); return (np.sin(TAU * f * q) + .35 * np.sin(TAU * f * 2.01 * q) * np.exp(-q * 9) + .14 * np.sin(TAU * f * 3.98 * q) * np.exp(-q * 16)) * np.exp(-q * 5.5) * np.clip(q / .003, 0, 1)
    q = tt(I + .4); put(b, (np.sin(TAU * 36.7 * q) + .7 * np.sin(TAU * 73.4 * q) + .25 * np.sin(TAU * 110.2 * q)) * np.clip(q / .1, 0, 1) * np.clip((I + .4 - q) / .4, 0, 1), 0, .2)
    m = -int(np.ceil(I / (4 * P)))
    while I + m * 4 * P < D - .6:
        t0 = I + m * 4 * P; ba, ns = CH[m % 4]; pl = m >= 0; fb = hz(ba); gr = t0 > FI - 1.2
        for n in ns[:3]: put(b, cordes(hz(n), 4 * P + .5), t0, .13 if pl else .07, (ns.index(n) - 1) * .5)
        for k in range(16):
            t = t0 + k * P / 4
            if t < 0: continue
            put(b, verre(hz(ns[AR[k % 8]]) * 2, .5), t, (.075 if pl else .05) * (1 if k % 4 == 0 else .7), .6 * math.sin(k * 1.7))
            if pl and k % 2: grain(t, .02, (8000, 14000), .035, .3)
        for k in range(4):
            t = t0 + k * P
            if t < 0: continue
            put(b, kick(), t, .5 if pl else .2)
            if pl: [put(b, basse(fb, P * .22), t + e * P, .3 if e else .2) for e in (.25, .5, .75)]
        if pl: put(b, clap(True), t0 + 2 * P, .16); put(b, clap(True), t0 + 3.5 * P, .07) if gr else None
        m += 1
    for t in (I, FI): put(w, whoosh(.9, 160, 5200), t - .75, .34); boum(t, .95, 52); put(b, cuivre(hz('D2'), 1.9), t, .34); [put(w, cl(f, 1.9), t + .05 + .05 * i, .08, (-.5, .5, -.2, .2)[i]) for i, f in enumerate((1174, 1760, 2349, 2637))]
    boum(.0, .5, 48); put(w, whoosh(.8, 2600, 260), 0, .26)
    for i, t in enumerate(C.get('frappes', [])): put(w, whoosh(.32, 320, 3400), t - .2, .24, (-.4, .4)[i % 2]); boum(t + .05, .48, 74); grain(t + .06, .045, (380, 2600), .3, (-.3, .3)[i % 2]); put(w, cl(880 * 2 ** ((0, 3, 5, 7, 10, 12)[i % 6] / 12), 1.3), t + .07, .07, (.4, -.4)[i % 2])
    for i, (t, d) in enumerate(C.get('balais', [])): put(w, whoosh(d, 700, 7000), t, .22, (-.6, .6)[i % 2]); q = tt(d); put(w, np.sin(TAU * (180 * q + 130 * q * q)) * np.sin(np.pi * q / d), t, .05)
    for i, t in enumerate(C.get('touches', [])): grain(t, .018, (1400, 5200), .3, .3 * math.sin(i * 2)); boum(t + .003, .26, 108); put(w, cl(1174 * 2 ** ((0, 3, 5, 7, 10)[i % 5] / 12), .5), t + .01, .04)
    for i, (t, d, f) in enumerate(C.get('sauts', [])):   # vitesse lumière : souffle qui monte, sifflement qui descend, chute grave
        if t < 0: continue
        q = tt(d); e = np.sin(np.pi * q / d) ** 2; put(w, whoosh(d, 240, 8600), t, .24 * f, (-.7, .7)[i % 2]); put(w, np.sin(TAU * (520 * q - 210 * q * q / d)) * e, t, .035 * f, (.7, -.7)[i % 2]); q = tt(.9); put(w, np.sin(TAU * (92 * q - 32 * q * q)) * np.exp(-q * 3.2) * np.clip(q / .012, 0, 1), t + d * .55, .34 * f)
    if 'froisse' in C:   # le papier se froisse : craquements serrés, de plus en plus denses, puis plus graves
        t0, t1 = C['froisse']
        for i in range(90): k = r.random() ** .8; grain(t0 + (t1 - t0) * k, r.uniform(.006, .03), (1500 + 1200 * (1 - k), 9500), r.uniform(.12, .42), r.uniform(-.6, .6))
        put(w, whoosh(t1 - t0 + .1, 1800, 5200), t0, .12)
    for t, f in C.get('poubelle', []):   # la boule cogne le métal : partiels désaccordés, papier, choc grave
        q = tt(1.1); put(w, sum(a_ * np.sin(TAU * fr * q + fr) * np.exp(-q * de) for fr, a_, de in ((183, .9, 6), (311, .7, 7), (487, .6, 9), (742, .45, 11), (1129, .35, 14), (1713, .22, 19), (2590, .15, 26))) * np.clip(q / .002, 0, 1), t, .3 * f, .1); boum(t, .8 * f, 88); [grain(t + .012 * i, .02, (1400, 7000), .35 * f, .2) for i in range(5)]
    for i, (t, d, sg) in enumerate(C.get('passages', [])):   # un vaisseau file : le moteur descend en passant (doppler), d'une oreille à l'autre
        q = tt(d); k = q / d; fr = 210 - 95 / (1 + np.exp(-(k - .5) * 16)); e = np.exp(-((k - .5) / .19) ** 2); y = (np.sign(np.sin(TAU * np.cumsum(fr) / SR)) * .3 + np.sin(TAU * np.cumsum(fr * 2.01) / SR)) * e; n = len(q) // 8
        for j in range(8): z = y.copy(); z[:j * n] = 0; z[(j + 1) * n:] = 0; put(w, z, t, .09, sg * (j - 3.5) / 4)
        put(w, whoosh(d, 5200, 500), t, .2, sg * .3)
    for i, t in enumerate(C.get('freins', [])): q = tt(.8); put(w, np.sin(TAU * (330 * q - 150 * q * q)) * np.exp(-q * 3) * np.clip(q / .05, 0, 1), t, .09, (-.6, .6, .3)[i % 3]); put(w, whoosh(.6, 3800, 300), t, .14, (-.6, .6, .3)[i % 3])
    if 'neon' in C:   # le néon hésite puis s'allume
        for dt, d in ((0, .05), (.1, .1), (.28, .06), (.42, .9)): q = tt(d); put(w, np.tanh(3 * np.sin(TAU * 100 * q)) * (.5 + .5 * np.sin(TAU * 200 * q)) * np.exp(-q * 2.2) * np.clip((d - q) / .01, 0, 1), C['neon'] + dt, .1); grain(C['neon'] + dt, .012, (2500, 9000), .4, .2)
        [put(w, cl(f, 1.8), C['neon'] + .42 + .03 * i, .1, (-.4, .4, 0)[i]) for i, f in enumerate((1046, 1568, 2093))]
    for i, t in enumerate(C.get('ampoules', [])): put(w, cl(1396 * 2 ** ((0, 2, 4, 7, 9)[i % 5] / 12) * (2 if i > 8 else 1), .6), t, .045, .7 * math.sin(i * 1.7))
    if 'choc' in C:   # « 21 € » s'écrase sur la Lune : sous-grave, poussière, or qui résonne
        t = C['choc']; boum(t, 1.15, 44); grain(t + .01, .4, (200, 1500), .34, 0); [put(w, cl(f, 2.2), t + .02, .1, (-.4, .4, 0)[i]) for i, f in enumerate((587, 1174, 1760))]; put(w, whoosh(.45, 5200, 260), t - .42, .3)
    if 'appel' in C: boum(C['appel'], .55, 66); [put(w, cl(f, 1.9), C['appel'] + .05 + .06 * i, .1) for i, f in enumerate((1174, 1480, 1760, 2349))]
else:                 # jardin : guitare pincée, marimba, percussions de bois ; chaque feuille a sa note
    P = 60 / 108; I = T[2]; CH = [('G2', ['G3', 'B3', 'D4', 'F#4']), ('E2', ['G3', 'B3', 'E4', 'F#4']), ('C2', ['G3', 'C4', 'E4', 'B4']), ('D2', ['A3', 'D4', 'F#4', 'E4'])]; n0 = -int(np.ceil(I / (4 * P)))
    for m in range(n0, 14):
        t0 = I + m * 4 * P; pl = m >= 0; ba, ns = CH[m % 4]
        if t0 > D - .9: break
        for k, i in enumerate((0, 2, 1, 3, 2, 1, 3, 2)): put(b, pince(hz(ns[i]) * (2 if k in (3, 6) else 1), 1.2, 4), t0 + k * P / 2 + (.02 if k % 2 else 0), .42 if k % 4 == 0 else .30, (-.35, .35)[k % 2])
        put(b, basse(hz(ba) * (2 if hz(ba) < 60 else 1), 1.4 * P), t0, .34 if pl else .2); put(b, basse(hz(ba) * (2 if hz(ba) < 60 else 1) * 1.5, .7 * P), t0 + 2.5 * P, .28 if pl else 0)
        for n in ns[:3]: put(b, cordes(hz(n), 4 * P + .5), t0, .13 if pl else .07, (ns.index(n) - 1) * .5)
        if pl:
            for k in range(8): put(b, hat(), t0 + k * P / 2, .10 if k % 2 else .05, .3)
            for k in (0, 2, 2.5): put(b, kick(), t0 + k * P, .42)
            for k in (1, 3): put(b, clap(True), t0 + k * P, .17); q = tt(.06); put(b, np.sin(TAU * 1150 * q) * np.exp(-q * 90), t0 + k * P + P / 2, .16, -.4)
    q = tt(.5); put(w, np.sin(TAU * (520 * q + 900 * q * q)) * np.exp(-q * 14), .62, .5); put(w, whoosh(.5, 2600, 500), .2, .12)                    # la goutte
    for i in range(7): pop(.68 + .05 * i, 700 + 130 * i, .08)
    for i in range(21): t = T[1] - .35 + (T[2] + .2 - T[1] + .35) * i / 20; put(w, pince(hz(('G4', 'A4', 'B4', 'D5', 'E5')[i % 5]) * (1 if i < 10 else 2), .7, 7), t, .13, r.uniform(-.7, .7)); grain(t, .09, (900, 3200), .07, r.uniform(-.7, .7))
    boum(I, .35); put(w, whoosh(.8, 400, 3800), I - .5, .22)
    for i, k in enumerate(('discute', 'découvre', 'partage')): t = h(k, T[3] + i * .7); put(w, cl((1568, 1760, 2093)[i], .8), t + .1, .15); put(w, cl((1318, 1480, 1760)[i], .8), t + .24, .12); put(w, whoosh(.4, 400, 2200), t - .25, .18)   # les tasses se posent
    put(w, whoosh(.6, 3000, 500), T[4] - .25, .2); pop(T[4] + .2, 420, .22); put(w, cl(1568, 1.4), T[4] + .5, .13); pop(T[5], 520, .2)
    for i, n in enumerate(('G3', 'B3', 'D4', 'G4', 'B4')): put(b, pince(hz(n), 1.6, 2), D - 1.7 + i * .05, .42)
x = b.x[:, :b.n]; x = x + {'barbier': .16, 'cour': .34, 'jardin': .24, 'dominos': .1, 'corbeille': .1, 'rideau': .26, 'paysage': .14, 'rendezvous': .2, 'chocolats': .24, 'signal': .26, 'demitour': .16, 'noel25': .3, 'noeltable': .34, 'sitepay': .2, 'eclats': .3, 'eclats3d': .3, 'coiffeur': .16, 'voeux': .16, 'monsite': .14, 'cosmos': .34, 'erreur': .12, 'taille': .1, 'garcin': .12}[ST] * reverb(x, wet=1.)[:, :b.n]; t = np.arange(b.n) / SR; x *= np.clip((D - t) / .45, 0, 1); s = w.x[:, :b.n]; s = s + .2 * reverb(s, wet=1.)[:, :b.n]; s *= np.clip((D - t) / .3, 0, 1)
sf.write(R + '/audio/music.wav', (x / abs(x).max() * .8).T, SR); sf.write(R + '/audio/sfx.wav', (s / abs(s).max() * .7).T, SR)
