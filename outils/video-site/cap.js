// Filme le vrai site image par image avec une horloge virtuelle (JS + animations CSS).
const {chromium}=require('playwright'),fs=require('fs');const FPS=60,B='http://localhost:8765/';
const INIT=()=>{let now=0,id=1;const T=new Map(),R=new Map(),A=new Map(),D0=new Date('2026-12-25T17:30:00+01:00').getTime();window.__v=false;
 const rP=performance.now.bind(performance),rR=requestAnimationFrame.bind(window),rS=setTimeout.bind(window),rI=setInterval.bind(window),cT=clearTimeout.bind(window),cR=cancelAnimationFrame.bind(window);
 performance.now=()=>now;Date.now=()=>D0+now;
 window.requestAnimationFrame=f=>{R.set(++id,f);return id};window.cancelAnimationFrame=i=>R.delete(i);
 window.setTimeout=(f,d=0,...a)=>{T.set(++id,{t:now+Math.max(0,+d||0),f:()=>f(...a)});return id};window.setInterval=(f,d,...a)=>{T.set(++id,{t:now+d,f:()=>f(...a),e:Math.max(1,d)});return id};
 window.clearTimeout=window.clearInterval=i=>T.delete(i);
 window.__step=async dt=>{const fin=now+dt;for(;;){let n=null;for(const[i,x]of T)if(x.t<=fin&&(!n||x.t<n[1].t))n=[i,x];if(!n)break;now=n[1].t;if(n[1].e)n[1].t+=n[1].e;else T.delete(n[0]);try{n[1].f()}catch(e){console.error(e)}await 0}now=fin;
  const rs=[...R.values()];R.clear();for(const f of rs)f(now);
  for(const a of document.getAnimations()){if(a.timeline!==document.timeline||a.playState=='finished'||a.playState=='idle')continue;let t=A.get(a);if(t===undefined){a.pause();t=a.currentTime||0}else t+=dt;A.set(a,t);const e=a.effect.getComputedTiming().endTime;if(t>=e&&e!==Infinity)a.finish();else a.currentTime=t}
  await new Promise(r=>rR(()=>r()))};
 window.__tap=(x,y)=>{const d=document.createElement('div');d.style.cssText=`position:fixed;left:${x-27}px;top:${y-27}px;width:54px;height:54px;border-radius:50%;background:rgba(255,255,255,.55);border:3px solid #111018;z-index:99999;pointer-events:none`;document.documentElement.append(d);d.animate([{transform:'scale(1.7)',opacity:0},{transform:'scale(.8)',opacity:1,offset:.35},{transform:'scale(1.5)',opacity:0}],{duration:460,easing:'ease-out'}).finished.then(()=>d.remove())}};
const ez=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
(async()=>{const b=await chromium.launch();
const film=async(nom,url,n,prep,script)=>{const d='f/'+nom;fs.mkdirSync(d,{recursive:true});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2.2,hasTouch:true,isMobile:true});p.on('pageerror',e=>console.log(nom,'ERR',e.message));await p.addInitScript(INIT);await p.goto(B+url);await p.addStyleTag({content:'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});await p.evaluate(()=>document.fonts.ready);
 const y=q=>p.evaluate(q=>{const r=document.querySelector(q).getBoundingClientRect();return r.top+scrollY},q);
 const tap=async(q,i=0)=>{const l=p.locator(q).nth(i),r=await l.boundingBox();await p.evaluate(([x,y])=>__tap(x,y),[r.x+r.width/2,r.y+r.height/2]);return()=>l.evaluate(e=>e.click())};
 const ctx={p,y,tap,go:(a,z,f,f0,f1)=>f>=f0&&f<=f1?p.evaluate(v=>scrollTo(0,v),a+(z-a)*ez((f-f0)/(f1-f0))):0};
 if(prep)await prep(ctx);for(let f=0;f<n;f++){await script(ctx,f);await p.evaluate(dt=>__step(dt),1000/FPS);await p.screenshot({path:`${d}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}await p.close();console.log(nom,n)};
const pas=async(p,n)=>{for(let i=0;i<n;i++)await p.evaluate(()=>__step(16.67))};
const mot='Chez Coco';let clk={};
const C={
 nom:()=>film('nom','?metier=restaurant',290,async c=>{await pas(c.p,90)},async(c,f)=>{const k=f/6-2;if(Number.isInteger(k)&&k>=0&&k<mot.length)await c.p.evaluate(v=>{const i=document.querySelector('#nom-essai');i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}))},mot.slice(0,k+1));
   for(const[a,m]of[[112,'coiffure'],[156,'artisan'],[200,'boutique']]){if(f==a){await c.p.evaluate(m=>{const s=document.querySelector('.metiers'),b=document.querySelector(`[data-m="${m}"]`);if(b)s.scrollLeft=b.offsetLeft-s.offsetLeft-(s.clientWidth-b.offsetWidth)/2},m);clk[a]=await c.tap(`.metiers [data-m="${m}"]`)}if(f==a+9)await clk[a]()}
   if(f==252)await c.tap('.portes a',0)}),
 site:()=>film('site','site-internet',300,async c=>{c.h=await c.y('.nuit')-84;await pas(c.p,70);await c.p.evaluate(v=>scrollTo(0,v-330),c.h)},async(c,f)=>{await c.go(c.h-330,c.h,f,0,34);if(f==262)await c.tap('.portes a',1)}),
 flyer:()=>film('flyer','flyers-menus',330,async c=>{await pas(c.p,30)},async(c,f)=>{if(f==296)await c.tap('.portes a',2)}),
 table:()=>film('table','flyers-menus',170,async c=>{c.h=await c.y('.table-f')-110;await c.p.evaluate(v=>scrollTo(0,v-420),c.h);await pas(c.p,20)},async(c,f)=>{await c.go(c.h-420,c.h,f,0,40);if(f==64)clk.t=await c.tap('.formules button',2).catch(()=>null);}),
 video:()=>film('video','video',330,async c=>{c.a=await c.y('.bobines')-10;c.b=await c.y('.esquisse')-92;await pas(c.p,60);await c.p.evaluate(v=>scrollTo(0,v),c.a);await pas(c.p,60)},async(c,f)=>{await c.go(c.a,c.b,f,62,112);if(f==128){await c.p.evaluate(()=>document.querySelectorAll('.pas button')[0].click())}if(f==150)await c.p.evaluate(()=>document.querySelectorAll('.pas button')[1].click());if(f==205)await c.p.evaluate(()=>document.querySelectorAll('.pas button')[2].click())})};
const q=process.argv.slice(2);await Promise.all(q.map(k=>C[k]()));await b.close()})()
