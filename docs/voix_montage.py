# Monte la voix d'un film : une prise par phrase, à la suite, et écrit voix.js (débuts et fins réels) pour que l'image suive la voix.
# usage : voix_montage.py DOSSIER_FILM DUREE p1.wav p2.wav …   (les .words.json Whisper sont à côté) ; variables : PAUSE=0.28  TEMPO=1.0
import sys, json, os, subprocess, numpy as np, soundfile as sf
F, D, P = sys.argv[1], float(sys.argv[2]), sys.argv[3:]; SR = 48000; PAUSE = float(os.environ.get('PAUSE', '.28')); TEMPO = float(os.environ.get('TEMPO', '1'))
CHAIN = "highpass=f=80,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.2:g=-2,deesser=i=0.3:m=0.5:f=0.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=4,equalizer=f=10000:t=h:w=2000:g=1.5,alimiter=limit=0.89"
out = np.zeros(int(D * SR), np.float32); V = []; t = 0.10
for i, p in enumerate(P):
    tmp = f'/tmp/vm_{i}.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', p, '-af', f'atempo={TEMPO}', '-ac', '1', '-ar', str(SR), tmp], check=True); x, _ = sf.read(tmp); x = x.astype(np.float32)
    # du premier au dernier son réel (énergie), pas seulement les mots de Whisper qui coupe parfois les fins
    n = int(.02 * SR); e = np.array([np.sqrt((x[k:k + n] ** 2).mean()) for k in range(0, len(x) - n, n)]); on = np.where(e > max(.012, e.max() * .06))[0]
    x = x[max(0, on[0] * n - int(.03 * SR)):min(len(x), (on[-1] + 1) * n + int(.09 * SR))]; f = int(.012 * SR); x[:f] *= np.linspace(0, 1, f); x[-f * 4:] *= np.linspace(1, 0, f * 4)
    x *= .11 / np.sqrt((x[np.abs(x) > .02] ** 2).mean()); s = int(t * SR); x = x[:len(out) - s]; out[s:s + len(x)] += x; V.append([round(t, 2), round(t + len(x) / SR - .06, 2)]); t += len(x) / SR + PAUSE + (float(os.environ.get('PAUSE_FIN', '0')) if i == len(P) - 2 else 0)
sf.write(F + '/audio/vo_raw.wav', np.clip(out, -.98, .98), SR); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', F + '/audio/vo_raw.wav', '-af', CHAIN, '-ar', str(SR), F + '/audio/vo.wav'], check=True)
open(F + '/voix.js', 'w').write('// écrit par docs/voix_montage.py : [début, fin] de chaque phrase, en secondes\nexport const V = ' + json.dumps(V) + ';\n'); print(V)
