/* Briques prêtes à l'emploi, tirées des sites d'il4n (voir docs/TECHNIQUES-SITES.md et exemple.html).
   Copier seulement celles dont le site a besoin. Tout le contenu doit rester lisible sans ce fichier. */
const Briques=(()=>{
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches,borne=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));

/* 1. Hasard toujours pareil : semer des miettes, pétales, mèches… sans que le dessin change à chaque visite */
const hasard=(g=7)=>(a=0,b=1)=>(g=g*16807%2147483647,a+(b-a)*g/2147483647);
const semer=(n,f,graine)=>{const h=hasard(graine);return Array.from({length:n},(_,i)=>f(h,i)).join('')};

/* 2. Ouvert ou fermé, à l'heure de Paris, jours fériés compris (jamais « ouvert » un jour férié : à vérifier avec le client)
   horaires = {1:[['08:00','12:00'],['14:00','18:00']], 6:[['09:00','12:30']]}  0 = dimanche, jour absent = fermé */
const ferie=t=>{const c=new Date(t),y=c.getUTCFullYear(),F=Math.floor;if(['1/1','1/5','8/5','14/7','15/8','1/11','11/11','25/12'].includes(c.getUTCDate()+'/'+(c.getUTCMonth()+1)))return true;
 const a=y%19,b=F(y/100),e=y%100,h=(19*a+b-F(b/4)-F((b-F((b+8)/25)+1)/3)+15)%30,l=(32+2*(b%4)+2*F(e/4)-h-e%4)%7,q=F((a+11*h+22*l)/451),n=h+l-7*q+114;return[1,39,50].includes((t-Date.UTC(y,F(n/31)-1,n%31+1))/864e5)};
const statut=(horaires,quand=new Date())=>{
 const o=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'Europe/Paris',year:'numeric',month:'numeric',day:'numeric',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(quand).map(x=>[x.type,x.value])),J=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];
 const auj=Date.UTC(o.year,o.month-1,o.day),m=+o.hour*60+ +o.minute,min=s=>{const[a,b]=s.split(':');return a*60+ +b},dit=s=>{const[a,b]=s.split(':');return+a+' h'+(+b?' '+b:'')},jour=t=>new Date(t).getUTCDay();
 if(ferie(auj))return{etat:'ferie',texte:'Jour férié, horaires à vérifier'};
 const p=horaires[jour(auj)]||[],ici=p.find(x=>m>=min(x[0])&&m<min(x[1]));
 if(ici)return{etat:min(ici[1])-m<=30?'bientot':'ouvert',texte:(min(ici[1])-m<=30?'Ferme bientôt, à ':'Ouvert jusqu’à ')+dit(ici[1])};
 const tot=p.find(x=>m<min(x[0]));if(tot)return{etat:'ferme',texte:'Fermé, ouvre à '+dit(tot[0])};
 for(let i=1;i<8;i++){const t=auj+i*864e5,h=horaires[jour(t)];if(!h||!h.length)continue;if(ferie(t))return{etat:'ferme',texte:'Fermé, '+(i>1?J[jour(t)]:'demain')+' férié, horaires à vérifier'};return{etat:'ferme',texte:`Fermé, ouvre ${i>1?J[jour(t)]:'demain'} à ${dit(h[0][0])}`}}
 return{etat:'ferme',texte:'Fermé'}};

/* 3. Un nom, court ou très long, prend toute la place sans couper un mot */
const caler=(el,max,min=14)=>{const b=el.parentElement,ok=()=>el.scrollWidth<=b.clientWidth+1&&el.offsetHeight<=b.clientHeight+1;let a=min,z=max;el.style.overflowWrap='';for(let i=0;i<11;i++){const m=(a+z)/2;el.style.fontSize=m+'px';ok()?a=m:z=m}el.style.fontSize=a+'px';if(!ok())el.style.overflowWrap='anywhere';return a};

/* 4. Le geste : l'outil suit le doigt ou la souris. passe(x,y) reçoit la place en % de la scène.
   Flèches du clavier comprises. Prévoir AUSSI des boutons qui donnent le même résultat. */
const manier=(scene,outil,passe,{x=50,y=50,pas=6}={})=>{let tient=false;const va=(a,b)=>{x=borne(a,0,100);y=borne(b,0,100);outil.style.left=x+'%';outil.style.top=y+'%';passe(x,y)},pos=e=>{const r=scene.getBoundingClientRect();return[(e.clientX-r.left)/r.width*100,(e.clientY-r.top)/r.height*100]};
 outil.style.touchAction='none';outil.addEventListener('pointerdown',e=>{tient=true;outil.setPointerCapture(e.pointerId);va(...pos(e));e.preventDefault();outil.focus({preventScroll:true})});outil.addEventListener('pointermove',e=>tient&&va(...pos(e)));for(const t of['pointerup','pointercancel'])outil.addEventListener(t,()=>tient=false);
 outil.addEventListener('keydown',e=>{const d={ArrowLeft:[-pas,0],ArrowRight:[pas,0],ArrowUp:[0,-pas],ArrowDown:[0,pas]}[e.key];if(d){e.preventDefault();va(x+d[0],y+d[1])}});outil.style.left=x+'%';outil.style.top=y+'%';return va};

/* 5. Un produit vole jusqu'au panier, à la boîte, à la vitrine */
const voler=(de,vers,fini=()=>{})=>{if(calme||!de.animate)return fini();const a=de.getBoundingClientRect(),b=vers.getBoundingClientRect(),c=de.cloneNode(true);c.removeAttribute('id');c.setAttribute('aria-hidden','true');c.inert=true;Object.assign(c.style,{position:'fixed',left:a.left+'px',top:a.top+'px',width:a.width+'px',height:a.height+'px',margin:0,zIndex:99,pointerEvents:'none'});document.body.append(c);
 const x=b.left+b.width/2-a.left-a.width/2,y=b.top+b.height/2-a.top-a.height/2;c.animate([{transform:'none'},{transform:`translate(${x*.5}px,${y*.5-90}px) scale(.75) rotate(9deg)`,offset:.5},{transform:`translate(${x}px,${y}px) scale(.25)`,opacity:.6}],{duration:620,easing:'cubic-bezier(.4,0,.3,1)'}).finished.finally(()=>{c.remove();fini()})};

/* 6. Le nouveau décor s'ouvre en rond depuis le doigt */
const ouvrirEnRond=(neuf,x,y,ms=560)=>{if(calme||!neuf.animate)return;const r=neuf.getBoundingClientRect(),X=(x??r.left+r.width/2)-r.left,Y=(y??r.top+r.height/2)-r.top,R=Math.hypot(Math.max(X,r.width-X),Math.max(Y,r.height-Y));return neuf.animate([{clipPath:`circle(0 at ${X}px ${Y}px)`},{clipPath:`circle(${R}px at ${X}px ${Y}px)`}],{duration:ms,easing:'cubic-bezier(.6,0,.2,1)'})};

/* 7. Ce qui n'est pas à l'écran dort (classe .dort) ; ce qui arrive se joue une fois (classe .vu).
   La classe .js qui cache avant l'arrivée est posée ici : sans ce fichier, tout est visible. */
const reveiller=(zones,scenes)=>{const io=new IntersectionObserver(l=>l.forEach(e=>e.target.classList.toggle('dort',!e.isIntersecting)));document.querySelectorAll(zones).forEach(z=>io.observe(z));
 const s=[...document.querySelectorAll(scenes)],un=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting||e.boundingClientRect.top<0){e.target.classList.add('vu');un.unobserve(e.target)}}),{threshold:.25});s.forEach(x=>un.observe(x));document.documentElement.classList.add('js')};

/* 8. Bouton Pause : obligatoire si quelque chose bouge plus de 5 s tout seul (classe .fige sur la page) */
const pause=b=>b.addEventListener('click',()=>{const f=document.documentElement.classList.toggle('fige');b.textContent=f?'Animer':'Pause';b.setAttribute('aria-label',f?'Relancer les animations':'Mettre les animations en pause')});

/* 9. Se souvenir d'un choix (panier, projet) sans planter si le navigateur refuse */
const garder=(cle,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem(cle)||'null');v===null?localStorage.removeItem(cle):localStorage.setItem(cle,JSON.stringify(v))}catch{return null}};

/* 10. Deviner le métier dans le nom : « Boulangerie Coulais » → boulangerie. nu() enlève accents et majuscules */
const nu=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
return{calme,borne,hasard,semer,ferie,statut,caler,manier,voler,ouvrirEnRond,reveiller,pause,garder,nu}})();
