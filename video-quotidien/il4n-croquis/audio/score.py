# Musique et bruitages composés pour il4n Studio (aucun son protégé). 120 bpm, 17 s.
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import soundfile as sf
D=17.0; d=sys.argv[2]; seed(84); r=np.random.default_rng(84); b=Bus(D,120); w=Bus(D,120)
CH=[['G3','B3','D4'],['E3','G3','B3'],['C3','E3','G3'],['D3','F#3','A3']]; BS=['G2','E2','C2','D2']
ME=['D5','B4','G4','B4','D5','E5','D5',None]; MB=['E5','D5','B4','G4','A4','B4',None,'D5']
def pz(n,v,u,p=0): b.add(ks_pluck(hz(n),.45,.75,.05),u,v,p)
for bar in range(8):
    u=bar*4+1 if bar>=1 else 0        # la révélation tombe sur le temps 13, les plans sur 17
    if u>=29: break
    c=CH[bar%4]; plein=u>=13; doux=5<=u<13
    if bar==0:
        for k in (0,2,4): pz('G3',.35,k); pz('D4',.22,k+.5,.2)
        continue
    for k in range(8):
        n=(ME if bar%2 else MB)[k]
        if n and (plein or k%2==0): pz(n,.30 if plein else .2,u+k*.5,(-.25,.25)[k%2])
    for k in (.5,1.5,2.5,3.5): b.add(pluck(c,.18,3000 if plein else 1500),u+k,.32 if plein else .16)
    for k,du in ((0,.5),(1.5,.3),(2,.5),(3.5,.25)) if plein else ((0,.6),(2,.6)): b.add(bass_note(BS[bar%4],du),u+k,.55 if plein else .32)
    if plein:
        for k in (0,2,2.75): b.add(kick(),u+k,.85)
        for k in (1,3): b.add(clap(),u+k,.42)
        for k in np.arange(0,4,.5): b.add(hat(),u+k,.18 if k%1 else .11,pan=.25)
    else:
        for k in (1,3): b.add(clap(True),u+k,.13)
for n in ('G2',): b.add(bass_note(n,1.6),29,.55)
b.add(kick(),29,.8)
for i,n in enumerate(['G4','B4','D5','G5']): pz(n,.36,29+i*.25,(-.3,-.1,.1,.3)[i])
b.add(keys(['G3','B3','D4','A4'],2.6),29,.34)
for i,n in enumerate(['D5','G5']): pz(n,.3,31.9+i*.5)
x=b.x[:,:b.n]; x=x+.16*reverb(x,wet=1.0)[:,:b.n]; t=np.arange(b.n)/SR; x*=np.clip((D-t)/1.0,0,1)
def trait(L): # crayon sur papier : bruit filtré, grain et va-et-vient
    n=int(SR*L); q=np.arange(n)/SR; y=filt(filt(r.standard_normal(n),'hp',1900),'lp',6800); m=np.abs(np.sin(2*np.pi*2.7*q+.6*np.sin(5*q)))**.5; return y*(.25+.75*m)*np.clip(q/.03,0,1)*np.clip((L-q)/.05,0,1)
for a,z,p in ((5.6,7.8,-.1),(8.0,9.6,-.3),(9.7,10.5,.4),(10.6,12.25,-.3),(23.2,24.25,-.2),(24.3,25.1,.2),(28.4,29.7,0)): w.add(trait((z-a)/2),a,.17,p)
def cloche(f,L=1.5): n=int(SR*L); q=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*e) for k,a,e in ((1,1,3),(2.76,.5,5),(5.4,.28,9)))
w.add(whoosh(.75,400,5200),12.0,.4); w.add(cloche(1568),13.0,.20,.3); w.add(cloche(2093),13.3,.15,.35)      # clochette de porte
for u in (17,20): w.add(whoosh(.3,900,4000),u-.3,.25)
for u in (17.5,20.5,26.2,29.9): w.add(cloche(2637,.5),u,.09)
w.add(whoosh(.5,500,4000),24.9,.25)
s=w.x[:,:b.n]; s=s+.12*reverb(s,wet=1.0)[:,:b.n]
sf.write(d+'/music.wav',(x/abs(x).max()*.8).T,SR); sf.write(d+'/sfx.wav',(s/abs(s).max()*.7).T,SR)
json.dump({"bpm":120,"period":.5,"offset":0.0,"beats":[i*.5 for i in range(35)]},open(d+'/../beats.json','w'))
