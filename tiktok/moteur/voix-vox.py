"""Voix officielle (narratrice inventée « Femme intime », choisie par Ilan le 24/12/2026) avec VoxCPM2 (Apache-2.0, 0 €).
OMP_NUM_THREADS=4 /home/user/vox-env/bin/python moteur/voix-vox.py <dossier-video>[,<dossier2>…] fidele|"(ton en anglais)" [graines…] [phrases=2-3] → <dossier-video>/.prises/vox-*.wav
fidele = continue l'extrait de référence (même voix, même jeu). À lancer seul (≈ 8 Go de mémoire).
Installation : python3 -m venv /home/user/vox-env ; pip install torch==2.6.0 torchaudio==2.6.0 torchcodec==0.2.1 --index-url https://download.pytorch.org/whl/cpu ; pip install voxcpm"""
import os,sys,json,time,torch,soundfile as sf
torch.set_num_threads(4)
from voxcpm import VoxCPM
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../narrateurs/voix-femme-ref.wav'));RT=open(R[:-3]+'txt').read().strip()
ds,st=sys.argv[1:3];ph=[a[8:].split('-') for a in sys.argv if a.startswith('phrases=')]
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu');sr=m.tts_model.sample_rate
for s in [int(a) for a in sys.argv[3:] if a.isdigit()] or [1,2]:
    for d in ds.split(','):
        N=json.load(open(f'{d}/narration.json'));N=N[int(ph[0][0])-1:int(ph[0][-1])] if ph else N;T=' '.join(p['texte'] for p in N);os.makedirs(f'{d}/.prises',exist_ok=True)
        t=time.time();torch.manual_seed(s);k=dict(prompt_wav_path=R,prompt_text=RT) if st=='fidele' else {}
        w=m.generate(text=('' if k else st)+T,reference_wav_path=R,cfg_value=2.0,inference_timesteps=int(os.environ.get("PAS","10")),**k)
        f=f"{d}/.prises/vox-{'fid' if k else 'ton'}{'-p'+'-'.join(ph[0]) if ph else ''}-{s}.wav";sf.write(f,w,sr);print(f,round(len(w)/sr,1),'s en',round(time.time()-t),flush=True)
