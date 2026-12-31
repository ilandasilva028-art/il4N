# Voix + sons fabriqués ici (papier, chocs, aimants, petite marimba). Sortie mix.wav 48 kHz stéréo
import numpy as np, json, subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000; DUR=13.2; N=int(SR*DUR); V=np.zeros(N); X=np.zeros(N); M=np.zeros(N); rn=np.random.default_rng(4)
B='../voix31/'; P=[("w/voix31_p1",.05,0),("x/v_p2b",2.05,0),("w/voix31_p3",3.57,0),("w/voix31_p4",6.15,1.04),("x/v_p5b",7.75,0),("x/v_p6a",10.55,0)]
def lire(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).astype(float)
mots=json.load(open('mots.json')); T=[]
for (f,t0,c),w in zip(P,mots):
    a=lire(B+f+'.wav')[int(c*SR):]; e=np.ones(len(a)); k=int(.012*SR); e[:k]=np.linspace(0,1,k); e[-k:]=np.linspace(1,0,k); act=np.abs(a)>.02; a=a*e/np.sqrt(np.mean(a[act]**2))*.13
    i=int(t0*SR); n=min(len(a),N-i); V[i:i+n]+=a[:n]; T.append([(x,round(s-c+t0,3),round(q-c+t0,3)) for x,s,q in w])
json.dump(T,open('temps.json','w'),ensure_ascii=False)
def bp(a,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),a)
def put(b,t,a,g=1):
    i=int(t*SR); n=min(len(a),N-i); b[i:i+n]+=a[:n]*g
def tt(d): return np.arange(int(d*SR))/SR
def souffle(d,lo,hi): x=tt(d); return bp(rn.standard_normal(len(x)),lo,hi)*np.sin(np.pi*x/d)**2
def choc(f,d=.16): x=tt(d); return np.sin(2*np.pi*f*x*(1-.8*x))*np.exp(-x*28)+.35*bp(rn.standard_normal(len(x)),700,3500)*np.exp(-x*90)
def clac(f=1500): x=tt(.09); return (.6*np.sin(2*np.pi*f*x)*np.exp(-x*95)+bp(rn.standard_normal(len(x)),1500,7000)*np.exp(-x*160)+.7*np.sin(2*np.pi*190*x)*np.exp(-x*45))
for k in range(4): put(X,.05+k*.42,souffle(.36,900,5000),.10)
put(X,1.98,choc(150),.35); put(X,2.95,souffle(.4,500,4000),.05); put(X,3.33,choc(95,.25),.38); put(X,3.36,souffle(.75,1200,7000),.30)
x=tt(.12); put(X,3.34,bp(rn.standard_normal(len(x)),800,6000)*np.exp(-x*40),.45)
put(X,4.16,choc(110,.22),.5)
for i in range(6): put(X,4.52+i*.055,clac(900+i*70),.10)
for i in range(10): put(X,5.12+i*.04,clac(1500+i*60),.05)
put(X,5.98,souffle(.62,500,4500),.32); put(X,6.58,choc(130),.35); put(X,6.86,clac(1300),.42); put(X,7.02,clac(1450),.42)
put(X,8.62,clac(1200),.36)
for i in range(3): put(X,9.22+i*.13,clac(1350+i*130),.40)
def mar(f,d=.5): x=tt(d); return (np.sin(2*np.pi*f*x)*np.exp(-x*9)+.25*np.sin(2*np.pi*3.93*f*x)*np.exp(-x*26))
b=60/116; ac=[(261.6,329.6,392,523.3),(220,261.6,329.6,440),(174.6,261.6,349.2,440),(196,293.7,392,493.9)]; k=0; t=0
while t<DUR-.5:
    if not(2.0<t<3.28):
        c=ac[(int(t/(4*b)))%4]; put(M,t,mar(c[[0,2,1,3,2,1,3,2][k%8]]*1.0),.10)
        if k%4==0: put(M,t,mar(c[0]/2,.7),.16)
    k+=1; t=k*b/2
env=np.abs(V); w=int(.12*SR); env=np.convolve(env,np.ones(w)/w,'same'); du=1-.62*np.clip(env/.05,0,1)
fin=np.ones(N); z=int(.7*SR); fin[-z:]=np.linspace(1,0,z)
Y=(V+X*(.55+.45*du)*.8+M*du*.8)*fin; Y=np.tanh(Y*1.1); wavfile.write('brut.wav',SR,(np.stack([Y,Y],1)/np.max(np.abs(Y))*.8*32767).astype(np.int16))
j=subprocess.run(['ffmpeg','-hide_banner','-i','brut.wav','-af','loudnorm=I=-14:TP=-1.6:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(j[j.rindex('{'):])
subprocess.run(['ffmpeg','-v','error','-y','-i','brut.wav','-af',f"loudnorm=I=-14:TP=-1.6:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=false",'-ar','48000','mix.wav']); print(open('temps.json').read()[:300])
