/* node rendre.cjs <dossier-video> [--planche]  → final.mp4 + couverture.png (ou planche-contact seule) */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http'),{spawn,execFileSync}=require('child_process');
const dir=path.resolve(process.argv[2]),pl=process.argv.includes('--planche'),racine=path.resolve(__dirname,'..'),N=4;let FPS=60;
const tmp=path.join(dir,'.tmp');fs.rmSync(tmp,{recursive:true,force:true});fs.mkdirSync(tmp,{recursive:true});
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);
 if(u==='/page'){r.setHeader('content-type','text/html');const t3=fs.readFileSync(path.join(dir,'scene.js'),'utf8').includes('E3')?'<script src=/moteur/3d/three.js></script><script src=/moteur/3d/engine3d.js></script><script src=/moteur/3d/espace.js></script>':'';return r.end('<meta charset=utf8><canvas id=c width=1080 height=1920></canvas><script src=/moteur/engine.js></script><script src=/moteur/immeuble.js></script><script>window.MOTS='+(fs.existsSync(path.join(dir,'mots.json'))?fs.readFileSync(path.join(dir,'mots.json'),'utf8'):'null')+'</script>'+t3+'<script src=/scene.js></script>')}
 const f=u==='/scene.js'?path.join(dir,'scene.js'):path.join(racine,u);if(!f.startsWith(racine)||!fs.existsSync(f)){r.statusCode=404;return r.end()}
 if(f.endsWith('.js'))r.setHeader('content-type','text/javascript; charset=utf-8');fs.createReadStream(f).pipe(r)});
const ff=a=>execFileSync('ffmpeg',['-y','-v','error',...a],{stdio:'inherit'});
(async()=>{await new Promise(r=>srv.listen(0,r));const url=`http://127.0.0.1:${srv.address().port}/page`,b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const page=async()=>{const p=await b.newPage();p.on('console',m=>m.type()==='error'&&console.error(m.text()));p.on('pageerror',e=>{console.error('ERREUR',e.message);process.exit(1)});await p.goto(url);await p.evaluate(()=>pret);return p};
 const p0=await page(),film=await p0.evaluate(()=>({duree:FILM.duree,sons:FILM.sons,bpm:FILM.bpm,ambiance:FILM.ambiance,fps:FILM.fps,couv:FILM.couverture}));
 FPS=film.fps||60;
 const img=async(p,t,f,ty)=>fs.writeFileSync(f,Buffer.from((await p.evaluate(([t,ty])=>image(t,ty),[t,ty])).split(',')[1],'base64'));
 // --son : ne refait que le son (voix.wav comprise) sur l'image déjà rendue, en quelques secondes ; --voix f.wav --sortie f.mp4 pour comparer
 const arg=n=>{const i=process.argv.indexOf(n);return i>0?path.resolve(process.argv[i+1]):null};
 if(process.argv.includes('--son')){await b.close();srv.close();const vx=arg('--voix')||path.join(dir,'voix.wav'),so=arg('--sortie')||path.join(dir,'final.mp4');if(fs.existsSync(vx))film.voix=vx;fs.writeFileSync(`${tmp}/son.json`,JSON.stringify(film));execFileSync('python3',[path.join(__dirname,'son.py'),`${tmp}/son.json`,`${tmp}/son.wav`],{stdio:'inherit'});ff(['-i',path.join(dir,'final.mp4'),'-i',`${tmp}/son.wav`,'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,alimiter=limit=0.7:level=false','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',`${tmp}/o.mp4`]);fs.copyFileSync(`${tmp}/o.mp4`,so);fs.rmSync(tmp,{recursive:true});return console.log('OK son',so)}
 if(pl){const n=15;for(let i=0;i<n;i++)await img(p0,film.duree*i/(n-1)*.999,`${tmp}/p${String(i).padStart(2,'0')}.jpg`,'image/jpeg');ff(['-i',`${tmp}/p%02d.jpg`,'-vf','scale=400:-1,tile=5x3:padding=6','-frames:v','1',path.join(dir,'planche.jpg')]);await b.close();srv.close();fs.rmSync(tmp,{recursive:true});return}
 const tot=Math.round(film.duree*FPS);
 await Promise.all([...Array(N)].map(async(_,w)=>{const p=w?await page():p0;for(let i=w;i<tot;i+=N)await img(p,i/FPS,`${tmp}/f${String(i).padStart(5,'0')}.jpg`,'image/jpeg')}));
 await img(p0,film.couv??1,path.join(dir,'couverture.png'),'image/png');await b.close();srv.close();
 const vx=path.join(dir,'voix.wav');if(fs.existsSync(vx))film.voix=vx;fs.writeFileSync(`${tmp}/son.json`,JSON.stringify(film));execFileSync('python3',[path.join(__dirname,'son.py'),`${tmp}/son.json`,`${tmp}/son.wav`],{stdio:'inherit'});
 ff(['-framerate',FPS,'-i',`${tmp}/f%05d.jpg`,'-i',`${tmp}/son.wav`,'-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,alimiter=limit=0.7:level=false','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',path.join(dir,'final.mp4')].map(String));
 fs.rmSync(tmp,{recursive:true});console.log('OK',Math.round(process.uptime())+'s',path.join(dir,'final.mp4'))})();
