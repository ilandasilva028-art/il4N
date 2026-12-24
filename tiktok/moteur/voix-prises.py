"""3 prises de la narration, d'une traite. /home/user/tts-env/bin/python voix-prises.py <dossier-video> [graines…] [phrases=2-3 pour ne refaire que ces phrases] → <dossier-video>/.prises/*.wav"""
import os;os.environ["OMP_NUM_THREADS"]="2"
import sys,json,torch,torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
d=sys.argv[1];R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));ph=[a[8:].split('-') for a in sys.argv if a.startswith('phrases=')];N=json.load(open(f'{d}/narration.json'));N=N[int(ph[0][0])-1:int(ph[0][-1])] if ph else N;T=' '.join(p['texte'] for p in N);tag='p'+'-'.join(ph[0])+'-' if ph else '';os.makedirs(f'{d}/.prises',exist_ok=True)
torch.set_num_threads(2)  # au-delà, 2 vidéos en parallèle se bloquent (20× plus lent)
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu',t3_model='v3')  # v3 : ni bégaiement ni bout de mot en trop (test du 24/12)
for s in map(int,[a for a in sys.argv[2:] if a.isdigit()] or [11,22,33]):
    torch.manual_seed(s);w=m.generate(T,language_id='fr',audio_prompt_path=f'{R}/tiktok/narrateurs/voix-femme-ref.wav',exaggeration=.5,cfg_weight=.5,temperature=.75);ta.save(f'{d}/.prises/cb-{tag}{s}.wav',w,m.sr);print(s,round(w.shape[-1]/m.sr,1),'s',flush=True)
