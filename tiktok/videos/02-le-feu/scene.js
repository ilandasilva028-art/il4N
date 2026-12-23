/* 02 · Motivation : tout le bois d'un coup. Discipline : une bûche à la fois. Une seule nuit. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,P,suite,mel,rnd}=E;
const T=300, SOL=1290, FB=335, FO=745;            // feux
const J=[.55,.95,1.35,1.75,2.15,2.55];            // bleu jette tout
const K=[.75,2.6,4.45,6.3,8.15,10.0];             // orange : une bûche à la fois
const INV=11.2;                                    // orange partage
const forceB=t=>{let f=.34;J.forEach(j=>f+=.30*S(seg(t,j+.25,j+.6)));return f*(1-S(seg(t,3.5,6.4)))};
const forceO=t=>{let f=0;[-1.1,...K].forEach(k=>{const a=t-k-.25;if(a>0)f=Math.max(f,.98-.36*clamp(a/1.85))*1});return f};
function buche(x,y,a=0,k=1){const C=E.C;C.save();C.translate(x,y);C.rotate(a);C.scale(k,k);C.fillStyle='#0a0c15';C.beginPath();C.roundRect(-44,-14,88,28,14);C.fill();C.fillStyle='#8a5a3a';C.beginPath();C.roundRect(-40,-11,80,22,11);C.fill();C.fillStyle='#d9a273';C.beginPath();C.ellipse(34,0,7,10,0,0,7);C.fill();C.restore()}
function feu(x,f,t,gr){const C=E.C;const h=330*f;
 E.lueur(x,SOL-60-h*.3,130+430*f,'#ff8a2a',.12+.5*Math.min(1,f));
 [-.32,.32].forEach(a=>buche(x,SOL-14,a));
 if(f>.03){E.doux(()=>{const C=E.C;C.globalCompositeOperation='lighter';const n=190;
  for(let i=0;i<n;i++){const v=.75+rnd(i+gr)*.7,p=(t*v+rnd(i*7+gr))%1,w=(40+85*f)*(1-p)*(rnd(i*3)+rnd(i*11+3)-1)*1.25+Math.sin(t*5+i)*12*p*f;const r=(9+23*Math.min(1.2,f))*(1-p*.8)*Math.min(1,p*8+.5);const y=SOL-26-h*p*(1-Math.abs(rnd(i*3)+rnd(i*11+3)-1)*.75);C.fillStyle=E.hexa(p<.25?'#ffd75a':p<.6?'#ff8b28':'#d8381c',.24*(1-p));C.beginPath();C.ellipse(x+w,y,r*.7,r*1.9,0,0,7);C.fill()}},'lighter');
  C.save();C.globalCompositeOperation='lighter';for(let i=0;i<16;i++){const p=(t*.45*(1+rnd(i))+rnd(i*5+gr))%1;C.fillStyle=E.hexa('#ffc66b',(1-p)*Math.min(1,f));C.beginPath();C.arc(x+(rnd(i*9)-.5)*150*f+Math.sin(t*3+i)*22*p,SOL-60-p*h*1.75,3.2,0,7);C.fill()}C.restore()}
 else{C.save();for(let i=0;i<5;i++){const p=(t*.3+i/5)%1;C.fillStyle=`rgba(170,180,210,${.13*(1-p)})`;C.beginPath();C.arc(x+Math.sin(p*5+i)*18,SOL-30-p*210,14+26*p,0,7);C.fill()}C.restore()}}
const vol=(t,k,x0,x1,i)=>{const p=seg(t,k,k+.3);if(p<=0||p>=1)return;buche(lerp(x0,x1,p),lerp(SOL-.6*T,SOL-60,p)-150*Math.sin(Math.PI*p),p*5+i)};
const tas=(x,n)=>{for(let i=0;i<n;i++){const r=i<3?0:i<5?1:2,c=r===0?i:r===1?i-3:0;buche(x+(c-(2-r)/2)*62,SOL-14-r*25,0,.78)}};
window.FILM={duree:17,bpm:104,couverture:2.9,ambiance:{drop:104>0?60/104*4:0,racine:49,calme:[[5.9,7.6]]},
sons:[{t:0,type:'feu',g:.6},...J.map((t,i)=>({t:t+.25,type:'feu',g:.45+i*.1,p:-.3})),...J.map(t=>({t,type:'souffle',g:.35,p:-.3})),...K.map(t=>({t:t+.28,type:'feu',g:.4,p:.3})),{t:3.0,type:'choc',g:.8},{t:5.9,type:'eteint',g:.8},{t:10.9,type:'pop',g:.5},{t:13.6,type:'choc',g:1},{t:14,type:'pop',g:.6},{t:14.6,type:'choc',g:.7},{t:14.75,type:'pop',g:.6},{t:14.9,type:'pop',g:.6}],
dessine(t){const X=E.X;const aube=S(seg(t,9.6,12.4));E.fond(E.mix('#121a36','#51406a',aube),E.mix('#070a16','#231d38',aube));
 const min=lerp(20*60,31*60,clamp(t/12.2)),h=Math.floor(min/60)%24,mm=Math.floor(min%60/10)*10;
 for(let i=0;i<70;i++){X.fillStyle=`rgba(255,255,255,${(.25+.5*rnd(i))*(1-aube)*(.7+.3*Math.sin(t*2+i))})`;X.beginPath();X.arc(rnd(i*3)*1080,330+rnd(i*5)*620,1.2+rnd(i*7)*1.8,0,7);X.fill()}
 // lune
 E.lueur(lerp(210,900,t/14),lerp(690,585,Math.sin(Math.min(1,t/12)*3.14)),120,'#dfe6ff',.35*(1-aube));X.fillStyle=E.hexa('#eef1ff',.9*(1-aube));X.beginPath();X.arc(lerp(210,900,t/14),lerp(690,585,Math.sin(Math.min(1,t/12)*3.14)),30,0,7);X.fill();
 if(aube>0){E.lueur(540,SOL+10,620*aube,'#ffb066',.45*aube,.5)}
 X.save();const z=1+.02*t/16;X.translate(540,900);X.scale(z,z);X.translate(-540,-900);
 const fb=forceB(t),fo=forceO(t);
 E.panneau(-40,-40,1120,1960,SOL,()=>{
  tas(118,Math.max(0,6-J.filter(j=>t>j-.2).length));tas(960,Math.max(0,6-K.filter(k=>t>k-.2).length));
  feu(FB,fb,t,1);feu(FO,fo,t,50);
  J.forEach((j,i)=>vol(t,j,250,FB,i));K.forEach((k,i)=>vol(t,k,872,FO,i));
  // BLEU
  const jet=J.find(j=>t>j-.22&&t<j+.2);let pb,xb=190,db=1,hb=0;const fr=Math.sin(t*46)*.006*S(seg(t,6.4,7));
  if(t<2.85){const a=jet?S(seg(t,jet-.22,jet-.02))*(1-S(seg(t,jet+.04,jet+.2))):0;pb=mel(P.porte,P.lance,a)}
  else pb=suite(t,[[2.85,P.porte],[3.15,q=>{const v={...P.victoire};v.hy=.45+.02*Math.abs(Math.sin(q*9));return v}],[5.3,P.debout],[6.2,P.abattu],[7.0,P.frileux]],.35);
  pb={...pb,hx:pb.hx+fr};
  if(t>INV+.3){const k=S(seg(t,INV+.3,12.7));xb=lerp(190,585,k);if(k<1)pb=P.marche(t*1.7,{amp:.13,penche:.12});else pb=suite(t,[[12.7,P.debout],[13,P.porte]])}
  // passe derrière le feu éteint
  E.perso(xb,SOL,T,E.mix(E.mix(BLEU,'#4f6fa0',S(seg(t,5.6,7))*.55),BLEU,S(seg(t,12,12.8))),pb,{dir:db,humeur:t>5.8&&t<12.6?'triste':'',clin:Math.sin(t*2.3)>.98?1:0});
  // ORANGE (tourné vers la gauche)
  const kj=K.find(k=>t>k-.3&&t<k+.3);let po=P.assis(.14),leve=0;const a=kj!=null?S(seg(t,kj-.3,kj-.02))*(1-S(seg(t,kj+.08,kj+.3))):0;
  po=mel(po,{...P.assis(.14),lean:.2,m1:[.36,.55],m2:[.30,.50],head:0},a);
  if(t>INV-.4)po=mel(po,{...P.assis(.14),head:-.05,lean:.02,m1:[.3,.62+.05*Math.sin(t*9)],m2:[.02,.2]},S(seg(t,INV-.4,INV))*(1-S(seg(t,12.4,12.8))));
  E.C.fillStyle='#3a2a22';E.C.beginPath();E.C.roundRect(868,SOL-44,90,44,12);E.C.fill();
  E.perso(910,SOL,T,ORANGE,po,{dir:-1,clin:Math.sin(t*1.9+2)>.98?1:0});
 },.22);
 E.sol(SOL,20,1060,E.mix('#8ea2d8','#ffc08a',aube));X.restore();
 E.ligne([['LA MOTIVATION ',BLEU]],540,190,88);E.ligne([['CONTRE ',BLANC],['LA DISCIPLINE',ORANGE]],540,284,66);
 E.texte(String(h).padStart(2,'0')+':'+String(mm).padStart(2,'0'),540,425,86,BLANC,{mono:1,a:.92,halo:'rgba(255,255,255,.25)'});
 E.pastille('MOTIVATION',250,1375,BLEU,{sz:34});E.pastille('DISCIPLINE',800,1375,ORANGE,{sz:34});
 E.fin(t,13.6,[['La motivation ',BLEU],['brûle vite.',BLANC]],[['La discipline ',ORANGE],['tient la nuit.',BLANC]],'T’ES LEQUEL ?',{sz:66});
 E.signature();E.grain(t)}}})();
