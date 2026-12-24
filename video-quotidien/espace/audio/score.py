# Musique « orbite » composée pour ce film (aucun son protégé) : nappe, arpège en delay, basse ; tout s'ouvre à l'impact. usage : score.py DSP
import sys, re, json, os, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V=json.loads(re.search(r'V = (.*);',open(R+'/voix.js').read()).group(1)); D=json.load(open(R+'/film.json'))['duration']
T1,T2,T3,T4,T5=[v[0] for v in V[1:]]; D1=V[1][1]-T1; D4=V[4][1]-T4; K=json.loads(re.search(r'K = (.*);',open(R+'/voix.js').read()).group(1)); X1=K[0]; X2=K[1]-.12; IMP=T3+1.; F4=[T4-.05,K[2]-.05,K[3]-.05]; FIN=T5-.12
BPM=124; P=60/BPM; OF=IMP%P; seed(5); r=np.random.default_rng(5); b=Bus(D,60); w=Bus(D,60); tt=lambda s:np.arange(int(SR*s))/SR
def saw(f,s,det=.006): q=tt(s); return sum(2*((f*(1+k*det)*q+k*.31)%1)-1 for k in(-1,0,1))/3
def nappe(ns,s,fc): q=tt(s); x=sum(saw(hz(n),s) for n in ns)/len(ns); return filt(x,'lp',fc)*np.clip(q/.35,0,1)*np.clip((s-q)/.5,0,1)
def arp(f,fc): q=tt(.32); return filt(saw(f,.32,.003),'lp',fc)*np.exp(-q*13)
def sub(f,s): q=tt(s); return np.tanh(1.6*np.sin(2*np.pi*f*q))*np.clip(q/.01,0,1)*np.clip((s-q)/.08,0,1)
CH=[('A1',['A3','C4','E4','B4']),('F1',['A3','C4','F4','G4']),('C2',['G3','C4','E4','B4']),('G1',['G3','B3','D4','A4'])]
n0=-int(np.ceil(IMP/(4*P)))
for m in range(n0,20):
    t0=IMP+m*4*P; ba,ns=CH[m%4]
    if t0>D-1.3: break
    s=min(4*P+.4,D-max(t0,0)-.2); a=max(t0,0); plein=m>=0
    if a+.6<D: b.add(nappe(ns,max(.8,s-(a-t0)),2600 if plein else 900),a,.34 if plein else .30)
    for k in range(16):
        x=t0+k*P/4
        if x<0 or x>D-1.1: continue
        f=hz(ns[(k*3)%4])*(2 if k%8>3 else 1); casse=(T2<x<T3)
        for e in range(3):
            if x+e*P*.75<D-.5: b.add(arp(f*(1+(r.random()-.5)*.03 if casse else 1),900+1500*plein+500*np.sin(x)),x+e*P*.75,(.20 if plein else .13)*.5**e,(-.6,.5,-.3)[e])
        if plein:
            if k%4==0: b.add(kick(),x,.62)
            if k%4==2: b.add(sub(hz(ba)*2,P*.45),x,.32); b.add(hat(),x,.14,.2)
            if k in(4,12): b.add(clap(True),x,.17)
            if k%2: b.add(hat(),x,.05,-.3)
        elif k%8==0: b.add(sub(hz(ba),P*1.4),x,.32)
g=D-1.55; b.add(nappe(['A3','C4','E4','B4'],1.5,3200),g,.5); b.add(sub(55,1.2),g,.4)
def cl(f,L=1.2): q=tt(L); return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*e) for k,a,e in((1,1,4),(2.76,.35,8),(5.4,.12,14)))
def pop(t,f=520,v=.2): q=tt(.13); w.add(np.sin(2*np.pi*(f*q+f*2*q*q))*np.exp(-q*34),t,v)
w.add(whoosh(.8,2400,300),0.02,.16)
for t in(T1,X1,X2): w.add(whoosh(.5,300,3400),t-.30,.28); pop(t+.2,380,.22)
for k in range(5): w.add(filt(r.standard_normal(int(SR*.03)),'bp',(1200,2600)),X2+.25+k*.06,.10)
w.add(whoosh(.6,2600,300),T2-.3,.26)
for k in range(6): q=tt(.16); w.add(np.sin(2*np.pi*(130+30*k)*q)*np.exp(-q*28),T2+.25+.19*k+.05*r.random(),.20,(-.6,.6)[k%2])
w.add(whoosh(1.05,220,5200),T3-.05,.34); q=tt(1.4); w.add(np.sin(2*np.pi*(95*q-28*q*q))*np.exp(-q*3.2),IMP,.75); w.add(filt(r.standard_normal(int(SR*.9)),'lp',2400)*np.exp(-tt(.9)*6),IMP,.22)
for i,f in enumerate((880,1319,1760,1976,2637)): w.add(cl(f,1.6),IMP+.08+i*.07,.13,(-.5,.5)[i%2])
for i,t in enumerate(F4): w.add(whoosh(.4,500,3600),t-.18,.24); w.add(cl((988,1319,1760)[i]),t+.28,.20); pop(t+.26,460+90*i,.22)
w.add(whoosh(.8,3600,300),FIN-.1,.28); q=tt(.9); w.add(np.sin(2*np.pi*(80*q-20*q*q))*np.exp(-q*5),FIN+.32,.5); w.add(cl(1760),FIN+.62,.16); pop(FIN+.66,600,.2)
x=b.x[:,:b.n]; x=x+.28*reverb(x,wet=1.0)[:,:b.n]; t=np.arange(b.n)/SR; x*=np.clip((D-t)/.45,0,1); s=w.x[:,:b.n]; s=s+.2*reverb(s,wet=1.0)[:,:b.n]
sf.write(R+'/audio/music.wav',(x/abs(x).max()*.8).T,SR); sf.write(R+'/audio/sfx.wav',(s/abs(s).max()*.7).T,SR)
