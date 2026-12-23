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
let encre=0;
const teindre=(s,k=metier,i=encre)=>{const a=ENCRES[k][0].split(' '),b=ENCRES[k][i].split(' ');return String(s).replace(/#[0-9a-f]{6}/g,c=>b[a.indexOf(c)]||c)};
const feuille=$('.feuille'),champ=$('#nom-essai'),scene=$('.scene'),chips=$('.metiers');
let metier='restaurant';
const lien=()=>{const q=new URLSearchParams({nom:champ.value.trim(),metier});if(encre)q.set('encre',encre+1);return champ.value.trim()?'https://il4nstudio.netlify.app/?'+q:''};
chips.innerHTML=Object.entries(METIERS).map(([k,m])=>`<button type="button" data-m="${k}" aria-pressed="false">${m.t}</button>`).join('');

/* Le nom prend toute la place disponible, sans jamais couper un mot */
function caler(el,max,min,haut){
 const u=feuille.clientWidth/100; let n=max;
 for(;n>min;n-=.35){el.style.fontSize=n*u+'px'; if(el.scrollWidth<=el.clientWidth+1&&el.offsetHeight<=haut*u)break}
 el.style.overflowWrap=n<=min?'anywhere':'';
}
function calerTout(){caler($('.fl .nom'),17,3.6,23);caler($('.si .nom'),6.4,1.9,9.5);caler($('.ca .nom'),6.2,1.9,10);[[$('.enseigne'),44,410],[$('.petite'),46,178]].forEach(([e,n,l])=>{do e.style.fontSize=n+'px';while(e.getComputedTextLength()>l&&(n-=1)>8)})}
function dessiner(anime){
 const m=METIERS[metier],nom=champ.value.trim()||'Votre nom',dessin=teindre(m.m);
 for(const e of [feuille,scene]){[...e.style].forEach(k=>e.style.removeProperty(k));for(const k in m.v)e.style.setProperty(k,teindre(m.v[k]))}
 $('.fl').dataset.l=m.l;
 $$('.nom',feuille).forEach(e=>e.textContent=nom);
 $('.fl .motif').innerHTML=$('.si .motif').innerHTML=$('.motif-rue').innerHTML=dessin;
 $$('.enseigne').forEach(e=>e.textContent=nom);$('.petite').setAttribute('y',m.l=='bas'?212:52);
 $('.palettes').innerHTML=ENCRES[metier].map((p,i)=>`<button type="button" data-e="${i}" aria-pressed="${i==encre}" aria-label="Couleurs ${i+1}" style="--1:${p.split(' ')[0]};--2:${p.split(' ')[1]};--3:${p.split(' ')[2]||'#fff'}"></button>`).join('');
 $('#lien').value=lien();$('.epreuve').textContent=`Épreuve 1, ${nom}, ${new Date().toLocaleDateString('fr-FR',{day:'numeric',month:'long',year:'numeric'})}`;
 $('.si .motif').setAttribute('viewBox',m.l=='bas'?'0 -24 200 150':'0 100 200 150');
 $('.fl p').textContent=m.p;$('.si em').textContent=m.b;
 $('.si header b').textContent=nom.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+'.fr';
 $('.tampon span').textContent=champ.value.trim()||'Votre nom, votre accord';
 $('.encre').setAttribute('aria-label',`Aperçu pour « ${nom} », style ${m.t} : flyer, site internet et carte de visite`);
 $$('button',chips).forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==metier));
 const c=$('#commerce');if(!c.dataset.main)c.value=champ.value.trim();
 $('#metier').value=champ.value.trim()?m.t:'';
 calerTout();
 if(anime){feuille.classList.remove('tire');void feuille.offsetWidth;feuille.classList.add('tire')}
}
chips.addEventListener('click',e=>{const b=e.target.closest('button');if(b){metier=b.dataset.m;encre=0;dessiner(true)}});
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
dessiner(true);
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
const bon=new Map(),SEUL=['Flyer Start','Flyer Pro','Flyer Prestige'];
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
 $('.recap').hidden=!bon.size;$('.recap span').textContent=texte+'. Total : '+total+'.';
 $('.flot').hidden=!bon.size;$('.flot').textContent=$('.pouce a+a').textContent=bon.size?`Ma commande, ${euros(t)}`:'Demander un devis';
}
compter();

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
$$('figure button').forEach(b=>b.addEventListener('click',()=>{const i=$('img',b);$('img',dlg).src=i.src;$('img',dlg).alt=i.alt;dlg.showModal()}));
dlg.addEventListener('click',()=>dlg.close());

/* ---------- Envoi (Netlify Forms) ---------- */
const f=$('form[name=demande-flyer]'),etat=$('.etat');
f.addEventListener('submit',async e=>{
 e.preventDefault();const b=$('button',f);b.disabled=true;etat.className='etat';etat.textContent='Envoi en cours…';
 try{
  const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()});
  if(!r.ok)throw 0;
  f.reset();bon.clear();compter();etat.className='etat oui';etat.textContent='C’est envoyé. Je vous réponds par e-mail.';
 }catch{etat.className='etat non';etat.textContent='L’envoi n’a pas marché. Appelez-moi au 06 10 55 71 25 ou réessayez.'}
 b.disabled=false;
});
}
