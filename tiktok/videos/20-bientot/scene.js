/* 20 · « J'ouvre bientôt. » : deux débutants côte à côte. BLEU a tout sauf un client. ORANGE a une table et un carton, mais c'est ouvert. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap,mix}=E;
const T=430,SOL=1330,XB=505,XO=935,XT=800,GRIS='#a9b0c6',ROUGE='#ff5f57',VERT='#5fe09a',OR='#ffcf4a';
const REC=3.05,J2=5.5,J7=8.1,OUI=10.15,J30=11.4,CL=14.2,Q1=14.6,VIDE=15.6,MORT=16.45,PART=16.9,LEVE=19.2,FIN=19.3;
let tt=0;const C0=()=>E.C;
const trait=(pts,w,c)=>{const C=E.C;for(const[l,s]of[[w+10,'#0a0c15'],[w,c]]){C.beginPath();pts.forEach((p,i)=>i?C.lineTo(...p):C.moveTo(...p));C.lineWidth=l;C.strokeStyle=s;C.lineCap=C.lineJoin='round';C.stroke()}};
const boite=(x,y,w,h,r,c,b=5)=>{const C=E.C;C.fillStyle='#0a0c15';C.beginPath();C.roundRect(x-b,y-b,w+2*b,h+2*b,r+b);C.fill();C.fillStyle=c;C.beginPath();C.roundRect(x,y,w,h,r);C.fill()};
/* rue : immeubles lointains, fenêtres, lampadaires flous */
const rue=(nuit)=>{const X=E.X;for(let k=0;k<2;k++)for(let i=0;i<8;i++){const w=150+60*rnd(i+k*9),x=-190+i*185+k*70,h=360+330*rnd(i*3.3+k*5)-k*120,c=mix(mix('#3a4675','#1a2140',nuit),'#0d1122',k*.35);X.fillStyle=c;X.fillRect(x,SOL-h-(k?0:120),w,h+130);
  for(let a=0;a<4;a++)for(let b=0;b<8;b++){const r=rnd(i*17+a*5+b*31+k*77);if(r<.52||(b+1)*62>h)continue;X.fillStyle=E.hexa(r>.8?'#ffd08a':'#ffb76a',(.10+.34*nuit)*(k?1:.6));X.fillRect(x+18+a*(w-30)/4,SOL-h-(k?0:120)+26+b*62,20,28)}}};
const teinte=t=>t<J30?'#6fb0ff':t<12.15?'#c58bff':t<12.75?'#5fe0c0':t<13.35?'#ff7fb0':'#6fc0ff';
/* boutique de BLEU : tout est neuf, tout est fermé */
const boutique=(t,on)=>{const C=E.C,ouv=S(seg(t,LEVE,LEVE+.55)),ch=t<.5?Math.exp(-t*9)*Math.sin(t*60)*7:0,col=teinte(t);
 boite(62,770,416,SOL-770,10,'#2c3563');for(let i=0;i<9;i++)for(let j=0;j<2;j++){C.fillStyle='rgba(255,255,255,.035)';C.fillRect(j?448:68,800+i*58+(j?14:0),24,30)}
 // intérieur chaud, visible quand le rideau monte
 const ix=100,iw=340,iy=872;C.save();C.beginPath();C.rect(ix,iy,iw,SOL-iy);C.clip();const g=C.createLinearGradient(0,iy,0,SOL);g.addColorStop(0,'#ffe2a6');g.addColorStop(1,'#d98a4c');C.fillStyle=g;C.fillRect(ix,iy,iw,SOL-iy);
 for(let r=0;r<2;r++){C.fillStyle='#8a5638';C.fillRect(ix,1000+r*120,iw,12);for(let i=0;i<6;i++){C.fillStyle=['#6fb0ff','#fffdf8','#ff9838'][(i+r)%3];C.beginPath();C.roundRect(ix+22+i*54,1000+r*120-46-(i%2)*14,36,46+(i%2)*14,6);C.fill()}}
 C.fillStyle='#7a4a30';C.fillRect(ix,SOL-96,iw,100);C.restore();
 // rideau de fer : claque à l'image 0
 const des=t<.09?lerp(.72,1,t/.09):1,hr=(SOL-iy)*des*(1-.93*ouv);C.save();C.beginPath();C.rect(ix,iy,iw,hr);C.clip();for(let y=0;y<SOL-iy+30;y+=26){const yy=iy+hr-(SOL-iy)+y+ch-13,gg=C.createLinearGradient(0,yy,0,yy+26);gg.addColorStop(0,'#9aa6cb');gg.addColorStop(.55,'#6c779f');gg.addColorStop(1,'#444d74');C.fillStyle=gg;C.fillRect(ix,yy,iw,26)}
 C.fillStyle='rgba(10,12,21,.28)';C.fillRect(ix,iy,iw,26);C.restore();C.fillStyle='#1a2040';C.fillRect(ix,iy+hr-10+ch,iw,12);C.fillStyle='#0a0c15';C.beginPath();C.roundRect(ix+iw/2-28,iy+hr-20+ch,56,12,6);C.fill();
 // store rayé
 for(let i=0;i<8;i++){C.fillStyle=i%2?'#f6f3ec':'#4f86e0';C.beginPath();C.moveTo(74+i*49,800);C.lineTo(74+(i+1)*49,800);C.lineTo(48+(i+1)*55.5,868);C.arc(48+(i+.5)*55.5,868,27.7,0,Math.PI);C.closePath();C.fill()}C.strokeStyle='#0a0c15';C.lineWidth=5;C.beginPath();C.moveTo(74,800);C.lineTo(466,800);C.stroke();
 // enseigne néon
 boite(44,672,452,122,18,'#12162c');const cl=on*(t<.6&&Math.sin(t*70)<-.2?.25:1);if(cl>0)E.lueur(270,733,330,col,.42*cl,.55);C.strokeStyle=mix('#39406a',col,cl);C.lineWidth=5;C.beginPath();C.roundRect(56,684,428,98,12);C.stroke();
 E.texte(ouv>.5?'OUVERT':'BIENTÔT',270,736,76,ouv>.5?mix('#39406a','#fff1c4',cl):mix('#39406a',mix(col,'#ffffff',.55),cl),cl>.3?{halo:ouv>.5?'#ffb44a':col}:{});
 // plantes et lampes : il a pensé à tout
 for(const x of[72,466]){boite(x-24,SOL-50,48,48,6,'#e9e2d4',4);for(let i=-2;i<3;i++){C.strokeStyle=i%2?'#3fa36b':'#57c283';C.lineWidth=11;C.lineCap='round';C.beginPath();C.moveTo(x,SOL-50);C.quadraticCurveTo(x+i*9,SOL-95,x+i*17+Math.sin(t*1.4+i)*2,SOL-104+Math.abs(i)*13);C.stroke()}}};
/* stand d'ORANGE : une table, un carton écrit au feutre */
const stand=(t)=>{const C=E.C,k=t<J2-.2?0:outBack(seg(t,J2-.2,J2+.12));if(k<=0)return;C.save();C.translate(XT,SOL);C.scale(1,k);C.translate(-XT,-SOL);
 trait([[XT-82,SOL-150],[XT-96,SOL-4]],12,'#7d5a45');trait([[XT+82,SOL-150],[XT+96,SOL-4]],12,'#7d5a45');boite(XT-112,SOL-168,224,20,8,'#b98a66');
 C.save();C.translate(XT,SOL-98);C.rotate(-.045+(t<J2+.8?.12*Math.sin((t-J2)*20)*Math.exp(-(t-J2)*5):0));boite(-98,-48,196,92,4,'#c89a6a');C.fillStyle='rgba(120,78,44,.35)';C.fillRect(-98,-6,196,3);C.save();C.rotate(.02);C.font='900 45px Inter';C.letterSpacing='-1px';C.textAlign='center';C.textBaseline='middle';C.fillStyle='#2a1a12';C.fillText('CRÊPES',0,-3);C.restore();C.restore();
 for(let i=0;i<3;i++){C.fillStyle='#0a0c15';C.beginPath();C.ellipse(XT-40,SOL-176-i*7,46,9,0,0,7);C.fill();C.fillStyle=i%2?'#f1c77e':'#e3ad5c';C.beginPath();C.ellipse(XT-40,SOL-177-i*7,42,6,0,0,7);C.fill()}
 for(let i=0;i<4;i++){const u=(t*.6+i/4)%1;C.strokeStyle=`rgba(255,255,255,${.22*Math.sin(Math.PI*u)})`;C.lineWidth=6;C.beginPath();C.moveTo(XT-55+i*10,SOL-200-u*70);C.quadraticCurveTo(XT-45+i*10+8*Math.sin(t*3+i),SOL-215-u*70,XT-55+i*10,SOL-232-u*70);C.stroke()}
 C.restore()};
const parle=(t,a,b)=>t>a&&t<b?.35+.65*Math.abs(Math.sin(t*15)):0;
const jour=t=>t<J2?1:t<J7?2:t<OUI-.25?Math.min(7,3+Math.floor((t-J7)/.42)):t<J30?7:t<J30+.5?Math.round(lerp(7,30,out(seg(t,J30,J30+.5)))):30;
const clients=t=>t<OUI+.1?0:t<J30?1:t<J30+.6?Math.round(lerp(1,12,seg(t,J30,J30+.6))):t<18.35?12:13;
const NON=[[J7-.75,'Non.'],[J7-.1,'Non merci.'],[J7+.55,'C’est moche.']];
window.FILM={duree:22.2,bpm:118,couverture:1.6,ambiance:{racine:55,drop:REC,calme:[[14,FIN]]},
sons:[{t:0,type:'choc',g:.95},{t:.02,type:'pose',g:.9},{t:.12,type:'pose',g:.5},{t:.3,type:'tic',g:.5},{t:.45,type:'tic',g:.4},{t:REC-.25,type:'souffle',g:.4},{t:4.0,type:'pop',g:.35},{t:J2-.15,type:'pose',g:.7},{t:J2+.15,type:'pose',g:.4},{t:6.5,type:'pop',g:.35},...[8.5,9.15,9.8].map(t=>({t,type:'pop',g:.4})),{t:OUI+.1,type:'cloche',g:.55},{t:J30,type:'souffle',g:.35},...[12.15,12.75,13.35].map(t=>({t,type:'tic',g:.7})),...[14,14.2].map(t=>({t,type:'pas',g:.5})),{t:Q1,type:'pop',g:.5},{t:VIDE,type:'pop',g:.35},{t:MORT,type:'eteint',g:.7},{t:MORT+.02,type:'tic',g:.8},...[17.1,17.35,17.6,17.85].map(t=>({t,type:'pas',g:.45})),{t:18.35,type:'cloche',g:.35},{t:LEVE,type:'souffle',g:.6},{t:LEVE+.5,type:'choc',g:.6},{t:LEVE+.55,type:'cloche',g:.5},{t:20.35,type:'pop',g:.45}],
dessine(t){tt=t;const X=E.X,noir=S(seg(t,MORT,MORT+.12))*(1-S(seg(t,LEVE+.1,LEVE+.6))),ch=S(seg(t,LEVE+.1,LEVE+.8)),nuit=t<J2?.75:t<J7?.35:t<J30?.35+.5*S(seg(t,J7,J30)):.9;
 E.fond(mix(mix('#3b4a86','#171d3a',nuit),'#5b4152',ch*.8),'#0b0e1c');X.save();
 const re=S(seg(t,REC-.3,REC+.35)),z0=1.62-.10*S(t/2.8),zc=1.16*S(seg(t,CL,CL+.5))*(1-S(seg(t,PART,PART+.6))),z=lerp(z0,1,re)+.09*zc/1.16,px=lerp(285,lerp(540,185,zc/1.16),re),py=lerp(1010,1130,re),sc=t<.4?Math.sin(t*75)*14*Math.exp(-t*11):0;
 X.translate(lerp(540,px,re)+sc*.4,lerp(1000,py,re)+sc);X.scale(z,z);X.translate(-px,-py);
 rue(nuit);const br=X.createLinearGradient(0,SOL-330,0,SOL);br.addColorStop(0,'rgba(11,14,28,0)');br.addColorStop(1,'rgba(11,14,28,.72)');X.fillStyle=br;X.fillRect(-400,SOL-330,1900,340);X.fillStyle='#0a0d1a';X.fillRect(-400,SOL,1900,900);
 E.projecteur(800,-80,SOL+20,560,'#ffd9a0',t>J2?.20:.06);E.projecteur(270,-80,SOL+20,620,'#a9c8ff',.13);
 E.panneau(-200,-60,1300,1980,SOL,()=>{const C=E.C;
  boutique(t,t<MORT?1:t<MORT+.35?(Math.sin(t*90)>.3?.6:0):t<LEVE+.35?0:1);if(noir>0){C.fillStyle=`rgba(8,10,22,${.42*noir})`;C.fillRect(30,660,480,SOL-660)}
  if(ch>0)E.lueur(270,1130,520,'#ffb45c',.42*ch);
  // ORANGE (arrive au jour 2)
  const gris=(x,p,o)=>E.perso(x,SOL,T*.95,GRIS,p,o);let ro=null;
  if(t>J2-.75){const x=lerp(1260,XO,out(seg(t,J2-.75,J2-.1)));let p=t<J2-.1?P.marche((t-J2)*2.6,{amp:.17}):{...P.debout,m1:[.20,.44],m2:[.14,.43],lean:.05};
   p=mel(p,{...P.tend,lean:.04,head:-.08,m1:[.24,.92]},S(seg(t,6.35,6.6))*(1-S(seg(t,7.6,7.9))));
   NON.forEach(q=>{p=mel(p,{...P.tend,lean:.14,m1:[.36,.60]},Math.sin(Math.PI*seg(t,q[0]+.7,q[0]+1.35)))});
   p=mel(p,{...P.victoire,lean:-.04},S(seg(t,OUI+.1,OUI+.3))*(1-S(seg(t,OUI+.95,OUI+1.2))));
   if(t>J30)p=mel(p,{...P.tend,lean:.10,m1:[.33,.54]},.5+.5*Math.sin(t*4));
   E.lueur(x,SOL-230,300,'#ffcf8a',.24);
   ro=E.perso(x,SOL,T,ORANGE,p,{dir:-1,bouche:.8,sourcils:.5,parle:parle(t,6.45,7.6),clin:Math.sin(t*2.3)>.985?1:0})}
  stand(t);
  // BLEU
  let pb={...P.debout,m1:[.10,.42]},db=-1,hu={bouche:.7,sourcils:.2};
  if(t<REC){pb={...P.debout,lean:-.06,head:-.12,m1:[.10,.50],m2:[-.12,.52]}}
  else if(t<J7){db=1;pb=mel(pb,{...P.debout,lean:-.05,head:-.10,m1:[.18,.72]},S(seg(t,3.9,4.15))*(1-S(seg(t,5.1,5.4))));if(t>J2)pb=mel(pb,{...P.debout,head:-.06,lean:.04},1);if(t>J2)hu={bouche:-.1,sourcils:-.3}}
  else if(t<J30){db=-1;pb={...P.debout,lean:.06,head:-.22,m1:[.20,.86+.03*Math.sin(t*9)]}}
  else if(t<CL){pb={...P.debout,lean:.02,head:-.34,m1:[.17+.05*Math.sin(t*8),1.0]}}
  else if(t<LEVE-.3){pb=mel(P.debout,{...P.abattu,lean:.22,head:.42},S(seg(t,MORT-.2,MORT+.3)));hu={bouche:t<Q1?.4:-.8,sourcils:t<Q1?0:-1}}
  else{pb=mel({...P.abattu,lean:.22,head:.3},{...P.debout,lean:-.02,head:-.12,m1:[.24,1.02]},S(seg(t,LEVE-.25,LEVE+.2)));if(t>20.1)pb=mel(pb,{...P.debout,head:-.05,m1:[.22,.62]},S(seg(t,20.1,20.4)));db=t>20.1?1:-1;hu={bouche:1,sourcils:.4}}
  const rb=E.perso(XB+(t>=REC?0:-20),SOL,T,mix(BLEU,'#51648f',.55*noir),pb,{dir:db,...hu,parle:parle(t,4,5.1)||parle(t,12.3,13.5)||parle(t,20.4,21.1),clin:Math.sin(t*2+1)>.985||(t>VIDE&&t<VIDE+.12)?1:0});
  if(t>=J30&&t<CL){const m=rb.main;trait([m,[m[0]-16,m[1]-52]],9,'#d9b06c');C.fillStyle=teinte(t);C.beginPath();C.ellipse(m[0]-18,m[1]-62,11,18,-.3,0,7);C.fill()}
  // les passants : trois non, puis un oui
  const bu=[];NON.forEach(([d,s])=>{const u=t-d;if(u<0||u>2.2)return;const x=-120+u*720;if(x>1230)return;const g=gris(x,P.marche(u*2.4,{amp:.19,penche:.12}),{dir:1,bouche:-.4});bu.push([s,Math.min(g.tete[0],950),g.tete[1]-72,ap(t,d+.72,d+1.42)])});
  if(t>OUI-1.05&&t<J30+.0){const x=lerp(-120,665,S(seg(t,OUI-1.05,OUI-.05)));const g=gris(x,t<OUI-.05?P.marche((t-OUI)*2.4,{amp:.18}):{...P.tend,m1:[.30,.56]},{dir:1,bouche:1,parle:parle(t,OUI,OUI+.7)});bu.push(['J’en prends deux !',g.tete[0],g.tete[1]-72,ap(t,OUI-.02,J30-.15)])}
  if(t>=J30&&t<CL+.4){const o=t<CL-.3?0:(t-CL+.3)*420;gris(665+o*1.1,o?P.marche(t*2.4,{amp:.18}):{...P.tend,m1:[.28+.03*Math.sin(t*4),.55]},{dir:1,bouche:1})}
  // la cliente de BLEU
  if(t>CL-.75){let x=lerp(-140,268,out(seg(t,CL-.75,CL+.25))),p=t<CL+.1?P.marche((t-CL)*2.4,{amp:.17}):P.debout,b=0;if(t>Q1-.1)p=mel(p,{...P.tend,lean:.02,head:-.03,m1:[.24,.58]},S(seg(t,Q1-.1,Q1+.15))*(1-S(seg(t,VIDE,VIDE+.25))));
   if(t>PART){x=lerp(268,665,S(seg(t,PART,PART+1.25)));p=t<PART+1.2?P.marche((t-PART)*2.4,{amp:.18}):{...P.tend,m1:[.30,.56]};b=t>PART+1.2?1:0}
   const g=gris(x,p,{dir:1,bouche:b,parle:parle(t,Q1,Q1+.75),clin:Math.abs(t-16.1)<.06?1:0});bu.push(['Vous vendez quoi ?',g.tete[0]+20,g.tete[1]-72,ap(t,Q1,VIDE+.05)])}
  const b=[rb.tete[0],rb.tete[1]-74],BL={col:'#cfe3ff',al:'d'};
  if(t>REC){E.bulle('J’ouvre bientôt.',b[0],b[1],ap(t,4.0,5.35),BL);E.bulle('Encore un peu…',b[0],b[1],ap(t,12.2,13.7),{...BL,sz:44});E.bulle('…',b[0],b[1],ap(t,VIDE+.05,PART+.1),{...BL,sz:64});E.bulle('C’est ouvert !',b[0]+20,b[1],ap(t,20.35),BL)}
  if(ro)E.bulle('C’est moche. C’est ouvert.',ro.tete[0],ro.tete[1]-74,ap(t,6.45,7.9),{sz:42,col:'#ffe3c4'});
  bu.forEach(a=>E.bulle(a[0],a[1],a[2],a[3],{col:'#e6e9f2',sz:46}));
 },.24);E.sol(SOL,-60,1140);
 // compteurs : le vrai score
 if(t>REC){const n=clients(t),pu=Math.max(...[OUI+.1,18.35].map(a=>t>a?Math.exp(-(t-a)*6):0));E.pastille('0 CLIENT',280,1404,mix(BLEU,'#ffffff',.1),{sz:40,k:ap(t,REC+.3)});if(t>J2)E.pastille(n+(n>1?' CLIENTS':' CLIENT'),815,1404,ORANGE,{sz:40,k:ap(t,J2+.1)*(1+.22*pu)})}
 X.restore();
 const fl=Math.max(0,1-Math.abs(t-REC)*10);if(fl>0){X.fillStyle=`rgba(214,228,255,${.35*fl})`;X.fillRect(0,0,1080,1920)}
 {const g=X.createLinearGradient(0,0,0,560);g.addColorStop(0,'rgba(7,9,20,.72)');g.addColorStop(.7,'rgba(7,9,20,.38)');g.addColorStop(1,'rgba(7,9,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,560)}
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,REC,k=>{E.texte('Il a tout.',540,205,138,BLANC,{k});const j=outBack(seg(t,.75,1.0));if(j>0)E.texte('Sauf un client.',540,345,124,ROUGE,{k:k*j})});
 b(REC+.1,CL-.1,k=>E.texte('JOUR '+jour(t),540,215,138,OR,{k}));
 b(FIN,99,k=>{E.texte('Ouvre moche.',540,205,128,BLANC,{k});const j=outBack(seg(t,20.25,20.5));if(j>0)E.texte('Mais ouvre.',540,342,128,OR,{k:j})});b(21.0,99,k=>E.texte('Toi, tu attends quoi ?',540,462,58,BLANC,{poids:700,k}));
 if(t>REC&&t<FIN-.05)E.soustitres(t,t<CL-.1?352:270,{sz:t<CL-.1?60:86,reste:.3});
 if(t<CL||t>PART+.5)E.signature();E.grain(t)}}})();
