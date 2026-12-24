'use strict';
const $=(s,p=document)=>p.querySelector(s),$$=(s,p=document)=>[...p.querySelectorAll(s)];
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
if(!calme)document.documentElement.classList.add('anime');
const pi=(b,l)=>l.forEach(e=>e.setAttribute('aria-pressed',e==b));
const jeux={}; // la petite démonstration de chaque métier, jouée une fois à l'arrivée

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
const va=()=>{const h=+r.value,k=Math.max(...Object.keys(T).map(Number).filter(x=>x<=h));e.style.setProperty('--fond',ciel(h));const t=T[k].replace(/^\d+ h/,h+' h');if($('h2',a).textContent!=t)$('h2',a).textContent=t;$('.cta',a).textContent=C[k];r.setAttribute('aria-valuetext',h+' heures');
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
s.innerHTML=o;$('.cta',a).textContent=`Mon devis en ${L} × ${H} cm`};
l.oninput=t.oninput=va;va();const f=(e,v)=>()=>{e.value=v;va()};
jeux.bois=[f(l,140),f(l,160),f(l,180),f(t,140),f(t,170),f(t,200)]}

/* ---------- Plomberie : la maison ouverte ---------- */
{const a=$('#eau'),s=$('svg',a),g=$('.puces',a);
const P=[['Bain','la salle de bain',36,112,'<path d="M20 56h100v10q0 20-20 20H40q-20 0-20-20z" fill="#fff"/><path d="M34 56V22q0-9 9-9t9 9" stroke="#0b1c57" stroke-width="5" fill="none"/><path d="M34 86v7M106 86v7" stroke="#0b1c57" stroke-width="5"/>',52,26],
['WC','les toilettes',184,112,'<rect x="74" y="20" width="32" height="38" rx="4" fill="#fff"/><path d="M36 54h70v6q-6 22-26 22l3 11H56l2-13Q38 76 36 54z" fill="#fff"/><path d="M36 54h70" stroke="#0b1c57" stroke-width="5"/>',68,62],
['Cuisine','la cuisine',36,210,'<rect x="12" y="50" width="116" height="43" fill="#fff"/><path d="M8 50h124" stroke="#0b1c57" stroke-width="6"/><path d="M58 47V26q0-10 11-10t11 10v5" stroke="#0b1c57" stroke-width="5" fill="none"/><path d="M50 53v40M90 53v40" stroke="#0b1c57" stroke-width="3"/><path d="M42 68v8M98 68v8" stroke="#0b1c57" stroke-width="4"/>',80,36],
['Chauffe-eau','le chauffe-eau',184,210,'<rect x="46" y="8" width="50" height="66" rx="16" fill="#fff"/><circle cx="71" cy="54" r="7" fill="#ff6b3d"/><path d="M59 74v19M83 74v10" stroke="#0b1c57" stroke-width="5"/><path d="M58 28h26" stroke="#0b1c57" stroke-width="3"/>',83,84]];
let c=-1;
const va=i=>{c=i;s.innerHTML=`<path d="M12 110L180 14l168 96z" fill="#0b1c57"/><rect x="256" y="26" width="28" height="50" fill="#0b1c57"/><circle cx="180" cy="72" r="17" fill="#ffd22e"/><path d="M180 55v34M163 72h34" stroke="#0b1c57" stroke-width="4"/><rect x="26" y="104" width="308" height="212" fill="#0b1c57"/><path d="M0 316h360" stroke="#fff" stroke-width="5"/>`+P.map((p,k)=>`<g class="piece" data-k="${k}" transform="translate(${p[2]} ${p[3]})"><rect class="mur" width="140" height="93" fill="${k==i?'#ffd22e':'#9db8ff'}"/>${p[4]}${k==i?`<g style="--ch:${88-p[6]}px"><path class="goutte" transform-origin="${p[5]} ${p[6]}" d="M${p[5]} ${p[6]}q-7 10 0 13 7-3 0-13z" fill="#1746d1"/><path class="goutte" transform-origin="${p[5]} ${p[6]}" d="M${p[5]} ${p[6]}q-7 10 0 13 7-3 0-13z" fill="#1746d1"/></g><path class="flaque" d="M${p[5]-44} 93q12-10 28-7 20-7 34 0 18-2 26 7z" fill="#1746d1"/>`:''}</g>`).join('');
$('.cta',a).textContent=i<0?'Appeler le plombier':`Appeler pour ${P[i][1]}`;$$('button',g).forEach((b,k)=>b.setAttribute('aria-pressed',k==i))};
g.innerHTML=P.map(p=>`<button type="button">${p[0]}</button>`).join('');$$('button',g).forEach((b,i)=>b.onclick=()=>va(i));
s.onclick=e=>{const p=e.target.closest('.piece');if(p)va(+p.dataset.k)};va(-1);jeux.eau=[()=>va(2)]}

/* ---------- Paysagiste : quatre saisons ---------- */
{const a=$('#jardin'),s=$('svg',a),g=$('.puces',a),e=$('.ecran',a);
const S=[['Printemps','#cfe9f2',['#f7b9cf','#fbd6e2','#8fbf5f','#a9d077','#8aa3c4','#b9a6d8','#f7b9cf']],['Été','#ffe3a1',['#3f8f3c','#66ae4e','#a8bd4a','#c9cf63','#8f9fc0','#7a55c7','#ffffff00']],['Automne','#f6d3b0',['#d9581f','#f0922f','#b98a35','#d3a94e','#8a8fab','#8d7a86','#e8762a']],['Hiver','#dfe6ee',['#ffffff00','#ffffff00','#e9eff4','#f7fafc','#a7b4c8','#b9c3cd','#ffffff']]];
const boule=(x,y,r,i)=>`<circle cx="${x}" cy="${y}" r="${r}" data-f="${i}"/>`;
let h='<path data-f="4" d="M-60 170L60 116 172 62q8-4 16 1L300 118l130 54v300H-60z"/><path fill="#fff" d="M128 83l44-21q8-4 16 1l42 20-20 4-14-7-18 9-18-8-14 8z"/><path data-f="3" d="M-60 196q120-46 250-14t240-8v300H-60z"/>';
h+=[74,100,124].map((x,i)=>`<path fill="#23472f" d="M${x} ${[118,146,168][i]}q${[17,13,10][i]} 46 ${[9,7,5][i]} ${[104,78,56][i]}h-${[18,14,10][i]}q-${[8,6,5][i]}-46 ${[9,7,5][i]}-${[104,78,56][i]}z"/>`).join('');
h+='<path data-f="2" d="M-60 226q150-30 480-6v260H-60z"/>';
for(let l=0;l<8;l++)for(let i=0;i<13;i++){const y=252+l*25,k=.7+l*.18,x=180+(i-6)*(26+l*9);h+=`<ellipse data-f="5" cx="${x.toFixed(0)}" cy="${y}" rx="${(12*k).toFixed(1)}" ry="${(8*k).toFixed(1)}"/><path d="M${x.toFixed(0)} ${y+4}v${(7*k).toFixed(0)}" stroke="#23472f" stroke-width="2"/>`}
h+='<g transform="translate(-24 0)"><path d="M252 262q8-48-2-84M251 214q-22-12-34-32M252 202q18-12 28-34M250 184q-8-20-6-36" stroke="#5a3a22" stroke-width="9" stroke-linecap="round" fill="none"/>'+boule(214,164,28,0)+boule(286,158,30,0)+boule(248,132,36,0)+boule(226,142,20,1)+boule(270,140,19,1)+boule(296,166,13,1)+boule(250,166,17,1)+'</g>';
h+=[...Array(9)].map((_,i)=>`<g class="vole" style="animation-delay:${-i*.67}s"><circle data-f="6" cx="${80+i*30}" cy="${40+(i*53)%90}" r="4.500"/></g>`).join('');
s.innerHTML=h;
const va=i=>{e.style.setProperty('--ciel',S[i][1]);$$('[data-f]',s).forEach(x=>x.style.fill=S[i][2][x.dataset.f]);$$('button',g).forEach((b,k)=>b.setAttribute('aria-pressed',k==i))};
g.innerHTML=S.map(x=>`<button type="button">${x[0]}</button>`).join('');$$('button',g).forEach((b,i)=>b.onclick=()=>va(i));va(0);
jeux.jardin=[1,2,3,1].map(i=>()=>va(i))}

/* ---------- Garage : les voyants ---------- */
{const a=$('#auto'),s=$('svg',a),g=$('.voyants',a);
const V=[['Huile','#ff4a3d','Pression d’huile. Arrêtez-vous dès que possible et coupez le moteur.','Appeler le garage','<path d="M6 26h8l6 8h22l12-14-5-3-9 7H18l-3-5H6zM24 24v-6m-5 0h10M54 27q-4 6 0 8 4-2 0-8z"/>',18],['Batterie','#ff4a3d','La batterie ne se recharge plus. Évitez les longs trajets, appelez vite.','Appeler le garage','<path d="M8 16h44v24H8zM15 16v-5h8v5M37 16v-5h8v5M15 28h9M36 28h9M40.500 23.500v9"/>',45],['Moteur','#ffb02e','Voyant orange fixe : roulez doucement et faites contrôler.','Prendre rendez-vous','<path d="M18 19h20v6h6l4 5h6v14h-6v-4h-3l-5 6H24l-6-6h-5V25h5zM24 19v-6M32 19v-6M19 12h18M7 26v13M7 32h6"/>',110],['Pneus','#ffb02e','Un pneu manque d’air. Vérifiez la pression, on regarde s’il est percé.','Prendre rendez-vous','<path d="M18 40Q4 24 16 9M42 40q14-16 2-31M16 40h28M22 40v5M30 40v5M38 40v5M30 16v12M30 34v.500"/>',80]];
let t='';for(let i=0;i<=10;i++){const r=(-210+i*24)*Math.PI/180;t+=`<path d="M${180+118*Math.cos(r)} ${150+118*Math.sin(r)}L${180+(i%2?106:98)*Math.cos(r)} ${150+(i%2?106:98)*Math.sin(r)}" stroke="${i>8?'#ff4a3d':'#f3f0e8'}" stroke-width="${i%2?3:5}"/>`;if(!(i%2))t+=`<text x="${180+78*Math.cos(r)}" y="${157+78*Math.sin(r)}" text-anchor="middle" font-family="Barlow" font-weight="800" font-size="21" fill="#f3f0e8">${i*20}</text>`}
s.innerHTML=`<circle cx="180" cy="150" r="136" fill="#0b0c0f"/><path d="M62.200 218A136 136 0 1 1 297.800 218" fill="none" stroke="#ff7a1a" stroke-width="7"/>${t}<g class="aiguille" style="transform-origin:180px 150px;transform:rotate(-120deg)"><path d="M176 162L180 48l4 114z" fill="#ff7a1a"/></g><circle cx="180" cy="150" r="17" fill="#24272e" stroke="#ff7a1a" stroke-width="4"/><g class="gros" transform="translate(139 186) scale(1.350)" fill="none" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"></g>`;
const va=i=>{const v=V[i];$('.mot',a).textContent=v?v[2]:'Touchez le même que sur votre tableau de bord.';$('.cta',a).textContent=v?v[3]:'Prendre rendez-vous';$('.gros',s).innerHTML=v?v[4]:'';if(v)$('.gros',s).setAttribute('stroke',v[1]);$('.aiguille',s).style.transform=`rotate(${v?v[5]-120:-120}deg)`;$$('button',g).forEach((b,k)=>b.setAttribute('aria-pressed',k==i))};
g.innerHTML=V.map(v=>`<button type="button" aria-label="${v[0]}" style="--c:${v[1]}"><svg viewBox="0 0 60 52" aria-hidden="true">${v[4]}</svg></button>`).join('');$$('button',g).forEach((b,i)=>b.onclick=()=>va(i));va(-1);jeux.auto=[()=>va(3),()=>va(2)]}

/* ---------- Fleuriste : le bouquet ---------- */
{const a=$('#fleur'),s=$('svg',a),g=$('.brins',a);
const tour=(n,f)=>[...Array(n)].map((_,i)=>`<g transform="rotate(${i*360/n})">${f}</g>`).join('');
const F=[['pivoine','pivoines',tour(8,'<ellipse cy="-19" rx="14" ry="17" fill="#e8447a"/>')+tour(6,'<ellipse cy="-10" rx="10" ry="13" fill="#ff86ab"/>')+tour(5,'<ellipse cy="-4" rx="6" ry="8" fill="#ffc2d5"/>')],['tournesol','tournesols',tour(14,'<path d="M0-37q8 13 0 24-8-11 0-24z" fill="#ffc21a"/>')+'<circle r="15" fill="#5a2c12"/>'+tour(8,'<circle cy="-9" r="1.800" fill="#c98a3d"/>')],['lavande','brins de lavande',[...Array(7)].map((_,i)=>`<ellipse cx="${i%2?7:-7}" cy="${22-i*10}" rx="8.500" ry="7" fill="${i%3?'#7a55c7':'#a184e0'}"/>`).join('')+'<ellipse cy="-46" rx="6" ry="8" fill="#a184e0"/>'],['coquelicot','coquelicots',tour(4,'<path d="M0 0Q-28-10-19-31 0-39 19-31 28-10 0 0z" fill="#ee3a24"/>')+'<circle r="9" fill="#1d1420"/>'+tour(8,'<circle cy="-13" r="1.800" fill="#1d1420"/>')]];
const place=[[180,100],[126,122],[234,122],[180,46],[92,72],[268,72],[138,64],[222,64],[180,146]],ordre=[4,5,3,6,7,1,2,0,8];let b=[];
const va=neuf=>{const L=b.map((f,i)=>[f,place[i],i]).sort((x,y)=>ordre.indexOf(x[2])-ordre.indexOf(y[2]));
let h='<ellipse cx="180" cy="334" rx="88" ry="9" fill="#143d2b" opacity=".15"/>';
h+='<path d="M96 168Q180 118 264 168l-58 100h-52z" fill="#b5895a"/>';
h+=L.map(([,p])=>`<path d="M${p[0]} ${p[1]}Q${180+(p[0]-180)*.4} 190 180 268" stroke="#2f7d4c" stroke-width="5" fill="none"/>`).join('');
h+=[[70,130,-42],[290,130,42],[112,158,-26],[248,158,26],[112,40,-20],[248,40,20]].slice(0,2+b.length).map(p=>`<path transform="translate(${p[0]} ${p[1]}) rotate(${p[2]})" d="M0 34q-20-30 0-62 20 32 0 62zM0 34v-50" fill="#3f8f5a" stroke="#143d2b" stroke-width="1.500"/>`).join('');
h+=L.map(([f,p,i])=>`<g transform="translate(${p[0]} ${p[1]})"><g class="${neuf&&i==b.length-1?'neuve':''}">${F[f][2]}</g></g>`).join('');
h+='<path d="M84 160q50 38 96 40 46-2 96-40l-64 112h-64z" fill="#dcae78"/><path d="M84 160q58 52 128 112h-64zM276 160q-38 60-96 90l32 22z" fill="#c9965c"/><path d="M150 268h60l22 62H128z" fill="#dcae78"/><path d="M142 260h76v17h-76z" fill="#c81f58"/><path d="M180 268q-38-26-42 0t42 0q38-26 42 0t-42 0zM176 270l-15 36M184 270l15 36" fill="#c81f58" stroke="#c81f58" stroke-width="7" stroke-linejoin="round"/>';
s.innerHTML=h;const n=b.length;$('.cta',a).textContent=n?`Commander ce bouquet (${n} fleur${n>1?'s':''})`:'Commander un bouquet';
$('.moins',g).disabled=!n;$('.moins',g).style.opacity=n?1:.3;
s.setAttribute('aria-label',n?'Bouquet : '+F.map((f,i)=>{const q=b.filter(x=>x==i).length;return q?`${q} ${f[q>1?1:0]}`:''}).filter(Boolean).join(', '):'Le papier du bouquet, encore vide')};
const plus=f=>{if(b.length>8){dire('Neuf fleurs, le bouquet est plein.');return}b.push(f);va(true)};
g.innerHTML=F.map((f,i)=>`<button type="button" data-f="${i}" aria-label="Ajouter : ${f[0]}"><svg viewBox="-40 -56 80 100" aria-hidden="true"><path d="M0 0v44" stroke="#2f7d4c" stroke-width="5"/>${f[2]}</svg></button>`).join('')+'<button type="button" class="moins" aria-label="Retirer la dernière fleur">↺</button>';
$$('[data-f]',g).forEach(x=>x.onclick=()=>plus(+x.dataset.f));$('.moins',g).onclick=()=>{b.pop();va()};
va();jeux.fleur=[0,1,3,2,0].map(f=>()=>plus(f))}

/* ---------- Boutons et démonstrations ---------- */
let minuteur;function dire(t){const n=$('.note');n.textContent=t;n.classList.add('la');clearTimeout(minuteur);minuteur=setTimeout(()=>n.classList.remove('la'),2600)}
$$('.cta').forEach(b=>b.addEventListener('click',()=>dire(/^Appeler/.test(b.textContent)?'Exemple : sur le vrai site, le téléphone appelle.':'Exemple : sur le vrai site, la demande part toute remplie.')));
const io=new IntersectionObserver(v=>v.forEach(x=>{if(!x.isIntersecting)return;io.unobserve(x.target);const a=x.target;jeux[a.id].forEach((f,i)=>calme?f():setTimeout(()=>{if(!a.fini)f()},700+i*800))}),{threshold:.6});
$$('article').forEach(a=>{const stop=e=>{if(e.isTrusted)a.fini=true};a.addEventListener('pointerdown',stop,true);a.addEventListener('keydown',stop,true);io.observe($('.ecran',a).parentNode)});
