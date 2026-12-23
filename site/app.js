{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const euros=n=>n+' €';

/* ---------- Aperçu : chaque métier a son dessin, ses couleurs, sa lettre ---------- */
const rond=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
const METIERS={
 restaurant:{t:'Restaurant',v:{'--b':'#e8432d','--t':'#fff3dc','--a':'#ffc42e','--at':'#3a1009','--sb':'#fff3dc','--st':'#3a1009','--cb':'#23402f','--ct':'#fff3dc','--f':'Fraunces','--fw':700},l:'bas',
  p:'À table, midi et soir.',b:'Réserver une table',d:'#ffc42e',
  m:`<g transform="translate(0 -42)"><circle cx="100" cy="92" r="82" fill="#fff3dc"/><circle cx="100" cy="92" r="59" fill="#ffc42e"/><path d="M100 33a59 59 0 0 1 0 118z" fill="#23402f"/><circle cx="82" cy="74" r="11" fill="#e8432d"/><circle cx="70" cy="104" r="11" fill="#e8432d"/><circle cx="90" cy="124" r="11" fill="#e8432d"/><path d="M118 62c22 6 26 40 4 60-16-18-18-42-4-60z" fill="#8fb35c"/></g>`},
 coiffure:{t:'Coiffure',v:{'--b':'#f7b5c8','--t':'#3b0d2e','--a':'#3b0d2e','--at':'#ffe3ea','--sb':'#fff','--st':'#3b0d2e','--cb':'#3b0d2e','--ct':'#ffd3de','--f':'Jost','--fw':600,'--ls':'-.045em'},l:'haut',
  p:'Coupe, couleur, coiffage.',b:'Prendre rendez-vous',
  m:`<g transform="translate(0 6)">`+rond(9,i=>`<path d="M${-30+i*4} ${300-i*3}C${10+i*10} ${120+i*7} ${70+i*13} ${250-i*4} ${84+i*15} ${150+i*6}S${190+i*4} ${60+i*17} ${240} ${96+i*20}" fill="none" stroke="${['#d8284f','#3b0d2e','#ff7f5c'][i%3]}" stroke-width="11"/>`)+`</g>`},
 artisan:{t:'Artisan',v:{'--b':'#ff7a1a','--t':'#13202f','--a':'#ff7a1a','--at':'#13202f','--sb':'#13202f','--st':'#fff','--cb':'#13202f','--ct':'#fff','--f':'Barlow','--fw':800,'--tt':'uppercase','--ls':'-.01em','--lh':'.88'},l:'haut',
  p:'Travaux et rénovation.',b:'Demander un devis',
  m:`<g transform="translate(0 -18)"><path d="M0 206 100 128l100 78v84H0z" fill="#13202f"/>`+rond(4,r=>rond(5,c=>`<rect x="${c*44-(r%2)*22+2}" y="${214+r*19}" width="40" height="15" fill="${(r+c)%4==1?'#fff':'#ff7a1a'}"/>`))+'</g>'},
 boutique:{t:'Boutique',v:{'--b':'#b9dcff','--t':'#12285c','--a':'#e0304a','--at':'#fff','--sb':'#fff','--st':'#12285c','--cb':'#e0304a','--ct':'#fff','--f':'Archivo','--fw':850,'--fs':'72%','--ls':'-.03em','--lh':'.88'},l:'bas',
  p:'Nouvelle collection en vitrine.',b:'Voir la boutique',
  m:`<g transform="translate(20 -18) scale(.8)"><rect x="26" y="62" width="148" height="112" fill="#fff"/><path d="M52 174v-52a28 28 0 0 1 56 0v52z" fill="#12285c"/><rect x="122" y="92" width="38" height="46" fill="#ffc42e"/>`+rond(7,i=>`<path d="M${16+i*24} 22h24v44a12 12 0 0 1-24 0z" fill="${i%2?'#fff':'#e0304a'}"/>`)+'</g>'},
 bienetre:{t:'Bien-être',v:{'--b':'#d9ead0','--t':'#1d4637','--a':'#1d4637','--at':'#eef6e9','--sb':'#f6faf3','--st':'#1d4637','--cb':'#1d4637','--ct':'#d9ead0','--f':'Cormorant','--fw':600,'--ls':'-.02em','--lh':'.9'},l:'haut',
  p:'Un moment pour vous.',b:'Réserver un soin',
  m:`<g transform="translate(100 178) scale(.74)">`+rond(12,i=>`<ellipse cx="0" cy="-58" rx="17" ry="50" transform="rotate(${i*30})" fill="${i%2?'#7fb08c':'#f2a58b'}" opacity=".88"/>`)+`<circle r="19" fill="#1d4637"/></g>`},
 evenement:{t:'Événement',v:{'--b':'#1b0f45','--t':'#fff','--a':'#ffc42e','--at':'#1b0f45','--sb':'#1b0f45','--st':'#fff','--cb':'#ffc42e','--ct':'#1b0f45','--f':'Archivo','--fw':900,'--fs':'118%','--tt':'uppercase','--ls':'-.045em','--lh':'.9'},l:'bas',
  p:'Une date, un lieu, on vous attend.',b:'Je viens',
  m:rond(24,i=>`<path d="M100 74 ${100+260*Math.cos(i*Math.PI/12)} ${74+260*Math.sin(i*Math.PI/12)} ${100+260*Math.cos((i+.5)*Math.PI/12)} ${74+260*Math.sin((i+.5)*Math.PI/12)}z" fill="${i%2?'#ff4f7b':'#5536e0'}"/>`)+`<circle cx="100" cy="74" r="50" fill="#ffc42e"/><path d="M0 112q100-22 200 0v172H0z" fill="#1b0f45"/>`}
};
/* Trois jeux d'encres par métier : le 1er est celui du dessin, les autres remplacent couleur par couleur */
const ENCRES={
 restaurant:['#e8432d #fff3dc #ffc42e #3a1009 #23402f #8fb35c','#1f6f63 #fff6e0 #ff9d5c #10302b #b8321f #ffd97a','#2b3fbf #f1f5ff #ffb3a0 #0f1a5c #c23a24 #ffe08a'],
 coiffure:['#f7b5c8 #3b0d2e #ffe3ea #ffd3de #d8284f #ff7f5c','#bfe3dc #0e3a3f #e4f7f3 #cdeee7 #e8652e #f5b82e','#ffd24a #2a1a5e #fff3cf #ffe79e #7a4be8 #ff6b4a'],
 artisan:['#ff7a1a #13202f','#ffd02e #1c1c24','#7cc7f2 #14294d'],
 boutique:['#b9dcff #12285c #e0304a #ffc42e','#ffd3c2 #4a1230 #b5285a #ff9a3d','#cfeccb #123d33 #c0401e #ffd24a'],
 bienetre:['#d9ead0 #1d4637 #eef6e9 #f6faf3 #7fb08c #f2a58b','#e7ddf5 #3b2460 #f3edfb #faf7fd #a98bd6 #f3b06f','#fbd9c6 #6b2a1c #fdeee5 #fff8f4 #e08a63 #8fb8a0'],
 evenement:['#1b0f45 #ffc42e #ff4f7b #5536e0','#05302b #ff8a3d #ffd95c #0f8a6a','#3a0a1e #ffb6d0 #ff5a2e #b3154f']
};
/* ---------- L'affiche géante : un grand dessin par métier, le nom d'un bord à l'autre ---------- */
const poisson=(x,y,k,r,s=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k*s} ${k})"><path d="M190 14l28-22 28 26zM200 104l22 20 18-24z" fill="#ffc42e"/><path d="M0 58C46 8 220-6 338 48L416 8c-14 30-16 62 4 98L336 70C230 116 60 112 0 58z" fill="#fff3dc"/><path d="M0 58C46 8 220-6 338 48l78-40c-7 15-11 32-10 48L330 58C230 46 110 44 0 58z" fill="#ffc42e"/>${rond(7,i=>`<circle cx="${112+i*31}" cy="${29+Math.abs(i-2)*1.8}" r="4.6" fill="#3a1009"/>`)}<g fill="none" stroke="#3a1009" stroke-width="3.4" stroke-linecap="round">${rond(6,i=>`<path d="M${110+i*34} ${64-(i%2)*4}q13 13 0 26"/>`)}<path d="M82 27c18 20 18 46 2 68M4 62q16 8 30 6"/></g><circle cx="44" cy="50" r="13" fill="#fff"/><circle class="oeil" cx="45" cy="50" r="7" fill="#3a1009"/></g>`;
const rondelle=(x,y,r)=>`<g transform="translate(${x} ${y})"><g class="tourne"><circle r="${r}" fill="#ffc42e"/><circle r="${r*.88}" fill="#fff3dc"/>${rond(8,i=>`<path transform="rotate(${i*45})" d="M0-${r*.1}L${r*.28}-${r*.7}Q0-${r*.88}-${r*.28}-${r*.7}z" fill="#ffc42e"/>`)}</g></g>`;
/* Les petits détails posés autour du grand dessin */
const sel=(n,f)=>rond(n,i=>{const a=Math.abs(Math.sin(i*12.9)*43758.5)%1,b=Math.abs(Math.sin(i*78.2)*12543.1)%1;return f(a,b,i)});
const olive=(x,y,r)=>`<g transform="translate(${x} ${y}) rotate(${r})"><ellipse rx="40" ry="31" fill="#8fb35c"/><ellipse cx="-9" cy="-10" rx="16" ry="8" fill="#fff3dc" opacity=".45"/><circle cx="29" cy="2" r="11" fill="#e8432d" stroke="#3a1009" stroke-width="4"/></g>`;
const ciseaux=(x,y,k,r)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k})"><g class="lame"><path d="M-9 0L-26-190Q4-150 11 0z" fill="#fff"/><path d="M0 0L-32 74" stroke="#3b0d2e" stroke-width="17"/><ellipse cx="-48" cy="106" rx="30" ry="38" fill="none" stroke="#3b0d2e" stroke-width="17"/></g><g class="lame b"><path d="M9 0L26-190Q-4-150-11 0z" fill="#ffe3ea"/><path d="M0 0L32 74" stroke="#d8284f" stroke-width="17"/><ellipse cx="48" cy="106" rx="30" ry="38" fill="none" stroke="#d8284f" stroke-width="17"/></g><circle r="9" fill="#3b0d2e"/></g>`;
const truelle=(x,y,k,r)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k})"><path d="M0-170L78-10Q0 26-78-10z" fill="#fff"/><path d="M0-170L78-10Q40 8 0 8z" fill="#c9d3dd"/><path d="M-60-20Q-30-62 4-48T62-24Q0 14-60-20z" fill="#ff7a1a"/><path d="M0 6v34q0 18 22 18" fill="none" stroke="#c9d3dd" stroke-width="13"/><rect x="18" y="42" width="120" height="33" rx="16" fill="#ff7a1a" stroke="#13202f" stroke-width="7"/></g>`;
const abeille=(x,y,k)=>`<g transform="translate(${x} ${y}) scale(${k})"><path d="M-250 96C-190 20-150 130-96 66S-60-10-40 6" fill="none" stroke="#1d4637" stroke-width="5" stroke-dasharray="3 15" stroke-linecap="round"/><ellipse cx="-4" cy="-34" rx="19" ry="33" fill="#f6faf3" transform="rotate(-24)"/><ellipse cx="17" cy="-33" rx="19" ry="33" fill="#f6faf3" transform="rotate(16)"/><ellipse rx="45" ry="30" fill="#ffc42e"/><path d="M-19-27v54M2-30v60M22-26v52" stroke="#1d4637" stroke-width="10"/><circle cx="34" cy="-6" r="4.500" fill="#1d4637"/><path d="M38-20q8-18 20-20" fill="none" stroke="#1d4637" stroke-width="4"/></g>`;
const DETAILS={
 restaurant:h=>(h?olive(590,300,20)+olive(690,250,-30):olive(1190,120,18)+olive(1290,80,-28)+olive(560,250,40))+sel(26,(a,b,i)=>`<rect x="${a*(h?900:1600)}" y="${200+b*(h?800:520)}" width="7" height="7" transform="rotate(${i*31} ${a*(h?900:1600)} ${200+b*(h?800:520)})" fill="#fff3dc"/>`),
 coiffure:h=>h?ciseaux(230,420,1.05,-32):ciseaux(1450,330,1.250,24),
 artisan:h=>h?truelle(640,330,1.150,34):truelle(1290,350,1.200,38),
 boutique:h=>`<g transform="translate(${h?450:1130} ${h?560:500}) scale(${h?2.3:2.15})"><g class="balance"><path d="M-52-188L-4-6M52-188L4-6M62 206h26M-88 206h26" fill="none" stroke="#fff" stroke-width="2.400" stroke-dasharray="7 6"/><g class="etiquette"><path d="M108-140Q128-104 122-76" fill="none" stroke="#12285c" stroke-width="3"/><path d="M106-78l16-13 16 13v58h-32z" fill="#ffc42e"/><circle cx="122" cy="-77" r="4" fill="#12285c"/><path d="M113-58h18M113-48h18M113-38h11" stroke="#12285c" stroke-width="3.600"/></g></g></g>`,
 bienetre:h=>(h?abeille(700,300,1):abeille(1400,170,1.200)+abeille(1500,600,.8))+sel(7,(a,b)=>{const x=h?120+a*660:640+a*820,y=h?270+b*560:130+b*560;return`<path d="M${x} ${y}q15 22 0 34q-15-12 0-34z" fill="#f6faf3"/>`}),
 evenement:h=>sel(46,(a,b,i)=>{const x=a*(h?900:1600),y=b*(h?1000:640);return`<path transform="translate(${x} ${y}) rotate(${i*47})" d="${i%3?'M-12-7h24v14h-24z':'M0-12a12 12 0 1 0 .1 0z'}" fill="${['#ffc42e','#fff','#ff4f7b','#5536e0'][i%4]}" stroke="#1b0f45" stroke-width="3"/>`})
};
const AFFICHES={
 restaurant:{n:'Pampille',c:'#fff3dc',o:'#3a1009',d:(L,H,h)=>h?rondelle(90,470,150)+rondelle(800,1010,190)+`<g class="nage">${poisson(850,210,2.6,-30,-1)}</g>`:rondelle(840,-10,190)+rondelle(60,760,230)+`<g class="nage">${poisson(1525,10,3.75,-17,-1)}</g>`},
 coiffure:{n:'Ondine',c:'#3b0d2e',o:'#ffe3ea',d:(L,H,h)=>rond(9,i=>{const y=(h?250:130)+i*(h?68:66),c=['#d8284f','#ff7f5c','#ffe3ea','#3b0d2e'][i%4];return`<path class="meche" style="--n:${i}" d="M${L+60} ${y}H${L*.7}C${L*.5} ${y} ${L*.52} ${y-190} ${L*.32} ${y-150}S${L*.12} ${y+170} -80 ${y+60}" fill="none" stroke="${c}" stroke-width="${h?52:50}" pathLength="1"/>`})+`<g class="peigne"><path d="M${L*.74} ${h?170:50}h${h?70:90}v${h?760:760}h-${h?70:90}z" fill="#3b0d2e"/>${rond(10,i=>`<rect x="${L*.74-150}" y="${(h?170:50)+8+i*(h?81:81)}" width="160" height="17" rx="8" fill="#3b0d2e"/>`)}</g>`},
 artisan:{n:'Rocher',c:'#fff',o:'#13202f',d:(L,H,h)=>rond(9,r=>rond(h?7:11,c=>{const w=h?170:176,x=c*w-(r%2)*w/2,y=H-100-r*92;return`<rect class="brique" style="--n:${r*2+c%4}" x="${x}" y="${y}" width="${w-12}" height="80" fill="${(r*5+c*3)%11==1?'#fff':'#13202f'}"/>`}))},
 boutique:{n:'Céleste',c:'#fff',o:'#12285c',d:(L,H,h)=>`<g transform="translate(${h?450:1130} ${h?560:500}) scale(${h?2.3:2.15})"><g class="balance"><path d="M0-250v-18a16 16 0 1 0-16-16M-92-196L0-250 92-196" fill="none" stroke="#12285c" stroke-width="9" stroke-linecap="round"/><path d="M-60-210h120l72 40 44 270-52 12-30-120 34 300h-256l34-300-30 120-52-12 44-270z" fill="#e0304a"/><path d="M-60-210L0-70 60-210l40 22L0 30-100-188z" fill="#12285c"/><path d="M0 30v262" stroke="#12285c" stroke-width="7"/>${rond(6,i=>`<circle cx="${i%2?26:-26}" cy="${62+(i>>1)*58}" r="12" fill="#ffc42e"/>`)}<path d="M-96 196h54v16h-54zM42 196h54v16H42z" fill="#12285c"/></g></g>`+(h?'':rond(9,i=>`<rect x="0" y="${i*104}" width="560" height="52" fill="#fff"/>`))},
 bienetre:{n:'Camomille',c:'#1d4637',o:'#f6faf3',d:(L,H,h)=>`<g transform="translate(${h?450:1010} ${h?560:450})"><g class="tourne lent">${rond(14,i=>`<ellipse class="petale" style="--n:${i}" cy="-${h?390:420}" rx="${h?96:104}" ry="${h?290:310}" transform="rotate(${i*360/14})" fill="${i%2?'#7fb08c':'#f2a58b'}"/>`)}</g><circle r="${h?150:165}" fill="#1d4637"/>${rond(16,i=>`<circle cx="${Math.cos(i*2.4)*Math.sqrt(i)*30}" cy="${Math.sin(i*2.4)*Math.sqrt(i)*30}" r="9" fill="#f2a58b"/>`)}</g>`},
 evenement:{n:'Le Grand Bal',c:'#ffc42e',o:'#1b0f45',d:(L,H,h)=>{const x=h?450:1130,y=h?500:330;return`<g transform="translate(${x} ${y})"><g class="tourne lent">${rond(16,i=>`<path transform="rotate(${i*22.5})" d="M0 0L-270-1500H270z" fill="${i%2?'#ff4f7b':'#5536e0'}"/>`)}</g><g class="balance"><circle r="${h?330:350}" fill="#ffc42e"/><g fill="#1b0f45"><ellipse class="oeil" cx="-110" cy="-110" rx="38" ry="54"/><ellipse class="oeil" cx="110" cy="-110" rx="38" ry="54"/><path d="M-210 20a210 210 0 0 0 420 0z"/></g><path d="M-92 184a130 90 0 0 1 184 0 210 210 0 0 1-184 0z" fill="#ff4f7b"/></g></g>`}}
};
let encre=0;
const teindre=(s,k=metier,i=encre)=>{const a=ENCRES[k][0].split(' '),b=ENCRES[k][i].split(' ');return String(s).replace(/#[0-9a-f]{6}/g,c=>b[a.indexOf(c)]||c)};
const feuille=$('.feuille'),champ=$('#nom-essai'),scene=$('.scene'),chips=$('.metiers');
let metier='restaurant';
const choc=$('.choc'),fonds=$('.fonds'),boite=$('.geants'),calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
let vu='';
/* Plus grande taille de lettre qui tient dans la boîte */
function calerGeant(){
 const e=$$('.nomg',boite)[1],h=boite.clientHeight;let a=20,z=h*1.15;
 for(let i=0;i<11;i++){const m=(a+z)/2;e.style.fontSize=m+'px';(e.scrollWidth<=e.clientWidth+1&&e.offsetHeight<=h+1)?a=m:z=m}
 $$('.nomg',boite).forEach(x=>x.style.fontSize=a+'px');
}
function affiche(nom,m,i,frappe,x,y){
 choc.style.setProperty('--ph',$('.pupitre').offsetHeight+'px');
 const A=AFFICHES[m],h=fonds.clientWidth<fonds.clientHeight*1.05,L=h?900:1600,H=h?1100:900,cle=m+i+h;
 for(const k of [...choc.style])if(!['--x','--y','--ph'].includes(k))choc.style.removeProperty(k);
 for(const k in METIERS[m].v)choc.style.setProperty(k,teindre(METIERS[m].v[k],m,i));
 choc.style.setProperty('--nc',teindre(A.c,m,i));choc.style.setProperty('--no',teindre(A.o,m,i));
 if(cle!=vu){vu=cle;
  const f=document.createElement('div');f.className='fond';f.style.background=teindre(METIERS[m].v['--b'],m,i);
  f.innerHTML=`<svg viewBox="0 0 ${L} ${H}" preserveAspectRatio="xMidYMin slice">${teindre(A.d(L,H,h)+DETAILS[m](h),m,i)}</svg>`;
  const vieux=[...fonds.children];fonds.append(f);
  if(vieux.length&&!calme&&f.animate){const r=choc.getBoundingClientRect(),X=(x??r.left+r.width/2)-r.left,Y=(y??r.top+r.height*.55)-r.top,R=Math.hypot(Math.max(X,r.width-X),Math.max(Y,r.height-Y));
   f.animate([{clipPath:`circle(0px at ${X}px ${Y}px)`},{clipPath:`circle(${R}px at ${X}px ${Y}px)`}],{duration:560,easing:'cubic-bezier(.6,0,.2,1)'}).finished.finally(()=>vieux.forEach(v=>v.remove()))}
  else vieux.forEach(v=>v.remove());
 }
 let n=0;const total=[...nom].length;
 for(const e of $$('.nomg',boite)){n=0;e.replaceChildren(...nom.split(/\s+/).flatMap((mot,j)=>{const w=document.createElement('span');w.className='mot';for(const c of mot){const s=document.createElement('span');s.textContent=c;s.style.setProperty('--n',n++);if(frappe=='tout')s.className='tape';w.append(s)}if(frappe=='fin')w.lastChild&&j==nom.split(/\s+/).length-1&&(w.lastChild.className='tape',w.lastChild.style.setProperty('--n',0));return j?[' ',w]:[w]}))}
 boite.classList.toggle('jambe',/[gjpqyç,;]/.test(nom)&&!METIERS[m].v['--tt']);
 calerGeant();
}
const lien=()=>{const q=new URLSearchParams({nom:champ.value.trim(),metier});if(encre)q.set('encre',encre+1);return champ.value.trim()?'https://il4nstudio.netlify.app/?'+q:''};
chips.innerHTML=Object.entries(METIERS).map(([k,m])=>`<button type="button" data-m="${k}" aria-pressed="false">${m.t}</button>`).join('');

/* Le nom prend toute la place disponible, sans jamais couper un mot */
function caler(el,max,min,haut){
 const u=feuille.clientWidth/100; let n=max;
 for(;n>min;n-=.35){el.style.fontSize=n*u+'px'; if(el.scrollWidth<=el.clientWidth+1&&el.offsetHeight<=haut*u)break}
 el.style.overflowWrap=n<=min?'anywhere':'';
}
function calerTout(){caler($('.fl .nom'),17,3.6,23);caler($('.si .nom'),6.4,1.9,9.5);caler($('.ca .nom'),6.2,1.9,10);[[$('.enseigne'),44,410],[$('.petite'),46,178]].forEach(([e,n,l])=>{do e.style.fontSize=n+'px';while(e.getComputedTextLength()>l&&(n-=1)>8)})}
/* Par quoi commencer, selon le métier : une seule idée, avec les prix de la page */
const CONSEILS={
 restaurant:['un restaurant',['Menu de restaurant','Site internet'],'La carte en main à table, et en ligne avant de venir.'],
 coiffure:['un salon de coiffure',['Flyer Pro','Carte de visite'],'Le flyer comprend sa story Instagram. La carte part avec chaque rendez-vous.'],
 artisan:['un artisan',['Pack Artisan'],'Logo, cartes et plaquette d’un coup : de quoi laisser une trace après chaque chantier.'],
 boutique:['une boutique',['Pack Lancement 360°'],'Le flyer, trois visuels, une story et la bannière, dans le même style.'],
 bienetre:['un lieu de bien-être',['Site internet','Carte de visite'],'Vos soins et vos coordonnées en ligne, une carte à donner après la séance.'],
 evenement:['un événement',['Flyer Prestige'],'L’affiche A3 et la story sont comprises : inutile de les prendre à part.']
};
const enPromo=Date.now()<=Date.parse('2026-12-31T23:59:59+01:00');
const boutons=()=>CONSEILS[metier][1].map(n=>$$('.add[data-nom]').find(b=>b.dataset.nom==n));
function conseiller(){
 const [qui,noms,pourquoi]=CONSEILS[metier],c=$('.debut'),nom=champ.value.trim();
 const t=boutons().reduce((a,b)=>a+ +(enPromo&&b.dataset.promo||b.dataset.prix),0),pris=noms.every(n=>bon.has(n));
 $('.pour',c).textContent=(nom?nom+', pour ':'Pour ')+qui+', je commencerais par';
 $('.quoi',c).textContent=noms.join(' + ');$('.raison',c).textContent=pourquoi;
 $('button',c).textContent=pris?'C’est dans votre commande':`Ajouter, ${euros(t)}`;$('button',c).disabled=pris;
}
/* Le même message, prêt à partir par SMS ou par e-mail */
const bref=()=>{const n=champ.value.trim(),c=$('#commande').value;return`Bonjour Ilan,${n?` je suis ${n}`+($('#metier').value?` (${$('#metier').value.toLowerCase()})`:'')+'.':''} J’aimerais un devis${c?` pour : ${c}. Total : ${$('#total').value}`:''}.`};
const parSms=t=>'sms:+33610557125?&body='+encodeURIComponent(t);
const TITRE=document.title;
let intro=null,clic=null;
function dessiner(anime){
 const m=METIERS[metier],nom=champ.value.trim()||'Votre nom',dessin=teindre(m.m);
 for(const e of [feuille,scene,$('.contact'),$('.unites'),$('table'),$('footer')]){[...e.style].forEach(k=>e.style.removeProperty(k));for(const k in m.v)e.style.setProperty(k,teindre(m.v[k]))}
 $('.fl').dataset.l=m.l;
 $$('.nom',feuille).forEach(e=>e.textContent=nom);
 $('.fl .motif').innerHTML=$('.si .motif').innerHTML=$('.motif-rue').innerHTML=$('#mm').innerHTML=$('#mr g').innerHTML=dessin;
 {const v=champ.value.trim();document.title=v?v+', vu par il4n Studio':TITRE;$('.titulaire').textContent=(v||'Votre commerce')+', '+new Date().toLocaleDateString('fr-FR',{day:'numeric',month:'long',year:'numeric'})}
 $$('.enseigne').forEach(e=>e.textContent=nom);$('.petite').setAttribute('y',m.l=='bas'?212:52);
 $('.palettes').innerHTML=ENCRES[metier].map((p,i)=>`<button type="button" data-e="${i}" aria-pressed="${i==encre}" aria-label="Couleurs ${i+1}" style="--1:${p.split(' ')[0]};--2:${p.split(' ')[1]};--3:${p.split(' ')[2]||'#fff'}"></button>`).join('');
 $('#lien').value=lien();$('.epreuve').textContent=`Épreuve 1, ${nom}, ${new Date().toLocaleDateString('fr-FR',{day:'numeric',month:'long',year:'numeric'})}`;
 $('.si .motif').setAttribute('viewBox',m.l=='bas'?'0 -24 200 150':'0 100 200 150');
 $('.fl p').textContent=m.p;$('.si em').textContent=m.b;
 $('.si header b').textContent=nom.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+'.fr';
 {const v=champ.value.trim();$('.quand').textContent=v?v+', ':'';$('.on').textContent=(v?'on':'On')+' s’y met\u00a0?';if(metier=='boutique'&&!encre)[$('.contact'),$('footer')].forEach(e=>e.style.setProperty('--cb','#d2263f'))}
 {const v=champ.value.trim();$('.devis').textContent=v&&v.length<19?'Un devis pour '+v:'Demander un devis gratuit'}
 conseiller();
 $('.tampon span').textContent=champ.value.trim()||'Votre nom, votre accord';
 $('.encre').setAttribute('aria-label',`Aperçu pour « ${nom} », style ${m.t} : flyer, site internet et carte de visite`);
 $$('button',chips).forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==metier));
 const c=$('#commerce');if(!c.dataset.main)c.value=champ.value.trim();
 $('#metier').value=champ.value.trim()?m.t:'';
 calerTout();
 if(!intro)affiche(nom,metier,encre,anime?'tout':'fin',...(clic||[]));clic=null;
 if(anime){feuille.classList.remove('tire');void feuille.offsetWidth;feuille.classList.add('tire')}
}
chips.addEventListener('click',e=>{const b=e.target.closest('button');if(b){clic=e.detail?[e.clientX,e.clientY]:null;metier=b.dataset.m;encre=0;dessiner(true)}});
$('.palettes').addEventListener('click',e=>{const b=e.target.closest('button');if(b){encre=+b.dataset.e;dessiner(true);$(`[data-e="${encre}"]`).focus({preventScroll:true})}});
$('.copier').addEventListener('click',async e=>{const b=e.currentTarget,t='Copier le lien de mon aperçu';if(!lien()){b.textContent='Écrivez d’abord votre nom';champ.focus()}else try{await navigator.clipboard.writeText(lien());b.textContent='Lien copié'}catch{b.textContent=lien()}setTimeout(()=>b.textContent=t,2600)});
$$('.heure button').forEach(b=>b.addEventListener('click',()=>{$('.rue').classList.toggle('soir',b.dataset.h=='soir');$$('.heure button').forEach(x=>x.setAttribute('aria-pressed',x==b))}));
champ.addEventListener('input',()=>dessiner(false));
$('.essai').addEventListener('submit',e=>{e.preventDefault();champ.blur();dessiner(true);$('#apercu').scrollIntoView({block:'center'})});
$('#commerce').addEventListener('input',e=>e.target.dataset.main=1);
/* Lien personnalisé : /?nom=Chez+Nine&metier=restaurant */
const q=new URLSearchParams(location.search);
if(q.get('nom'))champ.value=q.get('nom').slice(0,40);
if(Object.hasOwn(METIERS,q.get('metier')||''))metier=q.get('metier');
if(/^[23]$/.test(q.get('encre')))encre=q.get('encre')-1;
/* À l'arrivée, sans nom dans le lien : six métiers défilent en quatre secondes, puis c'est à vous. Un geste suffit à l'arrêter. */
const suite=Object.keys(AFFICHES);
const finir=()=>{if(!intro)return;clearInterval(intro);intro=null;['pointerdown','keydown','wheel','touchstart'].forEach(t=>removeEventListener(t,finir));dessiner(true)};
if(!calme&&!champ.value&&!q.get('metier')&&!scrollY){let k=1;intro=1;
 affiche(AFFICHES.restaurant.n,'restaurant',0,'tout');
 intro=setInterval(()=>{if(document.hidden)return;if(k>=suite.length)return finir();const m=suite[k++];$$('button',chips).forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==m));const r=choc.getBoundingClientRect();affiche(AFFICHES[m].n,m,0,'tout',r.left+r.width*(k%2?.2:.8),r.top+r.height*(k%3?.3:.7))},720);
 ['pointerdown','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,finir,{passive:true}));
}
const bon=new Map();
dessiner(true);
let formeChoc=choc.clientWidth+'x'+choc.clientHeight;
new ResizeObserver(()=>{const f=choc.clientWidth+'x'+choc.clientHeight;if(f!=formeChoc){formeChoc=f;if(!intro)affiche(champ.value.trim()||'Votre nom',metier,encre)}}).observe(choc);
document.fonts?.ready.then(calerGeant);document.fonts?.addEventListener?.('loadingdone',calerGeant);
document.fonts?.ready.then(calerTout);document.fonts?.addEventListener?.('loadingdone',calerTout);
let large=feuille.clientWidth;
new ResizeObserver(()=>{if(feuille.clientWidth!=large){large=feuille.clientWidth;calerTout()}}).observe(feuille);

/* ---------- Offre de fin d'année : s'arrête toute seule le 31/12/2026 ---------- */
const promo=Date.now()<=Date.parse('2026-12-31T23:59:59+01:00');
if(promo){
 $$('.montant[data-promo]').forEach(e=>{e.innerHTML=`<s>${euros(e.dataset.prix)}</s>${euros(e.dataset.promo)}`});
 $$('[data-texte-promo]').forEach(e=>e.textContent=e.dataset.textePromo);
}

/* ---------- Bon de commande ---------- */
const SEUL=['Flyer Start','Flyer Pro','Flyer Prestige'];
$$('.etiq[data-promo] span').forEach(s=>{if(promo)s.textContent=euros(s.parentNode.dataset.promo)});
$$('button[data-nom]').forEach(b=>{b.dataset.txt=b.textContent;
 b.addEventListener('click',()=>{const n=b.dataset.nom;
  if(bon.has(n))bon.delete(n);else{
   if(SEUL.includes(n))SEUL.forEach(x=>bon.delete(x));
   bon.set(n,b.dataset.prix?+(promo&&b.dataset.promo||b.dataset.prix):null)}
  compter()})});
function compter(){
 $$('button.etiq').forEach(b=>b.setAttribute('aria-pressed',bon.has(b.dataset.nom)));
 $$('.add[data-nom]').forEach(b=>{const o=bon.has(b.dataset.nom);b.setAttribute('aria-pressed',o);b.textContent=o?'Retirer':b.dataset.txt;b.setAttribute('aria-label',b.textContent+' : '+b.dataset.nom)});
 const t=[...bon.values()].reduce((a,p)=>a+(p||0),0),dv=[...bon.values()].includes(null);
 const total=euros(t)+(dv?' + devis':'');
 $('.bon ul').replaceChildren(...[...bon].map(([n,p])=>{const l=document.createElement('li'),b=document.createElement('b');b.textContent=p==null?'devis':euros(p);l.append(n,b);return l}));
 $('.bon .vide').hidden=bon.size>0;$('.bon .plein').hidden=!bon.size;
 $('.bon .montant').textContent=euros(t);$('.bon .plus').hidden=!dv;
 const texte=[...bon].map(([n,p])=>n+(p==null?' (sur devis)':` (${euros(p)})`)).join(', ');
 $('#commande').value=texte;$('#total').value=bon.size?total:'';
 conseiller();$('#message').required=!bon.size;$('.libre').hidden=!bon.size;$('.sms').href=parSms(bref());
 $('.recap').hidden=!bon.size;$('.recap span').textContent=texte+'. Total : '+total+'.';
 $('.flot').hidden=!bon.size;$('.flot').textContent=$('.pouce a+a').textContent=bon.size?`Ma commande, ${euros(t)}`:'Demander un devis';
}
compter();
$('.debut button').addEventListener('click',()=>boutons().forEach(b=>bon.has(b.dataset.nom)||b.click()));
champ.addEventListener('input',()=>$('.sms').href=parSms(bref()));
$('.vouloir').addEventListener('click',()=>{const m=$('#message'),n=champ.value.trim();if(!m.value)m.value=`J’ai essayé l’aperçu sur votre site. J’aimerais la vraie version${n?' pour '+n:''}.`});

/* Imprimer seulement le bon ; Ctrl+P seul imprime la feuille de prix */
$('.imprimer').addEventListener('click',()=>{document.documentElement.classList.add('que-bon');print()});
addEventListener('afterprint',()=>document.documentElement.classList.remove('que-bon'));

/* Le bouton flottant s'efface quand le bon ou le formulaire est à l'écran */
const vus=new Set(),guet=new IntersectionObserver(v=>{v.forEach(e=>e.isIntersecting?vus.add(e.target):vus.delete(e.target));$('.flot').style.visibility=vus.size?'hidden':''});guet.observe($('.bon'));guet.observe($('#contact'));
/* Le soir, la rue s'allume toute seule */
{const h=new Date().getHours();if(h>=18||h<7)$('[data-h=soir]').click()}

/* Le tampon frappe quand on arrive dessus */
const tampon=$('.tampon');new IntersectionObserver((v,o)=>v.forEach(e=>{if(e.isIntersecting){tampon.classList.add('frappe');o.disconnect()}}),{threshold:.6}).observe(tampon);

/* ---------- Agrandir une création ---------- */
const dlg=$('dialog');
const grand=(s,a)=>{$('img',dlg).src=s;$('img',dlg).alt=a;dlg.showModal()};
$$('[data-grand]').forEach(b=>b.addEventListener('click',()=>grand(b.dataset.grand,b.dataset.alt)));
const dep=$('.depliant'),plie=$('[data-plie]'),carte=$('.carte3d');
const plier=f=>{dep.classList.toggle('ferme',f);plie.textContent=f?'Ouvrir':'Refermer'};
plie.addEventListener('click',()=>plier(!dep.classList.contains('ferme')));
$('[data-retourne]').addEventListener('click',()=>carte.classList.toggle('verso'));
$$('figure>button').forEach(b=>b.addEventListener('click',()=>{const i=$('img',b);$('img',dlg).src=i.src;$('img',dlg).alt=i.alt;dlg.showModal()}));
dlg.addEventListener('click',()=>dlg.close());

/* ---------- Envoi (Netlify Forms) ---------- */
const f=$('form[name=demande-flyer]'),etat=$('.etat');
f.addEventListener('submit',async e=>{
 e.preventDefault();const b=$('button',f);b.disabled=true;etat.className='etat';etat.textContent='Envoi en cours…';
 try{
  const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()});
  if(!r.ok)throw 0;
  const p=$('#nom').value.trim();f.reset();bon.clear();compter();etat.className='etat oui';etat.textContent=`C’est envoyé, merci ${p}. Je lis votre demande et je vous réponds par e-mail. C’est pressé ? Appelez-moi au 06 10 55 71 25.`;
 }catch{etat.className='etat non';const v=i=>$('#'+i).value.trim(),t=`${v('message')||bref()}\n${v('commande')?'Commande : '+v('commande')+'\n':''}${v('nom')}${v('commerce')?', '+v('commerce'):''}\n${v('email')} ${v('telephone')}`;
  const a=(h,x)=>{const e=document.createElement('a');e.href=h;e.textContent=x;return e};
  etat.replaceChildren('L’envoi n’a pas marché, mais votre message n’est pas perdu. Envoyez-le ',a('mailto:ilandasilva028@gmail.com?subject='+encodeURIComponent('Demande de devis')+'&body='+encodeURIComponent(t),'par e-mail'),' ou ',a(parSms(t),'par SMS'),', ou appelez-moi au 06 10 55 71 25.')}
 b.disabled=false;
});
}
