# Musiques originales des vidéos clientes (aucun son protégé). usage : score.py DSP FILM STYLE   (barbier | cour | jardin)
import sys, re, json, os, numpy as np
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
x = b.x[:, :b.n]; x = x + {'barbier': .16, 'cour': .34, 'jardin': .24}[ST] * reverb(x, wet=1.)[:, :b.n]; t = np.arange(b.n) / SR; x *= np.clip((D - t) / .45, 0, 1); s = w.x[:, :b.n]; s = s + .2 * reverb(s, wet=1.)[:, :b.n]; s *= np.clip((D - t) / .3, 0, 1)
sf.write(R + '/audio/music.wav', (x / abs(x).max() * .8).T, SR); sf.write(R + '/audio/sfx.wav', (s / abs(s).max() * .7).T, SR)
