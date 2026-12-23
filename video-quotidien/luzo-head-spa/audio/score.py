# Musique et eau composées pour LUZO Head Spa (aucun son protégé). 75 bpm, 16 s, ré majeur.
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import dsp, soundfile as sf
D=16.0; BPM=75; d=sys.argv[2]; seed(84)
r=np.random.default_rng(84)
b=Bus(D,BPM); w=Bus(D,BPM); beat=60/BPM
CH=[['D3','A3','C#4','F#4'],['B2','F#3','A3','D4'],['G2','D3','B3','F#4'],['A2','E3','B3','C#4'],['D3','A3','E4','F#4']]
BASS=['D2','B1','G1','A1','D2']
for i,c in enumerate(CH):
    b.add(pad_chord(c,beat*4+1.2,1100,attack=.9 if i else .25,release=1.3),i*4,.30)
    n=int(SR*(beat*4)); t=np.arange(n)/SR; f=hz(BASS[i]); b.add(np.sin(2*np.pi*f*t)*np.minimum(1,t/.08)*np.exp(-t/2.2),i*4,.20)
def bol_(f,L=2.6):   # note douce, entre kalimba et bol
    t=np.arange(int(SR*L))/SR
    return (np.sin(2*np.pi*f*t)*np.exp(-t/.8)+.35*np.sin(2*np.pi*2.01*f*t)*np.exp(-t/.35)+.12*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.05))*np.minimum(1,t/.004)
MEL=[(0,'A4'),(1,'F#4'),(2,'E5'),(3,'D5'),(4,'D5'),(5,'F#4'),(6,'A4'),(7,'B4'),(8,'D5'),(9,'F#5'),(10,'E5'),(11,'C#5'),(11.5,'E5'),(12.5,'A5'),(14,'B4'),(15,'D5'),(15.5,'F#5'),(16,'A5'),(17.5,'D6')]
for i,(u,nn) in enumerate(MEL): b.add(bol_(hz(nn)),u,.20,pan=.35*(-1)**i)
x=reverb(b.x[:,:b.n],wet=.38); x=x[:,:b.n]
t=np.arange(b.n)/SR; fade=np.clip((D-t)/1.3,0,1); x=x*fade
# eau : souffle filtré + gouttes (petites notes qui montent)
nz=np.stack([filt(r.standard_normal(b.n),'band',[500,5200]) if 0 else filt(filt(r.standard_normal(b.n),'hp',450),'lp',4200) for _ in (0,1)])
env=np.interp(t,[0,.05,2.9,4.2,10.8,11.8,D],[.0,1,1,.30,.30,.16,.0])
w.x[:,:b.n]+=nz*env*.05
for _ in range(520):
    at=r.uniform(0,D-.4); g=np.interp(at,t[::4800],env[::4800]); 
    if r.random()>g+.12: continue
    f=r.uniform(500,2600); L=r.uniform(.03,.11); tt=np.arange(int(SR*L))/SR
    w.add(np.sin(2*np.pi*(f*tt+f*1.8*tt*tt))*np.exp(-tt/(L/4)),0,r.uniform(.02,.10),pan=r.uniform(-.8,.8),at=at)
def goutte(f): tt=np.arange(int(SR*.5))/SR; return np.sin(2*np.pi*f*(tt+.9*tt*tt))*np.exp(-tt/.055)
for i,u in enumerate([4.6,5.6,6.6,7.6,8.6,9.6]): w.add(goutte(620*2**([0,2,4,7,9,12][i]/12)),u,.24,pan=(-1)**i*.25)
for u,f in ((3.55,300),(11.0,520),(15.3,700),(17.0,930)): w.add(goutte(f),u,.26)
s=reverb(w.x[:,:b.n],wet=.25)[:,:b.n]*np.clip((D-t)/1.0,0,1)
pk=max(abs(x).max(),1e-9); sf.write(d+'/music.wav',(x/pk*.7).T,SR); sf.write(d+'/sfx.wav',(s/abs(s).max()*.6).T,SR)
json.dump({"bpm":BPM,"period":beat,"offset":0.0,"beats":[round(i*beat,5) for i in range(21)]},open(d+'/../beats.json','w'))
