(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
const borne=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),doux=t=>t*t*(3-2*t),mix=(a,b,t)=>a+(b-a)*t;
let nom='Votre nom';

/* ---------- 1. la nuit : le vrai relief du Ventoux vu de Sarrians, et les étoiles qui écrivent le nom ---------- */
const cv=$('#ciel');let gl=null,U={},UP={},pf,pe,tex,relief,tri,pts,nb=0,lum={x:.7,y:.6},but={x:.7,y:.6},souris=0,visible=true,depart=0,cibles=null,M=[0,0,1,1];
const VS='attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;varying vec2 v;uniform sampler2D T,V;uniform vec2 R,L;uniform vec4 M;uniform float P,B,D,S;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float etoiles(vec2 p,float c,float seuil){vec2 i=floor(p/c),f=p/c-i;float r=h(i);if(r<seuil)return 0.;vec2 o=vec2(h(i+3.7),h(i+9.1))*.7+.15;float t=.6+.4*sin(S*(.6+r*1.7)+r*60.);return smoothstep(1.25/c+.05*h(i+5.),0.,length(f-o))*t*(.35+.65*h(i+1.3));}
float couche(vec2 u,float k){return texture2D(V,vec2(u.x,1.-(k+1.)/4.+clamp(u.y,.004,.996)/4.)).r;}
void main(){vec2 px=v*R/D;float asp=R.x/R.y;vec2 q=vec2((v.x-L.x)*asp,v.y-L.y);
 float hz=(M.y+M.w*.6)/R.y;vec3 c=mix(vec3(.105,.098,.165),vec3(.036,.034,.058),smoothstep(hz-.1,1.05,v.y));
 float lac=dot(v-vec2(.5,.8),vec2(-.42,.9)),br=n(px*.008+3.)*.6+n(px*.021)*.3+n(px*.06)*.1;
 float voie=exp(-lac*lac*26.)*smoothstep(.28,.85,br);c+=vec3(.20,.17,.19)*voie*.62;
 c+=vec3(1.,.95,.86)*(etoiles(px,34.,.72)*.95+etoiles(px+91.,13.,.9)*.5*(.5+voie*2.));
 c+=vec3(.84,.60,.33)*(exp(-dot(q*vec2(.8,1.5),q*vec2(.8,1.5))*7.)*.42+exp(-abs(v.y-hz)*9.)*.09);
 vec4 t=texture2D(T,v);vec2 e=1.6/(R/D);
 if(t.g>.01){vec2 g=-vec2(texture2D(T,v+vec2(e.x,0.)).g-texture2D(T,v-vec2(e.x,0.)).g,texture2D(T,v+vec2(0.,e.y)).g-texture2D(T,v-vec2(0.,e.y)).g);
  vec2 f=vec2(n(px*.05)-.5,n(px*.05+9.)-.5);vec3 N=normalize(vec3(-g*3.4-f*.16,1.));
  float b=q.x*1.15+q.y*.62+N.x*1.7+N.y*.9,s=.5+.5*sin(b*5.2+1.2);vec3 o=mix(vec3(.40,.26,.11),vec3(.86,.67,.41),pow(s,2.));o=mix(o,vec3(1.,.96,.86),pow(s,12.)*.95);
  o+=vec3(1.,.9,.7)*smoothstep(.12,0.,abs(v.x*.86+v.y*.3-B))*.7;
  float a=smoothstep(.35,.65,t.r)*smoothstep(0.,.22,P*1.25-n(px*.045)*.7-n(px*.2)*.3);c+=vec3(.5,.34,.16)*t.g*P*.22;c=mix(c,o,a);}
 vec2 u=(v*R-M.xy)/M.zw;float bas=smoothstep(-.02,.0,u.y);
 float d=u.y<1.?couche(u,2.):0.,m=smoothstep(.05,.13,d)*step(u.y,.995);
 if(m>0.){vec3 N=vec3(couche(u,0.)*2.-1.,0.,couche(u,1.)*2.-1.);N.y=sqrt(max(0.,1.-dot(N.xz,N.xz)));float al=couche(u,3.);
  float loin=clamp((1.-d)/.8,0.,1.);vec3 l=normalize(vec3((L.x-v.x)*asp*2.6,.34,.30));float di=pow(max(dot(N,l),0.),1.25);
  vec3 ro=mix(vec3(.155,.150,.215),vec3(.86,.80,.71),al*.9);vec3 k=ro*(.075+di*1.02)*mix(.42,1.05,loin);
  k+=vec3(.84,.60,.33)*pow(1.-clamp(N.z*1.3,0.,1.),2.)*.12*exp(-abs(q.x)*2.2)*loin;k+=vec3(.05,.047,.078)*loin;
  float vil=(1.-smoothstep(.06,.26,u.y))*step(.0,u.y);vec2 pp=px*vec2(1.,1.9);k+=vec3(1.,.74,.40)*etoiles(pp,17.,.86)*vil*.95;
  c=mix(c,k,m);}
 c=mix(c,vec3(.043,.039,.067),(1.-smoothstep(-.05,.30,u.y))*.86);if(u.y<0.)c=mix(vec3(.043,.039,.067),c,bas);
 c+=(h(px+S)-.5)*.012;gl_FragColor=vec4(c,1.);}`;
const VP='attribute vec4 a;attribute vec3 b;uniform vec2 R;uniform float K,D,S;varying float o;void main(){float t=clamp((K-b.x)/.62,0.,1.);float e=1.-pow(1.-t,3.);vec2 d=a.zw-a.xy;vec2 p=mix(a.xy,a.zw,e)+vec2(-d.y,d.x)*sin(e*3.14159)*b.z;gl_Position=vec4(p*2.-1.,0.,1.);o=(.35+.65*e)*(1.-smoothstep(1.12,1.75,K)*.93)*(.7+.3*sin(S*3.+b.x*40.))*smoothstep(0.,.12,K);gl_PointSize=b.y*D*(1.+(1.-e)*.5);}';
const FP='precision mediump float;varying float o;void main(){float r=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(1.,.88,.66)*o*(exp(-r*r*5.)),1.);}';
function initGL(){try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'})}catch{}if(!gl)return;
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o},pro=(a,b)=>{const p=gl.createProgram();gl.attachShader(p,sh(35633,a));gl.attachShader(p,sh(35632,b));gl.linkProgram(p);return p};
 try{pf=pro(VS,FS);pe=pro(VP,FP)}catch(e){console.warn(e);gl=null;return}
 tri=gl.createBuffer();gl.bindBuffer(34962,tri);gl.bufferData(34962,new Float32Array([-1,-1,3,-1,-1,3]),35044);pts=gl.createBuffer();
 'T V R L M P B D S'.split(' ').forEach(k=>U[k]=gl.getUniformLocation(pf,k));'R K D S'.split(' ').forEach(k=>UP[k]=gl.getUniformLocation(pe,k));
 const nt=()=>{const x=gl.createTexture();gl.bindTexture(3553,x);[[10241,9729],[10240,9729],[10242,33071],[10243,33071]].forEach(([a,b])=>gl.texParameteri(3553,a,b));gl.texImage2D(3553,0,6408,1,1,0,6408,5121,new Uint8Array(4));return x};
 gl.pixelStorei(37440,true);tex=nt();relief=nt();const im=new Image();im.onload=()=>{if(!gl)return;gl.activeTexture(33985);gl.bindTexture(3553,relief);gl.texImage2D(3553,0,6408,6408,5121,im);boucle()};im.src='relief.webp';
 cv.addEventListener('webglcontextlost',()=>{gl=null;document.documentElement.classList.remove('gl')});document.documentElement.classList.add('gl')}
const enLignes=(g,mots,l)=>{const L=[];let c='';mots.forEach(m=>{const e=c?c+' '+m:m;if(c&&g.measureText(e).width>l){L.push(c);c=m}else c=e});L.push(c);return L};
let D=1;
function graver(){if(!gl)return;const tel=innerWidth<821;D=Math.min(devicePixelRatio||1,tel?1.6:1.35);const W=Math.round(cv.clientWidth*D),H=Math.round(cv.clientHeight*D);cv.width=W;cv.height=H;
 const bas=$('.bas').offsetHeight*D,mw=tel?W*2.35:Math.max(W*1.04,H*1.45),mh=Math.min(mw*.261*(tel?1.22:1.16),H*.5),y0=bas*(tel?.66:.3);M=[W*(tel?.5:.6)-mw*.438,y0,mw,mh];if(!tel)M[0]=borne(M[0],W-mw,0);
 const o=document.createElement('canvas');o.width=W;o.height=H;const g=o.getContext('2d',{willReadFrequently:true}),tete=(tel?66:84)*D,fin=H-y0-mh*.985,zone=fin-tete-10*D,large=W*.88,mots=nom.split(/\s+/);
 let t=Math.min(zone*1.05,W*.34),L;for(;t>18;t*=.955){g.font=`${t}px Gloock,Georgia,serif`;L=enLignes(g,mots,large);if(L.length*t*.98<=zone*1.06&&L.every(x=>g.measureText(x).width<=large))break}
 const yt=tete+zone*.5+t*.02-(L.length-1)*t*.49;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#000';g.fillRect(0,0,W,H);
 /* canal vert : le relief, flou ; canal rouge : la lettre, nette */
 g.shadowColor='#0f0';g.shadowBlur=Math.max(5,t*.045);g.shadowOffsetX=W*2;g.fillStyle='#0f0';L.forEach((x,i)=>g.fillText(x,W/2-W*2,yt+i*t*.98));g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetX=0;g.globalCompositeOperation='lighter';g.fillStyle='#f00';L.forEach((x,i)=>g.fillText(x,W/2,yt+i*t*.98));
 gl.activeTexture(33984);gl.bindTexture(3553,tex);gl.texImage2D(3553,0,6408,6408,5121,o);semer(g,W,H,Math.max(0,Math.floor(yt-t)),Math.min(H,Math.ceil(yt+L.length*t)),tel?1000:1700)}
/* chaque étoile part du ciel, ou de l'ancien nom, et rejoint une lettre du nouveau */
function semer(g,W,H,y0,y1,N){const im=g.getImageData(0,y0,W,Math.max(1,y1-y0)).data,l=[],pas=Math.max(2,Math.round(W/420));for(let y=0;y<y1-y0;y+=pas)for(let x=0;x<W;x+=pas)if(im[(y*W+x)*4]>140)l.push(x/W,1-(y+y0)/H);
 const n2=l.length/2,A=new Float32Array(N*7),neuf=[];if(!n2){nb=0;return}for(let i=0;i<N;i++){const k=Math.floor(Math.random()*n2)*2,x=l[k],y=l[k+1],av=cibles&&cibles[i],r=Math.random();neuf.push([x,y]);A.set([av?av[0]:Math.random()*1.2-.1,av?av[1]:.45+Math.random()*.6,x,y,r*.38,1.8+Math.pow(Math.random(),3)*5.5,(Math.random()-.5)*(av?1.5:.7)],i*7)}
 cibles=neuf;nb=N;gl.bindBuffer(34962,pts);gl.bufferData(34962,A,35044)}
const presser=()=>{depart=performance.now()};
function peindre(t){if(!gl)return;const s=calme?1:t/1000%600,k=calme?9:(t-depart)/1450,W=cv.width,H=cv.height;gl.viewport(0,0,W,H);
 gl.useProgram(pf);gl.disable(3042);gl.bindBuffer(34962,tri);let a=gl.getAttribLocation(pf,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,5126,false,0,0);gl.uniform1i(U.T,0);gl.uniform1i(U.V,1);gl.activeTexture(33985);gl.bindTexture(3553,relief);gl.activeTexture(33984);gl.bindTexture(3553,tex);
 gl.uniform2f(U.R,W,H);gl.uniform2f(U.L,lum.x,lum.y);gl.uniform4f(U.M,...M);gl.uniform1f(U.D,D);gl.uniform1f(U.S,s);gl.uniform1f(U.P,borne((k-.72)/.75));gl.uniform1f(U.B,calme?-.3:mix(-.25,1.5,doux(borne((k-1.05)/1.5))));gl.drawArrays(4,0,3);
 if(nb&&k<9&&!calme){gl.useProgram(pe);gl.enable(3042);gl.blendFunc(1,1);gl.bindBuffer(34962,pts);a=gl.getAttribLocation(pe,'a');const b=gl.getAttribLocation(pe,'b');gl.enableVertexAttribArray(a);gl.enableVertexAttribArray(b);gl.vertexAttribPointer(a,4,5126,false,28,0);gl.vertexAttribPointer(b,3,5126,false,28,16);gl.uniform2f(UP.R,W,H);gl.uniform1f(UP.K,k);gl.uniform1f(UP.D,D);gl.uniform1f(UP.S,s);gl.drawArrays(0,0,nb)}}
initGL();
$('.presse').addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();but={x:(e.clientX-r.left)/r.width,y:Math.max(.42,1-(e.clientY-r.top)/r.height)};souris=performance.now()},{passive:true});
new IntersectionObserver(e=>{visible=e[0].isIntersecting;if(visible)boucle()}).observe(cv);
let tourne=false,avantT=0,pair=0;function boucle(){if(tourne||!gl)return;tourne=true;requestAnimationFrame(tic)}
function tic(t){if(!visible||!gl||document.hidden){tourne=false;return}
 /* une image sur deux quand rien ne presse : la batterie dit merci */
 if(!calme&&t-depart>4200&&t-souris>900&&(pair^=1)){requestAnimationFrame(tic);return}
 const dt=Math.min(50,t-avantT);avantT=t;if(!calme&&t-souris>2200)but={x:.56+.34*Math.sin(t/5200),y:.56+.06*Math.cos(t/4100)};const k=1-Math.exp(-dt/300);lum.x+=(but.x-lum.x)*k;lum.y+=(but.y-lum.y)*k;peindre(t);
 if(calme){tourne=false;return}requestAnimationFrame(tic)}
document.addEventListener('visibilitychange',()=>!document.hidden&&boucle());

/* ---------- le nom écrit partout ---------- */
function nommer(){$$('.nom').forEach(e=>e.textContent=nom);const long=Math.max(...nom.split(/\s+/).map(m=>m.length)),k=borne(Math.min(9/Math.max(nom.length,7),6.2/Math.max(long,4)),.34,1.05);$('.feuille').style.setProperty('--k',k);$('.lettre').textContent=nom[0].toUpperCase();
 const z=$('.lettres');z.textContent='';let i=0;const mots=nom.split(/\s+/).slice(0,4);z.style.fontSize=Math.min(34,150/Math.max(...mots.map(m=>m.length),4))+'cqw';mots.forEach(m=>{const s=document.createElement('span');[...m].forEach(c=>{const l=document.createElement('i');l.textContent=c;l.style.setProperty('--i',i++);s.append(l)});z.append(s)})}
const champ=$('#essai');let att;champ.addEventListener('input',()=>{clearTimeout(att);att=setTimeout(()=>{nom=champ.value.trim().replace(/\s+/g,' ')||'Votre nom';nommer();const n2=$('#nom');if(!n2.dataset.main)n2.value=champ.value.trim();graver();presser();boucle()},260)});
$('.essai').addEventListener('submit',e=>{e.preventDefault();champ.blur()});$('#nom').addEventListener('input',e=>e.target.dataset.main=1);nommer();

/* ---------- le Ventoux, gravé ligne à ligne comme un billet ---------- */
/* profil mesuré : la vraie crête, vue de Sarrians */
const PROFIL=[.484,.483,.515,.54,.581,.61,.636,.631,.62,.599,.589,.617,.553,.589,.596,.611,.639,.633,.661,.718,.73,.765,.797,.854,.912,.976,.997,.998,.988,.973,.998,.963,.939,.928,.905,.873,.862,.84,.827,.817,.791,.77,.763,.741,.721,.71,.695,.681,.664,.657,.648,.628,.615,.608,.589,.579,.574,.557,.544,.543,.541],crete=x=>{const u=borne(x)*60,i=Math.min(59,Math.floor(u)),f=u-i;return (mix(PROFIL[i],PROFIL[i+1],f)-.42)/.58};
const bruit=(x,s)=>Math.sin(x*13.1+s)*.5+Math.sin(x*29.7+s*2.3)*.3+Math.sin(x*61.3+s*5.1)*.2;
function graverMont(c,lum=.35,coul='#d6a96a',pas=5){const w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;const d=Math.min(devicePixelRatio||1,2);c.width=w*d;c.height=h*d;const g=c.getContext('2d');g.scale(d,d);g.fillStyle=coul;const N=Math.round(h/pas),sx=Math.max(3,w/320);
 for(let j=0;j<N;j++){const v=j/N;/* chaque trait épouse la pente puis s'aplatit vers la plaine */
  const pts=[];for(let x=0;x<=w+sx;x+=sx){const u=x/w,cr=crete(u)+bruit(u,1)*.006,y=h*(1-cr*.86*Math.pow(1-v,1.35)-(1-v)*.05)+bruit(u,3+j*.12)*h*.012*(1-v);
   const pente=(crete(Math.min(1,u+.012))-crete(Math.max(0,u-.012)))*14,ravin=bruit(u*2.2+v*.5,j*.05+2),eclat=borne(.5+(lum-u)*pente*.9+ravin*.42);pts.push([x,y,(.25+eclat*pas*.52)*(1-v*.45)])}
  g.beginPath();pts.forEach(([x,y,e],i)=>i?g.lineTo(x,y-e/2):g.moveTo(x,y-e/2));pts.reverse().forEach(([x,y,e])=>g.lineTo(x,y+e/2));g.fill()}}

/* ---------- 2. une feuille, cinq métiers ---------- */
const scene=$('#feuille'),feuille=$('.feuille'),ombre=$('.ombre'),etats=$$('.etat'),leg=$$('.legendes li'),vg=$('.volet.g'),vd=$('.volet.d'),page=$('.page');let formes=[],placeW=0,etatVu=-1;
function mesurer(){const p=$('.plateau').getBoundingClientRect(),W=p.width,H=p.height*(innerWidth<821?.8:.74);placeW=W;const f=(r,mw=.82)=>{let w=Math.min(W*mw,H*r);return[w,w/r]};
 formes=[f(1.5,.9),f(.5625),f(.7),innerWidth<821?f(.62,.31):f(.62,.29),f(1.55,.72)];$$('.grav').forEach(c=>{c.dataset.fait=''})}
function jouer(p){const n=5,q=borne(p)*(n-1),i=Math.min(n-2,Math.floor(q)),z=q-i,t=doux(borne((z-.3)/.5)),a=t<.5?i:i+1;const F=formes[i],G=formes[i+1];if(!F)return;
 const w=mix(F[0],G[0],t),h=mix(F[1],G[1],t);feuille.style.setProperty('--w',w+'px');feuille.style.setProperty('--h',h+'px');
 const ry=t<.5?t*180:t*180-180,dehors=Math.sin(t*Math.PI),pose=[-6,8,5,0,-7],pi=mix(pose[i],pose[i+1],t);const pl=feuille.parentElement;feuille.style.transform=`translate(${(pl.clientWidth-w)/2}px,${(pl.clientHeight-h)/2-dehors*26}px) rotateX(${mix(6,3,Math.abs(z-.5)*2)+dehors*12}deg) rotateY(${ry+pi}deg) rotateZ(${mix([0,-2,2,0,-3][i],[0,-2,2,0,-3][i+1],t)}deg)`;
 feuille.style.setProperty('--lx',(100-(q*47)%100)+'%');ombre.style.transform=`translate(-50%,${h/2+10}px) scale(${w/400*(1-dehors*.55)},${1-dehors*.3})`;ombre.style.opacity=1-dehors*.4;
 if(a!==etatVu){etatVu=a;etats.forEach((e,j)=>e.classList.toggle('vu',j===a));$$('.grav',etats[a]).forEach(c=>{if(!c.dataset.fait){graverMont(c,.35,a===3?'#e4ddd0':'#d6a96a',a===3?4:5);c.dataset.fait=1}})}
 leg.forEach((l,j)=>l.classList.toggle('ici',j===a));
 /* le menu ouvre ses volets quand il est de face */
 const o=doux(borne((q-2.78)/.2))*(1-doux(borne((q-3.1)/.2)));[vg,vd].forEach((v,s)=>{v.style.visibility=a===3&&o>.02?'visible':'hidden';v.style.transform=`rotateY(${(s?1:-1)*-(1-o)*100+(s?-1:1)*14*o}deg)`});
 page.style.transform=`translateY(${-borne((q-.02)/.3)*46}%)`}

/* ---------- défilement ---------- */
const pli=$('.pli'),tourneC=$('.tourne'),mass=$('.massicot'),bandes=$$('.bande'),prix=$('.prix'),mobile=$('.mobile');
/* le dépliant : la couverture s'ouvre, puis le volet de droite. Le défilement l'ouvre, le doigt décide ensuite */
let ouv=calme?1:0,main=false,anim=0;const feu=$('.feuillet'),pg=$('.pan.g'),pd=$('.pan.d'),sol=$('.solpli'),geste=$('.geste');
function plier(o){ouv=o;const g=1-doux(borne(o/.62)),d=1-doux(borne((o-.38)/.62)),s=innerWidth<821?1.42:1.16;feu.style.setProperty('--g',g);feu.style.setProperty('--d',d);feu.style.setProperty('--p',mix(.4,1,Math.sin(o*Math.PI)));feu.style.setProperty('--e',mix(s,1,doux(o)));pg.style.setProperty('--o',Math.sin(g*Math.PI)*.3);pd.style.setProperty('--o',Math.sin(d*Math.PI)*.3);sol.style.setProperty('--s',mix(.42,1,doux(o)));const e=o>.5;if(pli.getAttribute('aria-expanded')!==String(e)){pli.setAttribute('aria-expanded',e);geste.textContent=e?'Replier le dépliant':'Déplier le dépliant'}}
pli.addEventListener('click',()=>{main=true;const de=ouv,vers=ouv>.5?0:1;cancelAnimationFrame(anim);if(calme)return plier(vers);const t0=performance.now();(function pas(t){const x=borne((t-t0)/1500);plier(mix(de,vers,x));if(x<1)anim=requestAnimationFrame(pas)})(t0)});plier(ouv);
let prevu=false;function suivre(){if(!prevu){prevu=true;requestAnimationFrame(peindreTout)}}
function peindreTout(){prevu=false;const H=innerHeight,pres=e=>{const r=e.getBoundingClientRect();return r.bottom>-80&&r.top<H+80?r:null};let r;
 if(calme){return}
 if(r=pres(scene))jouer(borne(-r.top/(r.height-H)));
 if(!main&&(r=pres(pli)))plier(borne((H*.72-r.top)/(H*.55)));
 if(r=pres(tourneC))tourneC.style.setProperty('--ry',-14+194*doux(borne((H*.62-r.top)/(H*.5)))+'deg');
 if(r=pres(prix))prix.style.setProperty('--lx',borne((H-r.top)/(H+r.height))*100+'%');
 if(r=pres(mass)){const p=borne((-r.top/(r.height-H)-.12)/.7),c=[[0,-1],[0,1],[-1,0],[1,0]];bandes.forEach((b,i)=>{const t=doux(borne(p*2.6-i*.5)),[x,y]=c[i];b.style.transform=`translate(${x*t*26}vw,${y*t*34+(x?t*60:0)}vh) rotate(${(i%2?1:-1)*t*(x?9:5)}deg)`})}
 const f=$('.contact form').getBoundingClientRect(),cache=scrollY<H*.9||f.top<H&&f.bottom>0||$('.contact').getBoundingClientRect().top<H*.4;mobile.hidden=cache}
addEventListener('scroll',suivre,{passive:true});
if(calme){document.documentElement.classList.remove('js');mobile.hidden=true}
let lg=0;function tailler(){if(innerWidth===lg&&lg&&matchMedia('(pointer:coarse)').matches)return;lg=innerWidth;graver();mesurer();etatVu=-1;mont.vu&&dessinerMont();suivre();boucle()}
const mont={vu:false},dessinerMont=()=>graverMont($('#ventoux'),.38,'#a9814a',innerWidth<821?5:7);new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){mont.vu=true;dessinerMont();o.disconnect()}},{rootMargin:'400px'}).observe($('#ventoux'));
addEventListener('resize',tailler);document.fonts.load('40px Gloock').finally(()=>{lg=0;tailler();presser();boucle()});

/* ---------- le devis : trois touches, un numéro ---------- */
const f=$('form[name=demande-flyer]'),etat=$('.etat',f),jo=$('#joindre');const net=s=>s.normalize('NFD').replace(/[^a-z]/gi,'').toLowerCase(),pour=new URLSearchParams(location.search).get('pour');if(pour)$$('[name=prestation]').forEach(c=>{if(net(c.value).startsWith(net(pour)))c.checked=true});
const joignable=v=>/^\S+@\S+\.\S{2,}$/.test(v)||/^(\+|00)?\d{10,14}$/.test(v.replace(/[ .()-]/g,''));jo.addEventListener('input',()=>jo.setCustomValidity(''));
f.addEventListener('submit',async e=>{e.preventDefault();const v=jo.value.trim();if(!joignable(v)){jo.setCustomValidity('Il manque un chiffre au numéro, ou une partie de l’e-mail.');jo.reportValidity();return}
 const b=$('button',f),d=new FormData(f);d.set('prestation',d.getAll('prestation').join(', '));d.set(v.includes('@')?'email':'telephone',v);b.disabled=true;etat.textContent='Envoi en cours…';
 try{const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(d).toString()});if(!r.ok)throw 0;f.reset();etat.textContent='Demande reçue. Je vous réponds personnellement.'}
 catch{etat.textContent='L’envoi n’a pas marché. Appelez-moi au 06 10 55 71 25, ou écrivez à ilandasilva028@gmail.com.'}b.disabled=false});
})();
