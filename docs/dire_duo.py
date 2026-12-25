# duo.py texte sortie A+B,A+B,… graine : dialogue, une ligne = une réplique (A commence), une seule prise à deux voix
import sys,time,torch,numpy as np,soundfile as sf
from moshi.models.loaders import CheckpointInfo
from moshi.models.tts import DEFAULT_DSM_TTS_REPO,TTSModel
torch.manual_seed(int(sys.argv[4])); torch.set_num_threads(4); t=time.time()
m=TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO),n_q=32,temp=.7,device='cpu',dtype=torch.float32); print('charge',round(time.time()-t),flush=True)
L=[l.strip() for l in open(sys.argv[1]) if l.strip()]; e=m.prepare_script(L,padding_between=1); PA=[p.split('+') for p in sys.argv[3].split(',')]
C=[m.make_condition_attributes([m.get_voice_path(v) for v in p],cfg_coef=2.0) for p in PA]; n=[0]
def f(x): n[0]+=1; n[0]%50==0 and print(n[0]/12.5,'s',round(time.time()-t),flush=True)
with torch.no_grad(): r=m.generate([e]*len(C),C,on_frame=f)
fr=r.frames[m.delay_steps:]
with m.mimi.streaming(len(C)),torch.no_grad(): x=np.concatenate([m.mimi.decode(a[:,1:,:].clamp(min=0)).numpy() for a in fr],-1)
for i,p in enumerate(PA):
    end=r.end_steps[i]; z=x[i,0]; z=z[:int((end+m.final_padding+6)*1920)] if end else z; sf.write(f'{sys.argv[2]}_{i}.wav',np.clip(z,-1,1),24000); print(i,p,round(len(z)/24000,2))
print('FINI',round(time.time()-t))
