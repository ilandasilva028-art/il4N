# Voix off gratuite Kyutai TTS 1.6B (français natif, CC-BY 4.0). Une prise = le texte entier, d’un seul trait.
# usage : kyutai-env/bin/python docs/voix_kyutai.py texte.txt SORTIE voix1,voix2,… [graine] [temp .7] [cfg 2]   (même voix répétée 6 fois = 6 prises)
import sys,time,torch,numpy as np,soundfile as sf
from moshi.models.loaders import CheckpointInfo
from moshi.models.tts import DEFAULT_DSM_TTS_REPO,TTSModel
V=sys.argv[3].split(','); torch.manual_seed(int(sys.argv[4]) if len(sys.argv)>4 else 1); torch.set_num_threads(4)
t=time.time(); m=TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO),n_q=32,temp=float(sys.argv[5]) if len(sys.argv)>5 else .6,device='cpu',dtype=torch.float32); print('charge',round(time.time()-t),flush=True)
for ft in sys.argv[1].split(','):
    txt=open(ft).read().strip(); nom=ft[:-4]
    e=m.prepare_script([txt],padding_between=1); C=[m.make_condition_attributes([m.get_voice_path(v)],cfg_coef=float(sys.argv[6]) if len(sys.argv)>6 else 2.0) for v in V]; n=[0]
    def f(x): n[0]+=1; n[0]%25==0 and print(n[0]/12.5,'s',round(time.time()-t),flush=True)
    with torch.no_grad(): r=m.generate([e]*len(V),C,on_frame=f)
    fr=r.frames[m.delay_steps:]
    with m.mimi.streaming(len(V)),torch.no_grad(): x=np.concatenate([m.mimi.decode(a[:,1:,:].clamp(min=0)).numpy() for a in fr],-1)
    for i,v in enumerate(V):
        end=r.end_steps[i]; z=x[i,0]; z=z[:int(((end or len(r.frames))+m.final_padding+6 if end else len(fr))*1920)]; sf.write(f'{sys.argv[2]}_{nom}_{i}.wav',np.clip(z,-1,1),m.mimi.sample_rate); print(i,v,round(len(z)/24000,2))
print('FINI',round(time.time()-t))
