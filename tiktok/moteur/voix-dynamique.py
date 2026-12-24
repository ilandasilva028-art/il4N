"""Voix dynamique et pilotable (VoxCPM2, Apache-2.0, 0 €) : même voix clonée, ton au choix.
OMP_NUM_THREADS=4 /home/user/vox-env/bin/python moteur/voix-dynamique.py <dossier-video> dyn|calme|nat|"(ton en anglais)" [graines…] → <dossier-video>/.prises/vox-*.wav
À lancer seul (≈ 8 Go de mémoire, ≈ 100 s par prise). Installation : python3 -m venv /home/user/vox-env ; pip install torch==2.6.0 torchaudio==2.6.0 torchcodec==0.2.1 --index-url https://download.pytorch.org/whl/cpu ; pip install voxcpm"""
import os,sys,json,torch,soundfile as sf
torch.set_num_threads(4)
from voxcpm import VoxCPM
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../voix/ref22.wav'));d,st=sys.argv[1:3]
ton={'dyn':'(dynamic, punchy, intense storyteller)','calme':'(calm, intimate storytelling, slow, emotional)','nat':''}.get(st,st)
T=' '.join(p['texte'] for p in json.load(open(f'{d}/narration.json')));os.makedirs(f'{d}/.prises',exist_ok=True)
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu');sr=m.tts_model.sample_rate
for s in map(int,sys.argv[3:] or [1,2,3]):
    torch.manual_seed(s);w=m.generate(text=ton+T,reference_wav_path=R,cfg_value=2.0,inference_timesteps=10)
    f=f"{d}/.prises/vox-{st if st in('dyn','calme','nat') else 'perso'}-{s}.wav";sf.write(f,w,sr);print(f,round(len(w)/sr,1),'s',flush=True)
