/* 17 · Il arrive : une chaise gardée toute la soirée. L'horloge avance, la guirlande s'éteint, tout le monde part. Lui attend. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap}=E;
const T=480,SOL=1330,XO=235,XT=505,XC=765,XG=905,HK=1.85,GRIS='#a9b0c6',ROUGE='#ff5f57';
const H20=HK,H22=4.6,H24=7.5,LEVE=10.35,NOIR=11.05,PORTE=12.0,DEDANS=13.05,FIN=15.35;
const bois=(l)=>E.mix('#59463f','#a87a5c',l);
const trait=(pts,w,c)=>{const C=E.C;for(const[l,s]of[[w+10,'#0a0c15'],[w,c]]){C.beginPath();pts.forEach((p,i)=>i?C.lineTo(...p):C.moveTo(...p));C.lineWidth=l;C.strokeStyle=s;C.lineCap=C.lineJoin='round';C.stroke()}};
/* chaise : dir=1 dossier à gauche (assis vers la droite), -1 dossier à droite */
const chaise=(x,dir,rot,l,echarpe,y=0)=>{const C=E.C,c=bois(l),h=132;C.save();C.translate(x+dir*-50*0,SOL+y);C.rotate(rot);C.scale(dir,1);
 trait([[-58,0],[-58,-h-190]],13,E.mix(c,'#101424',.25));trait([[52,0],[52,-h]],13,E.mix(c,'#101424',.25));trait([[-46,0],[-46,-h]],13,c);trait([[60,0],[60,-h]],13,c);
 trait([[-58,-h-184],[-58,-h-60]],20,c);trait([[-62,-h],[66,-h]],20,c);
 if(echarpe){trait([[-60,-h-176],[-60,-h-120]],30,BLEU);const b=Math.sin(echarpe*2)*4;trait([[-72,-h-140],[-80+b,-h-52]],20,E.mix(BLEU,'#ffffff',.12));trait([[-66,-h-140],[-60+b,-h-70]],20,BLEU);C.fillStyle='#f6f3ec';C.fillRect(-90+b,-h-62,20,7)}
 C.restore()};
const table=(l,fl)=>{const C=E.C,y=1118;trait([[XT,y],[XT,SOL-8]],15,bois(l));trait([[XT-46,SOL-7],[XT+46,SOL-7]],12,bois(l));C.fillStyle='#0a0c15';C.beginPath();C.roundRect(XT-128,y-15,256,30,15);C.fill();C.fillStyle=E.mix('#6d5548','#c08d6b',l);C.beginPath();C.roundRect(XT-122,y-10,244,20,10);C.fill();
 for(const s of[-1,1]){const x=XT+s*78;C.save();C.translate(x,y-14);C.fillStyle='#0a0c15';C.beginPath();C.ellipse(0,-1,35,8,0,0,7);C.fill();C.fillStyle='#f0e6da';C.beginPath();C.ellipse(0,-3,30,5,0,0,7);C.fill();C.restore()}
 C.fillStyle='#0a0c15';C.fillRect(XT-13,y-86,26,74);C.fillStyle='#f6f3ec';C.fillRect(XT-9,y-82,18,68);
 if(fl>0){E.lueur(XT,y-104,330,'#ffbf66',.62*fl);const v=Math.sin(performance_t*17)*2;C.fillStyle='#ffcf5a';C.beginPath();C.ellipse(XT+v,y-106,10*fl,24*fl,0,0,7);C.fill();C.fillStyle='#fff6d8';C.beginPath();C.ellipse(XT+v*.5,y-100,5*fl,12*fl,0,0,7);C.fill()}
 else{const k=seg(performance_t,NOIR,NOIR+1.5);if(k>0&&k<1)for(let i=0;i<4;i++){C.fillStyle=`rgba(220,225,240,${.25*(1-k)})`;C.beginPath();C.arc(XT+Math.sin(k*6+i)*14,y-95-k*130-i*16,7+i*4,0,7);C.fill()}}};
let performance_t=0;
/* heure affichée (en heures) */
const heure=t=>t<HK?20:t<H22-.35?20+.12*seg(t,HK,H22):t<H22+.2?lerp(20.12,22,S(seg(t,H22-.35,H22+.2))):t<H24-.35?22+.1*seg(t,H22,H24):t<H24+.2?lerp(22.1,24,S(seg(t,H24-.35,H24+.2))):24+.2*seg(t,H24,17.8);
const horloge=(t,l)=>{const C=E.C,x=XT,y=610,r=98,h=heure(t);E.lueur(x,y,230,'#ffd9a0',.18*l);C.save();C.translate(x,y);C.fillStyle='#0a0c15';C.beginPath();C.arc(0,0,r+9,0,7);C.fill();C.fillStyle=E.mix('#4c5268','#f4efe4',l);C.beginPath();C.arc(0,0,r,0,7);C.fill();for(let i=0;i<12;i++){C.save();C.rotate(i*Math.PI/6);C.fillStyle='#17131d';C.fillRect(-4,-r+10,8,i%3?13:22);C.restore()}
 for(const[a,L,w]of[[h/12,50,13],[h%1,74,8]]){C.save();C.rotate(a*2*Math.PI);C.strokeStyle='#17131d';C.lineWidth=w;C.lineCap='round';C.beginPath();C.moveTo(0,10);C.lineTo(0,-L);C.stroke();C.restore()}C.fillStyle=ROUGE;C.beginPath();C.arc(0,0,9,0,7);C.fill();C.restore()};
/* guirlande : 9 ampoules qui s'éteignent à mesure que les invités partent */
const guirlande=(t)=>{const C=E.C,ETEINT=[5.0,99,6.6,4.9,8.0,5.5,7.4,6.0,8.4];C.strokeStyle='#2b3150';C.lineWidth=5;C.beginPath();const p=i=>{const u=i/8;return[-30+1140*u,500-0+Math.sin(u*Math.PI*2-Math.PI/2)*0+52*Math.abs(Math.sin(u*Math.PI*2))]};for(let i=0;i<=64;i++){const q=p(i/8);i?C.lineTo(...q):C.moveTo(...q)}C.stroke();
 for(let i=0;i<9;i++){const q=p(i),on=t<HK?1:t>DEDANS?S(seg(t,DEDANS+i*.07,DEDANS+.2+i*.07)):t>=NOIR?0:ETEINT[i]>90?1-seg(t,NOIR,NOIR+.1):1-S(seg(t,ETEINT[i],ETEINT[i]+.12)),c=['#ffcf7a','#ff9b7a','#ffe6a8'][i%3];C.fillStyle='#0a0c15';C.beginPath();C.ellipse(q[0],q[1]+20,16,21,0,0,7);C.fill();C.fillStyle=E.mix('#3a4060',c,on);C.beginPath();C.ellipse(q[0],q[1]+20,12,17,0,0,7);C.fill();if(on>0)E.lueur(q[0],q[1]+20,95,c,.6*on)}};
window.FILM={duree:17.8,bpm:76,couverture:.5,ambiance:{racine:50,style:'piano',creux:[LEVE,DEDANS-.05]},
sons:[{t:0,type:'choc',g:.65},{t:0,type:'pose',g:.6},{t:.28,type:'tic',g:.7},{t:.55,type:'pose',g:.7},{t:HK,type:'souffle',g:.6},{t:2.05,type:'pop',g:.45},{t:3.1,type:'pop',g:.45},{t:H22-.3,type:'souffle',g:.4},...[4.9,5,5.5,6,6.6,7.4,8,8.4].map(t=>({t,type:'tic',g:.45})),{t:4.95,type:'pop',g:.45},{t:6.0,type:'pop',g:.45},...[6.75,6.98,7.21,7.44].map(t=>({t,type:'pas',g:.55})),{t:H24-.3,type:'souffle',g:.4},{t:9.0,type:'pop',g:.3},{t:LEVE,type:'pose',g:.35},{t:NOIR,type:'eteint',g:.6},{t:PORTE,type:'choc',g:.6},{t:PORTE+.02,type:'souffle',g:.6},...[12.35,12.55,12.75].map(t=>({t,type:'pas',g:.7})),{t:DEDANS,type:'cloche',g:.6},{t:DEDANS+.1,type:'pop',g:.5},{t:14.3,type:'pop',g:.6},{t:FIN,type:'choc',g:.45},{t:FIN+.95,type:'pop',g:.4}],
dessine(t){performance_t=t;const X=E.X,acc=t<HK,ch=S(seg(t,DEDANS,DEDANS+1)),n=t<HK?0:t>=NOIR?1-ch:.55*S(seg(t,H22,H24+1)),noir=t>=NOIR?1-ch:0,l=1-.75*n;
 E.fond(E.mix(E.mix('#2d3560','#0d1122',n),'#54404c',ch),'#090c18');X.save();
 const z=acc?1.24-.05*S(t/HK):1+.05*S(seg(t,H24,LEVE))*(1-S(seg(t,PORTE-.1,PORTE+.3))),px=acc?985:470;X.translate(px,1120);X.scale(z,z);X.translate(-px,-1120);
 E.projecteur(XT,-80,SOL+20,860,'#ffd9a0',.20);if(noir>0){X.fillStyle=`rgba(5,7,16,${.55*noir})`;X.fillRect(-200,-200,1500,2400)}
 if(ch>0)E.lueur(540,SOL-240,760,'#ffb45c',.32*ch);
 for(let i=0;i<26;i++){const x=540+(rnd(i)-.5)*980,y=(rnd(i*3.1)*1100+300-t*(10+18*rnd(i*7)))%1100+260;X.globalAlpha=(.1+.35*rnd(i*5))*(1-.8*n);X.fillStyle='#ffe6bd';X.beginPath();X.arc(x,y,1.5+2.6*rnd(i*9),0,7);X.fill()}X.globalAlpha=1;
 // porte qui s'ouvre : lumière venue de la droite
 const po=S(seg(t,PORTE,PORTE+.25));if(po>0){const a=po*(1-.45*ch);X.save();const g=X.createLinearGradient(1080,0,200,0);g.addColorStop(0,`rgba(255,222,160,${.85*a})`);g.addColorStop(1,'rgba(255,200,120,0)');X.fillStyle=g;X.beginPath();X.moveTo(1240,640);X.lineTo(1030,720);X.lineTo(1030,SOL);X.lineTo(160,SOL+130);X.lineTo(1240,SOL+230);X.fill();X.restore()}
 E.panneau(-160,-60,1240,1980,SOL,()=>{
  if(!acc){guirlande(t);horloge(t,l*(1-.4*noir))}
  const fl=t<NOIR?1-.35*S(seg(t,H22,NOIR)):S(seg(t,14.9,15.15));
  const choc=acc?Math.exp(-t*1.1)*Math.sin(t*23):0,tire=acc?1:0;
  // invité gris
  const dep=6.6;let g=null;
  if(t<7.9){const xg=acc?XG+38+choc*16:t<dep?XG+40:lerp(XG+40,1330,S(seg(t,dep,dep+1.2)));let p=acc?{...P.tend,lean:-.24-.05*choc,head:-.02,hy:.38,m1:[.36,.60],m2:[.34,.56],p1:[.17,0],p2:[-.13,0]}:P.debout;
   if(!acc&&t<H22){p=mel(P.debout,{...P.tend,lean:.06,m1:[.27,.55]},S(seg(t,2,2.3))*(1-S(seg(t,3.2,3.5))));p=mel(p,{...P.debout,head:.2},S(seg(t,3.4,3.7)))}
   if(t>H22)p=mel(P.debout,{...P.debout,head:.18,m1:[.12,.62]},S(seg(t,4.9,5.1))*(1-S(seg(t,5.9,6.1))));
   if(t>dep)p=mel(p,P.marche((t-dep)*2.1,{amp:.16}),S(seg(t,dep,dep+.15)));
   g=E.perso(xg,SOL,T*.97,E.mix(GRIS,'#4a5068',n*.5),p,{dir:t>dep?1:-1,clin:Math.sin(t*2.1)>.985?1:0})}
  if(!acc)chaise(XO-10,1,0,l,0);
  if(acc)table(l,fl);
  // chaise gardée
  const tir=t>14.3?S(seg(t,14.3,14.7)):0;chaise(acc?XC+8+choc*18:XC+tir*28,-1,acc?.10+choc*.07:0,l,t+1);
  if(!acc)table(l,fl);
  // ORANGE
  let po2,xo=XO,yo=0;const as={...P.assis(.265),lean:.06,head:.05,m1:[.24,.47],m2:[.20,.45],p1:[.25,0],p2:[.17,0]};
  if(acc){xo=XT+42+choc*12;po2={...P.tend,lean:.42-.06*choc,head:-.10,hy:.35,m1:[.39,.31],m2:[.37,.29],p1:[.12,0],p2:[-.22,0]}}
  else{po2=as;const v=(a,b)=>S(seg(t,a,a+.2))*(1-S(seg(t,b-.2,b)));
   po2=mel(po2,{...as,head:-.16,m1:[.33,.60]},v(3.0,4.4));po2=mel(po2,{...as,lean:.14,head:-.06,m1:[.27,.52]},v(5.95,7.2));
   po2=mel(po2,{...as,lean:.26,head:.55,m1:[.25,.44],m2:[.23,.43]},S(seg(t,8.0,9.0)));
   if(t>LEVE-.4){po2=mel(po2,{...P.abattu,lean:.16,head:.40},S(seg(t,LEVE-.35,LEVE+.1)));xo=lerp(XO,XO+58,S(seg(t,LEVE-.3,LEVE+.15)));po2=mel(po2,{...P.debout,lean:.34,head:.30,m1:[.08,.36]},S(seg(t,NOIR-.4,NOIR-.12))*(1-S(seg(t,NOIR+.05,NOIR+.4))))}
   if(t>PORTE)po2=mel(po2,{...P.debout,lean:-.02,head:-.12},S(seg(t,PORTE+.1,PORTE+.35)));
   if(t>14.2){po2=mel(po2,{...P.tend,lean:.08,head:-.06,m1:[.33,.62]},S(seg(t,14.2,14.5)))}}
  const colo=E.mix(ORANGE,'#5e4a48',.5*n);
  const ro=E.perso(xo,SOL,T,colo,po2,{dir:1,ombre:acc||t>LEVE?1:.0,humeur:t>8&&t<PORTE?'triste':'',clin:t>9.2&&t<LEVE-.3?.85:Math.sin(t*2)>.985?1:0});
  // BLEU arrive en courant
  let rb=null;if(t>PORTE+.15){const xb=lerp(1290,905,out(seg(t,PORTE+.15,DEDANS)));let p=P.marche((t-PORTE)*3.4,{amp:.19,penche:.2,course:1});const so=Math.sin(t*11)*.012*(1-seg(t,DEDANS,FIN));
   p=mel(p,{...P.debout,hy:.40+so,lean:.30,head:-.10,m1:[.20,.34],m2:[.14,.33],p1:[.09,0],p2:[-.08,0]},S(seg(t,DEDANS-.15,DEDANS+.1)));p=mel(p,{...P.debout,lean:.03,head:.02,m1:[.12,.46]},S(seg(t,14.1,14.6)));
   rb=E.perso(xb,SOL,T,BLEU,p,{dir:-1,clin:Math.sin(t*2.3+1)>.985?1:0})}
  const o=[ro.tete[0],ro.tete[1]-78],gg=g?[Math.min(g.tete[0],945),g.tete[1]-76]:0,CG={col:'#dfe3ee'};
  if(acc){E.bulle('Elle est prise !',o[0]-10,o[1],outBack(seg(t+.2,0,.2))*(1-S(seg(t,HK-.12,HK))),{sz:46})}
  else{if(g){E.bulle('Elle est libre ?',gg[0],gg[1],ap(t,2.05,4.3),{...CG,sz:44});E.bulle('Il viendra plus.',gg[0],gg[1],ap(t,4.95,6.7),{...CG,sz:44})}
   E.bulle('Non. Il arrive.',o[0]+10,o[1],ap(t,3.1,4.4));E.bulle('Il arrive.',o[0]+10,o[1],ap(t,6.0,7.4));E.bulle('…',o[0]+6,o[1],ap(t,9.0,LEVE-.3),{sz:56})}
  if(rb){E.bulle('Tu m’as attendu ?',Math.min(rb.tete[0],930),rb.tete[1]-76,ap(t,DEDANS+.1,14.3),{col:'#cfe3ff',sz:46});E.bulle('Je t’ai gardé ta place.',o[0],o[1]+(0),ap(t,14.35),{sz:48})}
 },.24);E.sol(SOL,-60,1140);X.restore();
 const fl=Math.max(0,1-Math.abs(t-HK)*9);if(fl>0){X.fillStyle=`rgba(255,240,214,${.75*fl})`;X.fillRect(0,0,1080,1920)}
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,HK,k=>{E.texte('Touche pas',540,210,124,BLANC,{k});E.texte('à cette chaise.',540,340,124,ROUGE,{k})});
 [[H20,H22-.05,'20 H','8 INVITÉS'],[H22,H24-.05,'22 H','2 INVITÉS'],[H24,LEVE+.2,'MINUIT','PLUS PERSONNE']].forEach(([a,c,h,s])=>b(a+.05,c,k=>{E.texte(h,540,225,150,'#ffcf7a',{k});E.texte(s,540,345,56,BLANC,{k,poids:700})}));
 b(FIN,99,k=>E.ligne([['Qui serait ',BLANC],['encore là ?','#ffb35c']],540,240,90,{k}));b(FIN+.95,99,k=>E.texte('Écris son prénom.',540,360,66,BLANC,{poids:700,k}));
 E.signature();E.grain(t)}}})();
