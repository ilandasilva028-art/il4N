# D'une prise complète (voix d'acteur) au film : coupe par phrase, monte, écrit voix.js (V + MOTS) et subs.js.
# Les sous-titres viennent TOUJOURS du texte affiché (affichage.txt, une phrase par ligne, mots clés entre *…*), jamais de la reconnaissance vocale : zéro faute.
# usage : voix_client.py FILM PRISE.wav affichage.txt debut1,debut2,…   (ou DECOUPE=1:prise2.wav pour remplacer une phrase)   ou PHRASE=2:phrase.wav (phrase déjà coupée)   env : TEMPO PAUSE PAUSE_FIN
import sys, os, re, json, subprocess, unicodedata, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
F, P, AFF, DEB = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(','); ICI = os.path.dirname(os.path.abspath(__file__)); M = WhisperModel('small', device='cpu', compute_type='int8')
def mots(f): s, _ = M.transcribe(f, language='fr', word_timestamps=True, beam_size=5); return [(w.word.strip(), w.start, w.end) for x in s for w in x.words]
def nu(x): x = unicodedata.normalize('NFD', x.lower().replace('œ', 'oe')); return re.sub(r'[^a-z0-9]', '', x)
def coupe(prise):
    x, s = sf.read(prise); W = mots(prise); print('entendu :', ' '.join(w for w, _, _ in W)); e = np.array([np.sqrt((x[j:j + s // 100] ** 2).mean()) for j in range(0, len(x) - s // 100, s // 100)]); c = [0]; i = 1
    for d in DEB[1:]:
        while not any(nu(W[i][0]).startswith(nu(k)) for k in d.split('|')): i += 1
        a, b = int((W[i][1] - .35) * 100), int((W[i][1] + .12) * 100); c.append((a + int(np.argmin(np.convolve(e, np.ones(5) / 5, 'same')[a:b]))) / 100); i += 1
    return x, s, c + [len(x) / s]
def serre(y, s, maxi=float(os.environ.get('SILENCE', '.24'))):   # blancs internes ramenés à 0,24 s : pas de temps mort, la respiration reste
    n = s // 100; e = np.array([np.sqrt((y[j:j + n] ** 2).mean()) for j in range(0, len(y) - n, n)]); bas = e < max(.006, e.max() * .035); out, i = [], 0
    while i < len(e):
        j = i
        while j < len(e) and bas[j] == bas[i]: j += 1
        z = y[i * n:j * n]
        if bas[i] and (j - i) / 100 > maxi: m = int(maxi * s / 2); f = np.linspace(0, 1, n); g, d = z[:m].copy(), z[-m:].copy(); g[-n:] *= f[::-1]; d[:n] *= f; z = np.concatenate([g, d])
        out.append(z); i = j
    return np.concatenate(out)
T = os.path.join(F, 'audio', 'phrases'); os.makedirs(T, exist_ok=True); rem = dict(q.split(':') for q in os.environ.get('DECOUPE', '').split(',') if q); lots = {}
if os.environ.get('ENTIERE'):   # prise complète gardée telle quelle : ni collage, ni ralenti, ni hauteur retouchée ; seuls les blancs trop longs sont raccourcis
    x, s = sf.read(P); x = x if x.ndim == 1 else x.mean(1); n = s // 100; e = np.array([np.sqrt((x[j:j + n] ** 2).mean()) for j in range(0, len(x) - n, n)]); ok = np.where(e > max(.006, e.max() * .03))[0]; x = x[max(0, ok[0] - 4) * n:(ok[-1] + 18) * n]; x = serre(x, s, float(os.environ.get('BLANC', '.36'))); f = np.linspace(0, 1, n * 3); x[-n * 3:] *= f[::-1]
    sf.write(F + '/audio/vo_raw.wav', np.concatenate([np.zeros(int(.08 * s)), x, np.zeros(int(8 * s))]), s); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', F + '/audio/vo_raw.wav', '-af', 'atempo=' + os.environ.get('TEMPO', '1') + ',aresample=48000,highpass=f=60,equalizer=f=220:t=q:w=1:g=-1.5,highshelf=f=5500:g=2.5,acompressor=threshold=-16dB:ratio=1.7:attack=18:release=180:makeup=1.6,alimiter=limit=.93:level=false', '-ac', '1', F + '/audio/vo.wav'], check=True)
    W = mots(F + '/audio/vo.wav'); L = [l.strip() for l in open(AFF) if l.strip()]; tk = [(i, nu(t)) for i, l in enumerate(L) for t in l.split() if nu(t)]; de = {}; fi = {}
    for bl in difflib.SequenceMatcher(None, [t for _, t in tk], [nu(w[0]) for w in W], autojunk=False).get_matching_blocks():
        for q in range(bl.size): i = tk[bl.a + q][0]; de.setdefault(i, W[bl.b + q][1]); fi[i] = W[bl.b + q][2]
    if W and de.get(0, 9) > .3: de[0] = W[0][1]   # premier mot reconnu avec une autre orthographe (« paysagistes »)
    V = [[round(max(.02, de[i]), 2), round(fi[i], 2)] for i in range(len(L))]; y, sr = sf.read(F + '/audio/vo.wav'); ee = [np.sqrt((y[j:j + sr // 100] ** 2).mean()) for j in range(0, len(y) - sr // 100, sr // 100)]; V[-1][1] = round(max(V[-1][1], max(i for i, q in enumerate(ee) if q > .01) / 100), 2)
    open(F + '/voix.js', 'w').write('// prise entière : [début, fin] de chaque phrase, en secondes\nexport const V = ' + json.dumps(V) + ';\n')
else:
    fs = []
    for k in range(len(DEB)):
        p = rem.get(str(k + 1), P); lots.setdefault(p, None); lots[p] = lots[p] or coupe(p); x, s, c = lots[p]; f = f'{T}/p{k + 1}.wav'; sf.write(f, serre(x[int(c[k] * s):int(c[k + 1] * s)], s), s); fs.append(f)
    for q in filter(None, os.environ.get('PHRASE', '').split(',')): k, f = q.split(':'); fs[int(k) - 1] = f
    D = json.load(open(F + '/film.json'))['duration']; subprocess.run([sys.executable, ICI + '/voix_montage.py', F, str(D + 6), *fs], check=True)
V = json.loads(re.search(r'V = (.*);', open(F + '/voix.js').read()).group(1)); D = round(V[-1][1] + float(os.environ.get('QUEUE', '1.6')), 1); j = json.load(open(F + '/film.json')); j['duration'] = D; json.dump(j, open(F + '/film.json', 'w'), ensure_ascii=False)
x, s = sf.read(F + '/audio/vo.wav'); sf.write(F + '/audio/vo.wav', x[:int(D * s)], s); W = mots(F + '/audio/vo.wav'); L = [l.strip() for l in open(AFF) if l.strip()]; SUBS, MOTS = [], []; SEC = set('le la les un une de du des et ou à au aux en sur votre pour avec ne se on'.split())
for (a, b), l in zip(V, L):
    ws = [w for w in W if a - .12 <= (w[1] + w[2]) / 2 <= b + .12]; toks = l.replace(' :', ':').replace(' ?', '\u202f?').replace(' !', '\u202f!').replace(' €', '\u202f€').split(' '); n = [nu(t) for t in toks]; pos = [None] * len(toks)
    for bl in difflib.SequenceMatcher(None, n, [nu(w[0]) for w in ws], autojunk=False).get_matching_blocks():
        for q in range(bl.size): pos[bl.a + q] = max(a, ws[bl.b + q][1])
    if pos[0] is None: pos[0] = a
    ks = [i for i, p in enumerate(pos) if p is not None] + [len(toks)]
    for u, v in zip(ks, ks[1:]):   # mots non reconnus : placés entre deux mots sûrs, selon leur longueur
        fin = pos[v] if v < len(toks) else b; tot = sum(len(t) + 1 for t in toks[u:v]); c = 0
        for i in range(u, v): pos[i] = round(pos[u] + (fin - pos[u]) * c / tot, 3); c += len(toks[i]) + 1
    g, i = [], 0
    while i < len(toks):
        k = min(3, len(toks) - i)
        while k > 1 and len(' '.join(toks[i:i + k])) > 23: k -= 1
        while k > 1 and i + k < len(toks) and (nu(toks[i + k - 1]) in SEC or toks[i + k - 1].endswith("’")): k -= 1
        for q in range(1, k):
            if re.search(r'[,.:?!…]$', toks[i + q - 1]): k = q; break
        if len(toks) - i - k == 1 and k > 1 and not re.search(r'[,.:?!…]$', toks[i + k - 1]) and len(' '.join(toks[i:])) > 23: k -= 1
        g.append(range(i, i + k)); i += k
    for r in g: SUBS.append({'t0': round(pos[r[0]] - .05, 3), 't1': round(b + .15, 3), 'words': [{'w': re.sub(r'[,.:]$', '', toks[i].replace('*', '')), 'key': '*' in toks[i], 'a': round(pos[i] - .03, 3)} for i in r]})
    MOTS += [[t.replace('*', '').lower().strip(' ,.!?\u202f'), p] for t, p in zip(toks, pos)]
for u, v in zip(SUBS, SUBS[1:]): u['t1'] = min(u['t1'], v['t0'])
open(F + '/voix.js', 'a').write('export const MOTS = ' + json.dumps(MOTS, ensure_ascii=False) + ';\n'); open(F + '/subs.js', 'w').write('export const SUBS = ' + json.dumps(SUBS, ensure_ascii=False) + ';\n'); print('durée', D); [print(f"{q['t0']:6.2f}-{q['t1']:6.2f}", ' '.join(w['w'] for w in q['words'])) for q in SUBS]
