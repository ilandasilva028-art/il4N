// Contrôle qualité d'un site généré : node modeles/qa.js dossier1 [dossier2 ...]
// Vérifie : erreurs console, débordement mobile, 1 seul h1, alt, ancres, fichiers liés, zones ≥ 44 px, contraste ≥ 4,5, attributs du formulaire Netlify, JSON-LD.
const {chromium}=require('playwright');const fs=require('fs');const dirs=process.argv.slice(2);
function lum(c){let m=c.match(/\d+(\.\d+)?/g).map(Number);if(c.startsWith('color(srgb'))m=m.map(v=>v*255);const [r,g,b]=m.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*r+.7152*g+.0722*b}
(async()=>{const b=await chromium.launch();let bad=0;
for(const dir of dirs){const t=dir.split('/').filter(Boolean).pop();const issues=[];
 for(const [w,h] of [[390,844],[1280,800]]){const p=await b.newPage({viewport:{width:w,height:h}});const errs=[];p.on('pageerror',x=>errs.push(x.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
  for(const pg of ['index','mentions-legales','confidentialite','merci']){await p.goto(`file://${dir}/${pg}.html`);await p.waitForTimeout(150);
   if(errs.length)issues.push(`${w} ${pg} erreurs: ${errs.join('|')}`);
   const o=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth);if(o)issues.push(`${w} ${pg} débordement horizontal`);
   const r=await p.evaluate(()=>{const o={};o.h1=document.querySelectorAll('h1').length;o.noalt=[...document.images].filter(i=>!i.hasAttribute('alt')).length;
    o.small=[...document.querySelectorAll('a.btn,button,input:not(.honey input),textarea,summary')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.height<44}).map(e=>e.tagName+':'+(e.textContent||e.name).slice(0,20));
    o.badlinks=[...document.querySelectorAll('a[href^="#"]')].filter(a=>a.getAttribute('href').length>1&&!document.querySelector(a.getAttribute('href'))).map(a=>a.href);
    const bg=getComputedStyle(document.body).backgroundColor;o.low=[];
    for(const e of document.querySelectorAll('p,h1,h2,h3,a,td,summary,label,small,span,div.eyebrow,em,b,li,blockquote')){if(!e.textContent.trim()||e.closest('.btn')||e.classList.contains('tbd'))continue;const c=getComputedStyle(e).color;{let hd=e;let hb='rgba(0, 0, 0, 0)';while(hd&&hb==='rgba(0, 0, 0, 0)'){hb=getComputedStyle(hd).backgroundColor;hd=hd.parentElement}o.low.push([c,hb==='rgba(0, 0, 0, 0)'?'rgb(255,255,255)':hb,e.tagName])}}
    o.t=document.title.length;return o});
   if(pg==='index'){if(r.h1!==1)issues.push(`h1=${r.h1}`);if(r.noalt)issues.push('img sans alt');if(r.badlinks.length)issues.push('ancres mortes '+r.badlinks);if(w===390&&r.small.length)issues.push('zones < 44px: '+[...new Set(r.small)].join(','));
    let worst=21;for(const [c,bg2] of r.low){const l1=lum(c),l2=lum(bg2);const cr=(Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);worst=Math.min(worst,cr)}if(worst<4.5)issues.push('contraste min '+worst.toFixed(2));else console.log(t,w,'contraste min',worst.toFixed(2),'titre',r.t,'car')}}
  await p.close()}
 // liens internes
 const html=fs.readFileSync(dir+'/index.html','utf8');for(const m of html.matchAll(/(?:href|src|action)="([^"#:]+?)"/g)){if(!/^(https?|mailto|tel)/.test(m[1])&&!fs.existsSync(dir+'/'+m[1]))issues.push('fichier manquant '+m[1])}
 const f=html.match(/<form[^>]*>/)[0];for(const k of ['name="demande"','data-netlify="true"','netlify-honeypot="bot-field"'])if(!f.includes(k))issues.push('form sans '+k);if(!html.includes('name="form-name" value="demande"'))issues.push('form-name manquant');
 JSON.parse(html.match(/ld\+json">(.*?)<\/script>/s)[1]);
 console.log(t,issues.length?'PROBLÈMES':'OK',issues);bad+=issues.length}
await b.close();process.exit(bad?1:0)})()
