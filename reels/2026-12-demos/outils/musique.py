"""Musique house synthétisée (124 bpm) + effets sonores calés sur <film>/evenements.json.
Usage (dans reels/2026-12-demos) : python3 outils/musique.py <film> <durée_s>  → <film>/audio_brut.wav (48 kHz stéréo)
Aucun échantillon externe : tout est généré ici (libre de droits)."""
import sys, json, wave
import numpy as np

film, duree = sys.argv[1], float(sys.argv[2])
SR = 48000
BPM = 124; BEAT = 60 / BPM; H = 3 * BEAT        # fin de l'accroche = arrivée du kick
N = int(duree * SR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(d * SR)) / SR

def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    s = sig[: max(0, N - i)] * gain
    if i < 0: s = s[-i:]; i = 0
    L[i:i + len(s)] += s * (1 - pan) ** .5 if pan > 0 else s
    R[i:i + len(s)] += s * (1 + pan) ** .5 if pan < 0 else s

def lp(x, a):  # passe-bas simple un pôle
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += a * (v - acc); y[i] = acc
    return y

def kick():
    t = t_(0.32); f = 48 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.95
def hat(open_=False):
    t = t_(0.16 if open_ else 0.05); n = rng.standard_normal(len(t)); n = n - lp(n, .35)
    return n * np.exp(-t * (22 if open_ else 70)) * 0.22
def clap():
    t = t_(0.18); n = rng.standard_normal(len(t)); n = n - lp(n, .08)
    env = np.exp(-t * 26) + 0.6 * np.exp(-((t - .012) * 300) ** 2) + 0.5 * np.exp(-((t - .024) * 300) ** 2)
    return n * env * 0.22
def note(f, d, forme='saw', a=0.005, r=0.08, vol=0.2):
    t = t_(d)
    if forme == 'saw': s = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 9))
    else: s = np.sin(2 * np.pi * f * t)
    env = np.minimum(1, t / a) * np.minimum(1, (d - t) / r).clip(0)
    return s * env * vol
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

# grille d'accords (la mineur) : Am - F - C - G, un accord par mesure
prog = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
basse = [33, 29, 36, 31]
nb = int(duree / BEAT) + 2
for b in range(nb):
    tb = b * BEAT; mesure = (b // 4) % 4; drop = tb >= H - 1e-6
    if drop:
        add(kick(), tb, 1.0)
        add(hat(True), tb + BEAT / 2, .9, .25)
        if b % 2 == 1: add(clap(), tb, 1.0, -.1)
        add(lp(note(hz(basse[mesure]), BEAT / 2 * .9, 'saw', vol=.32), .08), tb + BEAT / 2)
    for k in range(4 if drop else 2):
        add(hat(), tb + k * BEAT / 4 if drop else tb + k * BEAT / 2, .55 if drop else .4, -.3)
    # stabs d'accord sur le contretemps (le « mot qui claque » de l'accroche : stab dès l'image 0)
    if b % 2 == 0 or not drop:
        for m in prog[mesure]:
            add(lp(note(hz(m + 12), .16, 'saw', a=.002, r=.1, vol=.07), .22), tb + (0 if not drop else BEAT * .75), 1, .15)
    # nappe douce
    if b % 4 == 0:
        for m in prog[mesure]:
            add(lp(note(hz(m), BEAT * 4, 'saw', a=.3, r=.6, vol=.035), .03), tb, 1, -.15)

# ---------- effets ----------
def whoosh():
    t = t_(0.42); n = rng.standard_normal(len(t)); env = np.sin(np.pi * t / .42) ** 2
    lo = lp(n, .06); hi = n - lp(n, .25)
    return (lo * (1 - t / .42) + hi * (t / .42) * .5) * env * 0.5
def punch():
    t = t_(0.22); f = 60 + 60 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14) * .5
def tap():
    t = t_(0.04); return np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 120) * .22
def ding(fs, gap=.07, vol=.16):
    out = np.zeros(int((len(fs) * gap + .6) * SR))
    for i, f in enumerate(fs):
        t = t_(.6); s = (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 7) * vol
        j = int(i * gap * SR); out[j:j + len(s)] += s
    return out
def pop():
    t = t_(.09); f = 500 + 900 * t / .09; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 40) * .25
SFX = {'whoosh': (whoosh, -.21), 'punch': (punch, 0), 'tap': (tap, .17), 'ok': (lambda: ding([hz(88), hz(95)]), 0),
       'pop': (pop, 0), 'cta': (lambda: ding([hz(81), hz(85), hz(88)], .09, .18), 0)}
for nom, t0 in json.load(open(f'{film}/evenements.json')):
    f, dec = SFX[nom]; add(f(), t0 + dec, 1.0)

# fondu de 25 ms aux bouts (boucle propre)
f = int(.025 * SR); rampe = np.linspace(0, 1, f)
for c in (L, R): c[:f] *= rampe; c[-f:] *= rampe[::-1]
x = np.stack([L, R], 1); x /= max(1e-9, np.abs(x).max()) / .7
with wave.open(f'{film}/audio_brut.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
print(film, 'audio', duree, 's')
