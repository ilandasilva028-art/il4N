# voix (v/paulA.wav, x1.05) + sons papier/ardoise calés sur les mots -> mix.wav
import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000; rn=np.random.default_rng(5)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','hugo/voix.wav','-af','anull','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
T=json.load(open('temps.json')); r=json.load(open('reperes.json')); DUR=T[-1][2]+.55; json.dump(DUR,open('duree.json','w')); N=int(DUR*SR); V=np.zeros(N); X=np.zeros(N)
j=0; n=min(len(a),N); V[j:j+n]=a[:n]*.13/np.sqrt(np.mean(a[np.abs(a)>.02]**2))
tt=lambda d:np.arange(int(d*SR))/SR; bp=lambda q,l,h:sosfilt(butter(2,[l,h],'band',fs=SR,output='sos'),q)
def put(t,q,g):
    j=int(t*SR); q=q[max(0,-j):]; j=max(0,j); n=min(len(q),N-j)
    if n>0: X[j:j+n]+=q[:n]*g
def clac(f,d=.09): x=tt(d); return (np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*2.3*x))*np.exp(-x*60)+.5*bp(rn.standard_normal(len(x)),1500,6000)*np.exp(-x*220)
def boum(f=95,d=.3): x=tt(d); return np.sin(2*np.pi*f*x*np.exp(-x*2))*np.exp(-x*16)+.35*bp(rn.standard_normal(len(x)),300,2200)*np.exp(-x*60)
def papier(d,l=500,h=3200): x=tt(d); return bp(rn.standard_normal(len(x)),l,h)*np.sin(np.pi*x/d)**2
put(.02,boum(),.34); put(.33,clac(330,.12),.14)
put(r['moi']-.12,papier(.5),.20); put(r['moi']+.16,boum(120),.22)
for k in range(5): put(r['moi']+.24+k*.07,clac(520+60*k,.07),.10)
put(r['bou']-.10,papier(.28,700,4000),.16)
for k in range(3): put(r['prod']-.10+k*.11,clac(300+40*k,.1),.15); put(r['prix']+.02+k*.09,clac(900+120*k,.05),.10)
put(r['pl']+.02,papier(.5,400,2600),.20); put(r['pl']+.44,boum(130,.25),.20)
put(r['tap'],clac(1250,.05),.16)
for k in (.13,):
    x=tt(.34); put(r['tap']+k,(np.sin(2*np.pi*440*x)+np.sin(2*np.pi*554*x))*(.6+.4*np.sin(2*np.pi*22*x))*np.sin(np.pi*x/.34)**.5,.022)
put(r['deux']-.10,papier(.3,300,1600),.14); put(r['deux']+.20,boum(80,.4),.44); put(r['deux']+.46,clac(300,.12),.12)
X+=bp(rn.standard_normal(N),120,500)*.003
# petit lit rythmé, très bas, en la mineur : pincements doux sur 2 temps/s
for k in range(int(DUR*2)):
    f=[220,261.6,329.6,261.6,196,246.9,293.7,246.9][k%8]; x=tt(.45); put(k*.5,(np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x))*np.exp(-x*9),.022)
Y=np.tanh((V+X*.62)*1.1); wavfile.write('brut_bas.wav',SR,(np.stack([Y,Y],1)/np.max(np.abs(Y))*.8*32767).astype('int16'))
j=subprocess.run(['ffmpeg','-hide_banner','-i','brut_bas.wav','-af','loudnorm=I=-14:TP=-1.6:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; g=-14-float(json.loads(j[j.rindex('{'):])['input_i'])
subprocess.run(['ffmpeg','-v','error','-y','-i','brut_bas.wav','-af',f'volume={g}dB,alimiter=limit=0.80:attack=2:release=60:level=false','-ar','48000','mix_bas.wav']); print('durée',DUR)
