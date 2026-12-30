"""Voix off (clone de la voix d'Ilan, avec son accord, réservée à ses vidéos). 0 €, tout en local.
Lancer avec /home/user/tts-env/bin/python :
  voix.py noter  <dossier-video> prise1.wav ...   → fidélité au texte, ressemblance avec sa vraie voix, vie de l'intonation
  voix.py caler  <dossier-video> prise1.wav …     → <dossier-video>/voix.wav (chaque phrase à son temps)
<dossier-video>/narration.json = [{"t":0.1,"max":1.6,"texte":"…"}, …] ; max = temps de fin à ne pas dépasser ;
"coupe":1.42 (facultatif) = durée maximum gardée, pour enlever un bout de mot en trop."""
import sys,json,re,os,subprocess,tempfile,unicodedata,difflib,numpy as np,soundfile as sf,librosa
SR=48000;RAC=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
mode,dos,prises=sys.argv[1],sys.argv[2],sys.argv[3:]
N=json.load(open(f'{dos}/narration.json'))
U='zero un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf'.split()
def let(n):
    if n<20:return U[n].replace('-',' ')
    if n==100:return 'cent'
    if 100<n<1000:c,r=divmod(n,100);return ((U[c]+' ') if c>1 else '')+'cent'+(' '+let(r) if r else '')
    if n>100:return str(n)
    d,u=divmod(n,10)
    if d in(7,9):d-=1;u+=10
    return {2:'vingt',3:'trente',4:'quarante',5:'cinquante',6:'soixante',8:'quatre vingt'}[d]+(' '+('et ' if u in(1,11) and d!=8 else '')+U[u].replace('-',' ') if u else '')
chif=lambda s:re.sub(r'\d+',lambda m:' '+let(int(m[0]))+' ',re.sub(r'(\d+) ?h\b',r'\1 heures',s))
nor=lambda s:[w for w in re.sub(r"[^a-z0-9]+",' ',''.join(c for c in unicodedata.normalize('NFD',chif(s.lower())) if unicodedata.category(c)!='Mn')).split()]
from faster_whisper import WhisperModel
asr=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
def mots(f):
    s,_=asr.transcribe(f,language='fr',word_timestamps=True);r=[]
    for x in s:
        for w in x.words:
            for m in nor(w.word):r.append((m,w.start,w.end))
    return r
cible=[(m,i) for i,p in enumerate(N) for m in nor(p['texte'])]
def aligne(f):
    W=mots(f);sm=difflib.SequenceMatcher(None,[c[0] for c in cible],[w[0] for w in W],autojunk=False);return W,sm
def parasites(f,W):  # sons forts là où aucun mot n'est reconnu (bafouillage du modèle)
    y,_=librosa.load(f,sr=16000);h=160;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);s=np.percentile(e,90)*.12;r=[]
    B=[0]+[t for w in W for t in(w[1],w[2])]+[len(y)/16000]
    for a,b in zip(B[::2],B[1::2]):
        z=e[int((a+.15)*100):int((b-.15)*100)]
        if b-a>.6 and (z>s).sum()>25:r.append((round(a,1),round(b,1)))
    return r
def serre(g,seuil,place):  # phrase trop longue : raccourcir ses silences internes (jamais sous 0,12 s), sans toucher aux mots
    h=240
    for garde in(.3,.22,.16,.12):
        if len(g)/SR<=place:break
        e=np.array([np.sqrt((g[i:i+h]**2).mean()) for i in range(0,len(g)-h,h)])<seuil*.8;r=[];i=0;prec=0
        while i<len(e):
            j=i
            while j<len(e) and e[j]:j+=1
            if (j-i)*h/SR>garde and i>0 and j<len(e):
                k=int(garde*SR/2);a,b=i*h+k,j*h-k;f=min(240,k);x=g[prec:a].copy();x[-f:]*=np.linspace(1,0,f);r.append(x);g[b:b+f]*=np.linspace(0,1,f);prec=b
            i=max(j,i+1)
        g=np.concatenate(r+[g[prec:]])
    return g
if mode=='noter':
    from chatterbox.models.voice_encoder import VoiceEncoder
    import torch;from huggingface_hub import hf_hub_download
    ve=VoiceEncoder();ve.load_state_dict(torch.load(hf_hub_download('ResembleAI/chatterbox','ve.pt'),map_location='cpu',weights_only=True));ve.eval()
    emb=lambda f:ve.embeds_from_wavs([librosa.load(f,sr=16000)[0]],sample_rate=16000,as_spk=True)
    def f0(f):
        y,_=librosa.load(f,sr=16000);p,v,_=librosa.pyin(y,fmin=65,fmax=450,sr=16000,hop_length=320);p=p[v&~np.isnan(p)];return np.median(p),12*np.std(np.log2(p/np.median(p)))
    ref=f'{RAC}/tiktok/narrateurs/voix-femme-ref.wav';er=emb(ref);print('vraie voix : %.0f Hz, vie %.1f demi-tons'%f0(ref))
    for f in prises:
        W,sm=aligne(f);e=emb(f);sim=float(np.dot(e,er)/np.linalg.norm(e)/np.linalg.norm(er));h,v=f0(f)
        print(f"{os.path.basename(f)} | texte {sm.ratio():.2f} | ressemblance {sim:.2f} | {h:.0f} Hz, vie {v:.1f} | {W[-1][2]:.1f} s | {'PARASITE '+str(parasites(f,W)) if parasites(f,W) else 'propre'} | {' '.join(w[0] for w in W)}",flush=True)
else:
    # plusieurs prises possibles (même voix) : chaque phrase est réécoutée SEULE, la mieux comprise et la mieux placée gagne
    D=json.load(open(f'{dos}/film.json'))['duree'] if os.path.exists(f'{dos}/film.json') else max(p['max'] for p in N)+1
    out=np.zeros(int(D*SR)+SR,np.float32);h=480;C=[[] for _ in N]
    for f in prises:
        W,sm=aligne(f);y,_=librosa.load(f,sr=SR);B=[[] for _ in N]
        for a,b,n in sm.get_matching_blocks():
            for k in range(n):B[cible[a+k][1]].append(W[b+k])
        en=np.sqrt(np.convolve(y**2,np.ones(h)/h,'same'));seuil=np.percentile(en,95)*.06
        for i,p in enumerate(N):
            if not B[i]:continue
            av=max([w[2] for w in W if w[2]<=B[i][0][1]+.01] or [0]);ap=min([w[1] for w in W if w[1]>=B[i][-1][1]+.05] or [len(y)/SR])
            lo=int(max(av,B[i][0][1]-.35)*SR);hi=int(min(ap+.05,len(y)/SR)*SR);on=np.where(en[lo:hi]>seuil)[0]
            if not len(on):continue
            deb=lo+on[0]-int(.03*SR);x=int((B[i][-1][1]+.12)*SR)  # fin = premier vrai silence après le dernier mot
            while x<hi and (en[x:x+int(.13*SR)]>seuil).any():x+=h//2
            g=y[max(0,deb):min(x+int(.07*SR),len(y))].copy();g=g[:int(p.get('coupe',99)*SR)];g=serre(g,seuil,p['max']-p['t']);s,_=asr.transcribe(librosa.resample(np.pad(g,int(.4*SR)),orig_sr=SR,target_sr=16000),language='fr');t=nor(' '.join(q.text for q in s))
            r=difflib.SequenceMatcher(None,''.join(nor(p['texte'])),''.join(t)).ratio();tp=max(1,len(g)/SR/(p['max']-p['t']))
            C[i].append((r-max(0,tp-1.05),r,tp,os.path.basename(f),g,' '.join(t)))
    for i,p in enumerate(N):
        _,ok,tp,nom,s,t=max(C[i],key=lambda c:c[0])
        if tp>1.01:
            a,b=tempfile.mktemp('.wav'),tempfile.mktemp('.wav');sf.write(a,s,SR);subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-af',f'atempo={min(tp,1.05):.4f}',b],check=True);s=sf.read(b,dtype='float32')[0]
        n=int(.012*SR);s[:n]*=np.linspace(0,1,n);s[-3*n:]*=np.linspace(1,0,3*n)
        r=np.sqrt((s[np.abs(s)>.01]**2).mean());s*=.12/r;k=int(p['t']*SR);out[k:k+len(s)]+=s[:len(out)-k]
        print(f"{p['t']:5.2f} → {p['t']+len(s)/SR:5.2f} (max {p['max']}) ×{tp:.2f}{'  TROP LONG' if tp>1.05 else ''}  {p['texte']}  [{nom} compris {ok:.2f} : {t}]  "+' '.join(f'{c[3]}={c[1]:.2f}/×{c[2]:.2f}' for c in C[i]),flush=True)
    t=tempfile.mktemp('.wav');sf.write(t,out[:int(D*SR)],SR)
    # micro proche, naturel : grave nettoyé, présence légère, compression douce, sifflantes adoucies
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-af','highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=2,deesser=i=0.25,acompressor=threshold=-21dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.85','-ar',str(SR),'-ac','1',f'{dos}/voix.wav'],check=True)
