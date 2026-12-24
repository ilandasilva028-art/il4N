"""3 prises de la narration, d'une traite. /home/user/tts-env/bin/python voix-prises.py <dossier-video> [graines…] → <dossier-video>/.prises/*.wav"""
import os;os.environ["OMP_NUM_THREADS"]="2"
import sys,json,torch,torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
d=sys.argv[1];R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));T=' '.join(p['texte'] for p in json.load(open(f'{d}/narration.json')));os.makedirs(f'{d}/.prises',exist_ok=True)
torch.set_num_threads(2)  # au-delà, 2 vidéos en parallèle se bloquent (20× plus lent)
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
for s in map(int,sys.argv[2:] or [11,22,33]):
    torch.manual_seed(s);w=m.generate(T,language_id='fr',audio_prompt_path=f'{R}/voix/ref22.wav',exaggeration=.5,cfg_weight=.5,temperature=.75);ta.save(f'{d}/.prises/{s}.wav',w,m.sr);print(s,round(w.shape[-1]/m.sr,1),'s',flush=True)
