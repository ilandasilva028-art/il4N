#!/usr/bin/env python3
"""Monte la vidéo verticale 1080x1920 : habillage (fond + légendes + cadre) + plans enregistrés + musique."""
import subprocess as sp, json, os, sys, urllib.parse as up
ICI=os.path.dirname(os.path.abspath(__file__)); BRUT=sys.argv[1]; TMP=sys.argv[2]; SORTIE=sys.argv[3]
os.makedirs(TMP,exist_ok=True)
PLANS=[ # (clé, dossier brut, appareil, vitesse, sur-titre, titre, sous-titre)
 ('intro',None,None,None,'','','',2.6),
 ('p1','1-hero','ordi',1.25,'Ordinateur','Un site<br>qui réagit',"Le bouton attire la souris<br>et s'enfonce au clic",None),
 ('p2','2-services','ordi',1.6,'Ordinateur','Des services<br>vivants','Un halo orange suit la souris<br>sur chaque carte',None),
 ('p3','3-menu','ordi',1.4,'Ordinateur','Le menu suit<br>la lecture','Le trait glisse vers<br>la section affichée',None),
 ('p4','4-formulaire','ordi',1.8,'Ordinateur','Devis en<br>2 étapes',"Plus simple à remplir,<br>ça glisse dans le bon sens",None),
 ('p5','5-mobile-menu','tel',1.0,'Téléphone','Menu<br>tactile',"S'ouvre en douceur,<br>se referme tout seul",None),
 ('p6','6-mobile-appel','tel',1.5,'Téléphone','Toujours<br>joignable','Le bouton « Appeler »<br>arrive en défilant',None),
 ('fin',None,None,None,'','','',3.4),
]
# 1. habillages (Playwright)
js=[]
for i,(k,d,dev,v,sur,t,s,dur) in enumerate(PLANS):
    typ='intro' if k=='intro' else 'fin' if k=='fin' else 'plan'
    n=f'{i:02d} / 06' if typ=='plan' else ''
    q=up.urlencode({'t':t,'s':s,'sur':sur,'n':n,'dev':dev or '','type':typ})
    js.append((f'{TMP}/{k}_fond.png',q+'&couche=fond',False))
    if dev: js.append((f'{TMP}/{k}_devant.png',q+'&couche=devant',True))
script="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [o,q,t] of %s){await p.goto('file://%s/habillage.html?'+q);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:o,omitBackground:t})}await b.close()})()"%(json.dumps(js),ICI)
sp.run(['node','-e',script],check=True,env={**os.environ,'NODE_PATH':sp.check_output(['npm','root','-g'],text=True).strip()})
# 2. un clip par plan, 60 i/s
FPS=60; clips=[]; durs=[]
for k,d,dev,v,sur,t,s,dur in PLANS:
    out=f'{TMP}/{k}.mp4'
    if d is None:
        sp.run(['ffmpeg','-y','-v','error','-loop','1','-t',str(dur),'-i',f'{TMP}/{k}_fond.png','-vf',f'fps={FPS},format=yuv420p','-c:v','libx264','-crf','16','-preset','medium',out],check=True)
    else:
        x,y,w,h=(40,820,1000,625) if dev=='ordi' else (230,700,620,1056)
        dl=sum(float(l.split()[1]) for l in open(f'{BRUT}/{d}/liste.txt') if l.startswith('duration'))/v
        f=(f"[1:v]setpts=PTS/{v},fps={FPS},scale={w}:{h}:flags=lanczos[v];"
           f"[0:v][v]overlay={x}:{y}:shortest=1[a];[a][2:v]overlay=0:0:shortest=1,format=yuv420p")
        sp.run(['ffmpeg','-y','-v','error','-loop','1','-framerate',str(FPS),'-i',f'{TMP}/{k}_fond.png','-f','concat','-safe','0','-i',f'{BRUT}/{d}/liste.txt',
                '-loop','1','-framerate',str(FPS),'-i',f'{TMP}/{k}_devant.png','-filter_complex',f,'-c:v','libx264','-crf','16','-preset','medium','-r',str(FPS),'-t',f'{dl:.3f}',out],check=True)
    du=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out]))
    clips.append(out); durs.append(du); print(k,round(du,2),'s')
# 3. enchaînement en fondu (0,35 s)
X=.35; inp=[]; [inp.extend(['-i',c]) for c in clips]
f=''; prev='[0:v]'; off=0
for i in range(1,len(clips)):
    off+=durs[i-1]-X; lab=f'[x{i}]' if i<len(clips)-1 else '[vout]'
    f+=f"{prev}[{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}{lab};"; prev=lab
total=sum(durs)-X*(len(clips)-1)
sp.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',f.rstrip(';'),'-map','[vout]','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p',f'{TMP}/video.mp4'],check=True)
print('total',round(total,2))
# 4. musique : mesures du reel IL4N rallongées jusqu'à la durée, fondu de fin, -14 LUFS
import numpy as np, scipy.io.wavfile as w
sr,a=w.read('/home/user/il4n/reel/audio/music.wav'); a=a.astype(np.float64)/2**31
BAR=int(round(4*60/128*sr)); ordre=[0,1]+[2,3,4,5]*6+[6,7,8]; fd=int(sr*.004); out=[]
for i in ordre:
    m=a[i*BAR:(i+1)*BAR].copy(); m=np.pad(m,((0,BAR-len(m)),(0,0))) if len(m)<BAR else m
    m[:fd]*=np.linspace(0,1,fd)[:,None]; m[-fd:]*=np.linspace(1,0,fd)[:,None]; out.append(m)
mus=np.concatenate(out); N=int(total*sr); mus=mus[:N] if len(mus)>=N else np.pad(mus,((0,N-len(mus)),(0,0)))
fo=int(2.5*sr); mus[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
w.write(f'{TMP}/musique.wav',sr,(mus*0.8*2**31).astype(np.int32))
sp.run(['ffmpeg','-y','-v','error','-i',f'{TMP}/video.mp4','-i',f'{TMP}/musique.wav','-af','loudnorm=I=-14:TP=-2:LRA=9','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',SORTIE],check=True)
print('->',SORTIE)
