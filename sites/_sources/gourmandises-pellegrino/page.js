(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
document.documentElement.classList.add('js');
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
const G=$$('.g').map(el=>({el,id:el.dataset.id,nom:el.dataset.nom,prix:el.dataset.prix?+el.dataset.prix:null,envoi:el.dataset.envoi==='1',n:0}));
const eur=n=>n.toLocaleString('fr-FR',{style:'currency',currency:'EUR'});
const CLE='pellegrino-boite';
try{const m=JSON.parse(localStorage.getItem(CLE)||'{}');G.forEach(g=>g.n=Math.min(99,Math.max(0,m[g.id]|0)))}catch(e){}
const form=$('#commande'),boite=$('.boite'),PLACES=10;
let ordre=[];G.forEach(g=>{for(let i=0;i<g.n;i++)ordre.push(g.id)});
const lieu=()=>$('.vil input:checked');

function dessine(){
 const n=G.reduce((s,g)=>s+g.n,0),t=ordre.slice(0,PLACES);
 const pose=(d,o)=>d.innerHTML=t.map((id,i)=>[id,i]).filter(([,i])=>(i%2)===o).map(([id,i])=>`<use href="#${id}" x="${24+Math.floor(i/2)*57-(o?0:-4)}" y="${o?96:70}" width="68" height="68"/>`).join('');
 const cle=t.join();if(dessine.cle!==cle){dessine.cle=cle;pose($('#r0'),0);pose($('#r1'),1);
  $$('.bx use').forEach((u,i,a)=>{if(!dessine.neuf)u.style.animation='none'});}
 dessine.neuf=false;
 $('#surplus').textContent=n>PLACES?`+ ${n-PLACES}`:'';
 $('#phr').textContent=n?(n===1?'Un gâteau dans la boîte. On continue ?':`${n} gâteaux dans la boîte.`):'Touchez un gâteau, il file dans la boîte.';
 $('#aller').textContent=n?'Choisir où la récupérer':'Voir les marchés';
 G.forEach(g=>{g.el.classList.toggle('on',g.n>0);$('output',g.el).textContent=g.n||'';$('.plus',g.el).setAttribute('aria-label',`Ajouter : ${g.nom}`)});
 const L=G.filter(g=>g.n);
 $('#lignes').innerHTML=L.length?L.map(g=>`<li><svg aria-hidden="true"><use href="#${g.id}"/></svg><span>${g.nom}</span><b>× ${g.n}</b></li>`).join(''):'<li class="vide">Encore rien. <a href="#etal">Choisir des gâteaux</a></li>';
 const connus=L.every(g=>g.prix!==null),tot=L.reduce((s,g)=>s+g.n*(g.prix||0),0);
 $('#total').textContent=!n?'0 €':connus?eur(tot):'confirmé par Alex';
 const l=lieu(),env=l&&l.value.startsWith('Envoi');
 $('#ou').textContent=l?(l.dataset.court+(l.dataset.date?', '+l.dataset.date:'')):'à choisir';
 $('#adresse').hidden=!env;$('#adr').required=!!env;$('#adr').disabled=!env;
 const non=L.filter(g=>!g.envoi);
 $('#alerte').textContent=env&&non.length?`À récupérer sur un marché, trop fragile pour voyager : ${non.map(g=>g.nom.toLowerCase()).join(', ')}.`:'';
 $('#f-cmd').value=L.map(g=>`${g.n} x ${g.nom}`).join(', ')+(n&&connus?` = ${eur(tot)}`:'');
 $('#f-date').value=l&&l.dataset.date||'';
 $('#bn').textContent=n+(n>1?' gâteaux':' gâteau');$('.barre').classList.toggle('la',n>0&&!vuCmd);
 if(!envoye)try{localStorage.setItem(CLE,JSON.stringify(Object.fromEntries(L.map(g=>[g.id,g.n]))))}catch(e){}
}
let vuCmd=false,envoye=false;
function nouvelle(){envoye=false;G.forEach(g=>g.n=0);ordre=[];$('#fini').hidden=true;$('.ch').hidden=false;$('.bon .bt').hidden=false;$('#bon-bx').className=''}
function ajoute(g){
 if(envoye)nouvelle();if(g.n>=99)return;boite.classList.remove('fin');g.n++;ordre.push(g.id);dessine.neuf=true;
 $('#dit').textContent=`${g.nom} : ${g.n} dans la boîte.`;
 if(calme||!Element.prototype.animate)return dessine();
 const a=$('.p',g.el).getBoundingClientRect(),bar=getComputedStyle($('.barre')).display!=='none',c=$(bar?'.barre':'.bx').getBoundingClientRect();
 const v=document.createElementNS('http://www.w3.org/2000/svg','svg');v.setAttribute('class','vol');v.innerHTML=`<use href="#${g.id}"/>`;document.body.append(v);
 const x0=a.left+a.width/2-46,y0=a.top+a.height/2-46,x1=bar?innerWidth/2-46:c.left+c.width/2-46,y1=bar?innerHeight-70:Math.min(innerHeight,Math.max(-60,c.top+c.height*.42-46)),h=Math.min(y0,y1)-110;
 const pas=[];for(let i=0;i<=12;i++){const t=i/12,u=1-t;pas.push({transform:`translate(${u*u*x0+2*u*t*(x0+x1)/2+t*t*x1}px,${u*u*y0+2*u*t*h+t*t*y1}px) rotate(${t*340}deg) scale(${1-t*.25})`})}
 dessine.neuf=true;
 v.animate(pas,{duration:620,easing:'cubic-bezier(.4,.1,.7,1)'}).onfinish=()=>{v.remove();dessine.neuf=true;dessine();boite.classList.remove('sec');void boite.offsetWidth;boite.classList.add('sec')};
}
function enleve(g){if(!g.n||envoye)return;g.n--;ordre.splice(ordre.lastIndexOf(g.id),1);$('#dit').textContent=`${g.nom} : ${g.n} dans la boîte.`;dessine();if(!g.n)$('.plus',g.el).focus()}
G.forEach(g=>g.el.addEventListener('click',e=>{if(e.target.closest('.moins'))enleve(g);else if(e.target.closest('.plus')||!e.target.closest('.qt'))ajoute(g)}));

/* prochaine date de chaque marché, d'après son planning habituel */
const J=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'],auj=new Date();
$$('.vil input[data-j]').forEach(i=>{const d=new Date(auj),e=((+i.dataset.j-d.getDay()+7)%7)||7;d.setDate(d.getDate()+e);const t=d.toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long'});const f=['1/1','1/5','8/5','14/7','15/8','1/11','11/11','25/12'].includes(d.getDate()+'/'+(d.getMonth()+1));i.dataset.date=t+(f?' (férié, à confirmer)':'');i.dataset.ts=f?9e15:d.setHours(12,0,0,0);$('em',i.parentNode).textContent=t.replace(/^\S+ /,'le ')+(f?', férié : à confirmer':'')});
const pr=$$('.vil input[data-j]').sort((a,b)=>a.dataset.ts-b.dataset.ts)[0],pb=$('#proch');
pb.innerHTML='<span>Prochain marché<b></b><i></i><u>Récupérer ma boîte ici</u></span>';pb.prepend($('svg',pr.parentNode).cloneNode(true));$('b',pb).textContent=pr.dataset.court;$('i',pb).textContent=pr.dataset.date;pb.hidden=false;
pb.addEventListener('click',()=>{pr.checked=true;dessine();$('#commander').scrollIntoView();pr.focus({preventScroll:true})});
const P={0:"L'Isle-sur-la-Sorgue",2:'Vaison, le soir Velleron',3:'Saint-Rémy-de-Provence',4:'Nyons',5:'Velleron, le soir',6:'Uzès'},jj=auj.getDay();
$('#jour').textContent=P[jj]?`Le ${J[jj]} : ${P[jj]}`:'Le mardi : Vaison, le soir Velleron';
$$('.vil input').forEach(i=>i.addEventListener('change',dessine));

if('IntersectionObserver'in window){
 new IntersectionObserver(e=>{vuCmd=e[0].isIntersecting||e[0].boundingClientRect.top<0;dessine()},{rootMargin:'0px 0px -35% 0px'}).observe($('#commander'));
 new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){e[0].target.classList.add('vu');o.disconnect()}},{threshold:.6}).observe($('.fid'));
}else $('.fid').classList.add('vu');

/* envoi : on n'annonce « envoyée » que si le serveur a répondu */
form.noValidate=true;
form.addEventListener('submit',async e=>{
 e.preventDefault();const err=$('#err');err.textContent='';$$('[aria-invalid]',form).forEach(x=>x.removeAttribute('aria-invalid'));
 const stop=(m,c)=>{err.textContent=m;if(c){if(c.type!=='radio')c.setAttribute('aria-invalid','true');c.focus()}else err.scrollIntoView({block:'center'})};
 if(!G.some(g=>g.n))return stop('Votre boîte est vide : choisissez au moins un gâteau.');
 if(!lieu())return stop('Choisissez un marché, ou l’envoi chez vous.',$('.vil input'));
 if($('#alerte').textContent)return stop($('#alerte').textContent);
 const v=[...form.elements].find(x=>x.willValidate&&!x.checkValidity());
 if(v)return stop(v.validity.valueMissing?`Il manque : ${v.dataset.l}.`:`À vérifier : ${v.dataset.l}.`,v);
 const D=new URLSearchParams(new FormData(form)),bt=$('.bon .bt');
 const txt=`Bonjour, je voudrais commander : ${$('#f-cmd').value}. ${$('#ou').textContent}.${$('#adr').value&&!$('#adr').disabled?' Adresse : '+$('#adr').value+'.':''} ${$('#nom').value}, ${$('#tel').value}.${$('#msg').value?' '+$('#msg').value:''}`;
 bt.disabled=true;bt.textContent='Envoi…';let ok=false;
 if(!form.hasAttribute('data-maquette'))try{const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:D.toString()});ok=r.ok}catch(x){}
 bt.disabled=false;bt.textContent='Envoyer ma commande';
 const f=$('#fini');f.hidden=false;$('.ch').hidden=true;$('#fini h3').textContent=ok?'C’est envoyé, merci !':'Votre commande est prête';
 $('#fini p').textContent=ok?'Alex vous rappelle ou vous écrit pour confirmer le prix et le retrait.':form.hasAttribute('data-maquette')?'Maquette : rien n’est parti. Une fois le site en ligne, Alex la recevra par e-mail.':'Elle n’a pas pu partir d’ici. Envoyez-la à Alex en un geste :';
 $('#fini .r').hidden=ok||form.hasAttribute('data-maquette');
 $('#sms').href='sms:+33673615765?&body='+encodeURIComponent(txt);$('#ml').href='mailto:lesgourmandisespellegrino@gmail.com?subject='+encodeURIComponent('Commande de gâteaux')+'&body='+encodeURIComponent(txt);
 boite.classList.add('fin');const cp=$('.bx').cloneNode(true),bb=$('#bon-bx');cp.setAttribute('viewBox','0 46 340 168');$$('[id]',cp).forEach(x=>{if(/^r/.test(x.id))x.setAttribute('class','r');x.removeAttribute('id')});$$('.r',cp).forEach(x=>x.innerHTML='');bb.innerHTML='';bb.append(cp);void bb.offsetWidth;bb.className='fin';$('#modif').hidden=ok;bt.hidden=ok;envoye=ok;
 f.focus();if(ok){try{localStorage.removeItem(CLE)}catch(x){}}
});
$('#modif').addEventListener('click',()=>{$('#fini').hidden=true;$('.ch').hidden=false;boite.classList.remove('fin');$('#bon-bx').className='';$('#nom').focus()});
dessine();
})();
