// Enregistre le site qui bouge (CDP screencast, images horodatées) en plusieurs plans.
// Usage : NODE_PATH=$(npm root -g) node enregistrer.cjs <dossier_brut>
const {chromium,devices}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=path.resolve(process.argv[2]||'brut');const URL='file://'+path.resolve(__dirname,'../../SITE/index.html');
const CURSEUR=`(()=>{const c=document.createElement('div');c.id='faux-curseur';
c.innerHTML='<svg width="34" height="34" viewBox="0 0 24 24"><path d="M4 2l15 11-7 1 4 8-3 1-4-8-5 5z" fill="#111" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>';
c.style.cssText='position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transform:translate(-100px,-100px);transition:scale .15s';
const r=document.createElement('div');r.style.cssText='position:fixed;z-index:99998;pointer-events:none;width:60px;height:60px;margin:-30px 0 0 -30px;border-radius:50%;border:3px solid #c2662f;opacity:0';
addEventListener('DOMContentLoaded',()=>{document.body.append(c,r)});
addEventListener('mousemove',e=>{c.style.transform='translate('+(e.clientX-6)+'px,'+(e.clientY-4)+'px)'},true);
addEventListener('pointerdown',e=>{c.style.scale='.85';r.style.left=e.clientX+'px';r.style.top=e.clientY+'px';
 r.animate([{opacity:.9,transform:'scale(.3)'},{opacity:0,transform:'scale(1.4)'}],{duration:500,easing:'ease-out'})},true);
addEventListener('pointerup',()=>{c.style.scale='1'},true);
if(window.__tactile) c.style.display='none';})()`;
async function planTel(b,nom,ctx,action,R=.4){
 const c=await b.newContext(ctx);const p=await c.newPage();await p.addInitScript('window.__tactile=1');await p.addInitScript(CURSEUR);
 await p.goto(URL);await p.evaluate(()=>document.fonts.ready);const cdp=await c.newCDPSession(p);
 const dir=path.join(OUT,nom);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
 await cdp.send('Animation.enable');await cdp.send('Animation.setPlaybackRate',{playbackRate:R});
 const ts=[];let fin=false;const vw=ctx.viewport.width,vh=ctx.viewport.height;
 const boucle=(async()=>{while(!fin){const y=(await cdp.send('Runtime.evaluate',{expression:'scrollY',returnByValue:true})).result.value;
  const r=await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:92,optimizeForSpeed:true,clip:{x:0,y,width:vw,height:vh,scale:2}});
  fs.writeFileSync(path.join(dir,String(ts.length).padStart(5,'0')+'.jpg'),Buffer.from(r.data,'base64'));ts.push(Date.now()/1000)}})();
 global.LENT=1/R;await action(p);fin=true;await boucle;global.LENT=1;
 const d=ts.map((t,i)=>i<ts.length-1?(ts[i+1]-t)*R:1/30);
 fs.writeFileSync(path.join(dir,'liste.txt'),ts.map((t,i)=>`file '${String(i).padStart(5,'0')}.jpg'\nduration ${Math.max(d[i],.001).toFixed(4)}`).join('\n')+`\nfile '${String(ts.length-1).padStart(5,'0')}.jpg'\n`);
 console.log(nom,ts.length,'images, durée',d.reduce((a,b)=>a+b,0).toFixed(1)+'s');await c.close()}
global.LENT=1;
async function plan(b,nom,ctx,action){
 const c=await b.newContext(ctx);const p=await c.newPage();
 if(ctx.hasTouch) await p.addInitScript('window.__tactile=1');
 await p.addInitScript(CURSEUR);
 await p.goto(URL);await p.evaluate(()=>document.fonts.ready);
 const cdp=await c.newCDPSession(p);const dir=path.join(OUT,nom);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
 const imgs=[];cdp.on('Page.screencastFrame',async f=>{const n=imgs.length;fs.writeFileSync(path.join(dir,String(n).padStart(5,'0')+'.jpg'),Buffer.from(f.data,'base64'));
  imgs.push(f.metadata.timestamp);cdp.send('Page.screencastFrameAck',{sessionId:f.sessionId}).catch(()=>{})});
 const W=ctx.viewport.width*(ctx.deviceScaleFactor||1),H=ctx.viewport.height*(ctx.deviceScaleFactor||1);
 await cdp.send('Page.startScreencast',{format:'jpeg',quality:92,maxWidth:W,maxHeight:H,everyNthFrame:1});
 // petit ticker invisible pour forcer des images régulières même quand rien ne bouge
 await p.evaluate(()=>{const t=document.createElement('div');t.style.cssText='position:fixed;right:0;bottom:0;width:1px;height:1px;z-index:99999;pointer-events:none';document.body.append(t);let k=0;(function f(){t.style.background=k++%2?'rgba(0,0,0,.01)':'rgba(0,0,0,.02)';requestAnimationFrame(f)})()});
 const t0=Date.now();await action(p);
 await cdp.send('Page.stopScreencast');await new Promise(r=>setTimeout(r,300));
 const dur=imgs.map((t,i)=>i<imgs.length-1?imgs[i+1]-t:1/30);
 fs.writeFileSync(path.join(dir,'liste.txt'),imgs.map((t,i)=>`file '${String(i).padStart(5,'0')}.jpg'\nduration ${Math.max(dur[i],0.001).toFixed(4)}`).join('\n')+`\nfile '${String(imgs.length-1).padStart(5,'0')}.jpg'\n`);
 console.log(nom,imgs.length,'images',((Date.now()-t0)/1000).toFixed(1)+'s');await c.close();
}
const attendre=ms=>new Promise(r=>setTimeout(r,ms*global.LENT));
let pos={x:640,y:400};
async function aller(p,x,y,ms=900){const a={...pos},n=Math.max(2,Math.round(ms/16));for(let i=1;i<=n;i++){const k=i/n,e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;await p.mouse.move(a.x+(x-a.x)*e,a.y+(y-a.y)*e);await attendre(ms/n)}pos={x,y}}
async function versEl(p,sel,ms,dx=0,dy=0){const r=await p.locator(sel).first().boundingBox();await aller(p,r.x+r.width/2+dx,r.y+r.height/2+dy,ms)}
async function defiler(p,y,ms){await p.evaluate(([y,ms])=>new Promise(res=>{const a=scrollY,t0=performance.now();(function f(t){const k=Math.min(1,(t-t0)/ms),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;scrollTo(0,a+(y-a)*e);k<1?requestAnimationFrame(f):res()})(t0)}),[y,ms*global.LENT])}
const yDe=(p,sel,marge=0)=>p.evaluate(([s,m])=>document.querySelector(s).getBoundingClientRect().top+scrollY-m,[sel,marge]);
const ORDI={viewport:{width:1280,height:800},deviceScaleFactor:1.5};
const TEL={...devices['iPhone 13'],deviceScaleFactor:1};
(async()=>{const b=await chromium.launch();
// 1. arrivée + bouton magnétique + clic
await plan(b,'1-hero',ORDI,async p=>{pos={x:900,y:700};await p.mouse.move(pos.x,pos.y);await p.evaluate(()=>document.querySelectorAll('.hero .rev').forEach(e=>{e.style.transition='none';e.classList.remove('vu')}));await attendre(250);
 await p.evaluate(()=>document.querySelectorAll('.hero .rev').forEach((e,i)=>{e.style.transition='';setTimeout(()=>e.classList.add('vu'),i*250)}));await attendre(1700);
 await versEl(p,'.hero .ctas .btn-o',1200,-60,10);await versEl(p,'.hero .ctas .btn-o',500,30,-8);await versEl(p,'.hero .ctas .btn-o',500,-30,8);await attendre(300);
 await p.mouse.down();await attendre(160);await p.mouse.up();await attendre(200);await aller(p,1000,560,900);await attendre(500)});
// 2. services : halo + cartes
await plan(b,'2-services',ORDI,async p=>{await p.evaluate(()=>{document.querySelectorAll('.rev').forEach(e=>e.classList.add('vu'))});
 const y=await yDe(p,'#services',110);await p.evaluate(y=>scrollTo(0,y-500),y);pos={x:640,y:700};await p.mouse.move(640,700);await attendre(300);
 await defiler(p,y,1400);await attendre(200);
 await versEl(p,'.carte >> nth=0',900,-40,-30);await versEl(p,'.carte >> nth=0',700,60,40);
 await versEl(p,'.carte >> nth=1',800,0,-20);await versEl(p,'.carte >> nth=2',900,40,20);
 await versEl(p,'.carte >> nth=5',1000,-30,0);await versEl(p,'.carte.appel .btn',700,-20,0);await attendre(600)});
// 3. le menu suit la lecture
await plan(b,'3-menu',ORDI,async p=>{await p.evaluate(()=>{document.querySelectorAll('.rev').forEach(e=>e.classList.add('vu'))});
 pos={x:1180,y:600};await p.mouse.move(pos.x,pos.y);const ys=[];for(const s of ['#services','#methode','#realisations','#contact'])ys.push(await yDe(p,s,90));
 await p.evaluate(y=>scrollTo(0,y-300),ys[0]);await attendre(400);
 for(const y of ys){await defiler(p,y,1100);await attendre(650)}});
// 4. formulaire en 2 étapes
await plan(b,'4-formulaire',ORDI,async p=>{await p.evaluate(()=>{document.querySelectorAll('.rev').forEach(e=>e.classList.add('vu'))});
 const y=await yDe(p,'#contact',60);await p.evaluate(y=>scrollTo(0,y),y);pos={x:500,y:600};await p.mouse.move(500,600);await attendre(500);
 await versEl(p,'input[name=commune]',900);await p.mouse.down();await p.mouse.up();await p.keyboard.type('Sarrians',{delay:85});await attendre(250);
 await versEl(p,'textarea',700,-80,-20);await p.mouse.down();await p.mouse.up();await p.keyboard.type('Préparer le terrain pour une terrasse',{delay:45});await attendre(300);
 await versEl(p,'text=Continuer',800);await p.mouse.down();await attendre(140);await p.mouse.up();await attendre(1300);
 await versEl(p,'.retour',800);await p.mouse.down();await attendre(140);await p.mouse.up();await attendre(1100);
 await versEl(p,'text=Continuer',700);await p.mouse.down();await attendre(140);await p.mouse.up();await attendre(1200)});
// 5. mobile : menu burger
await planTel(b,'5-mobile-menu',TEL,async p=>{await attendre(1500);
 await p.tap('[data-menu]');await attendre(1400);await p.tap('#nav a[href="#services"]');await attendre(1800)});
// 6. mobile : défilement + bouton Appeler
await planTel(b,'6-mobile-appel',TEL,async p=>{await p.evaluate(()=>{document.querySelectorAll('.rev').forEach(e=>e.classList.add('vu'))});await attendre(500);
 const y=await yDe(p,'#methode',70);await defiler(p,y,2600);await attendre(500);
 await p.tap('[data-menu]');await attendre(900);await p.tap('[data-menu]');await attendre(1200)});
await b.close()})();
