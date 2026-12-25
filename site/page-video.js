/* ---------- Le film : une pizza, dix secondes, au doigt ; à plat ou en vraie 3D ---------- */
{const F=$('.film'),monde=$('.monde'),r=$('#temps'),jeu=$('.lecture'),mot=$('.mot'),sous=$('.sous-t'),st=$('.sous-t p'),fin=$('.fin-f'),cam=$('.cam'),ray=$('.rayons'),bs=$$('.duo-v button');
const pt=(a,R)=>[(200+R*Math.cos(a*Math.PI/180)).toFixed(1),(200+R*Math.sin(a*Math.PI/180)).toFixed(1)];
const A=[-75,-15]; // la part
const secteur=(R,part)=>{const[a,b]=A;return part?`M200 200L${pt(a,R)}A${R} ${R} 0 0 1 ${pt(b,R)}z`:`M200 200L${pt(b,R)}A${R} ${R} 0 1 1 ${pt(a,R)}z`};
const svg=(z,h)=>`<svg viewBox="0 0 400 400" data-z="${z}" aria-hidden="true">${h}</svg>`;
const pate=p=>{let h='';for(let i=0;i<7;i++)h+=svg(i*3.4,`<path d="${secteur(170-(i==0?5:0)-(i==6?3:0),p)}" fill="${i<6?['#a9641f','#c47c2c','#cf8a36','#d89644','#e0a252','#e6ac5e'][i]:'#f3c77e'}"/>`);
 let taches='';for(let i=0;i<22;i++){const a=i*16.4+(i%3)*4,x=pt(a,157+(i%2)*5);const dans=((a+75+360)%360)<60;if(dans==p)taches+=`<ellipse cx="${x[0]}" cy="${x[1]}" rx="${9+i%4*2}" ry="6" transform="rotate(${a+90} ${x[0]} ${x[1]})" fill="#a85a17" opacity=".75"/>`}
 let fro='';const id=p?'cp':'cg';[[150,120,34],[250,110,30],[205,170,36],[120,190,30],[285,185,34],[150,265,36],[235,255,38],[295,250,24],[190,315,26],[110,245,18],[215,85,20],[262,305,20]].forEach(([x,y,k],i)=>{fro+=`<path transform="translate(${x} ${y}) rotate(${i*47})" d="M-${k} 0Q-${k}-${k*.9} 0-${k*.8} ${k*1.1}-${k*.7} ${k} 0 ${k*.8} ${k} 0 ${k*.85}-${k} ${k*.9}-${k} 0z" fill="#fff0bd"/><ellipse cx="${x-4}" cy="${y-6}" rx="${k*.45}" ry="${k*.25}" fill="#fff" opacity=".7"/>`});
 return h+svg(21,`<g class="dore">${taches}</g>`)+svg(22,`<g class="sauce"><path d="${secteur(146,p)}" fill="#d42a17"/><path d="${secteur(118,p)}" fill="#e23f24"/></g>`)+svg(25,`<clipPath id="${id}"><path d="${secteur(143,p)}"/></clipPath><g clip-path="url(#${id})"><g class="fromage">${fro}</g></g>`)};
const basil='<path d="M4 34Q2 10 30 4 58 10 56 34 46 54 30 56 12 52 4 34z" fill="#2f8f3e"/><path d="M8 40Q30 34 54 28M22 37l-5-14M34 34l2-18" stroke="#8fd06a" stroke-width="3" fill="none" stroke-linecap="round"/>';
const olive='<circle cx="30" cy="30" r="17" fill="#2a1a3a"/><circle cx="30" cy="30" r="7" fill="#d42a17"/><path d="M18 24q4-8 12-8" stroke="#8d78b8" stroke-width="3" fill="none" stroke-linecap="round"/>';
const tomate='<circle cx="30" cy="30" r="23" fill="#e8341f"/><circle cx="30" cy="30" r="18" fill="#ff7a5c"/><path d="M30 14v32M16 22l28 16M44 22L16 38" stroke="#e8341f" stroke-width="4"/><circle cx="24" cy="21" r="2" fill="#ffe0a0"/><circle cx="37" cy="21" r="2" fill="#ffe0a0"/><circle cx="41" cy="31" r="2" fill="#ffe0a0"/><circle cx="19" cy="31" r="2" fill="#ffe0a0"/><circle cx="30" cy="42" r="2" fill="#ffe0a0"/>';
const G=[[-95,30,tomate,1.25],[-48,-88,tomate,1.2],[20,96,tomate,1.25],[88,36,tomate,1.1],[-10,-10,basil,1.25],[-84,-40,basil,1.1],[-40,84,basil,1.15],[62,-68,tomate,1.2],[96,-52,basil,.95],[38,-26,olive,1],[-46,30,olive,1],[58,82,olive,1],[-100,78,olive,.9],[-6,-118,olive,1],[26,42,olive,1],[-60,-14,olive,1]];
const ing=(x,y,s,k,i)=>`<div class="ing" data-i="${i}" data-x="${x}" data-y="${y}" data-k="${k}">${[0,1,2].map(j=>`<svg viewBox="0 0 60 60" data-z="${j*2.6}" style="${j<2?'filter:brightness(.62)':''}" aria-hidden="true">${s}</svg>`).join('')}</div>`;
const dedans=([x,y])=>{const a=(Math.atan2(y,x)*180/Math.PI+360)%360;return a>285&&a<345};
const pelle='<path d="M200 6C310 6 394 92 394 200S330 372 236 392v210q0 26-36 26t-36-26V392C70 372 6 308 6 200S90 6 200 6z" fill="#d79a55"/><path d="M60 110v180M110 60v286M160 40v340M210 36v350M260 44v336M310 70v260M350 120v150M184 420v170M214 420v170" stroke="#b97a38" stroke-width="3" fill="none" opacity=".7"/>';
monde.innerHTML=svg(-14,`<path transform="translate(14 22)" d="M200 6C310 6 394 92 394 200S330 372 236 392v210q0 26-36 26t-36-26V392C70 372 6 308 6 200S90 6 200 6z" fill="#000" opacity=".2"/>`)+svg(-8,`<g style="filter:brightness(.72)">${pelle}</g>`)+svg(-2,pelle)+`<div class="tout"><div class="grande">${pate(false)}${G.map((g,i)=>dedans(g)?'':ing(...g,i)).join('')}</div><div class="part">${pate(true)}${G.map((g,i)=>dedans(g)?ing(...g,i):'').join('')}</div></div>`;
const tout=$('.tout'),part=$('.part'),ings=$$('.ing'),sauces=$$('.sauce'),froms=$$('.fromage'),dores=$$('.dore'),plans=$$('.monde svg');
const S=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)},re=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t<=0?0:1+2.2*Math.pow(t-1,3)+1.2*Math.pow(t-1,2)};
const C=[[0,[255,201,60]],[.15,[255,201,60]],[.19,[255,107,61]],[.33,[255,107,61]],[.37,[226,60,110]],[.43,[226,60,110]],[.48,[34,140,86]],[.66,[34,140,86]],[.71,[178,28,16]],[.82,[178,28,16]],[.87,[74,38,160]],[1,[74,38,160]]];
const ciel=t=>{let i=C.findIndex(c=>c[0]>=t);if(i<1)return C[0][1].join();const[a,p]=C[i-1],[b,q]=C[i];return p.map((v,k)=>Math.round(v+(q[k]-v)*(t-a)/(b-a))).join()};
const T=[[0,'Pâte','La pâte, étalée à la main.'],[.16,'Sauce','La sauce tomate, en rond.'],[.34,'Mozza','La mozzarella.'],[.45,'Basilic','Tomates, olives, basilic.'],[.68,'Au four','Et hop, au four.'],[.85,'','Ce soir, c’est pizza !']];
let finH=90,aire=300,t=0,m=0,e=0,voulu=0,lit=false,vu=false,main=false,dern=0,scene=-1,k=1;
const cale=()=>{const h=$('.ouv').getBoundingClientRect(),a=$('.p-vid .mots').getBoundingClientRect(),b=$('.banc').getBoundingClientRect(),large=h.width>860;
 const y0=large?20:a.bottom-h.top,y1=b.top-h.top-(large?10:52),H=y1-y0;k=Math.min(H/(large?430:372),h.width/(large?900:392));F.style.setProperty('--cx',(large?h.width*.62:h.width/2)+'px');F.style.setProperty('--cy',y0+H/2+'px');mot.style.left=(large?h.width*.62-h.width/2:0)+'px';mot.style.top=(y0+H*(large?.7:.72)-h.height/2)+'px';finH=fin.offsetHeight;aire=H;F.style.setProperty('--fy',y1-finH-(large?74:10)+'px');cam.style.perspective=1150*k+'px';dessine()};
const dessine=()=>{F.style.setProperty('--ciel',`rgb(${ciel(t)})`);ray.style.transform=`rotate(${t*90}deg)`;
 const loin=S(.84,.93,t),petit=1-loin*(1-Math.max(.4,Math.min(1,(aire-finH)/aire*(e*.42+.94)-(1-e)*.04)));
 monde.style.transform=`translateY(${-(finH*.5+(1-e)*6)*loin}px) scale3d(${k*(1-.14*e)*petit},${k*(1-.14*e)*petit},${k*petit}) rotateX(${e*(58-16*S(.4,.7,t))}deg) rotateZ(${e*(-38+t*150)+(1-e)*(-10+t*26)}deg)`;
 plans.forEach(s=>{if(!s.parentNode.classList.contains('ing'))s.style.transform=`translateZ(${s.dataset.z*(.02+e*.98)}px)`});
 const p=re(.02,.15,t),q=.24+.76*p;tout.style.transform=`scale3d(${q},${q},${1+(1-p)*3.2*e})`;
 sauces.forEach(s=>{const v=S(.17,.32,t);s.style.transform=`rotate(${(1-v)*-220}deg) scale(${v})`});
 froms.forEach(s=>s.style.transform=`scale(${re(.35,.43,t)})`);
 dores.forEach(s=>s.style.opacity=S(.7,.8,t));
 ings.forEach(g=>{const i=+g.dataset.i,a=.455+i*.0105,v=S(a,a+.06,t);g.style.transform=`translate3d(${g.dataset.x}px,${g.dataset.y}px,${27*(.02+e*.98)+(1-v)*(e?420:560)}px) rotateZ(${i*53+(1-v)*200}deg) scale(${g.dataset.k})`;g.style.opacity=v>.02?1:0;[...g.children].forEach(s=>s.style.transform=`translateZ(${s.dataset.z*e}px)`)});
 const o=S(.8,.9,t),an=-45*Math.PI/180;part.style.transform=`translate3d(${Math.cos(an)*62*o}px,${Math.sin(an)*62*o}px,${60*o*e}px)`;
 let n=T.findIndex((x,i)=>t>=x[0]&&(!T[i+1]||t<T[i+1][0]));if(n!=scene){scene=n;mot.textContent=T[n][1];mot.style.fontSize=T[n][1].length>5?'min(25vw,30vh)':'';st.textContent=T[n][2];if(!calme&&lit)mot.animate([{transform:'translateY(18%) scale(.9)',opacity:0},{transform:'none',opacity:1}],{duration:260,easing:'cubic-bezier(.2,1.4,.4,1)'})}
 mot.style.opacity=1-e;const f=re(.88,.95,t);fin.style.opacity=f>.05?1:0;fin.style.transform=`scale(${Math.max(.01,f)})`;
 if(!main||lit)r.value=t*1000;r.setAttribute('aria-valuetext',T[n][2])};
const boucle=n=>{const d=Math.max(0,Math.min(60,n-dern));dern=n;let bouge=false;
 if(lit&&vu&&!document.hidden){t+=d/10500;if(t>=1.12)t=0;bouge=true}
 if(Math.abs(voulu-e)>.002){e+=(voulu-e)*Math.min(1,d/140);bouge=true}else e=voulu;
 const vrai=t;t=Math.max(0,Math.min(1,t));dessine();t=vrai;if(bouge)requestAnimationFrame(boucle);else dort=true};
let dort=true;const anime=()=>{if(dort){dort=false;dern=performance.now();requestAnimationFrame(boucle)}};
const lire=v=>{lit=v;jeu.setAttribute('aria-label',v?'Mettre le film en pause':'Lire le film');jeu.innerHTML=v?'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h5v18H5zM14 3h5v18h-5z"/></svg>':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2l16 10L6 22z"/></svg>';sous.classList.toggle('pause',!v);if(v)anime()};
const mode=i=>{pi(bs[i],bs);voulu=i;sous.hidden=!i;if(calme){e=i;dessine()}else anime();cale()};
bs.forEach((b,i)=>b.onclick=()=>mode(i));jeu.onclick=()=>{main=true;if(!lit&&t>=1)t=0;lire(!lit)};
r.oninput=()=>{main=true;lire(false);t=r.value/1000;dessine()};
let x0=null,t0;const O=$('.ouv');O.addEventListener('pointerdown',v=>{if(v.target.closest('a,button,input,.banc'))return;main=true;x0=v.clientX;t0=Math.min(1,t);O.setPointerCapture(v.pointerId)});O.addEventListener('pointermove',v=>{if(x0==null||Math.abs(v.clientX-x0)<6)return;lire(false);t=Math.min(1,Math.max(0,t0+(v.clientX-x0)/F.clientWidth*.9));r.value=t*1000;dessine()});['pointerup','pointercancel'].forEach(n=>O.addEventListener(n,()=>x0=null));
new ResizeObserver(cale).observe($('.ouv'));document.fonts?.ready.then(cale);
guette(F,v=>{vu=v;if(v&&lit)anime()},.2);
if(calme){t=.95;lire(false);mode(1)}else{lire(true);mode(1)}
window.film={va:(x,i)=>{lire(false);t=x;voulu=e=i;pi(bs[i],bs);sous.hidden=!i;cale();dessine()}}}
