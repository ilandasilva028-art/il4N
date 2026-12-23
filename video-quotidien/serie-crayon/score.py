# Musiques et bruitages composés pour la série « crayon » (aucun son protégé). usage: score.py DSP film
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); from dsp import *
import soundfile as sf
F=sys.argv[2]; CF={'camion':(15.0,120,51),'galette':(15.0,150,52),'fleurs':(15.0,100,53)}; D,BPM,sd=CF[F]; P=60/BPM; seed(sd); r=np.random.default_rng(sd); b=Bus(D,BPM); w=Bus(D,60)   # w : temps en secondes
def pz(n,v,u,p=0,L=.45,br=.75): b.add(ks_pluck(hz(n),L,br,.05),u,v,p)
def cloche(f,L=1.5): n=int(SR*L); q=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*e) for k,a,e in ((1,1,3),(2.76,.5,5),(5.4,.28,9)))
def trait(L): n=int(SR*L); q=np.arange(n)/SR; y=filt(filt(r.standard_normal(n),'hp',1900),'lp',6800); m=np.abs(np.sin(2*np.pi*2.7*q+.6*np.sin(5*q)))**.5; return y*(.25+.75*m)*np.clip(q/.03,0,1)*np.clip((L-q)/.05,0,1)
def ding(t,v=.09): w.add(cloche(2637,.5),t,v)
if F=='camion':      # funk sec : attente au feu, puis tout part au vert (6,0 s = temps 12)
    BL=[('E2',0,.35),('E2',.75,.2),('G2',1.5,.3),('A2',2,.3),('E2',2.75,.2),('D2',3.5,.3)]; CH=[['E3','G3','B3','D4'],['A3','C4','E4','G4']]
    for u0 in range(0,24,4):
        if u0>=23: break
        plein=u0>=12; v=.62 if plein else .45
        for n,u,L in BL:
            if u0+u<23: b.add(bass_note(n,L),u0+u,v)
        for k in (0,1,2,3):
            if u0+k>=23: continue
            b.add(kick(),u0+k,.85) if plein or k in(0,2) else None
            if k%2: b.add(clap(not plein),u0+k,.42 if plein else .22)
            for q in (0,.5): b.add(hat(),u0+k+q,.17 if q else .09,.25)
        if plein or u0==4:
            for u in (.5,1.25,2.5,3.25):
                if u0+u<23: b.add(pluck(CH[(u0//4)%2],.13,3400 if plein else 1600),u0+u,.34 if plein else .2)
        if plein:
            for i,(n,u) in enumerate((('B4',0),('D5',.5),('E5',1),('D5',1.75),('B4',2.5),('G4',3))):
                if u0+u<23: pz(n,.27,u0+u,(-.2,.2)[i%2])
    b.add(kick(),24.2,.8); b.add(bass_note('E2',1.6),24.2,.6); b.add(keys(['E3','G3','B3','D4'],2.6),24.2,.34); [pz(n,.34,24.2+i*.25,p) for i,(n,p) in enumerate((('E4',-.3),('G4',-.1),('B4',.1),('E5',.3)))]
    n=int(SR*6.2); q=np.arange(n)/SR; mo=filt(np.sign(np.sin(2*np.pi*27*q))*.5+r.standard_normal(n)*.35,'lp',190)*(1+.3*np.sin(2*np.pi*9*q))*np.clip(q/.05,0,1)*np.clip((6.2-q)/.5,0,1); w.add(mo,0,.20)      # moteur au ralenti
    TR=((3.1,5.9),(11.05,11.7)); REV=6.0; OFF=8.0; FIN=11.1; 
elif F=='galette':   # petite valse de comptoir, 150 à la noire ; révélation 5,7 s ~ mesure
    CH=[('C2',['E4','G4','C5']),('A2',['E4','A4','C5']),('D2',['F4','A4','D5']),('G2',['F4','G4','B4'])]; ME=[['G5','E5','C5'],['A5',None,'E5'],['F5','E5','D5'],['B4','D5','G5']]; of=.25
    for m in range(10):
        u0=m*3 if m<3 else m*3; plein=m>=3
        if u0*P>11.0: break
        ba,ch=CH[m%4]; b.add(bass_note(ba,.5),u0,.55)
        for k in (1,2): b.add(pluck(ch,.16,2600 if plein else 1700),u0+k,.34 if plein else .24); b.add(hat(),u0+k,.16 if plein else .07,.2)
        if plein: b.add(kick(),u0,.75); b.add(clap(True),u0+2,.2)
        if plein or m<2:
            for k,n in enumerate(ME[m%4]):
                if n: pz(n,.32,u0+k,(-.2,0,.2)[k],.5); (pz(n,.14,u0+k+.12,.3,.4) if plein else None)
    f=11.6/P; b.add(kick(),f,.7); b.add(bass_note('C2',1.5),f,.6); b.add(keys(['C3','E3','G3','D4'],2.6),f,.34); [pz(n,.34,f+i*.33,p) for i,(n,p) in enumerate((('C5',-.3),('E5',-.1),('G5',.1),('C6',.3)))]
    TR=((3.2,5.5),(10.55,11.2)); REV=5.7; OFF=7.7; FIN=10.6; pass
else:                # nappe du soir, puis tout s'ouvre
    CH=[['F3','A3','C4','E4'],['G3','B3','D4','F4'],['E3','G3','B3','D4'],['A3','C4','E4','G4']]; BS=['F2','G2','E2','A2']; AR=['A4','C5','E5','C5','D5','E5','G5','E5']; of=6.0/P-8
    for m in range(-1,5):
        u0=m*4+of; plein=m>=2
        if u0*P>11.0: break
        if u0<-.01:
            b.add(keys(CH[2],2.0),0,.3); pz('B4',.25,0); pz('D5',.2,.6,.2); continue
        b.add(keys(CH[m%4],2.4 if not plein else 1.6),u0,.32); b.add(bass_note(BS[m%4],1.0),u0,.5); b.add(bass_note(BS[m%4],.4),u0+2.5,.35)
        for i in range(8):
            u=u0+i*.5
            if u*P>11.35: break
            if plein or i%2==0: pz(AR[i],.30 if plein else .17,u,(-.3,.3)[i%2],.7)
            if plein: b.add(hat(),u,.14 if i%2 else .08,.25)
        for k in range(4):
            if (u0+k)*P>11.35: break
            if plein: b.add(kick(),u0+k,.75) if k in(0,2) else b.add(clap(),u0+k,.32)
            elif k in(1,3): b.add(clap(True),u0+k,.10)
    f=11.5/P; b.add(kick(),f,.6); b.add(bass_note('F2',1.8),f,.55); b.add(keys(['F3','A3','C4','G4'],2.8),f,.36); [pz(n,.32,f+i*.25,p) for i,(n,p) in enumerate((('A4',-.3),('C5',-.1),('F5',.1),('A5',.3)))]
    TR=((2.9,5.5),(11.05,11.7)); REV=5.6; OFF=7.6; FIN=11.1; pass
# la musique porte l'écran de fin jusqu'au bout, accord final vers 14 s
if F=='camion':
    for u in np.arange(25,28,.5):
        k=u-24; b.add(hat(),u,.17 if k%1 else .10,.25)
        if k%1==0: b.add(kick(),u,.7); b.add(clap(),u,.34) if k%2 else None
        b.add(bass_note(('E2','G2','A2')[int(k)%3],.25),u,.5) if k%1==0 else b.add(pluck(CH[1 if k>2 else 0],.13,3000),u,.3)
    for n,u in (('B4',25.5),('D5',26),('E5',26.5),('D5',27.25)): pz(n,.28,u,.1)
    g=28; b.add(kick(),g,.8); b.add(clap(),g,.3); b.add(bass_note('E2',1.0),g,.6); b.add(keys(['E3','G3','B3','E4'],1.0),g,.4); pz('E5',.36,g)
elif F=='galette':
    for m in (0,1):
        u0=f+1+m*3-1 if m else f; ba,ch=CH[(2,3)[m]] if m else CH[0]; b.add(bass_note(ba,.5),u0,.5); b.add(kick(),u0,.6)
        for k in (1,2): b.add(pluck(ch,.16,2600),u0+k,.3); b.add(hat(),u0+k,.15,.2)
        if m: [pz(n,.3,u0+k,(-.2,0,.2)[k],.5) for k,n in enumerate(('B4','D5','G5'))]
    g=f+6; b.add(kick(),g,.75); b.add(bass_note('C2',1.0),g,.6); b.add(keys(['C3','E3','G3','C4'],1.0),g,.4); [pz(n,.34,g+i*.12,p) for i,(n,p) in enumerate((('C5',-.2),('G5',.1),('C6',.3)))]
else:
    for i,u in enumerate(np.arange(f+1.5,f+4,.5)): pz(('C5','F5','A5','G5','E5')[i],.28,u,(-.3,.3)[i%2],.7); b.add(hat(),u,.12,.25); b.add(kick(),u,.5) if i in(1,3) else None
    b.add(bass_note('G2',.8),f+2,.5); b.add(keys(['G3','B3','D4','F4'],1.2),f+2,.3)
    g=f+4; b.add(kick(),g,.65); b.add(bass_note('F2',1.0),g,.55); b.add(keys(['F3','A3','C4','E4'],1.1),g,.4); [pz(n,.33,g+i*.2,p) for i,(n,p) in enumerate((('A4',-.3),('C5',0),('F5',.3)))]
def pop(t,f=620,v=.16,p=0): n=int(SR*.12); q=np.arange(n)/SR; w.add(np.sin(2*np.pi*(f*q+f*2.2*q*q))*np.exp(-q*38),t,v,p)
def coup(t,v=.5): w.add(kick(),t,v); w.add(filt(r.standard_normal(int(SR*.12)),'lp',900)*np.exp(-np.arange(int(SR*.12))/SR*40),t,v*.8)
def eau(t,n,v): [pop(t+i*.045+r.random()*.03,420+r.random()*900,v*(1-.6*i/n),r.random()-.5) for i in range(n)]
if F=='camion':
    n=int(SR*.75); q=np.arange(n)/SR; w.add(filt(np.sign(np.sin(2*np.pi*(1150-260*q)*q+.8*np.sin(2*np.pi*31*q)))*.4+r.standard_normal(n)*.25,'hp',900)*np.clip(q/.05,0,1)*np.exp(-q*3.2),.05,.10)   # freins
    coup(.5,.45); w.add(trait(.45),1.65,.22); w.add(whoosh(.5,2600,500),2.52,.25); coup(3.05,.6); eau(3.05,16,.2)
    for k in range(5): coup(3.68+k*.125,.42)
    w.add(whoosh(1.1,250,1500),4.2,.22); [pop(t,300,.25) for t in (4.75,5.0,5.2)]; ding(5.3,.06); ding(6.0,.14); w.add(whoosh(.6,400,4200),6.05,.3); coup(6.85,.25); coup(7.25,.25)
    w.add(whoosh(.6,500,3800),7.35,.42); coup(7.72,.4); [pop(8.15+k*.17,480+k*130,.24,(-.3,.3,.2)[k]) for k in range(3)]; coup(8.95,.5); ding(9.45,.16)
    [pop(9.2+k*.5,700,.12) for k in range(4)]; w.add(whoosh(.4,3800,500),10.65,.3); coup(11.5,.6); n=int(SR*2.2); q=np.arange(n)/SR; f0=np.cumsum(30+34*q/2.2)/SR; w.add(filt(np.sign(np.sin(2*np.pi*f0))*.5+r.standard_normal(n)*.4,'lp',260)*np.clip(q/.2,0,1)*np.exp(-q*1.1),11.6,.26)
    [coup(t,.36) for t in (12.12,12.37,12.62)]; ding(12.6,.13); [pop(12.7+k*.46,560+60*(k%2),.13) for k in range(5)]
elif F=='galette':
    w.add(filt(r.standard_normal(int(SR*.6)),'lp',400)*np.linspace(1,0,int(SR*.6)),0,.25); [pop(.85+k*.05,500+k*25,.09) for k in range(14)]
    for t in (2.4,2.8,3.2): w.add(whoosh(.24,1500,6500),t-.03,.42); coup(t+.16,.32); w.add(filt(r.standard_normal(int(SR*.18)),'hp',2500)*np.exp(-np.arange(int(SR*.18))/SR*22),t+.05,.16)
    coup(3.6,.55); [w.add(cloche(f_,1.3),3.62+i*.07,.15,(-.4,.4)[i%2]) for i,f_ in enumerate((1568,1976,2349,3136))]
    w.add(whoosh(.7,3600,350),5.45,.34); n=int(SR*.5); q=np.arange(n)/SR; w.add(filt(r.standard_normal(n),'bp',1400) if False else filt(filt(r.standard_normal(n),'hp',700),'lp',3000)*(.5+.5*np.sign(np.sin(2*np.pi*34*q)))*np.exp(-q*2),6.2,.22); coup(6.5,.3)
    coup(6.84,.5); ding(6.95,.16); w.add(cloche(1568),7.3,.2,.3); w.add(cloche(2093),7.55,.14,.35); w.add(whoosh(.6,400,4200),9.05,.34); coup(9.55,.3); coup(10.05,.4); ding(10.12,.17)
    [coup(11.85+k*.1,.3) for k in range(4)]; w.add(filt(r.standard_normal(int(SR*.8)),'lp',500)*np.linspace(1,.2,int(SR*.8)),12.15,.18); ding(12.95,.15); pop(12.95,520,.2)
else:
    [w.add(filt(r.standard_normal(int(SR*.02)),'hp',2200),.02+k*.0625,.10) for k in range(14)]
    n=int(SR*.5); q=np.arange(n)/SR; w.add(np.sign(np.sin(2*np.pi*88*q))*(np.sin(2*np.pi*62/6.28*q)>-.4)*.5*np.clip((.5-q)/.1,0,1)*filt(np.ones(n),'lp',50),1.32,.16); pop(1.35,260,.2)
    w.add(whoosh(.4,3800,700),2.95,.35); coup(3.3,.6); eau(3.32,5,.10)
    for i in range(13): pop(3.6+i*.14,440*2**([0,2,4,7,9,12,14,16,19,21,24,26,28][i]/12),.15,(-.4,.4)[i%2])
    w.add(whoosh(1.6,250,3200),4.4,.26); [w.add(cloche(f_,1.2),6.0+i*.08,.12,(-.4,.4)[i%2]) for i,f_ in enumerate((1319,1568,1976,2349,2637))]
    w.add(whoosh(.6,900,3600),7.45,.28); w.add(whoosh(.5,2800,600),8.1,.26); pop(8.5,340,.24); ding(8.6,.10); ding(8.95,.15); w.add(whoosh(.9,500,2600),9.15,.12); w.add(whoosh(.6,400,3800),11.2,.3)
    for i in range(10): pop(11.55+i*.09,440*2**([0,4,7,12,16,19,24,19,24,28][i]/12),.12,(-.4,.4)[i%2])
    ding(12.4,.12)
x=b.x[:,:b.n]; x=x+.15*reverb(x,wet=1.0)[:,:b.n]; t=np.arange(b.n)/SR; x*=np.clip((D-t)/.9,0,1); s=w.x[:,:b.n]; s=s+.12*reverb(s,wet=1.0)[:,:b.n]
sf.write(F+'/audio/music.wav',(x/abs(x).max()*.8).T,SR); sf.write(F+'/audio/sfx.wav',(s/abs(s).max()*.7).T,SR)
json.dump({"bpm":BPM,"period":P,"offset":0.0,"beats":[round(i*P,4) for i in range(int(D/P)+1)]},open(F+'/beats.json','w'))
