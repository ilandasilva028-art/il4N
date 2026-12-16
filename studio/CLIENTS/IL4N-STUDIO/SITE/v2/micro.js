/* IL4N · micro-interactions premium — JS vanilla (~2 ko), tout est piloté par attributs data-*.
   Aucune animation ne bloque un clic : tout est en transitions CSS, donc interruptible. */
(()=>{
const calme=matchMedia('(prefers-reduced-motion: reduce)').matches;
const souris=matchMedia('(hover: hover) and (pointer: fine)').matches;

// 2. Onglets : <div data-onglets><button aria-selected="true">Entrées</button>…</div>
document.querySelectorAll('[data-onglets]').forEach(g=>{
 const fond=document.createElement('span');fond.className='onglet-fond';g.prepend(fond);
 const btns=[...g.querySelectorAll('button,[role=tab]')];
 const place=b=>{fond.style.width=b.offsetWidth+'px';fond.style.transform=`translateX(${b.offsetLeft}px)`};
 const actif=()=>btns.find(b=>b.getAttribute('aria-selected')==='true')||btns[0];
 btns.forEach(b=>b.addEventListener('click',()=>{btns.forEach(x=>x.setAttribute('aria-selected',x===b));place(b);
  g.dispatchEvent(new CustomEvent('onglet',{detail:b.dataset.cible||b.textContent.trim()}))}));
 fond.style.transition='none';place(actif());requestAnimationFrame(()=>fond.style.transition='');
 addEventListener('resize',()=>place(actif()));
});

// 3. Compteurs : <span data-compteur="25" data-suffixe=" ans">25 ans</span>  (valeur RÉELLE du client uniquement)
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;io.unobserve(e.target);
 const el=e.target,fin=parseFloat(el.dataset.compteur),dec=(el.dataset.compteur.split('.')[1]||'').length,suf=el.dataset.suffixe||'',pre=el.dataset.prefixe||'';
 if(calme){return}const t0=performance.now(),d=+(el.dataset.duree||1400);
 const pas=t=>{const k=Math.min(1,(t-t0)/d),v=fin*(1-Math.pow(1-k,3));el.textContent=pre+v.toLocaleString('fr-FR',{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf;if(k<1)requestAnimationFrame(pas)};
 requestAnimationFrame(pas)}),{threshold:.6});
document.querySelectorAll('[data-compteur]').forEach(el=>io.observe(el));

// 4 + 7. Dépliables : <div data-depliable><button data-bascule>Titre <span class="plus"></span></button><div class="depli"><div>…</div></div></div>
document.querySelectorAll('[data-depliable]').forEach(c=>{const b=c.querySelector('[data-bascule]')||c;
 b.setAttribute('aria-expanded',c.classList.contains('ouvert'));
 b.addEventListener('click',()=>{const o=c.classList.toggle('ouvert');b.setAttribute('aria-expanded',o)})});
// burger : <button data-menu aria-controls="nav"><span class="burger"><i></i><i></i><i></i></span></button>
document.querySelectorAll('[data-menu]').forEach(b=>b.addEventListener('click',()=>{const o=b.classList.toggle('ouvert');b.setAttribute('aria-expanded',o);
 const n=document.getElementById(b.getAttribute('aria-controls'));if(n)n.classList.toggle('ouvert',o)}));

// 9. Étapes : window.IL4N.etape(conteneur, index) → entre par la droite si on avance, par la gauche si on recule
window.IL4N={etape(cont,i){const et=[...cont.children],a=et.findIndex(x=>!x.hidden);if(i===a)return;
 et.forEach((x,k)=>{x.hidden=k!==i;x.classList.remove('etape-entre-droite','etape-entre-gauche')});
 void et[i].offsetWidth;et[i].classList.add(i>a?'etape-entre-droite':'etape-entre-gauche')}};

// 10. Tri / filtre animé (FLIP) : IL4N.flip(liste, ()=>{ …changer l'ordre ou masquer… })
window.IL4N.flip=(liste,changer)=>{const it=[...liste.children],avant=new Map(it.map(x=>[x,x.getBoundingClientRect()]));changer();
 if(calme)return;it.forEach(x=>{const a=avant.get(x),b=x.getBoundingClientRect();if(!b.width)return;const dx=a.left-b.left,dy=a.top-b.top;
  if(dx||dy)x.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:'none'}],{duration:350,easing:'cubic-bezier(.22,1,.36,1)'})})};

// 14–16. DÉFILEMENT : chaque [data-defile] reçoit --vp (0 = entre en bas, 1 = sort en haut) et --ve (entrée 0→1).
//  data-defile="parallaxe" (image dans un cadre overflow:hidden) · "zoom" · "trace" (SVG path pathLength="1") · "monte"
//  + barre de lecture : <div class="mi-lecture"></div>
const lect=document.querySelector('.mi-lecture'),defs=[...document.querySelectorAll('[data-defile]')];
if(calme){defs.forEach(e=>{e.style.setProperty('--vp',.5);e.style.setProperty('--ve',1)});if(lect)lect.style.setProperty('--p',0)}
else if(defs.length||lect){const vis=new Set(),vio=new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?vis.add(e.target):vis.delete(e.target)),{rootMargin:'20% 0px'});
 defs.forEach(e=>vio.observe(e));let att=0;
 const maj=()=>{att=0;const vh=innerHeight;
  if(lect){const h=document.documentElement.scrollHeight-vh;lect.style.setProperty('--p',h>0?(scrollY/h).toFixed(4):0)}
  vis.forEach(e=>{const r=e.getBoundingClientRect(),vp=(vh-r.top)/(vh+r.height),ve=(vh-r.top)/(vh*(+e.dataset.plage||.6));
   e.style.setProperty('--vp',Math.min(1,Math.max(0,vp)).toFixed(4));e.style.setProperty('--ve',Math.min(1,Math.max(0,ve)).toFixed(4))})};
 addEventListener('scroll',()=>{if(!att)att=requestAnimationFrame(maj)},{passive:true});addEventListener('resize',maj);
 vio.takeRecords();requestAnimationFrame(()=>requestAnimationFrame(maj))}

// 17. Titre qui se révèle mot par mot : <h2 data-mots>…</h2> (classe .vu ajoutée quand visible)
document.querySelectorAll('[data-mots]').forEach(t=>{let i=0;const w=document.createTreeWalker(t,NodeFilter.SHOW_TEXT),nodes=[];while(w.nextNode())nodes.push(w.currentNode);
 nodes.forEach(n=>{const f=document.createDocumentFragment();n.textContent.split(/([ \t\n\r]+)/).forEach(m=>{if(!m)return;if(/^[ \t\n\r]+$/.test(m)){f.append(m);return}
  const s=document.createElement('span');s.className='mot';s.style.setProperty('--i',i++);s.textContent=m;f.append(s)});n.replaceWith(f)});
 if(calme){t.classList.add('vu');return}
 const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){t.classList.add('vu');o.disconnect()}},{threshold:.4});o.observe(t)});

// 18. Avant / après : <div class="avant-apres" data-avant-apres><div class="aa-apres">…</div><div class="aa-avant">…</div></div>
//  glisser (souris / doigt) ou flèches du clavier ; petit mouvement d'invitation à la première apparition.
document.querySelectorAll('[data-avant-apres]').forEach(c=>{
 const r=document.createElement('input');Object.assign(r,{type:'range',min:0,max:100,value:50,className:'aa-range'});r.setAttribute('aria-label',c.dataset.libelle||'Comparer avant et après');
 const p=document.createElement('span');p.className='aa-poignee';p.setAttribute('aria-hidden','true');c.append(r,p);
 const set=v=>{v=Math.max(0,Math.min(100,v));c.style.setProperty('--pos',v+'%');r.value=v};set(50);
 const depuis=e=>{const b=c.getBoundingClientRect();set((e.clientX-b.left)/b.width*100)};let tire=false;
 c.addEventListener('pointerdown',e=>{if(e.target===r)return;tire=true;c.classList.add('tire');c.setPointerCapture(e.pointerId);depuis(e)});
 c.addEventListener('pointermove',e=>{if(tire)depuis(e)});
 const fin=()=>{tire=false;c.classList.remove('tire')};c.addEventListener('pointerup',fin);c.addEventListener('pointercancel',fin);
 r.addEventListener('input',()=>set(+r.value));
 if(calme)return;const o=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;o.disconnect();
  const t0=performance.now(),k=[[0,50],[450,36],[1000,64],[1450,50]];
  const anim=t=>{if(tire)return;const d=t-t0;let j=1;while(j<k.length-1&&d>k[j][0])j++;const[a,va]=k[j-1],[b,vb]=k[j],u=Math.min(1,Math.max(0,(d-a)/(b-a))),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;
   set(va+(vb-va)*e);if(d<k[k.length-1][0])requestAnimationFrame(anim)};setTimeout(()=>requestAnimationFrame(anim),300)},{threshold:.6});o.observe(c)});

// 19. Formulaire → WhatsApp : <button type="button" data-whatsapp="33600000000" data-intro="Bonjour, …">
//  reprend les champs remplis (libellé : valeur). Le numéro doit être un vrai WhatsApp du client (à faire confirmer).
document.querySelectorAll('[data-whatsapp]').forEach(b=>b.addEventListener('click',()=>{const f=b.closest('form'),l=[b.dataset.intro||'Bonjour,'];
 if(f)[...f.elements].forEach(el=>{if(!el.name||!el.value||/^(form-name|bot-field|subject)$/.test(el.name)||/^(hidden|file|submit|button)$/.test(el.type))return;
  let lib=el.dataset.libelle;if(!lib&&el.labels&&el.labels[0]){const c=el.labels[0].cloneNode(true);c.querySelectorAll('input,select,textarea,i,small').forEach(x=>x.remove());lib=c.textContent.replace(/\s+/g,' ').trim()}lib=lib||el.name;
  l.push(lib+' : '+el.value.trim())});
 open('https://wa.me/'+b.dataset.whatsapp.replace(/\D/g,'')+'?text='+encodeURIComponent(l.join('\n')),'_blank','noopener')}));

// 20. Envoi sans changer de page (Netlify Forms) : <form data-netlify="true" data-envoi …> + <div class="envoye" hidden>Merci…</div>
//  data-maquette : envoi simulé (maquette non publiée). Sans JS, le formulaire part normalement vers son action.
document.querySelectorAll('form[data-envoi]').forEach(f=>f.addEventListener('submit',async e=>{e.preventDefault();
 const msg=f.querySelector('.envoi-msg'),ok=f.querySelector('.envoye'),btn=f.querySelector('[type=submit]'),dire=t=>{if(msg)msg.textContent=t};
 let poids=0;[...f.querySelectorAll('input[type=file]')].forEach(i=>[...i.files].forEach(x=>poids+=x.size));
 if(poids>7.5e6){dire('Les photos sont trop lourdes (8 Mo maximum au total). Envoyez-en moins ou des plus légères.');return}
 if(btn){btn.disabled=true;btn.classList.add('envoi')}
 try{if(!f.hasAttribute('data-maquette')){const r=await fetch('/',{method:'POST',body:new FormData(f)});if(!r.ok)throw 0}
  else await new Promise(r=>setTimeout(r,700));
  [...f.children].forEach(x=>{if(x!==ok)x.hidden=true});if(ok){ok.hidden=false;ok.classList.add('etape-entre-droite');ok.focus&&ok.focus()}}
 catch(_){dire(f.dataset.erreur||"L'envoi n'a pas fonctionné. Appelez-nous directement.")}
 finally{if(btn){btn.disabled=false;btn.classList.remove('envoi')}}}));

if(!souris||calme)return;
// 5. Bouton magnétique (desktop) : <a class="btn" data-magnet>Réserver</a> — 10 px max
document.querySelectorAll('[data-magnet]').forEach(b=>{
 b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;b.style.setProperty('--mx',x*20+'px');b.style.setProperty('--my',y*14+'px')});
 b.addEventListener('mouseleave',()=>{b.style.setProperty('--mx','0px');b.style.setProperty('--my','0px')})});
// 6. Halo sous la souris (desktop) : <div class="carte" data-spot>
document.querySelectorAll('[data-spot]').forEach(c=>c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--x',e.clientX-r.left+'px');c.style.setProperty('--y',e.clientY-r.top+'px')}));
})();
