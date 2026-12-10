# Voix off calée sur les plans : prise entière (intonation continue) découpée par phrase,
# chaque phrase démarre au début de son plan, débit ajusté (0.88-1.15) pour tenir dans la fenêtre.
# Usage : python vo_sync.py <take.wav>   (le .words.json Whisper doit exister à côté)
import sys, json, subprocess, numpy as np, soundfile as sf, os
FILM = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000; PER = 0.468779
TAKES = sys.argv[1:7] if len(sys.argv) > 6 else [sys.argv[1]] * 6
# premier mot de chaque phrase (minuscule, sans ponctuation) et début de plan (beats)
STARTS = [(("2026",), 0.1, 5.5), (("mon", "premier"), 5.7, 11.5), (("mes", "premiers"), 11.8, 19.5), (("mon", "propre"), 19.9, 26.5), (("et", "en"), 26.8, 32.4), (("écrivez",), 33.0, 37.6)]
def norm(w): return w.lower().strip(" ,.!?…:;'’-").replace("’", "'")
# repère l'index de début de chaque phrase dans l'ordre
def find(words, n):
    j = 0; out = []
    for key, *_ in STARTS:
        while tuple(norm(w[0]) for w in words[j:j + len(key)]) != key: j += 1
        out.append(j); j += 1
    return out
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    return np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x) if sr != SR else x
out = np.zeros(int(18.75 * SR), np.float32)
report = []
for n, (key, b0, b1) in enumerate(STARTS):
    words = json.load(open(TAKES[n] + ".words.json")); idx = find(words, n); x = load(TAKES[n])
    w0 = words[idx[n]]; wl = words[(idx[n + 1] - 1) if n + 1 < len(idx) else len(words) - 1]
    s = max(0, w0[1] - 0.04); e = wl[2] + 0.12
    seg = x[int(s * SR):int(e * SR)].astype(np.float32)
    f = int(0.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    win = (b1 - b0) * PER
    tempo = min(1.15, max(0.88, len(seg) / SR / win)) if len(seg) / SR > win else max(0.94, len(seg) / SR / win)
    tmp_in = f"/tmp/claude-0/vo_seg{n}.wav"; tmp_out = f"/tmp/claude-0/vo_seg{n}_t.wav"
    sf.write(tmp_in, seg, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp_in, "-af", f"atempo={tempo:.3f}", "-ar", str(SR), tmp_out], check=True)
    y, _ = sf.read(tmp_out); y = y.astype(np.float32)
    p0 = int(b0 * PER * SR); y = y[:len(out) - p0]
    out[p0:p0 + len(y)] += y
    report.append((' '.join(key), round(len(seg) / SR, 2), round(win, 2), round(tempo, 3), round(b0 * PER + len(y) / SR, 2)))
for r in report: print("phrase %-12s dur %.2f fen %.2f tempo %.3f fin %.2f s" % r)
raw = f"{FILM}/audio/vo_raw.wav"; sf.write(raw, out / max(1e-6, np.abs(out).max()) * 0.89, SR)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af",
  "highpass=f=90,equalizer=f=3200:t=q:w=1.2:g=3,equalizer=f=220:t=q:w=1:g=-2,acompressor=threshold=-20dB:ratio=3.5:attack=5:release=80:makeup=4,alimiter=limit=0.89",
  "-ar", str(SR), f"{FILM}/audio/vo.wav"], check=True)
print("-> audio/vo.wav")
