import subprocess,numpy as np,soundfile as sf,json
SR=48000;P=[('q_1_0.wav',.08),('r_1_0.wav',2.2),('voix/e15_10_1.wav',3.8),('voix/e15_4_1.wav',6.6),('q_3_1.wav',8.72),('voix/lib1.wav',11.2)]
CH="highpass=f=80,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.2:g=-2,deesser=i=0.3:m=0.5:f=0.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=4,equalizer=f=10000:t=h:w=2000:g=1.5,alimiter=limit=0.89"
out=np.zeros(15*SR,np.float32);end=0;V=[]
for i,(p,a) in enumerate(P):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',p,'-af','atempo=1.06','-ac','1','-ar',str(SR),'t.wav'],check=True);x,_=sf.read('t.wav');x=x.astype(np.float32)
    n=int(.02*SR);e=np.array([np.sqrt((x[k:k+n]**2).mean()) for k in range(0,len(x)-n,n)]);on=np.where(e>max(.012,e.max()*.06))[0]
    x=x[max(0,on[0]*n-int(.03*SR)):min(len(x),(on[-1]+1)*n+int(.09*SR))];f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f*4:]*=np.linspace(1,0,f*4);x*=.11/np.sqrt((x[np.abs(x)>.02]**2).mean())
    t=max(a,end+.12);s=int(t*SR);out[s:s+len(x)]+=x;end=t+len(x)/SR;V.append((round(t,2),round(end,2)))
sf.write('vo_raw.wav',np.clip(out,-.98,.98),SR);subprocess.run(['ffmpeg','-loglevel','error','-y','-i','vo_raw.wav','-af',CH,'-ar',str(SR),'reel/audio/vo.wav'],check=True);print(V)
