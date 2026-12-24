(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
document.documentElement.classList.add('js');
const D=JSON.parse($('#donnees').textContent),K=Object.keys(D),scene=$('.scene'),pan=$('.pan'),svg=$('.maison'),fiche=$('.fiche'),form=$('#devis');
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches,CLE='garcin-projet';
let P={},sel=null,envoye=false,joue=false;
try{const m=JSON.parse(localStorage.getItem(CLE)||'{}');K.forEach(k=>{if(m[k]>0)P[k]=Math.min(99,m[k]|0)})}catch(e){}
const it=k=>$('#it-'+k),coul=()=>$('.ral input:checked');

/* la maison s'ouvre pièce par pièce à l'arrivée */
if(calme)K.forEach(k=>it(k).classList.add('ouv'));
else K.forEach((k,i)=>setTimeout(()=>{if(!joue)it(k).classList.add('ouv')},1500+i*170));

function centre(k){if(pan.scrollWidth<=pan.clientWidth+4)return;const x=D[k].x/1440*svg.getBoundingClientRect().width;pan.scrollTo({left:x-pan.clientWidth/2,behavior:calme?'auto':'smooth'})}
function choisit(k,bouge=true){
 if(!joue){joue=true;K.forEach(x=>it(x).classList.add('ouv'))}
 const g=it(k);if(bouge)g.classList.toggle('ouv');
 sel=k;const d=D[k];
 $('#f-t').textContent=d.n;$('#f-p').textContent=d.p;$('#f-u').innerHTML=d.s.map(x=>`<li>${x}</li>`).join('');$('.fiche .a').hidden=false;
 fiche.classList.remove('neuf');void fiche.offsetWidth;fiche.classList.add('neuf');
 $$('.pin').forEach(p=>p.classList.toggle('sel',p.dataset.k===k));$$('.puces button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));
 etat();centre(k);fiche.scrollIntoView({block:'nearest',behavior:calme?'auto':'smooth'})
}
function etat(){if(!sel)return;const o=it(sel).classList.contains('ouv');$('#f-o').textContent=o?D[sel].f:D[sel].o;$('#f-a').textContent=P[sel]?'Dans votre projet ✓':'Ajouter à mon projet'}
svg.addEventListener('click',e=>{const g=e.target.closest('.it');if(g)return choisit(g.dataset.k);if(e.target.closest('.astre'))nuit()});
$$('.puces button').forEach(b=>b.addEventListener('click',()=>choisit(b.dataset.k)));
$('#f-o').addEventListener('click',()=>choisit(sel));
$('#f-a').addEventListener('click',()=>{if(envoye)nouveau();if(!P[sel])P[sel]=1;else return $('#projet').scrollIntoView();$('#dit').textContent=D[sel].n+' ajouté au projet.';projet()});
function nuit(){const n=scene.classList.toggle('nuit');$('.jn').textContent=n?'Voir de jour':'Voir de nuit';$('.jn').setAttribute('aria-pressed',n)}
$('.jn').addEventListener('click',nuit);
function teinte(){const c=coul();document.documentElement.style.setProperty('--r',c.dataset.c);$('.ral output').textContent=c.dataset.n;$('#cc').textContent=c.value;$('#f-c').value=c.value}
$$('.ral input').forEach(c=>c.addEventListener('change',teinte));

const FERME=['portail','garage','porte','volets'];
function vign(k){const c=it(k).cloneNode(true);c.removeAttribute('id');c.removeAttribute('class');c.classList.add(FERME.includes(k)?'v-f':'ouv');return c.outerHTML}
function projet(){
 const L=K.filter(k=>P[k]),n=L.reduce((s,k)=>s+P[k],0);
 $('.lst').innerHTML=L.length?L.map(k=>`<li><div class="vg0"><svg viewBox="${D[k].v}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect x="0" y="0" width="1440" height="660" fill="${/^(portail|pergola|veranda)$/.test(k)?'#d3effb':'#eef5f8'}"/>${vign(k)}</svg></div><div class="d"><b>${D[k].c}</b><div class="q"><button type="button" data-m="${k}" aria-label="Retirer : ${D[k].c}">−</button><output>${P[k]}</output><button type="button" data-p="${k}" aria-label="Ajouter : ${D[k].c}">+</button></div></div></li>`).join(''):'<li class="rien">Rien pour l’instant. Touchez la maison et ajoutez ce que vous voulez changer. <a href="#maison">Retour à la maison</a></li>';
 $('.cou').hidden=!L.length;$$('.pin').forEach(p=>p.classList.toggle('mis',!!P[p.dataset.k]));$$('.puces button').forEach(b=>b.classList.toggle('mis',!!P[b.dataset.k]));
 $('#f-l').value=L.map(k=>`${P[k]} x ${D[k].c}`).join(', ');$$('.nb').forEach(x=>x.textContent=n);
 etat();
 if(!envoye)try{localStorage.setItem(CLE,JSON.stringify(P))}catch(e){}
}
$('.lst').addEventListener('click',e=>{const p=e.target.closest('[data-p]'),m=e.target.closest('[data-m]');if(!p&&!m||envoye)return;const k=(p||m).dataset.p||(p||m).dataset.m;P[k]=Math.min(99,P[k]+(p?1:-1));if(!P[k])delete P[k];projet();($(`[data-${p?'p':'m'}="${k}"]`,$('.lst'))||$('.lst a,.lst button')).focus()});

/* chantiers derrière les volets */
$$('.fen .c').forEach(b=>{b.setAttribute('aria-expanded','false');b.addEventListener('click',()=>b.setAttribute('aria-expanded',b.getAttribute('aria-expanded')!=='true'))});
if('IntersectionObserver'in window){
 new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();$('.fen .c').setAttribute('aria-expanded','true')}},{threshold:.5}).observe($('.fens'));
}
if(pan.scrollWidth>pan.clientWidth)pan.scrollLeft=svg.getBoundingClientRect().width*.44-pan.clientWidth/2;

/* ouvert ou fermé, à l'heure d'Avignon */
(()=>{const now=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Paris'})),F=['1/1','1/5','8/5','14/7','15/8','1/11','11/11','25/12'],J=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];
 const jour=d=>d.getDay()%6!==0&&!F.includes(d.getDate()+'/'+(d.getMonth()+1)),h=now.getHours()+now.getMinutes()/60;let t;
 if(jour(now)&&h>=8&&h<12)t='Ouvert en ce moment, jusqu’à 12h';else if(jour(now)&&h>=14&&h<18)t='Ouvert en ce moment, jusqu’à 18h';
 else if(jour(now)&&h<8)t='Fermé, ouvre à 8h';else if(jour(now)&&h>=12&&h<14)t='Fermé, rouvre à 14h';
 else{const d=new Date(now);let i=0;do{d.setDate(d.getDate()+1);i++}while(!jour(d));t='Fermé, ouvre '+(i===1?'demain':J[d.getDay()])+' à 8h'}
 $('.et').textContent=t})();

/* envoi : jamais « envoyé » sans réponse du serveur */
function nouveau(){envoye=false;P={};$('#fini').hidden=true;$('.ch').hidden=false}
form.noValidate=true;
form.addEventListener('submit',async e=>{
 e.preventDefault();const err=$('.err');err.textContent='';$$('[aria-invalid]',form).forEach(x=>x.removeAttribute('aria-invalid'));
 if(!K.some(k=>P[k])&&!$('#msg').value.trim()){err.textContent='Ajoutez au moins un élément, ou décrivez votre projet.';$('#msg').focus();return}
 const v=[...form.elements].find(x=>x.willValidate&&!x.checkValidity());
 if(v){err.textContent=(v.validity.valueMissing?'Il manque : ':'À vérifier : ')+v.dataset.l+'.';v.setAttribute('aria-invalid','true');v.focus();return}
 const maq=form.hasAttribute('data-maquette'),b=$('#go'),corps=new URLSearchParams(new FormData(form)).toString();let ok=false;
 const txt=`Bonjour,\nJe voudrais un devis pour : ${$('#f-l').value||'voir message'}.\nCouleur : ${$('#f-c').value}. ${($('.ty input:checked')||{}).value||''}, à ${$('#ville').value}.\n${$('#msg').value}\n${$('#nom').value}, ${$('#tel').value}`;
 b.disabled=true;b.textContent='Envoi…';
 if(!maq)try{ok=(await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:corps})).ok}catch(x){}
 b.disabled=false;b.textContent='Demander mon devis';envoye=ok;
 $('#fini h3').textContent=ok?'C’est envoyé, merci !':maq?'Votre demande est prête':'La demande n’est pas partie';
 $('#fini p').textContent=ok?'L’équipe Garcin vous recontacte pour parler de votre projet.':maq?'Maquette : rien n’est parti. Une fois le site en ligne, l’équipe Garcin la recevra par e-mail.':'Envoyez-la par e-mail, ou appelez le 04 13 95 02 17.';
 $('#fini .r').hidden=ok;$('#ml').hidden=maq;$('#ml').href='mailto:menuiseriesgarcin@gmail.com?subject='+encodeURIComponent('Demande de devis')+'&body='+encodeURIComponent(txt);
 $('.ch').hidden=true;$('#fini').hidden=false;$('#fini').focus();if(ok)try{localStorage.removeItem(CLE)}catch(x){}
});
$('#modif').addEventListener('click',()=>{$('#fini').hidden=true;$('.ch').hidden=false;$('#nom').focus()});
teinte();projet();
})();
