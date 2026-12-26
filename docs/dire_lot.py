# dire_lot.py LISTE sortie [graine] [temp] [cfg] : plusieurs textes différents dits en même temps par la même voix.
# LISTE : une ligne par prise, « nom|texte ». Voix : cml-tts/fr/928_486 (LibriVox, CC-BY 4.0), la plus mélodieuse des essais du 26/12.
import sys,time,torch,numpy as np,soundfile as sf
from moshi.models.loaders import CheckpointInfo
from moshi.models.tts import DEFAULT_DSM_TTS_REPO,TTSModel
VOIX='cml-tts/fr/928_486_000075-0001_enhanced.wav'; a=sys.argv; torch.set_num_threads(4); LOT=7
L=[l.strip().split('|') for l in open(a[1]) if l.strip()]; L.sort(key=lambda q:len(q[1])); t=time.time()
m=TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO),n_q=32,temp=float(a[4]) if len(a)>4 else .75,device='cpu',dtype=torch.float32); vp=m.get_voice_path(VOIX); vus={}
for b in range(0,len(L),LOT):
    G=L[b:b+LOT]; torch.manual_seed((int(a[3]) if len(a)>3 else 1)+b); E=[m.prepare_script([x],padding_between=1) for _,x in G]; C=[m.make_condition_attributes([vp],cfg_coef=float(a[5]) if len(a)>5 else 2.5) for _ in G]
    with torch.no_grad(): r=m.generate(E,C)
    fr=r.frames[m.delay_steps:]
    with m.mimi.streaming(len(G)),torch.no_grad(): x=np.concatenate([m.mimi.decode(q[:,1:,:].clamp(min=0)).numpy() for q in fr],-1)
    for i,(n,_) in enumerate(G):
        e=r.end_steps[i]; z=x[i,0][:int((e+m.final_padding+6 if e else len(fr))*1920)]; k=vus[n]=vus.get(n,-1)+1; sf.write(f'{a[2]}_{n}_{k}.wav',np.clip(z,-1,1),m.mimi.sample_rate); print(n,k,round(len(z)/24000,1),round(time.time()-t),flush=True)
print('FINI')
