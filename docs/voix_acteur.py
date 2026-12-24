# Jeu d'acteur : une voix inventée joue le texte avec énergie ; docs/voix_timbre.py lui donne ensuite le timbre d'Ilan.
# usage : TAKES=3 /home/user/qwen-env/bin/python docs/voix_acteur.py sortie "texte entier" (écrit sortie_0.wav, sortie_1.wav…)
import sys, os, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
out, texte = sys.argv[1:3]
JEU = os.environ.get("JEU") or ("Jeune homme français de 20 ans, voix claire et naturelle, accent français de France. Il parle à un ami commerçant, "
  "très enthousiaste, énergique et souriant, débit rapide, intonation très variée qui monte et descend, mots importants appuyés, complice, jamais monotone.")
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
for k in range(int(os.environ.get("TAKES", "3"))):
    f = f"{out}_{k}.wav"
    if os.path.exists(f): continue
    t0 = time.time(); w, sr = m.generate_voice_design(text=texte, language="French", instruct=JEU, temperature=float(os.environ.get("CHALEUR", "1.0")), max_new_tokens=int(float(os.environ.get("MAXI", "22")) * 12.5))  # 12,5 jetons par seconde : une prise qui s'emballe s'arrête à MAXI secondes
    sf.write(f, w[0], sr); print(k, round(time.time() - t0), "s de calcul", round(len(w[0]) / sr, 2), "s", flush=True)
