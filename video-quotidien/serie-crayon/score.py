# Musiques et bruitages composés pour la série « crayon » (aucun son protégé). usage: score.py DSP film
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import soundfile as sf
F=sys.argv[2]; CF={'camion':(14.0,120,51),'galette':(13.5,150,52),'fleurs':(14.0,100,53)}; D,BPM,sd=CF[F]; P=60/BPM; seed(sd); r=np.random.default_rng(sd); b=Bus(D,BPM); w=Bus(D,60)   # w : temps en secondes
def pz(n,v,u,p=0,L=.45,br=.75): b.add(ks_pluck(hz(n),L,br,.05),u,v,p)
def cloche(f,L=1.5): n=int(SR*L); q=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*e) for k,a,e in ((1,1,3),(2.76,.5,5),(5.4,.28,9)))
def trait(L): n=int(SR*L); q=np.arange(n)/SR; y=filt(filt(r.standard_normal(n),'hp',1900),'lp',6800); m=np.abs(np.sin(2*np.pi*2.7*q+.6*np.sin(5*q)))**.5; return y*(.25+.75*m)*np.clip(q/.03,0,1)*np.clip((L-q)/.05,0,1)
def ding(t,v=.09): w.add(cloche(2637,.5),t,v)
if F=='camion':      # funk sec : attente au feu, puis tout part au vert (6,0 s = temps 12)
    BL=[('E2',0,.35),('E2',.75,.2),('G2',1.5,.3),('A2',2,.3),('E2',2.75,.2),('D2',3.5,.3)]; CH=[['E3','G3','B3','D4'],['A3','C4','E4','G4']]
    for u0 in range(0,24,4):
        if u0>=22: break
        plein=u0>=12; v=.62 if plein else .45
        for n,u,L in BL:
            if u0+u<22: b.add(bass_note(n,L),u0+u,v)
        for k in (0,1,2,3):
            if u0+k>=22: continue
            b.add(kick(),u0+k,.85) if plein or k in(0,2) else None
            if k%2: b.add(clap(not plein),u0+k,.42 if plein else .22)
            for q in (0,.5): b.add(hat(),u0+k+q,.17 if q else .09,.25)
        if plein or u0==4:
            for u in (.5,1.25,2.5,3.25):
                if u0+u<22: b.add(pluck(CH[(u0//4)%2],.13,3400 if plein else 1600),u0+u,.34 if plein else .2)
        if plein:
            for i,(n,u) in enumerate((('B4',0),('D5',.5),('E5',1),('D5',1.75),('B4',2.5),('G4',3))):
                if u0+u<22: pz(n,.27,u0+u,(-.2,.2)[i%2])
    b.add(kick(),22.2,.8); b.add(bass_note('E2',1.6),22.2,.6); b.add(keys(['E3','G3','B3','D4'],2.6),22.2,.34); [pz(n,.34,22.2+i*.25,p) for i,(n,p) in enumerate((('E4',-.3),('G4',-.1),('B4',.1),('E5',.3)))]
    n=int(SR*6.2); q=np.arange(n)/SR; mo=filt(np.sign(np.sin(2*np.pi*27*q))*.5+r.standard_normal(n)*.35,'lp',190)*(1+.3*np.sin(2*np.pi*9*q))*np.clip(q/.05,0,1)*np.clip((6.2-q)/.5,0,1); w.add(mo,0,.20)      # moteur au ralenti
    TR=((3.1,5.9),(11.05,11.7)); REV=6.0; OFF=8.0; FIN=11.1; w.add(trait(.45),1.55,.2)
elif F=='galette':   # petite valse de comptoir, 150 à la noire ; révélation 5,7 s ~ mesure
    CH=[('C2',['E4','G4','C5']),('A2',['E4','A4','C5']),('D2',['F4','A4','D5']),('G2',['F4','G4','B4'])]; ME=[['G5','E5','C5'],['A5',None,'E5'],['F5','E5','D5'],['B4','D5','G5']]; of=.25
    for m in range(9):
        u0=m*3+of if m else 0; plein=m>=5
        if u0*P>10.2: break
        ba,ch=CH[m%4]; b.add(bass_note(ba,.5),u0,.55)
        for k in (1,2): b.add(pluck(ch,.16,2600 if plein else 1700),u0+k,.34 if plein else .24); b.add(hat(),u0+k,.16 if plein else .07,.2)
        if plein: b.add(kick(),u0,.75); b.add(clap(True),u0+2,.2)
        if plein or m<2:
            for k,n in enumerate(ME[m%4]):
                if n: pz(n,.32,u0+k,(-.2,0,.2)[k],.5); (pz(n,.14,u0+k+.12,.3,.4) if plein else None)
    f=10.6/P; b.add(kick(),f,.7); b.add(bass_note('C2',1.5),f,.6); b.add(keys(['C3','E3','G3','D4'],2.6),f,.34); [pz(n,.34,f+i*.33,p) for i,(n,p) in enumerate((('C5',-.3),('E5',-.1),('G5',.1),('C6',.3)))]
    TR=((3.2,5.5),(10.55,11.2)); REV=5.7; OFF=7.7; FIN=10.6; w.add(whoosh(.8,3000,400),2.2,.3); w.add(cloche(1568),5.95,.2,.3); w.add(cloche(2093),6.2,.14,.35)
else:                # nappe du soir, puis tout s'ouvre
    CH=[['F3','A3','C4','E4'],['G3','B3','D4','F4'],['E3','G3','B3','D4'],['A3','C4','E4','G4']]; BS=['F2','G2','E2','A2']; AR=['A4','C5','E5','C5','D5','E5','G5','E5']; of=5.7/P-8
    for m in range(-1,5):
        u0=m*4+of; plein=m>=2
        if u0*P>10.6: break
        if u0<-.01:
            b.add(keys(CH[2],2.0),0,.3); pz('B4',.25,0); pz('D5',.2,.6,.2); continue
        b.add(keys(CH[m%4],2.4 if not plein else 1.6),u0,.32); b.add(bass_note(BS[m%4],1.0),u0,.5); b.add(bass_note(BS[m%4],.4),u0+2.5,.35)
        for i in range(8):
            u=u0+i*.5
            if u*P>10.95: break
            if plein or i%2==0: pz(AR[i],.30 if plein else .17,u,(-.3,.3)[i%2],.7)
            if plein: b.add(hat(),u,.14 if i%2 else .08,.25)
        for k in range(4):
            if (u0+k)*P>10.95: break
            if plein: b.add(kick(),u0+k,.75) if k in(0,2) else b.add(clap(),u0+k,.32)
            elif k in(1,3): b.add(clap(True),u0+k,.10)
    f=11.1/P; b.add(kick(),f,.6); b.add(bass_note('F2',1.8),f,.55); b.add(keys(['F3','A3','C4','G4'],2.8),f,.36); [pz(n,.32,f+i*.25,p) for i,(n,p) in enumerate((('A4',-.3),('C5',-.1),('F5',.1),('A5',.3)))]
    TR=((2.9,5.5),(11.05,11.7)); REV=5.6; OFF=7.6; FIN=11.1; ding(8.45,.12); w.add(trait(.4),1.25,.18); [w.add(cloche(f_,1.2),5.7+i*.09,.10,(-.4,.4)[i%2]) for i,f_ in enumerate((1319,1568,1976,2349,2637))]; w.add(whoosh(.9,500,2600),9.1,.12)
for a,z in TR: w.add(trait(z-a),a,.17,0)
w.add(whoosh(.7,400,5200),REV-.5,.4); w.add(whoosh(.35,900,4200),OFF-.2,.3); ding(OFF+.42,.13); ding(FIN+.62)
x=b.x[:,:b.n]; x=x+.15*reverb(x,wet=1.0)[:,:b.n]; t=np.arange(b.n)/SR; x*=np.clip((D-t)/.9,0,1); s=w.x[:,:b.n]; s=s+.12*reverb(s,wet=1.0)[:,:b.n]
sf.write(F+'/audio/music.wav',(x/abs(x).max()*.8).T,SR); sf.write(F+'/audio/sfx.wav',(s/abs(s).max()*.7).T,SR)
json.dump({"bpm":BPM,"period":P,"offset":0.0,"beats":[round(i*P,4) for i in range(int(D/P)+1)]},open(F+'/beats.json','w'))
