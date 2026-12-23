/* Mouvement du site. Tout reste visible et utilisable sans ce fichier ou si le visiteur a demandé moins d'animations. */
(()=>{
if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
const un=s=>document.querySelector(s),tous=s=>[...document.querySelectorAll(s)];
const borne=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,doux=t=>t*t*(3-2*t);
const racine=document.documentElement,sheet=un('.feuille'),decor=un('.decor'),rue=un('.rue');
racine.classList.add('vivant');

/* ---------- Pause : un bouton arrête tout ce qui bouge en continu (règle d'accessibilité WCAG 2.2.2) */
{const mettre=()=>{const f=racine.classList.toggle('fige');tous('.pause').forEach(b=>{b.setAttribute('aria-label',f?'Relancer les animations':'Mettre les animations en pause');b.lastElementChild.textContent=f?'Animer':'Pause'})};
 [un('.choc'),un('footer .w')].forEach((z,i)=>{const b=document.createElement('button');b.type='button';b.className='pause';b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path class="p" d="M6 4h4v16H6zM14 4h4v16h-4z"/><path class="l" d="M7 4l13 8-13 8z"/></svg><span></span>';b.setAttribute('aria-label','Mettre les animations en pause');b.lastElementChild.textContent='Pause';b.addEventListener('click',mettre);i?z.insertBefore(b,un('footer p')):z.append(b)})}

/* ---------- 1. Le point du logo traverse la page : il finit les titres, devient le soleil, puis rentre dans le logo */
const point=document.createElement('div');point.className='voyageur';point.setAttribute('aria-hidden','true');document.body.append(point);
const astre=un('.astre');let ancres=[],vols=[],H=0,V=0,L=0,fini=-1;
const place=e=>{const r=e.getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+scrollY+r.height/2,r:r.width/2,w:r.width,h:r.height}};
const dansRue=(x,y,w=0)=>{const r=decor.getBoundingClientRect(),k=r.width/1200;return{x:r.left+x*k,y:r.top+scrollY+y*k,r:w*k,w:w*k}};
function mesurer(){
 V=innerHeight;L=racine.clientWidth;H=racine.scrollHeight;
 const A=[],titre=s=>{const e=un(s+' .pt');if(e)A.push({...place(e),e})};
 titre('.choc');titre('.accueil');titre('#rue');A.push({...dansRue(905,92,42),e:un('.astre')});
 titre('#offres');titre('#realisations');
 {const e=un('.geant'),r=e.getBoundingClientRect(),k=r.width/1935;A.push({x:r.left+(1874-60)*k,y:r.top+scrollY+(722-8)*k,r:117*k,e:un('.geant .point')})}
 titre('#ilan');titre('.bat');titre('#faq');
 {const r=un('footer .logo svg').getBoundingClientRect(),k=r.width/1935;A.push({x:r.left+(1874-60)*k,y:r.top+scrollY+(722-8)*k,r:117*k,e:null})}
 ancres=A.sort((a,b)=>a.y-b.y);fini=-1;
 mesurerVols();
}
const lisse={x:0,y:0,r:0,v:0,pret:false};
function viser(){
 const max=Math.max(1,H-V),s=scrollY,f=s+V*mix(.64,.985,doux(borne((s-(max-V))/V)));
 let i=ancres.length-1;while(i>0&&ancres[i].y>f)i--;
 const a=ancres[i],b=ancres[i+1];if(!b||f<=a.y)return{i,x:a.x,y:a.y,r:a.r,pose:true};
 const ecart=b.y-a.y,h=i?Math.min(200,ecart*.3):Math.max(Math.min(200,ecart*.3),Math.min(V*.64-a.y+40,ecart*.6)),t=borne((f-a.y-h)/(ecart-h));
 if(t<=0)return{i,x:a.x,y:a.y,r:a.r,pose:true};
 const petit=L>860?9:5,marge=ecart>420?L-(L>860?Math.max(22,(L-1240)/4):9):mix(a.x,b.x,.5),d=borne(260/ecart,.12,.42);
 const x=t<d?mix(a.x,marge,doux(t/d)):t>1-d?mix(marge,b.x,doux((t-1+d)/d)):marge;
 const r=t<d?mix(a.r,petit,doux(borne(t/d*3))):t>1-d?mix(petit,b.r,doux((t-1+d)/d)):petit;
 return{i,x,y:mix(a.y,b.y,t),r,pose:false,versSoleil:t>.5&&b.e===astre};
}

/* ---------- 2. Le flyer et le site se découpent de la feuille et partent dans la rue */
function mesurerVols(){
 const enc=un('.encre').getBoundingClientRect(),k=enc.width/100,oy=enc.top+scrollY;
 const de=(x,y,w)=>({x:enc.left+x*k,y:oy+enc.height*y/100,w:w*k});
 const f=un('.piece.fl'),s=un('.piece.si');
 const lot=[[f,de(31,45.05,50),dansRue(448,450,68),un('.cible-affiche'),-13,.62],[s,de(77.5,31.25,33),dansRue(763,465,18),un('.cible-tel'),16,.66]];
 vols=lot.map(([e,a,b,c,tour,bas],n)=>{const s0=Math.max(0,a.y-V*(L>860?.42:.5))+n*V*.07+20;return{e,a,b,c,tour,s0,s1:Math.max(s0+V*.35,b.y-V*bas)}});
}
function voler(){
 for(const v of vols){
  const p=borne((scrollY-v.s0)/(v.s1-v.s0)),q=doux(p),e=v.e.style;
  if(p===v.p)continue;v.p=p;
  const arc=Math.sin(Math.PI*p);
  e.translate=`${mix(0,v.b.x-v.a.x,q)+arc*L*.05}px ${mix(0,v.b.y-v.a.y,q)-arc*V*.05}px`;
  e.scale=mix(1,v.b.w/v.a.w,q);e.rotate=arc*v.tour+'deg';
  e.visibility=p<1?'':'hidden';v.e.classList.toggle('vole',p>0);
  if(p>=1&&!v.la){v.la=true;v.c.classList.add('la')}else if(p<1&&v.la!==false){v.la=false;v.c.classList.remove('la')}
 }
}

/* ---------- Une seule boucle, active seulement quand quelque chose bouge */
let tourne=false;
function image(){
 voler();
 const c=viser(),d=lisse;
 if(!d.pret||Math.abs(c.y-d.y)>V*1.6)Object.assign(d,{x:c.x,y:c.y,r:c.r,pret:true});
 const ox=d.x,oy=d.y;d.x+=(c.x-d.x)*.24;d.y+=(c.y-d.y)*.24;d.r+=(c.r-d.r)*.24;
 const reste=Math.hypot(c.x-d.x,c.y-d.y)+Math.abs(c.r-d.r),pose=c.pose&&reste<1.2;
 const vx=d.x-ox,vy=d.y-oy,v=Math.min(.38,Math.hypot(vx,vy)/90),ang=Math.atan2(vy,vx);
 point.style.transform=`translate(${d.x-100}px,${d.y-100}px) rotate(${ang}rad) scale(${d.r/100*(1+v)},${d.r/100*(1-v)})`;
 const n=c.pose&&!pose?c.i-1:c.i;
 if(n!==fini){ancres.forEach((a,i)=>a.e&&a.e.classList.toggle('la',i<=n));fini=n}
 point.classList.toggle('soleil',!!c.versSoleil||ancres[c.i].e===astre&&d.r>(L>860?14:8));
 point.classList.toggle('range',pose&&!!ancres[c.i].e);
 const y=d.y-scrollY;point.classList.toggle('sur-or',zoneOr.some(e=>{const r=e.getBoundingClientRect();return y>r.top&&y<r.bottom}));
 if(reste>.3)requestAnimationFrame(image);else tourne=false;
}
const zoneOr=[un('.bat')];
const lancer=()=>{if(!tourne){tourne=true;requestAnimationFrame(image)}};
const refaire=()=>{mesurer();vols.forEach(v=>v.p=-1);lancer()};
addEventListener('scroll',lancer,{passive:true});addEventListener('resize',refaire);
new ResizeObserver(refaire).observe(document.body);document.fonts?.ready.then(refaire);refaire();

/* ---------- 3. La rue se déplie comme un livre animé */
new IntersectionObserver((v,o)=>v.forEach(e=>{if(e.isIntersecting){rue.classList.add('leve');o.disconnect()}}),{threshold:.22}).observe(un('.cadre'));

/* ---------- 4. La feuille suit la main : elle s'incline, les papiers se décollent */
if(matchMedia('(hover:hover) and (pointer:fine)').matches){
 const zone=un('.accueil');
 zone.addEventListener('pointermove',e=>{const r=sheet.getBoundingClientRect(),x=borne((e.clientX-r.left)/r.width-.5,-.9,.9),y=borne((e.clientY-r.top)/r.height-.5,-.9,.9),k=borne(1-(scrollY-vols[0].s0)/160);sheet.style.setProperty('--px',x*k);sheet.style.setProperty('--py',y*k)});
 const plat=()=>{sheet.style.setProperty('--px',0);sheet.style.setProperty('--py',0)};
 zone.addEventListener('pointerleave',plat);addEventListener('scroll',()=>{if(scrollY>vols[0].s0+40)plat()},{passive:true});
}

/* ---------- L'affiche géante a de la profondeur : le dessin et les lettres glissent à des vitesses différentes */
{const z=un('.choc');
 if(matchMedia('(hover:hover) and (pointer:fine)').matches)z.addEventListener('pointermove',e=>{z.style.setProperty('--x',(e.clientX/innerWidth-.5).toFixed(3));z.style.setProperty('--y',(e.clientY/innerHeight-.5).toFixed(3))});
 new IntersectionObserver(v=>v.forEach(e=>z.classList.toggle('dort',!e.isIntersecting))).observe(z)}

/* ---------- 5. Un point doré file du bouton jusqu'à la commande */
document.addEventListener('click',e=>{
 const b=e.target.closest('button[data-nom]');if(!b||b.getAttribute('aria-pressed')!=='true')return;
 const cible=['.bon .montant','.flot','.pouce a+a'].map(un).find(c=>{if(!c)return;const r=c.getBoundingClientRect();return r.width&&getComputedStyle(c).visibility!='hidden'&&r.top>0&&r.bottom<=innerHeight});if(!cible)return;
 const a=b.getBoundingClientRect(),z=cible.getBoundingClientRect(),x=a.left+a.width/2,y=a.top+a.height/2,X=z.left+z.width/2,Y=z.top+z.height/2;
 const g=document.createElement('i');g.className='bille';document.body.append(g);
 const pas=[];for(let i=0;i<=12;i++){const t=i/12;pas.push({transform:`translate(${mix(x,X,t)-9}px,${mix(y,Y,t)-Math.sin(Math.PI*t)*Math.min(150,innerHeight*.18)-9}px) scale(${1+Math.sin(Math.PI*t)*.7})`})}
 g.animate(pas,{duration:620,easing:'cubic-bezier(.4,0,.5,1)'}).finished.finally(()=>{g.remove();cible.animate([{scale:1},{scale:1.13},{scale:1}],{duration:260,easing:'ease-out'})});
});

/* ---------- 6. Les vrais travaux se manipulent : le dépliant s'ouvre, la carte se retourne */
const dep=un('.depliant'),plie=un('[data-plie]'),carte=un('.carte3d'),plier=f=>{if(dep.classList.contains('ferme')!==f)plie.click()};
plier(true);
const quand=(e,f)=>new IntersectionObserver((v,o)=>v.forEach(x=>{if(x.isIntersecting){o.disconnect();setTimeout(f,450)}}),{threshold:.6}).observe(e);
let touche=false;un('#realisations').addEventListener('click',e=>{if(e.isTrusted)touche=true});
quand(dep,()=>touche||plier(false));quand(carte,()=>touche||(carte.classList.add('verso'),setTimeout(()=>touche||carte.classList.remove('verso'),1900)));

/* ---------- 7. Le compte-fils : la loupe des imprimeurs, pour regarder les détails */
if(matchMedia('(hover:hover) and (pointer:fine)').matches){
 const l=document.createElement('div');l.className='comptefils';l.setAttribute('aria-hidden','true');document.body.append(l);
 tous('#realisations figure>button').forEach(b=>{const i=b.querySelector('img');
  b.addEventListener('pointermove',e=>{if(e.pointerType=='touch')return;const r=i.getBoundingClientRect(),z=2.1,x=e.clientX-r.left,y=e.clientY-r.top,c=l.clientWidth/2;l.style.backgroundImage=`url("${i.currentSrc}")`;l.style.backgroundSize=`${r.width*z}px ${r.height*z}px`;l.style.backgroundPosition=`${c-x*z}px ${c-y*z}px`;l.style.translate=`${e.clientX}px ${e.clientY}px`;l.classList.add('la')});
  b.addEventListener('pointerleave',()=>l.classList.remove('la'));b.addEventListener('click',()=>l.classList.remove('la'))});
 addEventListener('scroll',()=>l.classList.remove('la'),{passive:true});
}
})();
