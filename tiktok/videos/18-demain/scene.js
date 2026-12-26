/* 18 · Demain : un caillou grossit à chaque « Demain. ». Son étiquette, elle, ne change jamais : « 5 min ». */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap}=E;
const T=480,SOL=1330,XR=525,XB=190,XO=905,HK=1.9,ROUGE='#ff5f57',J2=4.65,J3=7.3,POUSSE=10.35,CASSE=12.35,PRIS=13.5,FIN=15.1;
const R0=34,R1=112,R2=238;
const forme=Array.from({length:13},(_,i)=>{const a=i/13*Math.PI*2;return[Math.cos(a)*(1+.10*(rnd(i+3)-.5)*2),Math.sin(a)*(1+.09*(rnd(i*3.7+1)-.5)*2)]});
const rocher=(x,y,r,fis,sq=0)=>{const C=E.C;C.save();C.translate(x,y);C.scale(1+sq*.10,1-sq*.12);C.translate(0,-r*.93);const tr=(k=1)=>{C.beginPath();forme.forEach((p,i)=>{const q=[p[0]*r*k,Math.min(p[1]*r*k,r*.93)];i?C.lineTo(...q):C.moveTo(...q)});C.closePath()};
 tr();C.lineJoin='round';C.lineWidth=12;C.strokeStyle='#0a0c15';C.stroke();const g=C.createLinearGradient(-r*.6,-r,r*.5,r);g.addColorStop(0,'#b7bccd');g.addColorStop(.45,'#7e859d');g.addColorStop(1,'#444a63');C.fillStyle=g;C.fill();C.save();tr();C.clip();
 // facettes
 for(const[a,b,c,al]of[[0,3,5,.10],[8,10,11,.16],[10,12,1,.12],[5,7,8,.05]]){C.beginPath();C.moveTo(forme[a][0]*r,forme[a][1]*r);C.lineTo(forme[b][0]*r,forme[b][1]*r);C.lineTo(forme[c][0]*r,forme[c][1]*r);C.lineTo(-r*.05,-r*.02);C.closePath();C.fillStyle=a===8||a===10?`rgba(255,255,255,${al})`:`rgba(8,10,25,${al*2})`;C.fill()}
 if(fis>0){C.strokeStyle='#ffe2a6';C.shadowColor='#ffb84d';C.shadowBlur=24;C.lineWidth=7;C.lineCap='round';for(let n=0;n<6;n++){const a0=n*1.05+.3;let px=-r*.55,py=-r*.05;C.beginPath();C.moveTo(px,py);for(let j=1;j<=6;j++){const u=j/6;if(u>fis+.01)break;px+=Math.cos(a0+(rnd(n*7+j)-.5)*1.5)*r*.33;py+=Math.sin(a0+(rnd(n*9+j)-.5)*1.5)*r*.33;C.lineTo(px,py)}C.stroke()}}
 C.restore();C.restore()};
/* étiquette de taille constante, accrochée par une ficelle */
const etiquette=(ax,ay,t,o={})=>{const C=E.C,k=o.k??1.0,rot=Math.sin(t*2.1)*.05+(o.r||0);C.save();C.translate(ax,ay);C.rotate(rot);C.scale(k,k);C.strokeStyle='#f1e2c0';C.lineWidth=5;C.beginPath();C.moveTo(0,0);C.lineTo(0,30);C.stroke();C.lineWidth=8;C.strokeStyle='#0a0c15';C.fillStyle='#ffcf6b';C.beginPath();C.moveTo(-26,26);C.lineTo(26,26);C.lineTo(82,52);C.lineTo(82,112);C.lineTo(-82,112);C.lineTo(-82,52);C.closePath();C.lineJoin='round';C.stroke();C.fill();C.fillStyle='#0a0c15';C.beginPath();C.arc(0,40,6,0,7);C.fill();C.font='900 46px Inter';C.letterSpacing='-1px';C.textAlign='center';C.textBaseline='middle';C.fillStyle='#17131d';C.fillText('5 min',0,82);C.restore()};
const poussiere=(t,t0,x,n,f)=>{const k=seg(t,t0,t0+.9);if(k<=0||k>=1)return;const C=E.C;for(let i=0;i<n;i++){const s=i%2?1:-1,d=out(k)*(120+260*rnd(i*3+t0));C.fillStyle=`rgba(196,202,224,${.42*(1-k)})`;C.beginPath();C.arc(x+s*(f+d),SOL-14-60*rnd(i*5)*Math.sin(k*2.2),(16+34*rnd(i))*(.5+k*.7),0,7);C.fill()}};
/* ciel : le soleil passe, une journée s'écoule */
const ciel=(t,ch)=>{const pass=(a,b)=>{const u=seg(t,a,b);if(u<=0||u>=1)return;const x=lerp(-120,1200,u),y=690-190*Math.sin(Math.PI*u);E.lueur(x,y,300,'#ffd98a',.6);const C=E.C;C.fillStyle='#ffe2a0';C.beginPath();C.arc(x,y,52,0,7);C.fill()};pass(J2-.55,J2+.25);pass(J3-.65,J3-.3);pass(J3-.3,J3+.08);
 const C=E.C;C.fillStyle=E.mix('#151a33','#4a3345',ch);C.beginPath();C.moveTo(-200,SOL);for(let x=-200;x<=1300;x+=20)C.lineTo(x,SOL-150-70*Math.sin(x*.0051+1)-34*Math.sin(x*.013));C.lineTo(1300,SOL);C.fill();C.fillStyle=E.mix('#10142a','#33263a',ch);C.beginPath();C.moveTo(-200,SOL);for(let x=-200;x<=1300;x+=20)C.lineTo(x,SOL-60-42*Math.sin(x*.0072+4));C.lineTo(1300,SOL);C.fill()};
window.FILM={duree:17.8,bpm:84,couverture:.6,ambiance:{racine:57,style:'piano',creux:[POUSSE-.1,CASSE-.05]},
sons:[{t:0,type:'choc',g:.9},{t:.02,type:'pose',g:.8},{t:.5,type:'tic',g:.4},{t:HK,type:'souffle',g:.6},{t:2.1,type:'pop',g:.45},{t:3.05,type:'pop',g:.5},{t:J2-.5,type:'souffle',g:.45},{t:J2,type:'pose',g:.8},{t:4.85,type:'pop',g:.4},{t:5.65,type:'pop',g:.5},{t:J3-.5,type:'souffle',g:.5},{t:J3,type:'choc',g:.8},...[POUSSE,10.75].map(t=>({t,type:'pas',g:.6})),{t:11.25,type:'pop',g:.5},{t:12.05,type:'tic',g:.6},{t:CASSE,type:'choc',g:.7},{t:CASSE+.02,type:'tic',g:.7},{t:CASSE+.1,type:'cloche',g:.55},{t:PRIS,type:'pop',g:.6},{t:14.0,type:'pop',g:.4},{t:FIN,type:'choc',g:.4},{t:16.2,type:'pop',g:.4}],
dessine(t){const X=E.X,acc=t<HK,ch=S(seg(t,CASSE,CASSE+1.1)),n=acc?.6:S(seg(t,2,J3+1))*(1-ch);
 E.fond(E.mix(E.mix('#3a4b86','#1a2040',n),'#54404c',ch),E.mix('#0e1226','#0e0d1a',ch));X.save();
 const imp=(a,f)=>t>a?f*Math.exp(-(t-a)*6)*Math.sin((t-a)*62):0,sh=imp(0,26)+(t>=J3?imp(J3,24):0)+(t>=CASSE?imp(CASSE,14):0)+(t>=J2?imp(J2,8):0);
 const z=acc?1.14-.06*S(t/HK):1+.05*S(seg(t,J3+.4,CASSE-.3))*(1-ch),px=acc?120:470;X.translate(px,1140+sh);X.scale(z,z);X.translate(-px,-1140);
 E.projecteur(XR,-80,SOL+20,900,'#ffd9a0',.16);if(ch>0)E.lueur(430,SOL-260,760,'#ffb45c',.36*ch);
 for(let i=0;i<24;i++){const x=540+(rnd(i)-.5)*980,y=(rnd(i*3.1)*1100+300-t*(10+18*rnd(i*7)))%1100+260;X.globalAlpha=(.1+.35*rnd(i*5));X.fillStyle='#ffe6bd';X.beginPath();X.arc(x,y,1.5+2.6*rnd(i*9),0,7);X.fill()}X.globalAlpha=1;
 E.panneau(-160,-60,1240,1980,SOL,()=>{const C=E.C;ciel(t,ch);
  let r=acc?R2:t<J2?R0:t<J3?lerp(R0,R1,outBack(seg(t,J2,J2+.3))):lerp(R1,R2,outBack(seg(t,J3,J3+.35)));
  const casse=t>CASSE,sq=acc?Math.exp(-t*7)*Math.cos(t*18):t>=J3?Math.exp(-(t-J3)*6)*Math.sin((t-J3)*20)*.7:0,fis=seg(t,11.95,CASSE);
  // ORANGE
  let ro=null;if(!acc){const dt=t<2?S(seg(t,HK,2.1)):1;let p=P.debout;const v=(a,b)=>S(seg(t,a,a+.2))*(1-S(seg(t,b-.2,b)));p=mel(p,{...P.tend,lean:.12,head:.15,m1:[.30,.44]},v(2.1,3.5));p=mel(p,{...P.tend,lean:.05,head:.05,m1:[.32,.55]},v(4.8,6.2));p=mel(p,{...P.debout,lean:-.14,head:-.30,m1:[.10,.60]},v(J3,8.9));p=mel(p,{...P.tend,lean:.08,head:.02,m1:[.36,.50]},v(11.15,CASSE+.3));if(t>PRIS)p=mel(p,{...P.victoire},v(PRIS+.1,15));
   const xo=XO+22*S(seg(t,J3-.05,J3+.2))*(1-ch)+(1-dt)*0;ro=E.perso(xo,SOL,T,ORANGE,p,{dir:-1,clin:Math.sin(t*2.3)>.985?1:0})}
  if(!casse){rocher(XR,SOL,r,fis,sq)}else{const k=t-CASSE;
   if(k<1.6)for(let i=0;i<22;i++){const a=rnd(i*2.1)*Math.PI*2,q=R2*Math.sqrt(rnd(i*4.7))*.85,vx=Math.cos(a)*(160+420*rnd(i)),vy=-260-520*rnd(i*8),x=XR+Math.cos(a)*q+vx*k,y=Math.min(SOL-10,SOL-R2*.9+Math.sin(a)*q+vy*k+1500*k*k),s=(26+44*rnd(i*6))*(1-seg(k,.7,1.6));if(s<1)continue;C.save();C.translate(x,y);C.rotate(k*(rnd(i)-.5)*12);C.beginPath();for(let j=0;j<6;j++)C.lineTo(Math.cos(j*1.05)*s*(.8+.3*rnd(i+j)),Math.sin(j*1.05)*s*(.75+.3*rnd(i*2+j)));C.closePath();C.lineWidth=8;C.strokeStyle='#0a0c15';C.stroke();C.fillStyle=E.mix('#8a91a8','#565d78',rnd(i*3));C.fill();C.restore()}}
  if(casse&&t<=PRIS)rocher(XR,SOL,R0,0);
  if(t<HK)poussiere(t,-.12,XR,20,R2*.8);poussiere(t,J2,XR,8,R1*.7);poussiere(t,J3,XR,18,R2*.8);poussiere(t,CASSE,XR,24,60);
  const pris=t>PRIS;
  // BLEU
  const inact={...P.debout,lean:.02,head:.10};let p=inact,xb=XB;const v=(a,b)=>S(seg(t,a,a+.2))*(1-S(seg(t,b-.2,b)));
  if(acc)p=mel({...P.debout,lean:-.34,head:-.22,hy:.37,m1:[.20,.80],m2:[.10,.74],p1:[.20,0],p2:[-.13,0]},{...P.debout,lean:-.16,head:-.30,hy:.41,m1:[.16,.62],m2:[.08,.56],p1:[.12,0],p2:[-.10,0]},S(seg(t,.35,1.1)));
  else{p=mel(p,{...P.debout,lean:-.06,head:-.10,m1:[.27,.62]},v(3.0,4.3));p=mel(p,{...P.debout,lean:-.06,head:-.10,m1:[.27,.62]},v(5.6,6.9));
   if(t>J3)p=mel(p,{...P.debout,lean:-.16,head:-.34,m1:[.14,.62],m2:[.06,.56]},S(seg(t,J3,J3+.2))*(1-S(seg(t,9.9,10.2))));
   const po=S(seg(t,POUSSE-.3,POUSSE))*(1-S(seg(t,11.1,11.35)));xb=lerp(XB,XB-22,po);p=mel(p,{...P.debout,hy:.38,lean:.52,head:-.05,m1:[.40,.55],m2:[.39,.45],p1:[.08+.01*Math.sin(t*38),0],p2:[-.24,0]},po);
   if(t>11.1&&t<CASSE+.5)p=mel(p,{...P.debout,lean:.10,head:-.02,m1:[.30,.66]},S(seg(t,11.7,11.95)));
   if(t>12.6){const u=S(seg(t,12.65,13.15));xb=lerp(XB,XR-150,u);if(u<1)p=mel(p,P.marche((t-12.65)*2.4,{amp:.15}),Math.min(1,Math.sin(Math.PI*u)*2));p=mel(p,P.accroupi,S(seg(t,13.05,13.3))*(1-S(seg(t,PRIS-.02,PRIS+.25))));p=mel(p,{...P.debout,lean:-.03,head:-.16,m1:[.24,.78]},S(seg(t,PRIS,PRIS+.3)))}}
  const rb=E.perso(xb,SOL,T,E.mix(BLEU,'#56679a',.35*n),p,{dir:1,humeur:t>J3+.5&&t<11?'triste':'',clin:Math.sin(t*2+1)>.985?1:0});
  // caillou dans la main
    const o=ro?[ro.tete[0],ro.tete[1]-78]:0,b=[rb.tete[0],rb.tete[1]-78],B={col:'#cfe3ff'};
  const m=rb.main;
  if(pris){rocher(m[0]+16,m[1]+6,30,0);etiquette(m[0]+18,m[1]-2,t,{k:.95})}
  else{const pt=casse?0:S(seg(r,R0,R0+40)),g=casse?S(seg(t,CASSE,CASSE+.35)):0,ax=lerp(XR+118,XR-r*.28,casse?0:pt),ay=lerp(SOL-122,SOL-r*1.42,casse?0:pt),fx=casse?lerp(XR-R2*.28,ax,g):ax,fy=casse?lerp(SOL-R2*1.42,ay,g*g):ay;if(pt<.5&&(!casse||g>=1)){C.strokeStyle='#f1e2c0';C.lineWidth=5;C.lineCap='round';C.beginPath();C.moveTo(XR+12,SOL-R0*1.6);C.quadraticCurveTo(XR+50,SOL-R0*1.6-70,fx,fy+36);C.stroke()}etiquette(fx,fy,t,{k:1})}
  if(!acc){E.bulle('Tu le ramasses ?',o[0],o[1],ap(t,2.1,4.3),{sz:46});E.bulle('Demain.',b[0]+20,b[1],ap(t,3.05,J2-.1),{...B,sz:58});
   E.bulle('Et maintenant ?',o[0],o[1],ap(t,4.85,6.9),{sz:46});E.bulle('Demain.',b[0]+20,b[1],ap(t,5.65,J3-.15),{...B,sz:58});
   E.bulle('Trop lourd…',b[0]+30,b[1],ap(t,10.45,11.2),{...B,sz:50});E.bulle('C’est toujours 5 min.',o[0],o[1],ap(t,11.25,CASSE+.1),{sz:48});E.bulle('C’était que ça ?',b[0],b[1],ap(t,14.0),{...B,sz:50})}
 },.24);E.sol(SOL,-60,1140);X.restore();
 const fl=Math.max(0,1-Math.abs(t-HK)*9);if(fl>0){X.fillStyle=`rgba(255,240,214,${.75*fl})`;X.fillRect(0,0,1080,1920)}
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,HK,k=>{E.texte('Lundi, c’était',540,210,118,BLANC,{k});E.texte('un caillou.',540,340,128,ROUGE,{k})});
 [[HK,J2-.3,'LUNDI','UN CAILLOU'],[J2,J3-.35,'MARDI','UNE PIERRE'],[J3,11.1,'MERCREDI','UN ROCHER']].forEach(([a,c,h,s])=>b(a+.05,c,k=>{E.texte(h,540,225,136,'#ffcf7a',{k});E.texte(s,540,340,56,BLANC,{k,poids:700})}));
 b(FIN,99,k=>E.ligne([['C’est l’attente ',BLANC],['qui pèse.','#ffb35c']],540,230,82,{k}));b(FIN+1.1,99,k=>E.texte('Tu repousses quoi ?',540,345,66,BLANC,{poids:700,k}));
 E.signature();E.grain(t)}}})();
