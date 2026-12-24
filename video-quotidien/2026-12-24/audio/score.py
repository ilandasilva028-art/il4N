# Boîte à musique et grelots composés pour le 24/12 (aucun son protégé). usage : score.py DSP   (lit ../voix.js)
import sys, re, json, os, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V=json.loads(re.search(r'= (.*);',open(R+'/voix.js').read()).group(1)); D=json.load(open(R+'/film.json'))['duration']
B,Ph,S,O=V[1][0],V[2][0],V[3][0],V[4][0]; FIN=V[5][0]-.1; ENV=S+.85; IMP=O-.02
BPM=126; P=60/BPM; seed(24); r=np.random.default_rng(24); b=Bus(D,BPM); w=Bus(D,60)
def cloche(f,L=1.4,d=4): n=int(SR*L); q=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*e*d/4) for k,a,e in ((1,1,4),(3.0,.32,8),(5.42,.16,13)))
def grelot(v=1): n=int(SR*.16); q=np.arange(n)/SR; return v*sum(np.sin(2*np.pi*f*q+i) for i,f in enumerate((5120,6350,7480,8890)))/4*np.exp(-q*26)*(1+.6*np.sin(2*np.pi*46*q))
# valse légère : do / la m / fa / sol ; plus pleine quand les horaires s'affichent
CH=[('C3',['E4','G4','C5']),('A2',['E4','A4','C5']),('F2',['F4','A4','C5']),('G2',['F4','G4','B4'])]
ME=[['G5','E5','G5','C6'],['B5','A5',None,'E5'],['F5','A5','C6','A5'],['G5','D5',None,'G5']]
nb=int((D-1.2)/P/3)  # mesures pleines, puis accord final
for m in range(nb):
    u=m*3; t0=u*P; plein=t0>=O-.2; ba,ch=CH[m%4]
    b.add(bass_note(ba,.5),u,.5 if plein else .32)
    for k in (1,2): b.add(pluck(ch,.16,2600 if plein else 1500),u+k,.30 if plein else .20)
    for k in range(6 if plein else 3): b.add(grelot(),u+(k*.5 if plein else k),.20 if plein else .10,.3)
    if plein: b.add(kick(),u,.55); b.add(clap(True),u+2,.13)
    for k,n in enumerate(ME[m%4]):
        if n: b.add(cloche(hz(n)),u+(0,1,2,2.5)[k],.24 if plein else .19,(-.25,.1,.25,0)[k])
g=nb*3+(1.5 if (D-nb*3*P)>1.75 else 0); b.add(bass_note('C3',1.2),g,.55); b.add(keys(['C4','E4','G4','C5'],1.2),g,.34); b.add(kick(),g,.5); [b.add(cloche(hz(n)),g+i*.25,.26) for i,n in enumerate(('C5','G5','C6'))]
def pop(t,f=560,v=.2): n=int(SR*.12); q=np.arange(n)/SR; w.add(np.sin(2*np.pi*(f*q+f*2*q*q))*np.exp(-q*36),t,v)
def bois(t,v=.5): n=int(SR*.14); q=np.arange(n)/SR; w.add(np.sin(2*np.pi*(190-300*q)*q)*np.exp(-q*30)+.5*filt(r.standard_normal(n),'lp',1800)*np.exp(-q*55),t,v)
def porte(t,v=.3): bois(t,v*.6); n=int(SR*.22); q=np.arange(n)/SR; w.add(filt(np.sign(np.sin(2*np.pi*(150+260*q)*q)),'lp',900)*np.sin(np.pi*q/.22)**2,t,v*.10); pop(t+.12,480+r.random()*200,v*.5)
for t in (.35,.95,1.5,B+.05,B+.55,B+1.0): porte(t)
for k in range(6): bois(Ph-.25+.08*k+.18,.42)
w.add(whoosh(.5,400,2600),Ph+.02,.28)
for k in range(4): pop(Ph+.42+.12*k,520+70*k,.14)
pop(S+.05,440,.3); pop(S+.13,660,.22); w.add(whoosh(max(.4,IMP-ENV),600,4200),ENV-.05,.30)
bois(IMP,.5); [w.add(cloche(f,1.6,3),IMP+i*.05,.16,(-.4,.4)[i%2]) for i,f in enumerate((1047,1319,1568,2093,2637))]
for i in range(6): porte(O+.12+.2*i,.34); w.add(cloche((784,880,988,1047,1175,1319)[i],.8),O+.22+.2*i,.13)
w.add(whoosh(.5,2600,400),FIN-.05,.3); bois(FIN+.28,.7); w.add(cloche(2093,1.2),FIN+.62,.14)
x=b.x[:,:b.n]; x=x+.2*reverb(x,wet=1.0)[:,:b.n]; t=np.arange(b.n)/SR; x*=np.clip((D-t)/.5,0,1); s=w.x[:,:b.n]; s=s+.14*reverb(s,wet=1.0)[:,:b.n]
sf.write(R+'/audio/music.wav',(x/abs(x).max()*.8).T,SR); sf.write(R+'/audio/sfx.wav',(s/abs(s).max()*.7).T,SR)
