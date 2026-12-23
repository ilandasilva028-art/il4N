/* 04 · La batterie : il recharge tout le monde, plus personne quand il est à plat… sauf un. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,P,suite,mel}=E;
const T=405, SOL=1310, XO=385;
const AMIS=[['#9d8bff',.0,8],['#4fd19a',2.35,12],['#ff7fae',4.7,5]];   // couleur, départ, batterie
const NIV=[100,68,37,2];
const niveau=t=>{let n=100;AMIS.forEach((a,i)=>{n=lerp(n,NIV[i+1],S(seg(t,a[1]+.85,a[1]+1.6)))});if(t>7.2)n=lerp(2,1,seg(t,7.2,8));if(t>11)n=lerp(1,76,S(seg(t,11,13.2)));return Math.round(n)};
const jauge=(x,y,n,o={})=>{const C=E.C,col=n<=20?'#ff4d4d':n<=50?'#ffc23d':'#54d98c';C.save();C.translate(x,y);C.scale(o.k??1,o.k??1);C.globalAlpha*=o.a??1;if(n<=5)C.globalAlpha*=.55+.45*Math.sin((o.t||0)*9);
 C.shadowColor=col;C.shadowBlur=o.charge?34:12;C.lineWidth=6;C.strokeStyle=BLANC;C.fillStyle='#0b0e1a';C.beginPath();C.roundRect(-66,-32,132,64,16);C.fill();C.stroke();C.shadowBlur=0;C.fillStyle=BLANC;C.beginPath();C.roundRect(70,-13,10,26,5);C.fill();C.fillStyle=col;C.beginPath();C.roundRect(-57,-23,Math.max(10,114*n/100),46,9);C.fill();
 C.restore();E.texte(n+' %',x,y-62*(o.k??1),38*(o.k??1),n<=20?'#ff7a74':BLANC,{a:o.a??1})};
const cable=(a,b,col,k,t,sens)=>{if(k<=0)return;const C=E.C;const bx=lerp(a[0],b[0],k),by=lerp(a[1],b[1],k),mx=(a[0]+bx)/2,my=Math.max(a[1],by)+95*k;C.save();C.lineCap='round';for(const[w,s]of[[17,'#0a0c15'],[9,E.mix(col,'#ffffff',.25)]]){C.lineWidth=w;C.strokeStyle=s;C.beginPath();C.moveTo(...a);C.quadraticCurveTo(mx,my,bx,by);C.stroke()}
 if(k>=1)for(let i=0;i<4;i++){let p=(t*1.5+i/4)%1;if(sens<0)p=1-p;const q=1-p,X=q*q*a[0]+2*q*p*mx+p*p*bx,Y=q*q*a[1]+2*q*p*my+p*p*by;E.lueur(X,Y,30,'#fff0b8',.9);C.fillStyle='#fffbe6';C.beginPath();C.arc(X,Y,6,0,7);C.fill()}C.restore()};
window.FILM={duree:17,bpm:88,couverture:1.35,ambiance:{racine:55,style:'piano',creux:[7,10.8]},
sons:[...AMIS.flatMap((a,i)=>[{t:a[1]+.8,type:'pop',g:.6},{t:a[1]+1.6,type:'cloche',g:.22}]),{t:7.05,type:'eteint',g:.5},{t:7.5,type:'choc',g:.7},...[0,1,2,3,4,5].map(i=>({t:8.1+i*.42,type:'tic',g:.35})),{t:10.95,type:'pop',g:.7},{t:11.1,type:'cloche',g:.55},{t:13.9,type:'choc',g:.7},{t:14.3,type:'pop',g:.5}],
dessine(t){const X=E.X;const nuit=S(seg(t,6.9,7.9))*(1-S(seg(t,11,12.6)));E.fond(E.mix(E.mix('#232b4d','#10131f',nuit),'#3a2f4a',S(seg(t,11.2,13))),E.NUIT);
 X.save();const z=1+.02*t/17+.06*S(seg(t,7,10));X.translate(XO+60,1100);X.scale(z,z);X.translate(-XO-60,-1100);
 E.projecteur(XO+60,-60,SOL+20,760,'#ffd9a0',.2);X.fillStyle=`rgba(9,11,20,${.0+.45*nuit})`;X.fillRect(-100,-100,1300,2100);
 E.panneau(-60,-40,1140,1960,SOL,()=>{const C=E.C,n=niveau(t);
  if(t>10.9)E.lueur(XO+40,SOL-200,520,'#ffb45c',.42*S(seg(t,11,12.8)));
  // passants indifférents
  if(t>7.7&&t<10.8){[['#5b648a',8.0,1],['#4d5678',8.95,1]].forEach(([c,d,s])=>{const k=(t-d)*430;const x=s>0?-140+k*1.15:1220-k*1.15;if(t>d&&x>-200&&x<1280){C.save();C.globalAlpha=.75;E.perso(x,SOL-26,T*.88,c,{...P.marche(t*1.7,{amp:.17}),m1:[.2,.56],head:.4},{dir:s,tel:1});C.restore()}})}
  // ORANGE
  const gris=1-n/100, col=E.mix(ORANGE,'#7b6a5e',.62*S(clamp((gris-.3)/.7)));
  const fat=S(seg(t,2,6.6));const base={...P.debout,lean:.02+.17*fat,head:.02+.3*fat,hy:.44-.012*fat};
  const donne=AMIS.find(a=>t>a[1]+.55&&t<a[1]+1.8);let p=base,yO=SOL;
  if(donne)p=mel(base,{...P.tend,m1:[.31,.52],lean:base.lean+.05,head:base.head*.7},S(seg(t,donne[1]+.55,donne[1]+.8))*(1-S(seg(t,donne[1]+1.6,donne[1]+1.8))));
  const sol0={...P.assisBas(.02),hx:0,hy:.075,lean:.5,head:.75,m1:[.30,.26],m2:[.27,.22],p1:[.30,0],p2:[.23,0]};
  if(t>7)p=mel(p,sol0,S(seg(t,7.05,7.6)));
  if(t>11.5)p=mel(sol0,{...sol0,lean:.12,head:-.12,m1:[.24,.18],m2:[-.12,.05]},S(seg(t,11.6,12.6)));
  // BLEU arrive par la droite, s'assoit
  let mainB=null;const xb=lerp(1230,760,out(seg(t,9.7,10.75)));
  if(t>9.7){let pb=t<10.55?P.marche(t*2.1,{amp:.16}):P.debout;if(t>10.4)pb=mel(pb,{...sol0,lean:.12,head:.1,m1:[.33,.24],m2:[-.1,.05]},S(seg(t,10.45,10.85)));const r=E.perso(xb,SOL,T,BLEU,pb,{dir:-1,clin:Math.sin(t*2.3)>.98?1:0});mainB=r.main;const nb=Math.round(lerp(82,55,S(seg(t,11,13.2))));jauge(xb-(t>10.8?20:10*0),r.tete[1]-105,nb,{k:.86*outBack(seg(t,10.3,10.6)),charge:t>11})}
  const r=E.perso(XO,yO,T,col,p,{humeur:t>4.5&&t<11.6?'triste':'',clin:t>8.2&&t<10.9?1:Math.sin(t*2)>.98?1:0});
  jauge(r.tete[0]+(t>7?0:0),r.tete[1]-112,n,{t,charge:t>11,k:t<.3?1:1+.12*Math.max(0,...AMIS.map(a=>Math.sin(Math.PI*seg(t,a[1]+.85,a[1]+1.6))))});
  if(mainB&&t>10.8)cable(mainB,r.ep,BLEU,S(seg(t,10.8,11)),t,1);
  // les amis
  AMIS.forEach(([c,d,b],i)=>{const u=t-d+(i===0?.42:0);if(u<0||u>2.75)return;const vient=out(seg(u,0,.6)),part=S(seg(u,1.85,2.7));let x=lerp(1190,785,vient);x=lerp(x,1230,part);const nv=Math.round(lerp(b,96,S(seg(t,d+.85,d+1.6)))),ok=nv>60;
   let q=u<.55?{...P.marche(u*2,{amp:.13,penche:.2}),head:.5}:u<1.85?mel(P.abattu,P.victoire,S(seg(t,d+1.4,d+1.65))):P.marche(u*2.3,{amp:.18,penche:.05});
   const f=E.perso(x,SOL,T*.94,E.mix(c,'#6b7088',ok?0:.5),q,{dir:part>0?1:-1,humeur:ok?'':'triste'});jauge(x,f.tete[1]-(q.m1[1]>.8?150:100),nv,{t,k:.86,charge:nv>b&&nv<96});
   const k=S(seg(t,d+.68,d+.85))*(1-S(seg(t,d+1.62,d+1.75)));if(k>0)cable(r.main,f.ep,ORANGE,k,t,1)});
 },.2);E.sol(SOL,20,1060);X.restore();
 E.ligne([['IL RECHARGE ',BLANC],['TOUT LE MONDE.',ORANGE]],540,205,61);
 E.texte('Regarde sa batterie.',540,288,54,BLANC,{poids:700,a:.92});
 const k=seg(t,13.9,14.2);if(k>0){X.fillStyle=`rgba(7,9,18,${.62*S(k)})`;X.fillRect(0,0,1080,1920);E.ligne([['Et toi,',BLANC]],540,560,108,{k:outBack(k)});if(t>14.3)E.ligne([['qui te ',BLANC],['recharge ?',ORANGE]],540,680,108,{k:outBack(seg(t,14.3,14.6))});if(t>15)E.texte('Écris son prénom.',540,820,62,BLANC,{poids:700,k:outBack(seg(t,15,15.3))})}
 E.signature();E.grain(t)}}})();
