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

if(!souris||calme)return;
// 5. Bouton magnétique (desktop) : <a class="btn" data-magnet>Réserver</a> — 10 px max
document.querySelectorAll('[data-magnet]').forEach(b=>{
 b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;b.style.setProperty('--mx',x*20+'px');b.style.setProperty('--my',y*14+'px')});
 b.addEventListener('mouseleave',()=>{b.style.setProperty('--mx','0px');b.style.setProperty('--my','0px')})});
// 6. Halo sous la souris (desktop) : <div class="carte" data-spot>
document.querySelectorAll('[data-spot]').forEach(c=>c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--x',e.clientX-r.left+'px');c.style.setProperty('--y',e.clientY-r.top+'px')}));
})();
