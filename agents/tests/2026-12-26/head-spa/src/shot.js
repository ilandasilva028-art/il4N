// node src/shot.js <dossier sortie> [poster]
const {chromium}=require('playwright'),path=require('path'),fs=require("fs"),http=require("http");
const dir=path.resolve(__dirname,'..'),out=path.resolve(process.argv[2]||"."),poster=process.argv[3]==='poster';if(require.main===module)fs.mkdirSync(out,{recursive:true});
exports.serveur=()=>new Promise(f=>{const s=http.createServer((q,r)=>{const u=q.url.split('?')[0],p=path.join(dir,u==='/'?'index.html':u);if(!fs.existsSync(p)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html; charset=utf-8','.woff2':'font/woff2','.webp':'image/webp'}[path.extname(p)]||''});r.end(fs.readFileSync(p))}).listen(0,'127.0.0.1',()=>f(s))});
if(require.main===module)(async()=>{const s=await exports.serveur(),b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const [nom,w,h,dpr] of [['tel',390,844,2],['ord',1440,900,1]]){
 const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:dpr,isMobile:w<700,hasTouch:w<700}),p=await c.newPage();
 p.on('console',m=>console.log(nom,m.text().slice(0,600)));p.on('pageerror',e=>console.log(e.message));
 await p.goto(`http://127.0.0.1:${s.address().port}/?capture=1${poster?'&poster=1':''}`);await p.waitForFunction('window.__pret',null,{timeout:20000});
 const joue=(i,t0,t1,doigt)=>p.evaluate(([i,t0,t1,d])=>{for(let t=t0;t<t1;t+=.3)__rendu(i,t);__rendu(i,t1)},[i,t0,t1,doigt]);
 if(poster){await p.addStyleTag({content:'.lieu,h1,.mot,h2,.gestes,.infos,.reserver,.pause{visibility:hidden!important}'});
  for(const [i,n] of [[0,'haut'],[1,'halo']]){await p.evaluate(i=>scrollTo(0,i*innerHeight),i);await joue(i,6,8);await p.screenshot({path:path.join(out,`${n}-${nom}.png`)})}
 }else{
  await joue(0,6,8);await p.screenshot({path:path.join(out,`haut-${nom}.png`)});
  // le doigt traverse les cheveux
  await p.evaluate(([w,h])=>{const g=w<700?[.92,.34,.34,.46]:[.9,.36,.55,.5];for(let k=0;k<=9;k++){const e=k/9;__rendu(0,8.2+k*.035,[w*(g[0]+(g[2]-g[0])*e),h*(g[1]+(g[3]-g[1])*e)])}__rendu(0,8.56)},[w,h]);
  await p.screenshot({path:path.join(out,`touche-${nom}.png`)});
  await p.evaluate(()=>scrollTo(0,innerHeight));await joue(1,6,8);await p.screenshot({path:path.join(out,`halo-${nom}.png`)});
 }
 await c.close()}
await b.close();s.close()})();
