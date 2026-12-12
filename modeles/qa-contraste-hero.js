// Contraste réel du texte de l'accueil sur la photo : node modeles/qa-contraste-hero.js /chemin/absolu/site [autre site ...]
// Masque le texte, mesure les pixels derrière chaque bloc (5e centile le plus clair) à 7 largeurs. Seuil : 4,5 (messages d'alerte sous 4,0).
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let bad=0;
for(const dir of process.argv.slice(2)){const mins=[];
 for(const w of [390,768,900,1024,1280,1600,1920]){const c=await b.newContext({viewport:{width:w,height:900},reducedMotion:'reduce'});const p=await c.newPage();await p.goto('file://'+dir+'/index.html');await p.waitForTimeout(300);
  const els=await p.evaluate(()=>[...document.querySelectorAll('.hero h1,.hero .lead,.hero .eyebrow,.hero .reass')].map(e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return {x:r.left,y:r.top+scrollY,w:r.width,h:r.height,col:cs.color}}));
  await p.addStyleTag({content:'.hero .txt *{color:transparent!important;text-shadow:none!important}.hero .txt .btn{visibility:hidden}'});
  const buf=(await p.screenshot({fullPage:true})).toString('base64');
  const r=await p.evaluate(async(a)=>{const [b64,els]=a;const i=new Image();i.src='data:image/png;base64,'+b64;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d');x.drawImage(i,0,0);const L=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};let worst=21;
   for(const e of els){const m=e.col.match(/[\d.]+/g).map(Number);const tl=.2126*L(m[0])+.7152*L(m[1])+.0722*L(m[2]);const d=x.getImageData(Math.max(0,e.x|0),e.y|0,Math.max(1,Math.min(e.w|0,i.width-(e.x|0))),Math.max(1,e.h|0)).data;const cr=[];for(let k=0;k<d.length;k+=16){const bl=.2126*L(d[k])+.7152*L(d[k+1])+.0722*L(d[k+2]);cr.push((Math.max(tl,bl)+.05)/(Math.min(tl,bl)+.05))}cr.sort((a,b)=>a-b);worst=Math.min(worst,cr[Math.floor(cr.length*.05)])}return worst},[buf,els]);
  mins.push(w+'px:'+r.toFixed(2));if(r<4.0)bad++;await c.close()}
 console.log(dir.split('/').pop(),mins.join(' '))}
await b.close();process.exit(bad?1:0)})()
