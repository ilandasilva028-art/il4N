# Musique (reprise de la musique house du reel IL4N, rallongée par mesures) + bruitages synthétisés
import numpy as np, scipy.io.wavfile as w, scipy.signal as sg, sys
sr,a=w.read('/home/user/il4n/reel/audio/music.wav'); a=a.astype(np.float64)/2**31
B=60/128; BAR=int(round(4*B*sr))
ordre=[0,1,2,3,4,5,2,3,4,5,6,7,8]
x=4  # ms de fondu aux raccords
f=int(sr*x/1000); out=[]
for k,i in enumerate(ordre):
    m=a[i*BAR:(i+1)*BAR].copy()
    if len(m)<BAR: m=np.pad(m,((0,BAR-len(m)),(0,0)))
    if k>0: m[:f]*=np.linspace(0,1,f)[:,None]
    if k<len(ordre)-1: m[-f:]*=np.linspace(1,0,f)[:,None]
    out.append(m)
mus=np.concatenate(out)
N=len(mus); sfx=np.zeros(N)
rng=np.random.default_rng(4)
def whoosh(tc,dur=.42,amp=.5):
    n=int(dur*sr); bruit=rng.standard_normal(n)
    t=np.linspace(0,1,n); fc=300+3500*np.sin(np.pi*t)**2
    y=np.zeros(n); z=0
    for j in range(n):
        al=1-np.exp(-2*np.pi*fc[j]/sr); z+=al*(bruit[j]-z); y[j]=z
    env=np.sin(np.pi*t)**2.2; y*=env*amp/ (np.abs(y).max()+1e-9)
    s=int((tc-dur/2)*sr); sfx[s:s+n]+=y[:max(0,min(n,N-s))]
def impact(tc,amp=.9):
    n=int(.6*sr); t=np.arange(n)/sr
    y=np.sin(2*np.pi*(55*t+30*(1-np.exp(-t*12))/12))*np.exp(-t*6)
    y+=.3*rng.standard_normal(n)*np.exp(-t*60)
    s=int(tc*sr); sfx[s:s+n]+=amp*y/np.abs(y).max()
def tic(tc,amp=.25,fq=1800):
    n=int(.05*sr); t=np.arange(n)/sr; y=np.sin(2*np.pi*fq*t)*np.exp(-t*90)
    s=int(tc*sr); sfx[s:s+n]+=amp*y
T0=8*B; DS=6*B
impact(T0)
for i in range(1,7): whoosh(T0+i*DS)
for k in range(6): tic(5*B+k*B/2,fq=1500+k*120)
tic(T0+6*DS+0.9,amp=.35,fq=1200); tic(T0+6*DS+0.93,amp=.25,fq=2400)
mix=mus*10**(-3/20)+np.stack([sfx,sfx],1)*10**(-4/20)
mix/=max(1,np.abs(mix).max()/0.95)
w.write(sys.argv[1],sr,(mix*32767).astype(np.int16))
print('durée',N/sr)
