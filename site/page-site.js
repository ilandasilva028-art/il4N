/* ---------- L'écran qui passe de l'ordinateur au téléphone : le site se range pour de vrai ---------- */
{const sc=$('.scene-ap'),app=$('.app'),pg=$('.pg'),r=$('#taille'),socle=$('.socle');
const bon=(x,y,k,a,c,d,rot=0)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${k})"><g class="bonbon"><g clip-path="url(#berl)"><path d="M-80-70H80V60H-80z" fill="${c}"/><path d="M4-70L22 50H90V-70z" fill="${d}"/><path d="M-80 32Q-20 52 20 34M-80 4Q-20 24 16 8M-60-22Q-16-6 12-16M-40-46Q-10-32 8-38M20 34Q50 34 80 14M16 8Q46 6 76-14M12-16Q34-18 60-36" stroke="${a}" stroke-width="11" fill="none"/></g><path d="M-14-40l-24 30" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".9"/></g></g>`;
const R=['#fff','#ef3340','#c4182c'],M=['#fff','#19b38f','#0c8f72'],J=['#fff','#ffb81c','#e89400'],V=['#fff','#8a4fd8','#6a32b5'],P=['#fff','#ff5a8c','#de3a70'];
$('.ar',pg).innerHTML=`<clipPath id="berl"><path d="M-58 28Q-68 18-58 5L-13-50Q0-63 13-50L58 5Q68 18 58 28 0 50-58 28z"/></clipPath><circle cx="260" cy="232" r="205" fill="#ffc6d6"/>
<ellipse cx="262" cy="424" rx="180" ry="18" fill="#5b0c3a" opacity=".18"/>
<path d="M136 128h248q34 26 34 74v170q0 50-50 50H152q-50 0-50-50V202q0-48 34-74z" fill="#fffaf3"/>
<path d="M124 176q-10 14-10 32v158q0 44 44 44h204q44 0 44-44V208q0-18-10-32z" fill="#ffe3ea"/>
${bon(170,372,.86,...R,-8)}${bon(262,376,.86,...M,10)}${bon(352,370,.86,...J,-14)}${bon(212,312,.86,...V,16)}${bon(306,314,.86,...P,-6)}${bon(156,276,.8,...J,20)}${bon(362,282,.8,...R,14)}${bon(262,250,.86,...J,-18)}${bon(196,226,.78,...M,8)}${bon(330,222,.78,...V,-10)}
<path d="M128 190v160" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".85"/>
<rect x="150" y="318" width="220" height="62" rx="8" fill="#5b0c3a"/><text x="260" y="360" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="36" fill="#ffd23f">Rayures</text>
<rect x="124" y="92" width="272" height="44" rx="12" fill="#ff5a8c"/><path d="M146 92v44M184 92v44M222 92v44M260 92v44M298 92v44M336 92v44M374 92v44" stroke="#fff" stroke-width="16"/><circle cx="260" cy="80" r="17" fill="#5b0c3a"/>
${bon(62,392,.72,...M,-20)}${bon(462,398,.78,...R,18)}${bon(470,120,.6,...J,24)}${bon(54,150,.62,...V,-26)}`;
const [a,b,c]=$$('.pd svg',pg);
a.innerHTML=bon(60,62,.86,...R,-8);
b.innerHTML='<g class="bonbon"><path d="M60 62v52" stroke="#fff" stroke-width="8" stroke-linecap="round"/><circle cx="60" cy="42" r="36" fill="#8a4fd8"/><path d="M60 42q10-10 18 0t-6 20-32-2-2-36 40-4 14 34" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>';
c.innerHTML='<g class="bonbon"><path d="M12 44l70-16 26 18-68 20z" fill="#fff7e4"/><path d="M12 44l28 22v34L12 76z" fill="#e9d3ac"/><path d="M40 66l68-20v32l-68 22z" fill="#f7e7c6"/><path d="M52 74l12-4M80 62l12 4M62 88l14-6M90 74l8-4M34 44l14 2M62 38l14 4" stroke="#b8702a" stroke-width="7" stroke-linecap="round"/><path d="M76 82l8-2M52 90l4-2M80 48l8-2" stroke="#4e9a3a" stroke-width="6" stroke-linecap="round"/></g>';
$('.bonbons')&&($('.bonbons').innerHTML=bon(70,96,1.1,...R,-12)+bon(168,70,1,...M,14)+bon(252,112,1.12,...V,-6)+bon(158,140,.8,...J,22));
let forme='l';
const lieux=()=>new Map($$(':scope>*',pg).filter(e=>e.offsetWidth).map(e=>[e,[e.offsetLeft,e.offsetTop,e.offsetWidth]]));
const pose=()=>{const v=r.value/100,W=1060-(1060-390)*v,H=660+(780-660)*v,f=W>850?'l':W>560?'m':'s';
 app.style.width=W+'px';app.style.height=H+'px';app.style.setProperty('--ray',20+26*v+'px');socle.style.opacity=Math.max(0,1-v*4);socle.style.transform=`scaleX(${1-v*.5})`;
 const bas=46*Math.max(0,1-v*4),k=Math.min((sc.clientWidth-16)/(W*(1+.18*Math.max(0,1-v*4))),(sc.clientHeight-14)/(H+28+bas));
 app.style.transform=`scale(${k}) translate(-50%,${-(H+16+bas)}px)`;
 r.setAttribute('aria-valuetext',{l:'Ordinateur',m:'Tablette',s:'Téléphone'}[f]);
 if(f!=forme){const av=lieux();pg.className='pg '+f;forme=f;
  if(!calme)for(const[e,[x,y,w]]of lieux()){const o=av.get(e);if(o)e.animate([{transform:`translate(${o[0]-x}px,${o[1]-y}px)`},{transform:'none'}],{duration:520,easing:'cubic-bezier(.2,1.1,.3,1)'});else e.animate([{opacity:0,transform:'translateY(20px)'},{opacity:1,transform:'none'}],{duration:420})}}};
let main=false;const prend=()=>{main=true};
r.addEventListener('input',()=>{prend();pose()});r.addEventListener('keydown',prend);
let x0=null,v0;sc.addEventListener('pointerdown',e=>{prend();x0=e.clientX;v0=+r.value;sc.setPointerCapture(e.pointerId)});
sc.addEventListener('pointermove',e=>{if(x0==null)return;r.value=v0-(e.clientX-x0)/sc.clientWidth*130;pose()});
['pointerup','pointercancel'].forEach(t=>sc.addEventListener(t,()=>x0=null));
new ResizeObserver(pose).observe(sc);pose();requestAnimationFrame(()=>app.classList.add('pret'));
/* Une seule fois à l'arrivée : ordinateur, téléphone, puis la main au visiteur */
if(!calme){const d=performance.now()+1300,pas=t=>{if(main)return;const u=Math.min(1,Math.max(0,(t-d)/2600));r.value=100*(u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2);pose();if(u<1)requestAnimationFrame(pas)};requestAnimationFrame(pas)}}

/* ---------- La boutique s'allume : la même en bleu nuit dessous, les couleurs par-dessus ---------- */
{const s=$('.nuit'),bs=$$('.inters button'),g=n=>$('.g'+n,s);
const nuit=c=>{let h=c.slice(1);if(h.length==3)h=[...h].map(x=>x+x).join('');const l=(parseInt(h.slice(0,2),16)*.3+parseInt(h.slice(2,4),16)*.59+parseInt(h.slice(4),16)*.11)/255;return`rgb(${22+l*44|0} ${28+l*50|0} ${72+l*78|0})`};
[1,4,2,3].forEach(n=>{const o=g(n),d=o.cloneNode(true);d.setAttribute('class','eteint');d.innerHTML=o.innerHTML.replace(/#[0-9a-f]{6}\b|#[0-9a-f]{3}\b/gi,nuit);if(n!=1)$$('[opacity]',d).forEach(e=>e.remove());o.before(d)});
const met=(b,v)=>{b.setAttribute('aria-checked',v);g(b.dataset.g).classList.toggle('non',!v)};
let touche=false,fait=0;bs.forEach(b=>b.onclick=()=>{touche=true;met(b,b.getAttribute('aria-checked')!='true')});
if(!calme){bs.forEach(b=>met(b,false));guette(s,v=>{if(v&&!fait++)bs.forEach((b,i)=>setTimeout(()=>{if(!touche)met(b,true)},450+i*650))},.35)}}

/* ---------- Une idée par métier ---------- */
const jeux={};
/* ---------- Restaurant : la table se dresse ---------- */
{const a=$('#resto'),s=$('svg',a);let n=2;
const plats=[
'<path d="M-17 1Q-4-13 12 0l8-7v15l-8-7Q-4 14-17 1z" fill="#3f7fa6"/><circle cx="-10" cy="-1" r="1.800" fill="#fff"/><path d="M-3-6Q1 0-3 7M4-5q3 5 0 9" stroke="#bfe0ee" stroke-width="1.500" fill="none"/><path d="M4 12a8 8 0 0 1 14-3z" fill="#ffd23c"/>',
'<path d="M-15 3Q-14-13 0-13 14-13 15 3 8 13 0 13-9 13-15 3z" fill="#f3c04b"/><path d="M-10 2q5-11 10 0t10 0M-8 8q4-8 8 0t8-2M-7-5q4-6 8 0t7-1" stroke="#d1902a" stroke-width="2" fill="none"/><circle cx="-3" cy="-2" r="4.500" fill="#d8331f"/><path d="M2 1q9-9 9 2-6 4-9-2z" fill="#4d8a3a"/>',
'<circle r="15" fill="#6da544"/><circle cx="-6" cy="-5" r="5" fill="#d8331f"/><circle cx="6" cy="4" r="5.500" fill="#d8331f"/><circle cx="-5" cy="7" r="4" fill="#fff"/><circle cx="7" cy="-6" r="3.500" fill="#3b2450"/><path d="M-13 0q6-5 9 1" stroke="#3f7a24" stroke-width="2" fill="none"/>'];
const table=()=>{let h='<g transform="translate(180 172)">';
for(let i=0;i<n;i++)h+=`<g transform="rotate(${i*360/n})"><rect x="-27" y="-163" width="54" height="42" rx="14" fill="#3b0d06"/><rect x="-21" y="-152" width="42" height="26" rx="9" fill="#8c2a17"/></g>`;
h+='<circle cy="7" r="128" fill="#3b0d06" opacity=".22"/><circle r="126" fill="#fffaf0"/><circle r="118" fill="none" stroke="#d8331f" stroke-width="2" stroke-dasharray="7 6"/>';
for(let i=0;i<n;i++)h+=`<g transform="rotate(${i*360/n}) translate(0 -80)"><g class="${i==n-1?'neuf':''}"><circle cy="2" r="28" fill="#3b0d06" opacity=".16"/><circle r="28" fill="#fff"/><circle r="28" fill="none" stroke="${['#1f4e79','#4d8a3a','#d8331f'][i%3]}" stroke-width="3"/><circle r="21" fill="#f6efe2"/>${plats[i%3]}</g>${n<7?'<path d="M-37-13v26M-40-13v8h6v-8M37-14v28" stroke="#9a9186" stroke-width="2.500" fill="none"/>':''}<circle cx="${n<7?25:19}" cy="${n<7?33:31}" r="7" fill="#a71c2c"/><circle cx="${n<7?25:19}" cy="${n<7?33:31}" r="7" fill="none" stroke="#e8dccb" stroke-width="2.500"/></g>`;
h+='<ellipse rx="25" ry="17" fill="#c98a3d"/><path d="M-19-2q9-10 38-3M-15 6q14-8 31-1" stroke="#fff3dc" stroke-width="3" fill="none"/></g>';
s.innerHTML=h;const p=$('.neuf',s);if(p&&!calme)p.animate([{transform:'scale(0) rotate(-90deg)'},{transform:'none'}],{duration:420,easing:'cubic-bezier(.2,1.4,.4,1)'});
$('output',a).textContent=n;$('.cta',a).textContent=`Réserver pour ${n}`;$('[data-n="-1"]',a).disabled=n<2;$('[data-n="1"]',a).disabled=n>7};
const va=k=>{n=Math.min(8,Math.max(1,n+k));table()};
$$('[data-n]',a).forEach(b=>b.onclick=()=>va(+b.dataset.n));table();
jeux.resto=[()=>va(1),()=>va(1)]}

/* ---------- Boulangerie : la journée ---------- */
{const a=$('#pain'),s=$('svg',a),r=$('input',a),e=$('.ecran',a);
const ciels=[[5,'#131a3d'],[6,'#4b2f78'],[7,'#c94a2b'],[8,'#2a7cc0'],[13,'#1f6fb3'],[17,'#2a7cc0'],[18,'#c2472f'],[19,'#2b2154']];
const rgb=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16));
const ciel=h=>{let i=ciels.findIndex(c=>c[0]>=h);if(i<1)return ciels[0][1];const [x,A]=ciels[i-1],[y,B]=ciels[i],t=(h-x)/(y-x),p=rgb(A),q=rgb(B);return`rgb(${p.map((v,k)=>Math.round(v+(q[k]-v)*t))})`};
const bag=(x,y)=>`<g transform="translate(${x} ${y}) rotate(-76)"><rect x="-31" y="-6.500" width="62" height="13" rx="6.500" fill="#e09a3a"/><path d="M-20 4l7-8M-8 4l7-8M4 4l7-8M16 4l7-8" stroke="#fbe2b0" stroke-width="3" stroke-linecap="round"/></g>`;
const cro=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-19 9Q-21-9 0-11 21-9 19 9 13 1 0 2-13 1-19 9z" fill="#d9822b"/><path d="M-10-7l3 9M0-11V2M10-7L7 2" stroke="#8f4a12" stroke-width="2"/></g>`;
const tar=(x,y,c)=>`<g transform="translate(${x} ${y})"><path d="M-21-4h42l-5 13h-32z" fill="#d9a050"/><ellipse cy="-4" rx="21" ry="7" fill="${c}"/><path d="M-12-5h4M-2-7h4M7-4h4M-4-2h4" stroke="#fff" stroke-width="2.500" stroke-linecap="round" opacity=".7"/></g>`;
const cho=(x,y)=>`<g transform="translate(${x} ${y})">${[[-12,5],[0,5],[12,5],[-6,-5],[6,-5]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="7.500" fill="#e3a14a"/><path d="M${p[0]-3} ${p[1]-3}h1M${p[0]+2} ${p[1]-1}h1" stroke="#fff" stroke-width="2.500" stroke-linecap="round"/>`).join('')}</g>`;
s.innerHTML=`<circle class="astre" r="24" fill="#ffd97a"/><rect x="18" y="92" width="324" height="248" fill="#7a2417"/><rect x="18" y="92" width="324" height="34" fill="#4d1209"/><text x="180" y="117" text-anchor="middle" font-family="Barlow" font-weight="800" font-size="25" letter-spacing="5" fill="#ffd08a">BOULANGERIE</text>
<rect x="34" y="150" width="222" height="172" fill="#2a1405"/><rect class="lum" x="40" y="156" width="210" height="160" fill="#ffc861"/><path d="M40 210h210M40 264h210" stroke="#7a3b12" stroke-width="6"/>
<rect x="272" y="150" width="54" height="190" fill="#2a1405"/><rect class="lum" x="278" y="156" width="42" height="118" fill="#ffc861"/><circle cx="283" cy="292" r="4" fill="#ffd08a"/>
<g class="tour" data-de="7" data-a="19">${[58,76,94,112,130].map(x=>bag(x,236)).join('')}</g><g class="tour" data-de="8" data-a="14">${[74,122,170,218].map(x=>cro(x,200)).join('')}</g><g class="tour" data-de="11" data-a="18">${[70,122].map(x=>tar(x,305,'#c9302c')).join('')}${[174,224].map(x=>tar(x,305,'#f2b632')).join('')}</g><g class="tour" data-de="16" data-a="19">${[74,122,170,218].map(x=>cho(x,196)).join('')}</g>
<g class="tour" data-de="6" data-a="19"><g transform="translate(200 236)"><ellipse cx="-14" cy="6" rx="27" ry="19" fill="#b66a24"/><path d="M-30 0q15-12 32 0M-28 9q14-9 30-1" stroke="#fbe2b0" stroke-width="3" fill="none"/><ellipse cx="28" cy="10" rx="18" ry="14" fill="#8f4a12"/><path d="M18 7l19 6M19 14l17-7" stroke="#fbe2b0" stroke-width="2.500"/></g></g>
${[...Array(9)].map((_,i)=>`<path d="M${14+i*37} 126h37v24a18.500 18.500 0 0 1-37 0z" fill="${i%2?'#fff3dc':'#d8331f'}"/>`).join('')}`;
const T={5:'5 h : le four chauffe.',6:'6 h : pain de campagne.',7:'7 h : baguettes chaudes.',8:'8 h : croissants chauds.',11:'11 h : les tartes arrivent.',16:'16 h : l’heure des chouquettes.',19:'19 h : dernières baguettes.'};
const C={5:'Commander pour ce matin',6:'Garder un pain de campagne',7:'Garder une baguette',8:'Garder des croissants',11:'Garder une tarte',16:'Garder des chouquettes',19:'Garder une baguette'};
const va=()=>{const h=+r.value,k=Math.max(...Object.keys(T).map(Number).filter(x=>x<=h));e.style.setProperty('--fond',ciel(h));const t=T[k].replace(/^\d+ h/,h+' h');if($('.gt',a).textContent!=t)$('.gt',a).textContent=t;$('.cta',a).textContent=C[k];r.setAttribute('aria-valuetext',h+' heures');
$$('.tour',s).forEach(g=>g.classList.toggle('non',h<+g.dataset.de||h>+g.dataset.a));
const nuit=h<7||h>18,x=nuit?300:30+(h-7)/11*300,y=nuit?34:70-Math.sin((h-7)/11*Math.PI)*46;$('.astre',s).setAttribute('cx',x);$('.astre',s).setAttribute('cy',y);$('.astre',s).setAttribute('fill',nuit?'#f4f0e0':'#ffd97a');
$$('.lum',s).forEach(l=>l.setAttribute('fill',nuit?'#ffc861':'#fff0cc'))};
r.oninput=va;va();jeux.pain=[6,7,8].map(v=>()=>{r.value=v;va()})}

/* ---------- Coiffure : longueur et couleur ---------- */
{const a=$('#coif'),s=$('svg',a),r=$('input',a),g=$('.teintes',a);
const T=[['Rouge cuivré','#d9283f','#ff7d4d'],['Châtain','#6b3217','#b8713c'],['Blond','#e8a92b','#ffe08a'],['Noir bleuté','#1b1838','#5d58b8']];let c=0;
const tete=()=>{const L=112+r.value*2.1,[,f,m]=T[c],pts=d=>{const o=[];for(let y=78;y<=L;y+=3){const t=(y-78)/40,w=Math.min(1,t)*(74+(y-78)*.09);o.push([180+d*w+Math.sin(y/21)*7*Math.min(1,t),y])}return o};
const li=p=>p.map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L'),G=pts(-1),D=pts(1);
let h=`<circle cx="180" cy="165" r="150" fill="#ffd3de"/><path d="M${li(G)}Q180 ${L+22} ${D.at(-1).map(v=>v.toFixed(1)).join(' ')}L${li(D.reverse())}Q180 6 ${G[0].join(' ')}z" fill="${f}"/>`;
h+='<path d="M156 210h48v50q-24 22-48 0z" fill="#e39a76"/><path d="M78 340q4-72 78-88 24 20 48 0 74 16 78 88z" fill="#3d0b2e"/><path d="M156 252q24 20 48 0l6 3q-30 32-60 0z" fill="#ff7d4d"/>';
const n=[];for(const k of [-.86,-.68,-.5,.5,.68,.86]){const p=[];for(let y=104;y<=L-6;y+=4){const t=Math.min(1,(y-78)/40);p.push([180+k*t*(74+(y-78)*.09)+Math.sin(y/21)*7*t,y])}if(p.length>1&&(L<215||1))n.push(`<path d="M${li(p)}" fill="none" stroke="${m}" stroke-width="5" stroke-linecap="round"/>`)}
const devant=L>255?`<g clip-path="url(#cotes)"><path d="M${li(G)}Q180 ${L+22} ${pts(1).at(-1).map(v=>v.toFixed(1)).join(' ')}L${li(D)}z" fill="${f}"/>${n.join('')}</g>`:n.join('');
h+=`<clipPath id="cotes"><path d="M0 60h128v280H0zM232 60h128v280H232z"/></clipPath>${devant}`;
h+=`<path d="M128 128q0-54 52-54t52 54v34q0 58-52 64-52-6-52-64z" fill="#f2b28e"/><path d="M146 160q10 8 21 0M193 160q11 8 21 0" stroke="#3d0b2e" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M145 143q11-7 22-2M193 141q11-5 22 2" stroke="${f}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M180 160q-7 19 3 22" stroke="#cf7f5b" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M166 198q7-6 14-2 7-4 14 2-14 14-28 0z" fill="#d9283f"/><circle cx="146" cy="180" r="9" fill="#ff7d4d" opacity=".45"/><circle cx="214" cy="180" r="9" fill="#ff7d4d" opacity=".45"/>`;
h+=`<path d="M120 152Q108 58 180 52q74 4 60 100-6-46-34-62-34 32-72 26-12 12-14 36z" fill="${f}"/><path d="M134 104q34 2 64-26M130 92q30-2 52-26M212 86q16 14 22 36" stroke="${m}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
s.innerHTML=h};
g.innerHTML=T.map((t,i)=>`<button type="button" aria-label="${t[0]}" aria-pressed="${!i}" style="--c:${t[1]}"></button>`).join('');
const bs=$$('button',g);bs.forEach((b,i)=>b.onclick=()=>{c=i;pi(b,bs);tete()});r.oninput=tete;tete();
const va=v=>()=>{const d=+r.value,t0=performance.now();const pas=t=>{const k=Math.min(1,(t-t0)/600);r.value=d+(v-d)*k*(2-k);tete();if(k<1&&!a.fini)requestAnimationFrame(pas)};requestAnimationFrame(pas)};
jeux.coif=[va(20),()=>bs[1].click(),va(65)]}

/* ---------- Menuiserie : le meuble à ses mesures ---------- */
{const a=$('#bois'),s=$('svg',a),l=$('[data-l]',a),t=$('[data-h]',a);
const dos=['#1f5a43','#c8452b','#e0a63a','#2f4f7c','#7b3a57','#efe6d2'];
const va=()=>{const L=+l.value,H=+t.value,k=1.12,w=L*k,h=H*k,x=190-w/2,y=304-h,nc=Math.max(1,Math.round(L/80)),nr=Math.max(2,Math.round(H/38)),cw=(w-8)/nc,rh=(h-8)/nr;
let o=`<path d="M0 305h360" stroke="#2b1a0d" stroke-width="3"/><rect x="${x+7}" y="${y+7}" width="${w}" height="${h-7}" fill="#2b1a0d" opacity=".16"/><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#c98a4b"/>`;
for(let i=0;i<nc;i++)for(let j=0;j<nr;j++){const X=x+6+i*cw,Y=y+6+j*rh,W=cw-4,B=Y+rh-4,g=(i*7+j*5)%6;o+=`<rect x="${X}" y="${Y}" width="${W}" height="${rh-4}" fill="#8f5a2a"/>`;
if(g==2)o+=`<path d="M${X+W/2-9} ${B}q-7-13 2-19h14q9 6 2 19z" fill="#efe6d2"/><path d="M${X+W/2} ${B-18}q-3-9-12-10M${X+W/2} ${B-18}q3-10 13-9" stroke="#1f5a43" stroke-width="4" stroke-linecap="round" fill="none"/>`;
else if(g==4)o+=`<circle cx="${X+W/2}" cy="${B-12}" r="12" fill="#c8452b"/><path d="M${X+W/2-12} ${B-12}h24" stroke="#efe6d2" stroke-width="3"/>`;
else{let u=X+5,q=0;while(u<X+W*(g%2?.92:.62)-9){const e=7+(q*3+j)%4,z=(rh-9)*(.68+((q*5+i+j)%4)*.08);o+=`<rect x="${u}" y="${B-z}" width="${e}" height="${z}" fill="${dos[(q+i*2+j)%6]}"/>`;u+=e+1;q++}}}
o+=`<path d="M${x+10} ${y+2.500}h${w-20}M${x+2.500} ${y+14}v${h-26}" stroke="#e7b77c" stroke-width="1.500"/>`;
o+=`<g stroke="#2b1a0d" stroke-width="1.500" fill="none"><path d="M${x} 318h${w}M${x} 312v12M${x+w} 312v12M${x-14} ${y}v${h}M${x-20} ${y}h12M${x-20} ${y+h}h12"/></g><g font-family="Archivo" font-weight="700" font-size="15" fill="#2b1a0d" text-anchor="middle"><text x="190" y="338">${L} cm</text><text transform="translate(${x-22} ${y+h/2}) rotate(-90)">${H} cm</text></g>`;
s.innerHTML=o;$('.cta',a).textContent=`Devis en ${L} × ${H} cm`};
l.oninput=t.oninput=va;va();const f=(e,v)=>()=>{e.value=v;va()};
jeux.bois=[f(l,140),f(l,160),f(l,180),f(t,140),f(t,170),f(t,200)]}

/* ---------- Boutons et démonstrations ---------- */
let minuteur;function dire(t){const n=$('.note-i');n.textContent=t;n.classList.add('la');clearTimeout(minuteur);minuteur=setTimeout(()=>n.classList.remove('la'),2600)}
$$('.rang .cta').forEach(b=>b.addEventListener('click',()=>dire(/^Appeler/.test(b.textContent)?'Exemple : sur le vrai site, le téléphone appelle.':'Exemple : sur le vrai site, la demande part toute remplie.')));
const io=new IntersectionObserver(v=>v.forEach(x=>{if(!x.isIntersecting)return;io.unobserve(x.target);const a=x.target;jeux[a.id].forEach((f,i)=>calme?f():setTimeout(()=>{if(!a.fini)f()},700+i*800))}),{threshold:.6});
$$('.rang article').forEach(a=>{const stop=e=>{if(e.isTrusted)a.fini=true};a.addEventListener('pointerdown',stop,true);a.addEventListener('keydown',stop,true);io.observe($('.ecran',a).parentNode)});
