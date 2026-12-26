"""Musique et bruitages synthétisés (originaux, libres de droits). python3 son.py film.json sortie.wav"""
import json,sys,wave,numpy as np
F=json.load(open(sys.argv[1]));D=F['duree'];SR=48000;n=int(D*SR);R=np.random.default_rng(7)
L=np.zeros(n+SR*4);Rr=np.zeros_like(L)
def pose(x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=n:return
    e=min(len(x),len(L)-i);L[i:i+e]+=x[:e]*g*(1-max(0,pan));Rr[i:i+e]+=x[:e]*g*(1+min(0,pan))
T=lambda d:np.arange(int(d*SR))/SR
def lp(x,fc):  # passe-bas par FFT
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/np.sqrt(1+(f/fc)**6),len(x))
def hp(x,fc):return x-lp(x,fc)
def bruit(d):return R.standard_normal(int(d*SR))
def kick(f=48,d=.34):t=T(d);return np.sin(2*np.pi*(f*t+38*.045*(1-np.exp(-t/.045))))*np.exp(-t/.12)
def hat():t=T(.05);return hp(bruit(.05),7000)*np.exp(-t/.014)*.5
def clap():t=T(.2);return lp(hp(bruit(.2),900),6000)*np.exp(-t/.05)
def note(f,d,fc=1400,a=.005,r=.25):
    t=T(d);x=sum(np.sin(2*np.pi*f*k*t*(1+.0015*s)+s)/k for k in range(1,8) for s in(-1,1));e=np.minimum(t/a,1)*np.exp(-t/r);return lp(x*e,fc)*.3
SFX={
 'pop':lambda:(lambda t:np.sin(2*np.pi*(380+900*t/.09)*t)*np.exp(-t/.03))(T(.12)),
 'pose':lambda:(lambda t:np.sin(2*np.pi*95*t)*np.exp(-t/.06)+lp(bruit(.2),1800)*np.exp(-t/.025)*.7)(T(.2)),
 'choc':lambda:(lambda t:np.sin(2*np.pi*(42*t+3*(1-np.exp(-t/.06))))*np.exp(-t/.32)*1.5+lp(bruit(1),500)*np.exp(-t/.12)*.9)(T(1)),
 'souffle':lambda:(lambda t:lp(hp(bruit(.45),500),3800)*np.sin(np.pi*t/.45)**2*.55)(T(.45)),
 'tic':lambda:(lambda t:hp(bruit(.03),2500)*np.exp(-t/.005)*.5+np.sin(2*np.pi*1900*t)*np.exp(-t/.008)*.35)(T(.03)),
 'feu':lambda:(lambda t:lp(bruit(1.2),900)*np.sin(np.pi*t/1.2)**.6*np.exp(-t/.5)*1.1)(T(1.2)),
 'eteint':lambda:(lambda t:hp(bruit(1.1),3000)*np.exp(-t/.35)*np.minimum(t/.03,1)*.35)(T(1.1)),
 'cloche':lambda:(lambda t:sum(np.sin(2*np.pi*f*t)*np.exp(-t/r)/k for k,(f,r) in enumerate([(880,.7),(1318.5,.6),(1760,.4)],1))*.45)(T(1.6)),
 'pluie':lambda:(lambda t:(lp(hp(bruit(2),700),5200)*.30+lp(bruit(2),420)*.35)*np.sin(np.pi*t/2)**2)(T(2)),  # à poser toutes les 1 s
 'pas':lambda:(lambda t:lp(bruit(.07),900)*np.exp(-t/.014)*.6)(T(.07)),
}
B=60/F.get('bpm',112);a=F.get('ambiance') or {};drop=a.get('drop',2*B);calme=a.get('calme',[]);rac=a.get('racine',55.0)
ACC=[[0,3,7,12],[-4,0,3,8],[-2,2,5,10],[-5,-1,2,7]] if not a.get('majeur') else [[0,4,7,12],[-3,0,4,9],[-7,-3,0,5],[-5,-1,2,7]]
calm=lambda t:any(x<=t<y for x,y in calme)
def piano(f,d=2.6,v=1):
    t=T(d);return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.75*k))*(.62**(k-1)) for k in range(1,9))*np.minimum(t/.004,1)*np.minimum((d-t)/.1,1)*v+lp(R.standard_normal(len(t)),900)*np.exp(-t/.012)*.05*v
if a.get('style')=='piano':   # émotion : piano + nappe, sans batterie
    PR=[[-3,4,9,12,16],[-7,5,9,12,17],[0,4,7,12,16],[-5,2,7,11,14]];M=[[16,12],[17,16],[19,16],[14,11]];cr=a.get('creux',[1e9,1e9]);b=0
    while b*B<D:
        t=b*B;ac=PR[(b//4)%4];vide=cr[0]<=t<cr[1];plein=t>=cr[1]
        if b%4==0:
            pose(piano(rac*2**(ac[0]/12)*2,3.6),t,.30)
            tt=T(4*B+.8)
            for s_ in ac[1:4]:
                f=rac*4*2**(s_/12);env=np.minimum(tt/.8,1)*np.minimum((4*B+.8-tt)/.8,1);pose(lp(sum(np.sin(2*np.pi*f*q*tt+q*9) for q in(.997,1,1.003))*env,900),t,.10 if plein else .035)
        for k in range(2):
            i=(b%4)*2+k
            if vide and i%4:continue
            pose(piano(rac*4*2**(ac[1+[0,1,2,3,2,1,2,1][i]]/12)),t+k*B/2+.006*R.random(),.17 if not vide else .12,.25*(-1)**i)
        if not vide and b%2==0:pose(piano(rac*8*2**(M[(b//4)%4][(b%4)//2]/12),3),t,.17 if plein else .12)
        b+=1
    tt=T(2.4)
    for ch in(L,Rr):
        ir=lp(R.standard_normal(len(tt)),3500)*np.exp(-tt/.5);N=len(ch)+len(ir);w_=np.fft.irfft(np.fft.rfft(ch,N)*np.fft.rfft(ir,N),N)[:len(ch)];ch+=w_/np.sqrt((ir**2).sum())*.38
else:
    b=0
    while b*B<D:
        t=b*B;ac=ACC[(b//4)%4];bas=rac*2**(ac[0]/12);c=calm(t);plein=t>=drop-1e-3 and not c
        if b%4==0:
            for s in ac:
                tt=T(4*B+.6);f=rac*4*2**(s/12);env=np.minimum(tt/.35,1)*np.minimum((4*B+.6-tt)/.6,1);x=sum(np.sin(2*np.pi*f*d*tt+q) for d,q in((1,0),(1.004,1),(.996,2)))*env;pose(lp(x,1100),t,.045,.3*(-1)**(s%2))
        if plein or b%2==0 and not c:pose(kick(),t,.85)
        if plein and b%2==1:pose(clap(),t,.2)
        for k in range(4):
            q=t+k*B/4
            if plein and k!=0:pose(note(bas,B/4+.12,520,r=.12),q,.55)
            if plein and k==2:pose(hat(),q,.35,.2)
            if not c:pose(note(rac*8*2**(ac[(b*4+k)*3%4]/12),.5,2600 if plein else 1300,r=.13),q,.13 if plein else .09,.45*(-1)**k)
        b+=1
mus=np.stack([L,Rr])*.62
L[:]=0;Rr[:]=0
for i,s in enumerate(F.get('sons') or []):
    x=SFX[s['type']]();pose(x,s['t'],s.get('g',.8),s.get('p',0))
fx=np.stack([L,Rr])
# la musique s'efface un peu sous les bruitages
env=np.convolve(np.abs(fx).max(0),np.ones(2400)/2400,'same');mus*=1/(1+1.6*np.minimum(env,1))
# voix off : au centre, la musique et les bruitages passent dessous
v=np.zeros(L.shape[0])
if F.get('voix'):
    # traitement « studio » de la voix : graves nettoyés, présence, sifflantes adoucies, niveau régulier
    import subprocess;vf=sys.argv[2]+'.voix.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',F['voix'],'-af','highpass=f=75,equalizer=f=260:t=q:w=1:g=-2,equalizer=f=4300:t=q:w=1.1:g=2.5,deesser=i=0.25,acompressor=threshold=-21dB:ratio=2.6:attack=8:release=140:makeup=1.6,alimiter=limit=0.95:level=false','-ar','48000','-ac','1','-c:a','pcm_s16le',vf],check=True)
    w=wave.open(vf);assert w.getframerate()==SR and w.getnchannels()==1;x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;v[:len(x)]=x[:len(v)]
    e=np.convolve(np.abs(v),np.ones(9600)/9600,'same');d=1/(1+2.2*np.minimum(e/.05,1));mus*=d;fx*=.45+.55*d
y=(mus+fx+v*1.25)[:,:n];f=int(.05*SR);y[:,-f:]*=np.linspace(1,0,f);y=np.tanh(y*.9)
w=wave.open(sys.argv[2],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y.T*32000).astype('<i2').tobytes());w.close()
