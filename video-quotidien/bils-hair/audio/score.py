# Musique et bruitages composés pour Bil's Hair (aucun son protégé). 120 bpm, 14 s.
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import soundfile as sf
D=14.0; BPM=120; d=sys.argv[2]; seed(36); r=np.random.default_rng(36)
b=Bus(D,BPM); w=Bus(D,BPM)
CH=[['E3','G3','B3','D4'],['C3','E3','G3','B3'],['A2','E3','G3','C4'],['B2','F#3','A3','D4']]; BS=['E1','C2','A1','B1']
for bar in range(7):
    c=CH[bar%4]; u=bar*4; last=bar==6
    b.add(keys(c,1.5 if not last else 3),u,.34); 
    if not last: b.add(keys(c,.35),u+2.5,.22)
    for k,du in ((0,.55),(1.5,.3),(2.5,.45)) if not last else ((0,1.6),): b.add(bass_note(BS[bar%4].replace('1','2') if BS[bar%4]=='E1' else BS[bar%4],du),u+k,.55)
    if last: b.add(kick(),u,.9); continue
    if bar>=1 or True:
        for k in (0,1.75,2.5) if bar else (2,2.75): b.add(kick(),u+k,.85)
        for k in (1,3) if bar else (3,): b.add(clap(),u+k,.42)
        for k in np.arange(0 if bar else 2,4,.5): b.add(hat(),u+k+(.04 if k%1 else 0),.20 if k%1 else .13,pan=.25)
x=b.x[:,:b.n]; x=x+.18*reverb(x,wet=1.0)[:,:b.n]; t=np.arange(b.n)/SR; x*=np.clip((D-t)/1.1,0,1)
def nz(L,f,e): n=int(SR*L); y=filt(filt(r.standard_normal(n),'hp',f[0]),'lp',f[1]); q=np.arange(n)/n; return y*e(q)
def tube(L): n=int(SR*L); q=np.arange(n)/SR; return (np.sign(np.sin(2*np.pi*100*q))*.2+.3*np.sin(2*np.pi*200*q))*np.exp(-q/ (L/3))
for u in (.6,.95,1.5): w.add(filt(tube(.12),'hp',180),u,.45); w.add(nz(.03,(1500,8000),lambda q:np.exp(-q*5)),u,.5)
def tondeuse(L): n=int(SR*L); q=np.arange(n)/SR; return filt((saw(120,n)+.5*saw(240.7,n))*np.clip(q/.05,0,1)*np.clip((L-q)/.08,0,1),'lp',2600)
def ciseau(): return np.concatenate([nz(.05,(3000,12000),lambda q:np.sin(np.pi*q)**.5),np.zeros(int(SR*.02)),nz(.03,(2500,14000),lambda q:np.exp(-q*4))*1.8])
w.add(ciseau(),5.05,.5,-.3); w.add(ciseau(),5.55,.5,.2); w.add(tondeuse(.62),6.6,.16); w.add(nz(.5,(1800,9000),lambda q:np.sin(np.pi*q)**1.5),8.1,.28,.2)
w.add(nz(.75,(250,2400),lambda q:np.sin(np.pi*q)**1.2),8.95,.45)                         # la mousse monte
for i in range(3): w.add(nz(.42,(1400,7500),lambda q:np.sin(np.pi*q)**.7)*(1+.4*np.sign(np.sin(np.arange(int(SR*.42))*2*np.pi*70/SR))),17+i*.8,.5,(-.5,0,.5)[i])  # trois coups de rasoir
s=w.x[:,:b.n]; s=s+.12*reverb(s,wet=1.0)[:,:b.n]
sf.write(d+'/music.wav',(x/abs(x).max()*.8).T,SR); sf.write(d+'/sfx.wav',(s/abs(s).max()*.7).T,SR)
json.dump({"bpm":BPM,"period":.5,"offset":0.0,"beats":[i*.5 for i in range(29)]},open(d+'/../beats.json','w'))
