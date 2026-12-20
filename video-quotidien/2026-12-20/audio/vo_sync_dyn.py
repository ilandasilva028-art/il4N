# Voix off calée sur les plans : prise entière (intonation continue) découpée par phrase,
# chaque phrase démarre au début de son plan, débit ajusté (0.88-1.15) pour tenir dans la fenêtre.
# Usage : python vo_sync.py <take.wav>   (le .words.json Whisper doit exister à côté)
import sys, json, subprocess, numpy as np, soundfile as sf, os
FILM = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000; PER = 0.468779
TAKES = sys.argv[1:8] if len(sys.argv) > 7 else [sys.argv[1]] * 7
# premier mot de chaque phrase (minuscule, sans ponctuation) et début de plan (beats)
STARTS = [(("bleu","ou"), 0.2, 4.8), (("même","carte"), 4.8, 8.2), (("en","bleu"), 8.2, 11.4), (("en","orange"), 11.4, 15.7), (("une","couleur"), 15.7, 18.45), (("votre","carte"), 18.45, 22.5), (("écrivez",), 22.5, 28.8)]
def norm(w): return w.lower().strip(" ,.!?…:;'’-€").replace("’", "'")
# repère l'index de début de chaque phrase dans l'ordre
def find(words, n):
    # index du début de chaque phrase ; None si la phrase n'est pas dans cette prise (évite la boucle infinie)
    out = []; j = 0
    for key, *_ in STARTS:
        while j < len(words) and tuple(norm(w[0]) for w in words[j:j + len(key)]) != key: j += 1
        if j >= len(words): out.append(None); j = len(words); continue
        out.append(j); j += 1
    return out
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    return np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x) if sr != SR else x
out = np.zeros(int(13.5 * SR), np.float32)
report = []; prev_end = 0.0
for n, (key, b0, b1) in enumerate(STARTS):
    words = json.load(open(TAKES[n] + ".words.json")); x = load(TAKES[n])
    # une prise = une phrase : du premier au dernier mot
    w0 = words[0]; wl = words[-1]
    s = max(0, w0[1] - 0.03); e = wl[2] + 0.08
    seg = x[int(s * SR):int(e * SR)].astype(np.float32)
    f = int(0.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    win = (b1 - b0) * PER
    # version dynamique : jamais ralentie (l'ancienne ralentissait jusqu'à 0.94), accélérée jusqu'à 1.15 seulement si la phrase déborde.
    # Testé : 1.06 de base mange le « il », EQ agressive + de-esser transforme « effet » en « essai ».
    TB = float(os.environ.get('TBASE', '1.0')); tempo = min(1.15, max(TB, len(seg) / SR / win))
    tmp_in = f"/tmp/claude-0/vo_seg{n}.wav"; tmp_out = f"/tmp/claude-0/vo_seg{n}_t.wav"
    sf.write(tmp_in, seg, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp_in, "-af", f"atempo={tempo:.3f}", "-ar", str(SR), tmp_out], check=True)
    y, _ = sf.read(tmp_out); y = y.astype(np.float32)
    # FLOW : la phrase peut partir jusqu'à 0,6 s avant son plan pour enchaîner (pas de blanc > 0,35 s)
    st = b0 * PER
    if n and os.environ.get('FLOW', '1') == '1': st = max(st - 0.6, min(st, prev_end + 0.35))
    p0 = int(st * SR); y = y[:len(out) - p0]; prev_end = st + len(y) / SR
    out[p0:p0 + len(y)] += y
    report.append((' '.join(key), round(len(seg) / SR, 2), round(win, 2), round(tempo, 3), round(prev_end, 2)))
for r in report: print("phrase %-12s dur %.2f fen %.2f tempo %.3f fin %.2f s" % r)
raw = f"{FILM}/audio/vo_raw.wav"; sf.write(raw, out / max(1e-6, np.abs(out).max()) * 0.89, SR)
CH = os.environ.get("CHAIN") or "highpass=f=90,equalizer=f=230:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1.2:g=3.5,acompressor=threshold=-22dB:ratio=4:attack=5:release=70:makeup=5,alimiter=limit=0.89"
OUT = os.environ.get("OUT", f"{FILM}/audio/vo.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", CH, "-ar", str(SR), OUT], check=True)
print("-> audio/vo.wav")
