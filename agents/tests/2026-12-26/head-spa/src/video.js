// node src/video.js <dossier images> : 9 s à 20 images/s sur un écran de téléphone, puis ffmpeg
const {chromium}=require('playwright'),fs=require('fs'),{serveur}=require('./shot.js');
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
(async()=>{const s=await serveur(),b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await (await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1.5,isMobile:true,hasTouch:true})).newPage();
await p.goto(`http://127.0.0.1:${s.address().port}/?capture=1`);await p.waitForFunction('window.__pret');
await p.evaluate(()=>{for(let t=4;t<6;t+=.2)__rendu(0,t)});
let n=0;const img=async()=>p.screenshot({path:`${out}/${String(n++).padStart(4,'0')}.jpg`,quality:90,type:'jpeg'});
const passe=(t,a,z,x0,y0,x1,y1)=>t>=a&&t<z?[390*(x0+(x1-x0)*(t-a)/(z-a)),844*(y0+(y1-y0)*(t-a)/(z-a))]:null;
for(let i=0;i<130;i++){const t=i/20,d=passe(t,1.6,2.4,.95,.30,.25,.52)||passe(t,3.8,4.6,.15,.55,.80,.40)||passe(t,5,5.7,.3,.82,.75,.86);await p.evaluate(([t,d])=>__rendu(0,6+t,d),[t,d]);await img()}
await p.evaluate(()=>{scrollTo(0,innerHeight);for(let t=4;t<6;t+=.2)__rendu(1,t)});
for(let i=0;i<70;i++){const t=i/20,d=passe(t,1,2,.2,.45,.8,.62);await p.evaluate(([t,d])=>__rendu(1,6+t*1,d),[t,d]);await img()}
await b.close();s.close()})();
