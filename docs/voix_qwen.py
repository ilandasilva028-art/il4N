# Voix provisoire (clone Qwen, seulement pour les vidéos d'Ilan). usage : TEMP=1.15 TAKES=4 voix_qwen.py MODELE sortie "phrase 1" "phrase 2"…
# Une prise de chaque phrase d'abord, puis la suivante ; une prise déjà faite est gardée.
import sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
name=sys.argv[1]; out=sys.argv[2]; lines=sys.argv[3:]
m=Qwen3TTSModel.from_pretrained(name, device_map="cpu", dtype=torch.float32)
import os
ref=os.environ.get("REF","/home/user/il4N/voix/qwen/ref_clip.wav")
rt=os.environ.get("REFTXT") or "Bonjour, c'est Ilan, je suis graphiste et web designer. Je vais créer des sites web, voilà, je suis à Sarrians dans le Vaucluse."
p=m.create_voice_clone_prompt(ref_audio=ref, ref_text=rt)
for k in range(int(os.environ.get("TAKES","1"))):
  for i,t in enumerate(lines):
    f=f"{out}_{i+1}_{k}.wav"
    if os.path.exists(f): continue
    t0=time.time(); w,sr=m.generate_voice_clone(text=t, language="French", voice_clone_prompt=p, temperature=float(os.environ.get("TEMP","0.9")))
    sf.write(f, w[0], sr); print(i+1,k, round(time.time()-t0,1),"s", round(len(w[0])/sr,2), flush=True)
