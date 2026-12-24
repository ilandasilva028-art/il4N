# lisibilité : la même phrase, propre puis avec du bruit de fond, écoutée 2 fois par Whisper
import sys,glob,numpy as np,librosa,parselmouth
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
for f in sorted(glob.glob(sys.argv[1])):
    x,_=librosa.load(f,sr=16000); x=x*.1/np.sqrt((x**2).mean()); r=[]
    p=parselmouth.Sound(x.astype(float),16000).to_pitch(.01,70,400).selected_array['frequency']; p=p[p>0]; d=12*np.log2(p/np.median(p))
    for b in (0,.01,.03):
        y=np.pad(x+b*np.random.default_rng(1).standard_normal(len(x)).astype(np.float32),8000).astype(np.float32); s,_=m.transcribe(y,language='fr',beam_size=5); s=list(s); r.append(''.join(q.text for q in s).strip()+' (%.2f)'%(np.mean([q.avg_logprob for q in s]) if s else -9))
    print(f.split('/')[-1],'%.1f dt'%d.std(),'%d Hz'%np.median(p),r,flush=True)
