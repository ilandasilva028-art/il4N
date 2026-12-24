/* 16 · 0 sur 3 : toi au 31 décembre face à toi au 1er janvier. Tout est raté… sauf une ligne que personne n'avait écrite : Tenir. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap}=E;
const T=460,SOL=1330,XB=315,XO=790,VERT='#3fc27a',ROUGE='#ff5f57',ARR=1.75;
const Q=[[2.75,'Le sport ?','Deux semaines.'],[4.55,'Les économies ?','Envolées.'],[6.35,'Le projet ?','Pas commencé.']],L=['Le sport','Les économies','Le grand projet'];
const DECU=8.2,DUR=9.55,REL=10.85,SAUT=12.1,PLUS=13.1,FIN=15;
const feuille=(t)=>{const C=E.C,x=540,y0=lerp(455,432,S(seg(t,SAUT-.35,SAUT))),w=620,k5=S(seg(t,SAUT-.35,SAUT)),h=232+72*k5;C.save();C.translate(x,y0);{const q=lerp(1,.92,S(seg(t,SAUT-.35,SAUT)));C.scale(q,q)}{const f=1+.22*(1-out(seg(t,0,.16)));C.scale(f,f)}C.rotate(-.012+.05*Math.sin(t*26)*Math.exp(-t*6)+.008*Math.sin(t*1.3)+(t>SAUT+.0?.03*Math.sin((t-SAUT)*22)*Math.exp(-(t-SAUT)*5):0));C.fillStyle='rgba(0,0,0,.45)';C.beginPath();C.roundRect(-w/2+8,12,w,h,20);C.fill();C.fillStyle='#f4efe4';C.beginPath();C.roundRect(-w/2,0,w,h,20);C.fill();C.fillStyle='#d9b06c';C.beginPath();C.roundRect(-62,-17,124,38,9);C.fill();
 L.forEach((s,i)=>{const y=54+i*66,act=t>Q[i][0]&&t<Q[i][0]+1.75;if(act){C.fillStyle='rgba(255,95,87,.16)';C.beginPath();C.roundRect(-w/2+16,y-31,w-32,62,12);C.fill()}C.font='700 46px Inter';C.letterSpacing='-1px';C.textAlign='left';C.textBaseline='middle';C.fillStyle=act?'#17131d':'#6d6875';C.fillText(s,-w/2+48,y);const tp=.3+i*.27,d=outBack(seg(t,tp,tp+.16))*(1+.5*(1-seg(t,tp,tp+.16))),sc=t<ARR?Math.max(.001,d):act?1+.25*Math.max(0,Math.sin(Math.PI*seg(t,Q[i][0]+.75,Q[i][0]+1.05))):1;C.save();C.translate(w/2-62,y);C.scale(sc,sc);C.strokeStyle='#e2463d';C.lineWidth=10;C.lineCap='round';C.beginPath();C.moveTo(-17,-17);C.lineTo(17,17);C.moveTo(17,-17);C.lineTo(-17,17);C.stroke();C.restore()});
 if(t>SAUT-.05){const y=54+3*66+8,k=outBack(seg(t,SAUT-.05,SAUT+.25)),c=S(seg(t,SAUT+.4,SAUT+.75));C.fillStyle='rgba(63,194,122,.24)';C.beginPath();C.roundRect(-w/2+16,y-34,w-32,68,12);C.fill();C.save();C.translate(-w/2+48,y);C.scale(k,k);C.font='900 54px Inter';C.textAlign='left';C.textBaseline='middle';C.fillStyle='#17131d';C.fillText('Tenir',0,0);C.restore();if(c>0){C.strokeStyle='#23a25d';C.lineWidth=13;C.lineCap=C.lineJoin='round';C.beginPath();const a=[w/2-86,y+1],b=[w/2-66,y+21],d=[w/2-30,y-22],k1=Math.min(1,c*2.5),k2=Math.max(0,(c-.4)/.6);C.moveTo(...a);C.lineTo(lerp(a[0],b[0],k1),lerp(a[1],b[1],k1));if(k2>0)C.lineTo(lerp(b[0],d[0],k2),lerp(b[1],d[1],k2));C.stroke()}}
 C.restore()};
window.FILM={duree:17.6,bpm:84,couverture:1.3,ambiance:{racine:55,style:'piano',creux:[DECU,SAUT-.1]},
sons:[{t:0,type:'choc',g:.8},...[.33,.6,.87].map(t=>({t,type:'pose',g:.8})),...[.33,.6,.87].map(t=>({t,type:'tic',g:.6})),...[1.8,2.02,2.24,2.46].map(t=>({t,type:'pas',g:.6})),...Q.flatMap(q=>[{t:q[0],type:'pop',g:.5},{t:q[0]+.7,type:'pop',g:.35},{t:q[0]+.9,type:'pose',g:.5}]),{t:DECU,type:'eteint',g:.35},{t:DECU+.1,type:'pop',g:.35},{t:DUR,type:'pop',g:.5},{t:REL,type:'pop',g:.5},{t:SAUT-.3,type:'souffle',g:.5},{t:SAUT,type:'pose',g:.8},{t:SAUT+.45,type:'cloche',g:.6},{t:PLUS,type:'pop',g:.6},{t:FIN,type:'choc',g:.5},{t:FIN+.4,type:'pop',g:.4},{t:FIN+1.1,type:'pop',g:.4}],
dessine(t){const X=E.X,ch=S(seg(t,SAUT+.2,SAUT+1.3)),n=S(seg(t,DECU,DECU+.5))*(1-ch),bas=S(seg(t,2.6,8.4))*(1-S(seg(t,REL,SAUT+.6)));
 E.fond(E.mix(E.mix('#262e55','#141a30',Math.max(n,.35*bas)),'#573f48',ch),'#0b0e1c');X.save();
 const z=t<ARR+.3?lerp(1.08,1.0,S(seg(t,1.3,ARR+.3))):1+.03*seg(t,DECU,11)*(1-ch);X.translate(540,1150);X.scale(z,z);X.translate(-540,-1150);
 E.projecteur(540,-80,SOL+20,900,'#ffd9a0',.18+.0*ch);if(ch>0)E.lueur(540,SOL-260,760,'#ffb45c',.34*ch);
 for(let i=0;i<(ch>0?60:24);i++){const x=540+(rnd(i)-.5)*980,y=(rnd(i*3.1)*1100+300-t*(12+(20+60*ch*0)*rnd(i*7)))%1100+260;X.globalAlpha=(.1+.4*rnd(i*5))*(i<24?1-.6*n:ch);X.fillStyle='#ffe6bd';X.beginPath();X.arc(x,y,1.5+2.8*rnd(i*9),0,7);X.fill()}X.globalAlpha=1;
 E.panneau(-160,-60,1240,1980,SOL,()=>{const C=E.C;feuille(t);
  const rec=seg(t,ARR-.1,ARR+.6),xb=lerp(520,XB,S(rec));
  let pb=mel({...P.abattu,lean:.16,head:.42},{...P.abattu,lean:.34,head:.62,hy:.42},bas);
  if(t<2.8&&t>ARR)pb=mel(pb,{...P.debout,head:.02,lean:.05},Math.sin(Math.PI*seg(t,ARR+.3,2.8)));
  Q.forEach(q=>{pb=mel(pb,{...pb,head:pb.head*.35},Math.sin(Math.PI*seg(t,q[0]+.55,q[0]+1.6)))});
  if(t>REL-.2)pb=mel(pb,{...P.debout,lean:.10,head:.12},S(seg(t,REL-.2,REL+.3)));
  if(t>SAUT)pb=mel(pb,{...P.debout,lean:-.03,head:-.16},S(seg(t,SAUT+.2,SAUT+.6)));
  if(t<ARR)[.33,.6,.87].forEach(q=>{const c=Math.sin(Math.PI*seg(t,q,q+.24));pb={...pb,hy:pb.hy-.03*c,head:pb.head+.22*c}});
  if(rec>0&&rec<1)pb=mel(pb,P.marche(-rec*1.3,{amp:.11,penche:.02}),Math.sin(Math.PI*rec));
  const rb=E.perso(xb,SOL,T,E.mix(BLEU,'#5f6f92',.6*Math.max(bas,n)),pb,{dir:1,humeur:t<SAUT?'triste':'',clin:t>DECU+.2&&t<DUR?.85:Math.sin(t*2+1)>.985?1:0});
  // ORANGE = toi au 1er janvier
  let ro=null;if(t>ARR){let x=lerp(1260,XO,out(seg(t,ARR,ARR+.85)));x=lerp(x,XO-60,S(seg(t,DECU+.9,DUR)));x=lerp(x,XO-105,S(seg(t,PLUS-.2,PLUS+.2)));
   let p=t<ARR+.7?P.marche((t-ARR)*2.6,{amp:.17}):P.debout;p=mel(p,P.debout,S(seg(t,ARR+.55,ARR+.85)));
   Q.forEach(q=>{p=mel(p,{...P.debout,head:-.18,m1:[.20,.98]},S(seg(t,q[0]-.15,q[0]+.1))*(1-S(seg(t,q[0]+.8,q[0]+1.1))))});
   if(t>DUR-.7&&t<DUR)p=mel(p,P.marche((t-DUR+.7)*2,{amp:.10}),Math.sin(Math.PI*seg(t,DUR-.7,DUR)));
   if(t>DUR)p=mel(p,{...P.tend,lean:.10,head:.05,m1:[.28,.62]},S(seg(t,DUR,DUR+.25))*(1-S(seg(t,SAUT-.8,SAUT-.55))));
   const acr=S(seg(t,SAUT-.65,SAUT-.38))*(1-S(seg(t,SAUT-.35,SAUT-.2))),h=t>SAUT-.35&&t<SAUT+.35?190*Math.sin(Math.PI*seg(t,SAUT-.35,SAUT+.35)):0;
   p=mel(p,{...P.debout,hy:.33,lean:.25,m1:[-.08,.36]},acr);p=mel(p,{...P.debout,hy:.45,head:-.3,m1:[.10,1.06],m2:[-.12,.5]},S(seg(t,SAUT-.36,SAUT-.18))*(1-S(seg(t,SAUT+.15,SAUT+.4))));
   if(t>PLUS-.2)p=mel(p,{...P.tend,lean:.05,head:-.04,m1:[.33,.68]},S(seg(t,PLUS-.1,PLUS+.2)));
   E.lueur(x,SOL-230,330,'#ffcf8a',.22);ro=E.perso(x,SOL-h,T,ORANGE,p,{dir:-1,ombre:h>5?0:1,clin:Math.sin(t*2.3)>.985?1:0});
   if(t<PLUS+.4&&t>ARR+.5||t>=PLUS+.4)E.pastille('TOI, 1er JANVIER',x-(x-790)*.2,1398,ORANGE,{sz:32,k:ap(t,ARR+.6)})}
  E.pastille('TOI, 31 DÉCEMBRE',XB-20,1398,BLEU,{sz:32,k:ap(t,ARR+.4)});
  const b=[rb.tete[0],rb.tete[1]-76],o=ro?[ro.tete[0],ro.tete[1]-76]:0;
  Q.forEach(q=>{E.bulle(q[1],o[0],o[1],ap(t,q[0],q[0]+1.7));E.bulle(q[2],b[0],b[1],ap(t,q[0]+.7,q[0]+1.7),{col:'#cfe3ff'})});
  E.bulle('Je t’ai déçu.',b[0],b[1],ap(t,DECU+.1,DUR),{col:'#cfe3ff'});E.bulle('Et les jours durs ?',o[0],o[1],ap(t,DUR,REL));E.bulle('… Je me suis relevé.',b[0],b[1],ap(t,REL,SAUT-.4),{col:'#cfe3ff',sz:50});if(t>PLUS)E.bulle('C’était le plus dur.',o[0],o[1],ap(t,PLUS),{sz:44});
 },.24);E.sol(SOL,-60,1140);X.restore();
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,ARR,k=>{E.texte('Il s’était fait',540,190,104,BLANC,{k});E.texte('une promesse.',540,305,104,ROUGE,{k})});
 b(ARR+.1,DECU,k=>{E.texte('Face à lui :',540,220,66,BLANC,{k,poids:700});E.ligne([['lui, ',BLANC],['il y a un an.',ORANGE]],540,325,100,{k})});
 b(DUR+.1,SAUT-.2,k=>E.texte('Une ligne manque.',540,270,100,BLANC,{k}));
 b(SAUT+.5,FIN,k=>E.ligne([['1 SUR 4. ',BLANC],['La bonne.','#5fe09a']],540,270,96,{k}));
 b(FIN,99,k=>E.ligne([['Tu as ',BLANC],['tenu.','#5fe09a']],540,195,124,{k}));b(FIN+.4,99,k=>E.texte('C’est déjà énorme.',540,300,68,BLANC,{k}));b(FIN+1.1,99,k=>E.texte('Tu as tenu face à quoi ?',540,373,46,BLANC,{poids:700,k}));
 E.signature();E.grain(t)}}})();
