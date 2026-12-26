# revoix_muet.py FILM VIDEO SORTIE TEXTES.json CLE prise1.wav [prise2.wav…] : change la voix d'une vidéo finie sans recalculer l'image.
# Chaque phrase est calée sur le début de l'ancienne phrase (sous-titres et gestes restent à l'heure) ; la musique et les bruitages du film sont remixés.
# À lancer depuis video-quotidien. SK = dossier de motion-reel. Choix de la prise : celle qui demande le moins d'accélération, sans mot manquant.
import sys, os, re, json, subprocess, shutil, unicodedata, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
F, VID, OUT, TX, CLE, PR = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6:]; M = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2); L = [l.strip() for l in json.load(open(TX))[CLE] if l.strip()]
NB = {'39': 'trenteneuf', '129': 'centvingtneuf', '59': 'cinquanteneuf', '25': 'vingtcinq', '15': 'quinze', '24': 'vingtquatre', '14': 'quatorze', '1': 'un', '2': 'deux', '3': 'trois', '10': 'dix', '19': 'dixneuf', '4': 'quatre', '5': 'cinq'}
def nu(x): x = re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', x.lower().replace('œ', 'oe').replace('€', 'euros')).encode('ascii', 'ignore').decode()); return NB.get(x, x)
def mots(f): s, _ = M.transcribe(f, language='fr', word_timestamps=True, beam_size=5); return [(nu(w.word), w.start, w.end) for x in s for w in x.words]
TK = [(i, nu(t)) for i, l in enumerate(L) for t in l.replace("'", "' ").replace('’', "' ").split() if nu(t)]
def aligne(W):   # par lettres : tolère « trente-neuf » / « 39 » et les mots coupés autrement
    a = ''.join(t for _, t in TK); ia = [i for i, t in TK for _ in t]; b = ''.join(w for w, _, _ in W); ib = [k for k, (w, _, _) in enumerate(W) for _ in w]; de, fi, n = {}, {}, 0
    for q in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        if q.size < 3: continue
        for k in range(q.size): i, w = ia[q.a + k], ib[q.b + k]; de.setdefault(i, W[w][1]); fi[i] = W[w][2]; n += 1
    return de, fi, n / len(a)
def nrj(x, s): n = s // 100; return np.array([np.sqrt((x[j:j + n] ** 2).mean()) for j in range(0, len(x) - n, n)])
def coupe(f):
    x, s = sf.read(f); x = x if x.ndim == 1 else x.mean(1); W = mots(f); de, fi, ok = aligne(W); e = nrj(x, s); bas = e < max(.004, e.max() * .035)
    if len(de) < len(L): return None, s, ok
    c = [0]
    for i in range(len(L) - 1):   # le plus long silence entre la fin de la phrase i et le début de la suivante
        a, b = max(c[-1] + 20, int((fi[i] - .35) * 100)), min(len(e) - 1, int((de[i + 1] + .3) * 100)); best = (0, None); j = a
        while j < b:
            k = j
            while k < b and bas[k]: k += 1
            if k - j > best[0]: best = (k - j, (j + k) // 2)
            j = max(k, j + 1)
        c.append(best[1] if best[1] else a + int(np.argmin(e[a:b])))
    c.append(len(e)); P = []
    for a, b in zip(c, c[1:]):
        z, ee = x[a * s // 100:b * s // 100], e[a:b]; v = np.where(ee > max(.005, e.max() * .03))[0]
        if not len(v): return None, s, ok
        z = z[max(0, v[0] - 3) * s // 100:(v[-1] + 9) * s // 100]; ee = nrj(z, s); q = ee < max(.005, e.max() * .03); o, j = [], 0   # blancs internes ramenés à 0,16 s
        while j < len(q):
            k = j
            while k < len(q) and q[k] == q[j]: k += 1
            y = z[j * s // 100:k * s // 100]
            if q[j] and k - j > 16: m = 8 * s // 100; r = np.linspace(1, 0, s // 100); g, d = y[:m].copy(), y[-m:].copy(); g[-len(r):] *= r; d[:len(r)] *= r[::-1]; y = np.concatenate([g, d])
            o.append(y); j = k
        P.append(np.concatenate(o))
    return P, s, ok
vj = F + '/voix.js'; V = json.loads(re.search(r'V = (\[\[.*?\]\]);?', open(vj).read(), re.S).group(1)) if os.path.exists(vj) else None
if not V or len(V) != len(L):
    de, fi, ok = aligne(mots(F + '/audio/vo.wav')); assert len(de) == len(L), (CLE, 'anciennes phrases non retrouvées', len(de), len(L)); V = [[de[i], fi[i]] for i in range(len(L))]
D = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', VID], capture_output=True, text=True).stdout.strip().split('\n')[0].strip(',')); fin = [V[i + 1][0] - .07 for i in range(len(V) - 1)] + [min(D - .25, V[-1][1] + .9)]; best = None
for f in PR:
    P, s, ok = coupe(f)
    if P is None: print(CLE, f, 'phrase manquante', round(ok, 2)); continue
    r = [len(p) / s / (b - a) for p, (a, _), b in zip(P, V, fin)]; note = max(r) + .5 * np.mean(r) + 4 * (1 - ok); print(CLE, os.path.basename(f), 'texte', round(ok, 2), 'tempo nécessaire', [round(q, 2) for q in r])
    if best is None or note < best[0]: best = (note, P, s, f, r)
if not best: sys.exit(CLE + ' ÉCHEC')
_, P, s, f, r = best; R = f'{os.environ["TMPV"]}/{CLE}'; shutil.rmtree(R, ignore_errors=True); A = f'{R}/{F}/audio'; os.makedirs(A); y = np.zeros(int(48000 * (D + 1))); pire = 0; t0 = 0
for i, (p, (a, b)) in enumerate(zip(P, V)):
    t = max(a, t0); t -= min(.38, max(0, t - t0 - .62)) if i else 0; du = len(p) / s; vise = max(.6, b - t); k = max(.87, min(1.12, du / vise)); t += min(.22, max(0, V[i + 1][0] - t - du / k - .9)) if i + 1 < len(V) else 0;   # phrase trop courte : un peu ralentie, et la suivante avancée, pour ne pas laisser de trou
    k = max(k, min(1.3, du / max(.3, fin[i] - t))); sf.write(R + '/p.wav', p, s)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + '/p.wav', '-af', f'atempo={k:.4f},aresample=48000,highpass=f=70,equalizer=f=230:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=0.09:ratio=2.6:attack=6:release=90:makeup=1.6', '-ac', '1', R + '/q.wav'], check=True)
    q, _ = sf.read(R + '/q.wav'); q = q / max(.05, np.abs(q).max()) * .8; j = int(t * 48000); q = q[:len(y) - j]; y[j:j + len(q)] += q; t0 = t + len(q) / 48000 + .04; pire = max(pire, abs(t - a), k - 1.2)
sf.write(A + '/vo.wav', y[:int(D * 48000)], 48000)
for n in ('music', 'sfx'):
    if os.path.exists(f'{F}/audio/{n}.wav'): shutil.copy(f'{F}/audio/{n}.wav', A)
json.dump({'duration': D, 'formats': ['9x16']}, open(f'{R}/{F}/film.json', 'w')); m = subprocess.run(['node', os.environ['SK'] + '/scripts/mix.mjs', F, '--no-mux', '--music-db', '-5', '--sfx-db', '-3', '--vo-db', '5'], cwd=R, capture_output=True, text=True); assert m.returncode == 0, m.stderr
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', A + '/mix.wav', '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-af', 'aresample=192000,alimiter=limit=0.79:level=0,aresample=48000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(D), OUT], check=True)
print(f'{CLE} OK prise {os.path.basename(f)} | décalage/tempo {pire:.2f} | fin voix {t0:.1f}/{D:.1f}s')
