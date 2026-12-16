# Voix off automatique SANS faute : génère chaque phrase, la fait réécouter par Whisper,
# recommence tant que ce n'est pas exact, puis garde la prise juste la plus vivante.
# Usage : /home/user/tts-env/bin/python docs/voix_auto.py phrases.txt dossier_sortie [ref.wav]
#   phrases.txt : une phrase par ligne, chiffres ÉCRITS EN LETTRES (« Trente-neuf euros »).
# Sortie : dossier_sortie/p<i>_<réglage><graine>.wav (+ .words.json) et best.txt (une prise par phrase, dans l'ordre),
#          à passer ensuite à audio/vo_sync_dyn.py du film.
import sys, os, re, json, unicodedata, numpy as np, torch, torchaudio as ta, librosa
from faster_whisper import WhisperModel
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

PH = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
OUT = sys.argv[2]; REF = sys.argv[3] if len(sys.argv) > 3 else "/home/user/il4N/voix/ref_v2.wav"
os.makedirs(OUT, exist_ok=True)
# du plus énergique au plus sûr ; les phrases courtes dérapent plus à haute énergie
SETTINGS = [("d", 0.9, 0.30, 0.65), ("a", 0.85, 0.30, 0.8), ("c", 0.75, 0.40, 0.8)]
SEEDS = (1, 2, 3)
WANT = 2          # nombre de prises justes avant de s'arrêter (pour pouvoir choisir la plus vivante)

# nombres écrits en lettres dans le texte -> chiffres (Whisper écrit « 129 »), du plus long au plus court
NUM = {"seize": "16", "260 et un": "261", "260 et 1": "261", "deux cent soixante et un": "261", "deux cent quatre-vingt-dix": "290", "cent vingt-neuf": "129", "quatre-vingt-dix-sept": "97",
       "cinquante-neuf": "59", "quarante-neuf": "49", "quarante-cinq": "45", "trente-neuf": "39", "trente-cinq": "35",
       "vingt-cinq": "25", "vingt": "20", "quinze": "15", "dix": "10"}
def norm(s):
    s = s.lower().replace("-", " ")
    for k, v in NUM.items(): s = s.replace(k.replace("-", " "), v)
    s = s.replace("€", " euros")
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    out = []
    for w in s.split():
        w = {"fin": "faim", "prets": "pret"}.get(w, w)
        if len(w) > 4 and re.search(r"(ez|er|ee|es)$", w): w = w[:-2] + "e"   # homophones validez/valider
        out.append(w)
    return out

def liveliness(path):
    y, sr = librosa.load(path, sr=16000); f0, _, pr = librosa.pyin(y, fmin=75, fmax=260, sr=sr)
    f = f0[(pr > 0.3) & ~np.isnan(f0)]
    if len(f) < 10: return 0.0
    st = 12 * np.log2(f / np.median(f)); st = st[np.abs(st) < 9]
    return float(np.percentile(st, 90) - np.percentile(st, 10))

tts = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
asr = WhisperModel("small", device="cpu", compute_type="int8")
best = []
for i, text in enumerate(PH):
    ok = []; tries = 0
    for tag, ex, cf, te in SETTINGS:
        for sd in SEEDS:
            torch.manual_seed(sd); tries += 1
            wav = tts.generate(text, language_id="fr", audio_prompt_path=REF, exaggeration=ex, cfg_weight=cf, temperature=te)
            p = f"{OUT}/p{i}_{tag}{sd}.wav"; ta.save(p, wav, tts.sr)
            segs, _ = asr.transcribe(p, language="fr", word_timestamps=True, beam_size=5)
            words = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]
            json.dump(words, open(p + ".words.json", "w"), ensure_ascii=False)
            heard = " ".join(w for w, _, _ in words)
            exact = norm(heard) == norm(text)
            # garde-fou : pas de traîne (souffle, mot inventé) après le dernier mot
            tail = (len(wav[0]) / tts.sr - words[-1][2]) if words else 9
            if exact and tail < 1.2:
                rate = len(words) / max(0.3, words[-1][2] - words[0][1])   # mots/s : une prise traînante n'est pas dynamique
                ok.append((liveliness(p) + 2.0 * rate, p)); print(f"  ✅ {i} {tag}{sd} : {heard}", flush=True)
            else:
                print(f"  ✗ {i} {tag}{sd} : {heard}", flush=True)
            if len(ok) >= WANT: break
        if len(ok) >= WANT: break
    if not ok:
        print(f"❌ phrase {i} jamais juste après {tries} essais : « {text} » → la reformuler (plus longue, sans abréviation)", flush=True)
        best.append("ECHEC"); continue
    ok.sort(reverse=True); best.append(ok[0][1])
    print(f"→ phrase {i} : {os.path.basename(ok[0][1])} (score vivacité + débit {ok[0][0]:.1f}, {tries} essais)", flush=True)
open(f"{OUT}/best.txt", "w").write(" ".join(best))
print("BEST", " ".join(best))
sys.exit(1 if "ECHEC" in best else 0)
