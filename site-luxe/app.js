(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
const borne=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),doux=t=>t*t*(3-2*t),mix=(a,b,t)=>a+(b-a)*t;
let nom='Votre nom';

/* ---------- 1. la presse : papier, gaufrage et cuivre calculés point par point ---------- */
const cv=$('#papier');let gl=null,U={},tex,frappe=0,cible=1,lum={x:.3,y:.72},but={x:.3,y:.72},souris=0,visible=true,balai=-.3;
const VS='attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;varying vec2 v;uniform sampler2D T;uniform vec2 R,L;uniform float P,B,D;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float grain(vec2 p){return n(p*.34)*.5+n(p*vec2(.09,.5)+7.)*.32+n(p*vec2(.62,.1)+31.)*.3+n(p*1.1)*.2;}
float haut(vec2 u){return -texture2D(T,u).g*P;}
void main(){vec2 px=v*R/D,e=1.6/(R/D);vec4 t=texture2D(T,v);
 vec2 g=vec2(haut(v+vec2(e.x,0.))-haut(v-vec2(e.x,0.)),haut(v+vec2(0.,e.y))-haut(v-vec2(0.,e.y)));
 vec2 q=vec2(grain(px+vec2(1.,0.))-grain(px-vec2(1.,0.)),grain(px+vec2(0.,1.))-grain(px-vec2(0.,1.)));
 vec2 asp=vec2(R.x/R.y,1.);vec3 l=normalize(vec3((L-v)*asp,.42));
 vec3 N=normalize(vec3(-g*2.6-q*.34,1.));float d=max(dot(N,l),0.);
 float loin=length((L-v)*asp);vec3 papier=mix(vec3(.30,.062,.105),vec3(.15,.028,.052),smoothstep(0.,1.25,loin));
 vec3 c=papier*(.42+1.02*d);c+=vec3(.9,.55,.5)*pow(max(dot(N,normalize(l+vec3(0.,0.,1.))),0.),26.)*.035;
 c*=1.-.5*smoothstep(.02,.6,t.g)*(1.-t.r)*P;
 vec2 f=vec2(n(px*.05)-.5,n(px*.05+9.)-.5);vec3 M=normalize(vec3(-g*3.4-q*.05-f*.16,1.));
 float r=dot(normalize(vec3((v-L)*asp,.55)),vec3(M.xy*1.5,M.z));float b=(v.x-L.x)*asp.x*1.15+(v.y-L.y)*.62+M.x*1.7+M.y*.9;
 float s=.5+.5*sin(b*5.2+1.2);float k=pow(s,2.2);vec3 cu=mix(vec3(.36,.135,.075),vec3(.84,.46,.30),k);cu=mix(cu,vec3(1.,.88,.77),pow(s,13.)*.92);
 cu*=.62+.6*smoothstep(1.5,.1,loin);float w=smoothstep(.13,0.,abs(v.x*.86+v.y*.3-B));cu+=vec3(1.,.82,.68)*w*.75;
 cu*=.93+.12*n(px*.9);float m=smoothstep(.35,.65,t.r)*smoothstep(.12,.5,P);c=mix(c,cu,m);
 gl_FragColor=vec4(pow(c,vec3(.92)),1.);}`;
function initGL(){try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'})}catch{}if(!gl)return;
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o};
 const p=gl.createProgram();try{gl.attachShader(p,sh(35633,VS));gl.attachShader(p,sh(35632,FS));gl.linkProgram(p)}catch(e){gl=null;return}
 gl.useProgram(p);gl.bindBuffer(34962,gl.createBuffer());gl.bufferData(34962,new Float32Array([-1,-1,3,-1,-1,3]),35044);gl.enableVertexAttribArray(0);gl.bindAttribLocation(p,0,'a');gl.vertexAttribPointer(gl.getAttribLocation(p,'a'),2,5126,false,0,0);
 'T R L P B D'.split(' ').forEach(k=>U[k]=gl.getUniformLocation(p,k));tex=gl.createTexture();gl.bindTexture(3553,tex);[[10241,9729],[10240,9729],[10242,33071],[10243,33071]].forEach(([a,b])=>gl.texParameteri(3553,a,b));gl.pixelStorei(37440,true);
 cv.addEventListener('webglcontextlost',()=>{gl=null;document.documentElement.classList.remove('gl')});document.documentElement.classList.add('gl')}
const enLignes=(g,mots,l)=>{const L=[];let c='';mots.forEach(m=>{const e=c?c+' '+m:m;if(c&&g.measureText(e).width>l){L.push(c);c=m}else c=e});L.push(c);return L};
let D=1;
function graver(){if(!gl)return;D=Math.min(devicePixelRatio||1,innerWidth<821?1.6:1.35);const W=Math.round(cv.clientWidth*D),H=Math.round(cv.clientHeight*D);cv.width=W;cv.height=H;
 const o=document.createElement('canvas');o.width=W;o.height=H;const g=o.getContext('2d'),bas=$('.bas').offsetHeight*D,tete=70*D,zone=H-bas-tete-30*D,large=W*.88,mots=nom.split(/\s+/);
 let t=Math.min(zone*.86,W*.34),L;for(;t>18;t*=.955){g.font=`${t}px Gloock,Georgia,serif`;L=enLignes(g,mots,large);if(L.length*t*.98<=zone&&L.every(x=>g.measureText(x).width<=large))break}
 const y0=tete+zone/2+20*D-(L.length-1)*t*.49;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#000';g.fillRect(0,0,W,H);
 /* canal vert : la pression, floue ; canal rouge : le cuivre, net */
 g.shadowColor='#0f0';g.shadowBlur=Math.max(5,t*.045);g.shadowOffsetX=W*2;g.fillStyle='#0f0';L.forEach((x,i)=>{g.fillText(x,W/2-W*2,y0+i*t*.98)});g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetX=0;g.globalCompositeOperation='lighter';g.fillStyle='#f00';L.forEach((x,i)=>g.fillText(x,W/2,y0+i*t*.98));
 gl.bindTexture(3553,tex);gl.texImage2D(3553,0,6408,6408,5121,o);gl.viewport(0,0,W,H);gl.uniform2f(U.R,W,H);gl.uniform1f(U.D,D)}
function peindre(){if(!gl)return;gl.uniform2f(U.L,lum.x,lum.y);gl.uniform1f(U.P,frappe);gl.uniform1f(U.B,balai);gl.drawArrays(4,0,3)}
const presser=()=>{frappe=0;balai=-.3;depart=performance.now()};let depart=0;
initGL();
$('.presse').addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();but={x:(e.clientX-r.left)/r.width,y:1-(e.clientY-r.top)/r.height};souris=performance.now()},{passive:true});
new IntersectionObserver(e=>{visible=e[0].isIntersecting;if(visible)boucle()}).observe(cv);
let tourne=false,avantT=0;function boucle(){if(tourne||!gl)return;tourne=true;requestAnimationFrame(tic)}
function tic(t){if(!visible||!gl||document.hidden){tourne=false;return}const dt=Math.min(50,t-avantT);avantT=t;
 const x=borne((t-depart)/700);frappe=calme?1:x<.55?Math.pow(x/.55,3)*1.14:mix(1.14,1,doux((x-.55)/.45));balai=calme?-.3:mix(-.25,1.5,doux(borne((t-depart-420)/1900)));
 if(!calme&&t-souris>2200)but={x:.5+.36*Math.sin(t/4200),y:.66+.16*Math.cos(t/3100)};const k=1-Math.exp(-dt/260);lum.x+=(but.x-lum.x)*k;lum.y+=(but.y-lum.y)*k;peindre();
 if(calme&&x===1){tourne=false;return}requestAnimationFrame(tic)}
document.addEventListener('visibilitychange',()=>!document.hidden&&boucle());

/* ---------- le nom écrit partout ---------- */
function nommer(){$$('.nom').forEach(e=>e.textContent=nom);const long=Math.max(...nom.split(/\s+/).map(m=>m.length)),k=borne(Math.min(9/Math.max(nom.length,7),6.2/Math.max(long,4)),.34,1.05);$('.feuille').style.setProperty('--k',k);$('.lettre').textContent=nom[0].toUpperCase();
 const z=$('.lettres');z.textContent='';let i=0;const mots=nom.split(/\s+/).slice(0,4);z.style.fontSize=Math.min(34,150/Math.max(...mots.map(m=>m.length),4))+'cqw';mots.forEach(m=>{const s=document.createElement('span');[...m].forEach(c=>{const l=document.createElement('i');l.textContent=c;l.style.setProperty('--i',i++);s.append(l)});z.append(s)})}
const champ=$('#essai');let att;champ.addEventListener('input',()=>{clearTimeout(att);att=setTimeout(()=>{nom=champ.value.trim().replace(/\s+/g,' ')||'Votre nom';nommer();$('#commerce').value=champ.value.trim();graver();presser();if(calme)frappe=1;boucle()},260)});
$('.essai').addEventListener('submit',e=>{e.preventDefault();champ.blur()});nommer();

/* ---------- le Ventoux, gravé ligne à ligne comme un billet ---------- */
const crete=x=>{const p=[[0,.1],[.1,.17],[.22,.34],[.33,.52],[.43,.76],[.5,.95],[.535,1],[.57,.94],[.66,.8],[.76,.62],[.88,.4],[1,.27]];let i=1;while(p[i][0]<x&&i<p.length-1)i++;const [a,b]=[p[i-1],p[i]];return mix(a[1],b[1],doux(borne((x-a[0])/(b[0]-a[0]))))};
const bruit=(x,s)=>Math.sin(x*13.1+s)*.5+Math.sin(x*29.7+s*2.3)*.3+Math.sin(x*61.3+s*5.1)*.2;
function graverMont(c,lum=.35,coul='#dc9771',pas=5){const w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;const d=Math.min(devicePixelRatio||1,2);c.width=w*d;c.height=h*d;const g=c.getContext('2d');g.scale(d,d);g.fillStyle=coul;const N=Math.round(h/pas),sx=Math.max(3,w/320);
 for(let j=0;j<N;j++){const v=j/N;/* chaque trait épouse la pente puis s'aplatit vers la plaine */
  const pts=[];for(let x=0;x<=w+sx;x+=sx){const u=x/w,cr=crete(u)+bruit(u,1)*.022,y=h*(1-cr*.86*Math.pow(1-v,1.35)-(1-v)*.05)+bruit(u,3+j*.12)*h*.012*(1-v);
   const pente=(crete(Math.min(1,u+.012))-crete(Math.max(0,u-.012)))*14,ravin=bruit(u*2.2+v*.5,j*.05+2),eclat=borne(.5+(lum-u)*pente*.9+ravin*.42);pts.push([x,y,(.25+eclat*pas*.52)*(1-v*.45)])}
  g.beginPath();pts.forEach(([x,y,e],i)=>i?g.lineTo(x,y-e/2):g.moveTo(x,y-e/2));pts.reverse().forEach(([x,y,e])=>g.lineTo(x,y+e/2));g.fill()}}

/* ---------- 2. une feuille, cinq métiers ---------- */
const scene=$('#feuille'),feuille=$('.feuille'),ombre=$('.ombre'),etats=$$('.etat'),leg=$$('.legendes li'),vg=$('.volet.g'),vd=$('.volet.d'),page=$('.page');let formes=[],placeW=0,etatVu=-1;
function mesurer(){const p=$('.plateau').getBoundingClientRect(),W=p.width,H=p.height*(innerWidth<821?.8:.74);placeW=W;const f=(r,mw=.82)=>{let w=Math.min(W*mw,H*r);return[w,w/r]};
 formes=[f(1.55,.72),f(.7),innerWidth<821?f(.62,.31):f(.62,.29),f(1.5,.9),f(.5625)];$$('.grav').forEach(c=>{c.dataset.fait=''})}
function jouer(p){const n=5,q=borne(p)*(n-1),i=Math.min(n-2,Math.floor(q)),z=q-i,t=doux(borne((z-.3)/.5)),a=t<.5?i:i+1;const F=formes[i],G=formes[i+1];if(!F)return;
 const w=mix(F[0],G[0],t),h=mix(F[1],G[1],t);feuille.style.setProperty('--w',w+'px');feuille.style.setProperty('--h',h+'px');
 const ry=t<.5?t*180:t*180-180,dehors=Math.sin(t*Math.PI),pose=[-7,5,0,-6,8],pi=mix(pose[i],pose[i+1],t);feuille.style.transform=`translateY(${-dehors*26}px) rotateX(${mix(6,3,Math.abs(z-.5)*2)+dehors*12}deg) rotateY(${ry+pi}deg) rotateZ(${mix([-3,2,0,0,-2][i],[-3,2,0,0,-2][i+1],t)}deg)`;
 feuille.style.setProperty('--lx',(100-(q*47)%100)+'%');ombre.style.transform=`translate(-50%,${h/2+10}px) scale(${w/400*(1-dehors*.55)},${1-dehors*.3})`;ombre.style.opacity=1-dehors*.4;
 if(a!==etatVu){etatVu=a;etats.forEach((e,j)=>e.classList.toggle('vu',j===a));$$('.grav',etats[a]).forEach(c=>{if(!c.dataset.fait){graverMont(c,.35,a===2?'#e9cfca':'#dc9771',a===2?4:5);c.dataset.fait=1}})}
 leg.forEach((l,j)=>l.classList.toggle('ici',j===a));
 /* le menu ouvre ses volets quand il est de face */
 const o=doux(borne((q-1.78)/.2))*(1-doux(borne((q-2.1)/.2)));[vg,vd].forEach((v,s)=>{v.style.visibility=a===2&&o>.02?'visible':'hidden';v.style.transform=`rotateY(${(s?1:-1)*-(1-o)*100+(s?-1:1)*14*o}deg)`});
 page.style.transform=`translateY(${-borne((q-2.85)/.42)*46}%)`}

/* ---------- défilement ---------- */
const table=$('.table'),loupe=$('.loupe'),img=$('img',table),tourneC=$('.tourne'),mass=$('.massicot'),bandes=$$('.bande'),prix=$('.prix'),mobile=$('.mobile');let doigt=null,lp=null;
function viser(x,y){const r=img.getBoundingClientRect(),d=loupe.offsetWidth,z=2.3,w=img.offsetWidth,h=img.offsetHeight;loupe.style.backgroundImage=`url(${img.currentSrc||img.src})`;loupe.style.backgroundSize=`${w*z}px ${h*z}px`;loupe.style.backgroundPosition=`${d/2-x*w*z}px ${d/2-y*h*z}px`;loupe.style.transform=`translate(${x*w-d/2}px,${y*h-d/2}px)`}
table.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;const r=img.getBoundingClientRect();doigt=[borne((e.clientX-r.left)/r.width),borne((e.clientY-r.top)/r.height)];suivre()},{passive:true});table.addEventListener('pointerleave',()=>{doigt=null;suivre()});
const avance=(e,f=0)=>{const r=e.getBoundingClientRect();return borne((innerHeight*f-r.top)/(r.height-innerHeight*(1-f*0)))};
let prevu=false;function suivre(){if(!prevu){prevu=true;requestAnimationFrame(peindreTout)}}
function peindreTout(){prevu=false;const H=innerHeight,pres=e=>{const r=e.getBoundingClientRect();return r.bottom>-80&&r.top<H+80?r:null};let r;
 if(calme){return}
 if(r=pres(scene))jouer(borne(-r.top/(r.height-H)));
 if(r=pres(table)){const p=borne((H*.95-r.top)/(H*.9+r.height));const v=doigt||[mix(.12,.86,doux(p)),.5+Math.sin(p*5.2+.5)*.24];if(!lp)lp=v.slice();const k=doigt?.28:.16;lp[0]+=(v[0]-lp[0])*k;lp[1]+=(v[1]-lp[1])*k;viser(...lp);if(Math.abs(v[0]-lp[0])+Math.abs(v[1]-lp[1])>.002)suivre()}
 if(r=pres(tourneC))tourneC.style.setProperty('--ry',-14+194*doux(borne((H*.62-r.top)/(H*.5)))+'deg');
 if(r=pres(prix))prix.style.setProperty('--lx',borne((H-r.top)/(H+r.height))*100+'%');
 if(r=pres(mass)){const p=borne((-r.top/(r.height-H)-.12)/.7),c=[[0,-1],[0,1],[-1,0],[1,0]];bandes.forEach((b,i)=>{const t=doux(borne(p*2.6-i*.5)),[x,y]=c[i];b.style.transform=`translate(${x*t*26}vw,${y*t*34+(x?t*60:0)}vh) rotate(${(i%2?1:-1)*t*(x?9:5)}deg)`})}
 const f=$('.contact form').getBoundingClientRect(),cache=scrollY<H*.9||f.top<H&&f.bottom>0||$('.contact').getBoundingClientRect().top<H*.4;mobile.hidden=cache}
addEventListener('scroll',suivre,{passive:true});
if(calme){document.documentElement.classList.remove('js');mobile.hidden=true}
let lg=0;function tailler(){if(innerWidth===lg&&lg&&matchMedia('(pointer:coarse)').matches)return;lg=innerWidth;graver();mesurer();etatVu=-1;mont.vu&&dessinerMont();suivre();boucle()}
const mont={vu:false},dessinerMont=()=>graverMont($('#ventoux'),.38,'#b96f4e',innerWidth<821?5:7);new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){mont.vu=true;dessinerMont();o.disconnect()}},{rootMargin:'400px'}).observe($('#ventoux'));
addEventListener('resize',tailler);document.fonts.load('40px Gloock').finally(()=>{lg=0;tailler();presser();boucle()});

/* ---------- le devis ---------- */
const f=$('form[name=demande-flyer]'),etat=$('.etat');f.addEventListener('submit',async e=>{e.preventDefault();const b=$('button',f);b.disabled=true;etat.textContent='Envoi en cours…';
 try{const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()});if(!r.ok)throw 0;f.reset();etat.textContent='Demande reçue. Je vous réponds personnellement.'}
 catch{etat.textContent='L’envoi n’a pas marché. Appelez-moi au 06 10 55 71 25, ou écrivez à ilandasilva028@gmail.com.'}b.disabled=false});
})();
