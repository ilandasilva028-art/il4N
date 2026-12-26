/* Moteur « Toi contre toi » : bonshommes animés, 100 % calculés (aucune image, aucun service payant).
   Une scène = window.FILM = {duree, titre, dessine(t,E), sons:[{t,type,g}]}. Unité : pixels d'un cadre 1080×1920. */
(() => {
const W=1080,H=1920, cv=document.getElementById('c'), X=cv.getContext('2d');
const BLEU='#6fb0ff', ORANGE='#ff9838', BLANC='#f6f3ec', NUIT='#090b14';
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), lerp=(a,b,k)=>a+(b-a)*k;
const seg=(t,a,b)=>clamp((t-a)/(b-a)), S=k=>k*k*(3-2*k);
const outBack=k=>1+2.7*Math.pow(k-1,3)+1.7*Math.pow(k-1,2), out=k=>1-Math.pow(1-k,3), inn=k=>k*k*k;
const rnd=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const hexa=(h,a)=>{const n=parseInt(h.slice(1),16);return `rgba(${n>>16},${n>>8&255},${n&255},${a})`};
const mix=(a,b,k)=>{const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));const A=p(a),B=p(b);return '#'+A.map((v,i)=>Math.round(lerp(v,B[i],k)).toString(16).padStart(2,'0')).join('')};
let C=X;                         // contexte courant (X ou calque)
const avec=(c,f)=>{const o=C;C=c;f();C=o};
/* ---------- POSES : coordonnées relatives (1 = taille du bonhomme), x vers l'avant, y vers le haut ---------- */
const P={
 debout:{hx:0,hy:.44,lean:0,head:0,m1:[.05,.40],m2:[-.05,.40],p1:[.055,0],p2:[-.055,0]},
 porte:{hx:0,hy:.43,lean:-.05,head:0,m1:[.24,.60],m2:[.22,.58],p1:[.06,0],p2:[-.06,0]},
 accroupi:{hx:-.10,hy:.25,lean:.62,head:.25,m1:[.30,.10],m2:[.27,.09],p1:[.07,0],p2:[-.09,0]},
 victoire:{hx:0,hy:.45,lean:-.08,head:-.2,m1:[.23,1.02],m2:[-.21,1.02],p1:[.08,0],p2:[-.08,0]},
 abattu:{hx:0,hy:.43,lean:.28,head:.55,m1:[.17,.36],m2:[.10,.35],p1:[.05,0],p2:[-.05,0]},
 lance:{hx:.02,hy:.42,lean:.2,head:0,m1:[.36,.62],m2:[.30,.55],p1:[.12,0],p2:[-.10,0]},
 frileux:{hx:-.04,hy:.40,lean:.26,head:.35,m1:[.13,.56],m2:[.15,.50],p1:[.04,0],p2:[-.05,0]},
 tend:{hx:.03,hy:.42,lean:.12,head:0,m1:[.34,.58],m2:[-.02,.40],p1:[.10,0],p2:[-.07,0]},
};
P.assis=(h=.16)=>({hx:0,hy:h+.05,lean:.10,head:.38,m1:[.21,h+.30],m2:[.19,h+.27],p1:[.27,0],p2:[.21,0]});
P.assisBas=(h=.16)=>({hx:0,hy:h+.05,lean:.42,head:.6,m1:[.27,h+.12],m2:[.25,h+.10],p1:[.27,0],p2:[.20,0]});
const mel=(a,b,k)=>{const r={};for(const n in a)r[n]=Array.isArray(a[n])?a[n].map((v,i)=>lerp(v,b[n][i],k)):lerp(a[n],b[n],k);return r};
/* marche : ph = tours de cycle ; amp = longueur du demi-pas ; penche = effort */
P.marche=(ph,{amp=.15,penche=.08,leve=.09,course=0}={})=>{
 const pied=p=>{p=((p%1)+1)%1;return p<.55?[lerp(amp,-amp,p/.55),0]:[lerp(-amp,amp,S((p-.55)/.45)),leve*Math.sin(Math.PI*(p-.55)/.45)]};
 const s=Math.sin(ph*2*Math.PI),b=Math.abs(Math.cos(ph*2*Math.PI));
 return {hx:0,hy:.425+.014*b,lean:penche,head:penche*.3,m1:[-s*(.13+course*.08)+penche*.3,.41+course*.12+Math.abs(s)*.03],m2:[s*(.13+course*.08)+penche*.3,.41+course*.12+Math.abs(s)*.03],p1:pied(ph),p2:pied(ph+.5)}};
/* enchaînement de poses : [[t,pose],...] avec transition douce de d secondes avant chaque clé */
const suite=(t,k,d=.28)=>{let p=k[0][1];p=typeof p==='function'?p(t):p;for(let i=1;i<k.length;i++){if(t<k[i][0]-d)break;const q=typeof k[i][1]==='function'?k[i][1](t):k[i][1];p=mel(p,q,S(seg(t,k[i][0]-d,k[i][0])))}return p};
function ik(ax,ay,bx,by,l1,l2,cote){let dx=bx-ax,dy=by-ay,d=Math.hypot(dx,dy)||1e-6;const m=(l1+l2)*.999;if(d>m){bx=ax+dx/d*m;by=ay+dy/d*m;dx=bx-ax;dy=by-ay;d=m}
 const a=Math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)),b=Math.atan2(dy,dx)+a*cote;return [[ax+Math.cos(b)*l1,ay+Math.sin(b)*l1],[bx,by]]}
/* bonhomme(x,y sol,taille,couleur,pose,{dir,yeux,tel,bandeau,ombre}) */
function perso(x,y,T,col,p,o={}){
 const dir=o.dir||1,w=.088*T, q=(a,b)=>[x+dir*a*T,y-b*T];
 const hip=[p.hx,p.hy],up=[Math.sin(p.lean),Math.cos(p.lean)],ep=[hip[0]+up[0]*.29,hip[1]+up[1]*.29];
 const ha=p.lean+p.head*.6,te=[ep[0]+Math.sin(ha)*.165+.012,ep[1]+Math.cos(ha)*.165];
 const j=(f)=>{const [g,e]=ik(hip[0],hip[1]-.01,f[0],f[1]+.035,.215,.215,1);return[hip,g,e]};
 const b=(m)=>{const [c,e]=ik(ep[0],ep[1]-.02,m[0],m[1],.165,.165,-1);return[[ep[0],ep[1]-.02],c,e]};
 const membre=(pts,c,l=w)=>{for(const [lw,st] of [[l+T*.022,'#0a0c15'],[l,c]]){C.beginPath();pts.forEach((s,i)=>{const r=q(...s);i?C.lineTo(...r):C.moveTo(...r)});C.lineWidth=lw;C.strokeStyle=st;C.lineCap=C.lineJoin='round';C.stroke()}};
 const pied=(f,c)=>membre([[f[0],f[1]],[f[0]+.05,f[1]]],c,w*.8);
 const loin=mix(col,'#101424',.42);
 C.save();
 if(o.ombre!==0){const s=q(p.hx,0);const g=C.createRadialGradient(0,0,0,0,0,T*.3);g.addColorStop(0,'rgba(0,0,0,.55)');g.addColorStop(1,'rgba(0,0,0,0)');C.save();C.translate(s[0],y+3);C.scale(1,.13);C.fillStyle=g;C.fillRect(-T*.3,-T*.3,T*.6,T*.6);C.restore()}
 let l=b(p.m2);membre(l,loin,w*.86);l=j(p.p2);pied(l[2],loin);membre(l,loin);
 l=j(p.p1);pied(l[2],col);membre(l,col);
 membre([hip,ep],col,w*1.42);
 if(o.dos)o.dos(q,ep,hip,T,dir);
 const r=q(...te);C.beginPath();C.arc(r[0],r[1],T*.108+T*.011,0,7);C.fillStyle='#0a0c15';C.fill();
 C.beginPath();C.arc(r[0],r[1],T*.108,0,7);const gg=C.createRadialGradient(r[0]-dir*-T*.03,r[1]-T*.04,0,r[0],r[1],T*.12);gg.addColorStop(0,mix(col,'#ffffff',.45));gg.addColorStop(1,col);C.fillStyle=gg;C.fill();
 // yeux : ce qui rend nos personnages reconnaissables
 const cl=o.clin||0,ey=T*.012;C.fillStyle='#11131f';for(const e of[.028,.072]){C.save();C.translate(r[0]+dir*T*e+dir*Math.sin(ha)*T*.02,r[1]+ey+Math.sin(p.head)*T*.03);const f=o.humeur==='triste'?.55:1;C.beginPath();C.ellipse(0,0,T*.0125,T*.024*f*(1-cl*.9),0,0,7);C.fill();C.restore()}
 // visage (option) : bouche -1 triste … 1 sourire, parle 0…1 ouvre la bouche, sourcils -1 inquiet … 1 décidé
 if(o.bouche!=null||o.parle){const mx=r[0]+dir*T*.05+dir*Math.sin(ha)*T*.02,my=r[1]+T*.054+Math.sin(p.head)*T*.03,bo=o.bouche||0,pa=o.parle||0;C.strokeStyle=C.fillStyle='#11131f';C.lineWidth=T*.0105;C.lineCap='round';C.beginPath();if(pa>.08){C.ellipse(mx,my,T*.02,T*.022*pa,0,0,7);C.fill()}else{C.moveTo(mx-T*.024,my-bo*T*.008);C.quadraticCurveTo(mx,my+bo*T*.02,mx+T*.024,my-bo*T*.008);C.stroke()}}
 if(o.sourcils!=null){C.strokeStyle='#11131f';C.lineWidth=T*.0105;C.lineCap='round';for(const[e,c]of[[.028,-1],[.072,1]]){const sx=r[0]+dir*T*e+dir*Math.sin(ha)*T*.02,sy=r[1]-T*.031+Math.sin(p.head)*T*.03,d=-o.sourcils*c*T*.008;C.beginPath();C.moveTo(sx-dir*T*.015,sy-d);C.lineTo(sx+dir*T*.015,sy+d*.2);C.stroke()}}
 if(o.devant)o.devant(q,l,ep);
 l=b(p.m1);membre(l,col,w*.86);
 if(o.tel){const m=q(l[2][0]+.015,l[2][1]+.03);C.save();C.translate(...m);C.rotate(dir*-.35);C.fillStyle='#0a0c15';C.fillRect(-T*.034,-T*.06,T*.068,T*.12);C.fillStyle='#d9ecff';C.shadowColor='#9fd0ff';C.shadowBlur=T*.13;C.fillRect(-T*.025,-T*.05,T*.05,T*.1);C.restore()}
 C.restore();return {tete:r,main:q(...l[2]),ep:q(...ep)}}
/* ---------- décor ---------- */
const calque=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c.getContext('2d')};
const petit=(d)=>{const c=document.createElement('canvas');c.width=W/d;c.height=H/d;return c.getContext('2d')};
const L1=calque(),L4=petit(4),F8=petit(8);
/* doux(f) : dessine f flouté (résolution /8, très rapide), mode d'addition possible */
function doux(f,mode='source-over'){const c=C;F8.setTransform(1,0,0,1,0,0);F8.clearRect(0,0,W/8,H/8);F8.save();F8.scale(.125,.125);avec(F8,f);F8.restore();c.save();c.globalCompositeOperation=mode;c.imageSmoothingQuality='high';c.drawImage(F8.canvas,0,0,W,H);c.restore()}
function fond(c1='#1a2038',c2=NUIT){const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,c1);g.addColorStop(.75,c2);g.addColorStop(1,'#05060c');X.fillStyle=g;X.fillRect(0,0,W,H)}
function lueur(x,y,r,col,a=.5,sy=1){C.save();C.translate(x,y);C.scale(1,sy);const g=C.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,hexa(col,a));g.addColorStop(.5,hexa(col,a*.32));g.addColorStop(1,hexa(col,0));C.fillStyle=g;C.fillRect(-r,-r,2*r,2*r);C.restore()}
const memo={};function projecteur(x,y0,y1,l,col,a=.16){const k=[x,y0,y1,l,col,a].join();if(!memo[k]){const c=calque();memo[k]=c.canvas;avec(c,()=>projBrut(x,y0,y1,l,col,a))}C.drawImage(memo[k],0,0)}
function projBrut(x,y0,y1,l,col,a){C.save();const g=C.createLinearGradient(0,y0,0,y1);g.addColorStop(0,hexa(col,a));g.addColorStop(1,hexa(col,a*.12));C.fillStyle=g;C.filter='blur(14px)';C.beginPath();C.moveTo(x-l*.18,y0);C.lineTo(x+l*.18,y0);C.lineTo(x+l*.62,y1);C.lineTo(x-l*.62,y1);C.fill();C.restore()}
/* panneau(y0,y1,sol,dessin) : dessine dans un calque, puis ajoute le reflet sur le sol */
function panneau(x0,y0,x1,y1,sol,f,refl=.2){L1.clearRect(0,0,W,H);avec(L1,f);
 X.save();X.beginPath();X.rect(x0,y0,x1-x0,y1-y0);X.clip();
 if(refl){L4.globalCompositeOperation='source-over';L4.clearRect(0,0,W/4,H/4);L4.save();L4.setTransform(.25,0,0,-.25,0,2*sol/4);L4.drawImage(L1.canvas,0,0);L4.restore();L4.globalCompositeOperation='destination-in';const g=L4.createLinearGradient(0,sol/4,0,(sol+150)/4);g.addColorStop(0,`rgba(0,0,0,${refl})`);g.addColorStop(1,'rgba(0,0,0,0)');L4.fillStyle=g;L4.fillRect(0,0,W/4,H/4);
  X.save();X.beginPath();X.rect(0,sol,W,H);X.clip();X.imageSmoothingQuality='high';X.drawImage(L4.canvas,0,0,W,H);X.restore()}
 X.drawImage(L1.canvas,0,0);X.restore()}
function sol(y,x0=0,x1=W,col='#8ea2d8'){const g=C.createLinearGradient(x0,0,x1,0);g.addColorStop(0,hexa(col,0));g.addColorStop(.5,hexa(col,.55));g.addColorStop(1,hexa(col,0));C.fillStyle=g;C.fillRect(x0,y,x1-x0,2.5)}
function texte(s,x,y,sz,col=BLANC,o={}){C.save();C.globalAlpha*=o.a??1;C.font=`${o.poids||900} ${sz}px ${o.mono?'Mono':'Inter'}`;C.letterSpacing=(o.esp??(o.mono?2:-sz*.02))+'px';C.textAlign=o.al||'center';C.textBaseline='middle';C.translate(x,y);C.scale(o.k??1,o.k??1);if(o.halo){C.shadowColor=o.halo;C.shadowBlur=sz*.5}else{C.shadowColor='rgba(0,0,0,.85)';C.shadowBlur=sz*.22}C.fillStyle=col;C.fillText(s,0,0);const w=C.measureText(s).width;C.restore();return w}
/* titre à plusieurs couleurs : [['mot',col],...] centré */
function ligne(m,x,y,sz,o={}){C.save();C.font=`900 ${sz}px Inter`;C.letterSpacing=(-sz*.02)+'px';const w=m.map(a=>C.measureText(a[0]).width),tot=w.reduce((a,b)=>a+b,0);C.restore();C.save();C.translate(x,y);C.scale(o.k??1,o.k??1);let c=-tot/2;m.forEach((a,i)=>{texte(a[0],c,0,sz,a[1]||BLANC,{al:'left',a:o.a});c+=w[i]});C.restore()}
function pastille(s,x,y,col,o={}){const sz=o.sz||34;C.save();C.font=`900 ${sz}px Inter`;C.letterSpacing='1px';const w=C.measureText(s).width+sz*1.3,h=sz*1.75;C.translate(o.al==='left'?x+w/2:x,y);C.scale(o.k??1,o.k??1);C.globalAlpha*=o.a??1;C.fillStyle=col;C.beginPath();C.roundRect(-w/2,-h/2,w,h,h/2);C.fill();C.fillStyle='#0b0d16';C.textAlign='center';C.textBaseline='middle';C.fillText(s,0,sz*.05);C.restore();return w}
function calendrier(jour,mois,x,y,k=1,rouge='#ff5a4f'){C.save();C.translate(x,y);C.scale(k,k);C.fillStyle='rgba(0,0,0,.5)';C.beginPath();C.roundRect(-58,-60,124,132,16);C.fill();C.fillStyle=BLANC;C.beginPath();C.roundRect(-62,-66,124,132,16);C.fill();C.fillStyle=rouge;C.beginPath();C.roundRect(-62,-66,124,42,[16,16,0,0]);C.fill();C.textAlign='center';C.textBaseline='middle';C.font='900 25px Inter';C.letterSpacing='2px';C.fillStyle='#fff';C.fillText(mois,1,-44);C.letterSpacing='-2px';C.font='900 68px Inter';C.fillStyle='#12141f';C.fillText(jour,-1,25);C.restore()}
/* fin commune : question + 2 boutons couleur ; se superpose à la scène */
function fin(t,t0,l1,l2,q='T’ES LEQUEL ?',o={}){const k=seg(t,t0,t0+.3);if(k<=0)return;X.save();X.globalAlpha=S(k)*.78;X.fillStyle='#070912';X.fillRect(0,0,W,H);X.restore();
 const b=(d)=>outBack(seg(t,t0+d,t0+d+.32));
 if(seg(t,t0+.05,t0+.1)>0)ligne(l1,W/2,640,o.sz||78,{k:b(.05)});if(t>t0+.4)ligne(l2,W/2,740,o.sz||78,{k:b(.4)});
 if(q&&t>t0+1.0){texte(q,W/2,930,104,BLANC,{k:b(1.0)});const p=1+.03*Math.sin((t-t0)*7);pastille(o.b1||'BLEU',335,1090,BLEU,{sz:62,k:b(1.15)*p});pastille(o.b2||'ORANGE',700,1090,ORANGE,{sz:62,k:b(1.3)*p});}}
/* bulle de dialogue : x,y = pointe ; k = échelle d'apparition. ap = apparition/disparition ; bloc = titre visible entre a et b */
function bulle(s,x,y,k,o={}){if(k<=0)return;const sz=o.sz||48;C.save();C.translate(x,y);C.scale(k,k);C.globalAlpha*=o.a??1;C.font=`700 ${sz}px Inter`;C.letterSpacing='-1px';const w=C.measureText(s).width+sz*1.3,h=sz*1.85,g=o.al==='d'?-54:o.al==='g'?54-w:clamp(-w/2,45-x,1000-x-w);C.shadowColor='rgba(0,0,0,.45)';C.shadowBlur=22;C.fillStyle=o.col||BLANC;C.beginPath();C.roundRect(g,-h-20,w,h,h*.36);C.fill();C.shadowBlur=0;C.beginPath();C.moveTo(-17,-24);C.lineTo(0,4);C.lineTo(17,-24);C.fill();C.fillStyle='#12141f';C.textBaseline='middle';C.textAlign='center';C.fillText(s,g+w/2,-h/2-18);C.restore()}
const ap=(t,a,b=99)=>outBack(seg(t,a,a+.22))*(1-S(seg(t,b-.14,b)));
const bloc=(t,a,b,f)=>{if(t>=a&&t<b){X.save();X.globalAlpha=b<90?1-S(seg(t,b-.13,b)):1;f(a?outBack(seg(t,a,a+.25)):1);X.restore()}};
/* sous-titres mot à mot (window.MOTS = mots.json, fait par moteur/mots.py) : la phrase en cours, le mot dit en couleur */
function soustitres(t,y,o={}){const M=window.MOTS||[],p=M.find(p=>t>=p.a-.04&&t<p.b+(o.reste??.25));if(!p)return;const sz=o.sz||62;C.save();C.font=`900 ${sz}px Inter`;C.letterSpacing=(-sz*.02)+'px';const e=sz*.27,W1=o.l||900,L=[[]];const A=p.mots.map(m=>({...m,m:m.m.replace(/'/g,'’')}));A.forEach(m=>m.w=C.measureText(m.m).width);const som=l=>l.reduce((s,m)=>s+m.w+e,-e);
 // trop long : on coupe en 2 lignes équilibrées, de préférence après un point ou une virgule
 if(som(A)<=W1)L[0]=A;else{let k=1,best=1e9;for(let i=1;i<A.length;i++){const n=Math.max(som(A.slice(0,i)),som(A.slice(i))),v=n+(n>W1?1e4:0)-(/[.,:]$/.test(A[i-1].m)?sz*6:0);if(v<best){best=v;k=i}}L[0]=A.slice(0,k);L[1]=A.slice(k)}
 L.forEach((l,i)=>{let x=W/2-(l.reduce((s,m)=>s+m.w,0)+e*(l.length-1))/2;for(const m of l){const on=t>=m.a-.03&&t<m.b-.03,k=t<m.a-.03?0:1;const g=on?1+.10*Math.sin(Math.PI*clamp((t-m.a+.03)/.2)):1;texte(m.m,x+m.w/2,y+i*sz*1.12,sz,on?(o.col||'#ffcf4a'):BLANC,{k:g,a:k?1:.32});x+=m.w+e}});C.restore()}
function signature(){texte('TOI CONTRE TOI',W/2,1478,22,BLANC,{mono:1,a:.38,esp:7})}
function grain(t){X.save();X.globalAlpha=.05;for(let i=0;i<260;i++){const a=rnd(i+Math.floor(t*24)*3.1),b=rnd(i*2.3+Math.floor(t*24));X.fillStyle=i%2?'#fff':'#000';X.fillRect(a*W,b*H,2.5,2.5)}X.restore();const g=X.createRadialGradient(W/2,H*.42,500,W/2,H*.45,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.6)');X.fillStyle=g;X.fillRect(0,0,W,H)}
window.E={W,H,X,soustitres,bulle,ap,bloc,get C(){return C},avec,BLEU,ORANGE,BLANC,NUIT,clamp,lerp,seg,S,out,inn,outBack,rnd,hexa,mix,P,mel,suite,perso,fond,lueur,projecteur,panneau,doux,sol,texte,ligne,pastille,calendrier,fin,signature,grain};
window.pret=Promise.all([['Inter',900,'Inter-900'],['Inter',700,'Inter-700'],['Mono',900,'JetBrainsMono-ExtraBold']].map(([f,w,u])=>{const a=new FontFace(f,`url(/moteur/fonts/${u}.ttf)`,{weight:w});document.fonts.add(a);return a.load()}));
window.image=(t,type='image/jpeg')=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;FILM.dessine(t,E);return cv.toDataURL(type,.95)};
})();
