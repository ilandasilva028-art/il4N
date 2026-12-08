// rendu image par image du film → ffmpeg (vidéo muette), 1080×1920
const {chromium}=require('playwright');const path=require('path');const {spawn}=require('child_process');
const fps=+(process.argv[3]||60),out=process.argv[2];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'../film/index.html'));await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));await p.waitForTimeout(500);
const D=await p.evaluate(()=>DUREE);const n=Math.round(D*fps);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r',String(fps),out],{stdio:['pipe','inherit','inherit']});
const t0=Date.now();
for(let i=0;i<n;i++){await p.evaluate(t=>setTime(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:93});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
 if(i%120==0)console.log(i,'/',n,Math.round((Date.now()-t0)/1000)+'s');}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('fini',n,'images');})();
