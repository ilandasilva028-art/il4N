/* 04 · La batterie (V2) : il dit toujours oui, il finit à 2 %. Personne ne demande… sauf un : « Et toi, ça va ? » */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,rnd,P,mel}=E;
const T=480,SOL=1330,XO=325,XA=775,HK=1.65;
const AMIS=[['#a08fff',1.65,8,'T’as 2 minutes ?','Bien sûr !'],['#4fd19a',3.95,12,'J’ai besoin de toi.','Bien sûr.'],['#ff7fae',6.25,5,'Encore un service…','… oui.']];
const NIV=[100,68,37,2],SEUL=8.55,BL=11.0,ASK=11.75,CH=12.9;
/* accroche = le départ du 3e ami, puis on repart à 100 % */
const niveau=t=>{let n=100;AMIS.forEach((a,i)=>{n=lerp(n,NIV[i+1],S(seg(t,a[1]+.98,a[1]+1.56)))});if(t>9)n=lerp(2,1,seg(t,9.9,10.1));if(t>CH)n=lerp(1,64,S(seg(t,CH,15.2)));return Math.round(n)};
const jauge=(x,y,n,o={})=>{const C=E.C,k=o.k??1,col=n<=20?'#ff4d4d':n<=50?'#ffc23d':'#54d98c';C.save();C.translate(x,y);C.scale(k,k);if(n<=5)C.globalAlpha*=.6+.4*Math.sin((o.t||0)*9);
 C.shadowColor=col;C.shadowBlur=o.charge?38:14;C.lineWidth=7;C.strokeStyle=BLANC;C.fillStyle='#0b0e1a';C.beginPath();C.roundRect(-78,-37,156,74,18);C.fill();C.stroke();C.shadowBlur=0;C.fillStyle=BLANC;C.beginPath();C.roundRect(83,-15,11,30,5);C.fill();
 const w=Math.max(10,136*n/100),g=C.createLinearGradient(0,-28,0,28);g.addColorStop(0,E.mix(col,'#ffffff',.35));g.addColorStop(.5,col);g.addColorStop(1,E.mix(col,'#101424',.25));C.fillStyle=g;C.beginPath();C.roundRect(-68,-27,w,54,10);C.fill();C.restore();E.texte(n+' %',x,y-72*k,50*k,n<=20?'#ff7a74':BLANC)};
const cable=(a,b,col,k,t)=>{if(k<=0)return;const C=E.C,bx=lerp(a[0],b[0],k),by=lerp(a[1],b[1],k),mx=(a[0]+bx)/2,my=Math.max(a[1],by)+110*k;C.save();C.lineCap='round';for(const[w,s]of[[21,'#0a0c15'],[12,E.mix(col,'#ffffff',.25)]]){C.lineWidth=w;C.strokeStyle=s;C.beginPath();C.moveTo(...a);C.quadraticCurveTo(mx,my,bx,by);C.stroke()}
 C.save();C.translate(bx,by);C.fillStyle='#0a0c15';C.beginPath();C.arc(0,0,19,0,7);C.fill();C.fillStyle=BLANC;C.beginPath();C.arc(0,0,13,0,7);C.fill();C.restore();
 if(k>=1)for(let i=0;i<5;i++){const p=(t*1.5+i/5)%1,q=1-p,u=q*q*a[0]+2*q*p*mx+p*p*bx,v=q*q*a[1]+2*q*p*my+p*p*by;E.lueur(u,v,38,'#fff0b8',.9);C.fillStyle='#fffbe6';C.beginPath();C.arc(u,v,7.5,0,7);C.fill()}C.restore()};
/* bulle : x = pointe, y = bas ; a gauche/droite selon la place */
const bulle=(s,x,y,k,o={})=>{if(k<=0)return;const C=E.C,sz=o.sz||48;C.save();C.translate(x,y);C.scale(k,k);C.globalAlpha*=o.a??1;C.font=`700 ${sz}px Inter`;C.letterSpacing='-1px';const w=C.measureText(s).width+sz*1.3,h=sz*1.85,g=clamp(-w/2,45-x,965-x-w);C.shadowColor='rgba(0,0,0,.45)';C.shadowBlur=22;C.fillStyle=o.col||BLANC;C.beginPath();C.roundRect(g,-h-20,w,h,h*.36);C.fill();C.shadowBlur=0;C.beginPath();C.moveTo(-17,-24);C.lineTo(0,4);C.lineTo(17,-24);C.fill();C.fillStyle='#12141f';C.textBaseline='middle';C.textAlign='center';C.fillText(s,g+w/2,-h/2-18);C.restore()};
const ap=(t,a,b)=>outBack(seg(t,a,a+.22))*(1-S(seg(t,b-.14,b)));
const lampe=(l,t)=>{const C=E.C,x=118;C.strokeStyle='#0a0c15';C.lineCap='round';C.lineWidth=16;C.beginPath();C.moveTo(x,SOL-4);C.lineTo(x,870);C.stroke();C.lineWidth=8;C.strokeStyle='#6d7592';C.stroke();C.fillStyle='#0a0c15';C.beginPath();C.ellipse(x,SOL-3,58,12,0,0,7);C.fill();if(l>0){E.lueur(x,860,330,'#ffca7d',.62*l);}
 C.beginPath();C.moveTo(x-40,770);C.lineTo(x+40,770);C.lineTo(x+76,884);C.lineTo(x-76,884);C.closePath();C.fillStyle=E.mix('#39405e','#ffdf9c',l);C.strokeStyle='#0a0c15';C.lineWidth=8;C.lineJoin='round';C.stroke();C.fill()};
const evt=[...AMIS.flatMap((a,i)=>[{t:a[1]+.2,type:'pop',g:.55},{t:a[1]+.72,type:'pop',g:.35},{t:a[1]+1.0,type:'pose',g:.5},{t:a[1]+1.6,type:'cloche',g:.2}])];
window.FILM={duree:17.4,bpm:88,couverture:.9,ambiance:{racine:55,style:'piano',creux:[SEUL,12.7]},
sons:[{t:0,type:'choc',g:.7},{t:.1,type:'pop',g:.4},{t:HK,type:'souffle',g:.6},{t:HK,type:'cloche',g:.35},...evt,{t:SEUL,type:'eteint',g:.45},{t:8.95,type:'choc',g:.6},{t:9.3,type:'pop',g:.45},...[10.0,10.12,10.24].map(t=>({t,type:'tic',g:.6})),{t:10.75,type:'eteint',g:.3},...[11.05,11.25,11.45].map(t=>({t,type:'pas',g:.6})),{t:ASK,type:'pop',g:.8},{t:CH,type:'pose',g:.5},{t:CH+.1,type:'cloche',g:.55},{t:15.0,type:'choc',g:.5},{t:15.4,type:'pop',g:.4},{t:16,type:'pop',g:.4}],
dessine(t0){const X=E.X,acc=t0<HK,t=acc?lerp(7.84,8.6,t0/HK):t0,n=niveau(t),chaud=S(seg(t,CH,14.6)),vie=t<CH?Math.pow(clamp((n-2)/98),.65):lerp(0,1,chaud);
 const l=n<=2&&t<CH?(t<9.9?.10+.10*(Math.sin(t*31)>.2):.0):.25+.75*vie;
 E.fond(E.mix('#0f1424',chaud>0?'#4a3850':'#2b3560',vie),E.mix('#06080f','#0d1020',vie));
 X.save();const z=acc?1.16+.05*t0/HK:1+.05*S(seg(t,8.6,10.6))+.03*seg(t,2,8),px=acc?XO+70:t>8.5?XO+130:540;X.translate(px,1120);X.scale(z,z);X.translate(-px,-1120);
 E.projecteur(XO+90,-80,SOL+20,820,'#ffd9a0',.24);X.fillStyle=`rgba(6,8,15,${.62*(1-vie)})`;X.fillRect(-200,-200,1500,2400);
 for(let i=0;i<34;i++){const x=XO+90+(rnd(i)-.5)*560,y=(rnd(i*3.1)*1100+300-t*(10+18*rnd(i*7)))%1100+260;X.globalAlpha=(.10+.35*rnd(i*5))*(.15+vie)*(.6+.4*Math.sin(t*2+i));X.fillStyle='#ffe6bd';X.beginPath();X.arc(x,y,1.5+2.6*rnd(i*9),0,7);X.fill()}X.globalAlpha=1;
 E.panneau(-160,-60,1240,1980,SOL,()=>{const C=E.C;
  lampe(l,t);if(chaud>0)E.lueur(XO+210,SOL-190,620,'#ffb45c',.42*chaud);
  const fat=S(seg(t,3,8)),col=E.mix(ORANGE,'#6f5d54',.7*(1-vie)*S(seg(1-vie,.25,1)));
  const base={...P.debout,lean:.02+.20*fat,head:.02+.34*fat,hy:.44-.014*fat};let p=base;
  const a=AMIS.find(a=>t>a[1]+.7&&t<a[1]+1.95);
  if(a)p=mel(base,{...P.tend,m1:[.30,.53],lean:base.lean+.05,head:base.head*.6},S(seg(t,a[1]+.72,a[1]+.95))*(1-S(seg(t,a[1]+1.68,a[1]+1.9))));
  const assis={...P.assisBas(.02),hx:0,hy:.075,lean:.34,head:.72,m1:[.25,.30],m2:[.22,.26],p1:[.30,0],p2:[.23,0]},tel=t>9.0&&t<10.8;
  if(t>SEUL)p=mel(p,assis,S(seg(t,SEUL,SEUL+.5)));
  if(t>10.75)p=mel(p,{...assis,lean:.5,head:.85,m1:[.29,.22],m2:[.27,.19]},S(seg(t,10.75,11.1)));
  if(t>ASK+.35)p=mel(p,{...assis,lean:.08,head:-.10,m1:[.24,.20],m2:[-.12,.05]},S(seg(t,ASK+.35,ASK+.85)));
  // BLEU
  let bm=null;if(t>BL){const x=lerp(1260,735,out(seg(t,BL,BL+.75)));let q=t<BL+.6?P.marche(t*2.1,{amp:.16}):P.debout;const pose={...assis,lean:.12,head:.10,m1:[.22,.22],m2:[-.1,.05]};q=mel(q,pose,S(seg(t,BL+.5,BL+.85)));q=mel(q,{...pose,m1:[.33,.27]},S(seg(t,CH-.4,CH-.1)));
   const r=E.perso(x,SOL,T,BLEU,q,{dir:-1,clin:Math.sin(t*2.3)>.98?1:0});bm={m:r.main,t:r.tete};jauge(r.tete[0]+30,r.tete[1]-128,Math.round(lerp(34,58,S(seg(t,CH,15.2)))),{t,k:.9*outBack(seg(t,BL+.75,BL+1)),charge:t>CH})}
  const r=E.perso(XO,SOL,T,col,p,{humeur:t>5.5&&t<ASK+.5?'triste':'',clin:t>10.8&&t<ASK+.35?1:Math.sin(t*2)>.985?1:0,tel});
  if(bm&&t>CH-.15)cable(bm.m,r.ep,BLEU,S(seg(t,CH-.15,CH)),t);
  // AMIS
  AMIS.forEach(([c,d,b,ask,rep],i)=>{const u=t-d+(i===0?.3:0);if(u<0||t-d>2.45)return;const v=t-d,vient=out(seg(u,0,.42)),part=S(seg(v,1.75,2.4));let x=lerp(1260,XA,vient);x=lerp(x,1300,part);const nv=Math.round(lerp(b,97,S(seg(t,d+1.0,d+1.65)))),ok=nv>60;
   const q=u<.36?{...P.marche(u*2.4,{amp:.14,penche:.18}),head:.45}:v<1.75?mel({...P.abattu,head:.38},{...P.debout,head:-.08,m1:[.2,.6]},S(seg(v,1.4,1.65))):P.marche(v*2.4,{amp:.18,penche:.04});
   const f=E.perso(x,SOL,T*.95,E.mix(c,'#5f6682',ok?0:.5),q,{dir:part>0?1:-1,humeur:ok?'':'triste'});jauge(x+(part>0?0:10),f.tete[1]-128,nv,{t,k:.9,charge:nv>b&&nv<97});
   const k=S(seg(v,.86,1.0))*(1-S(seg(v,1.66,1.76)));cable(r.main,f.ep,ORANGE,k,t);
   if(!acc){bulle(ask,x-20,f.tete[1]-250,ap(v,.12,.98));bulle(rep,r.tete[0]+10,r.tete[1]-250,ap(v,.68,1.72),{a:i===2?.85:1,sz:i===2?42:48})}else bulle('Merci, à plus !',x-20,f.tete[1]-250,outBack(seg(t0,.05,.25))*(1-S(seg(t0,.9,1.05))))});
  jauge(r.tete[0],r.tete[1]-132,n,{t,charge:t>CH&&n<64,k:1+.13*Math.max(0,...AMIS.map(a=>Math.sin(Math.PI*seg(t,a[1]+1.0,a[1]+1.65))))});
  // le message que personne n'ouvre vraiment
  if(t>9.2&&t<11.4){const k=ap(t,9.2,11.0),yb=735;C.save();C.translate(690,yb);C.scale(k,k);C.fillStyle='#3d8bff';C.beginPath();C.roundRect(-260,-62,520,124,[44,44,44,14]);C.fill();C.restore();if(k>.05){E.texte('Quelqu’un est là ?',690,yb,50,'#ffffff',{poids:700,k});AMIS.forEach((a,i)=>{const q=outBack(seg(t,10+i*.12,10.2+i*.12))*k;if(q>0){C.fillStyle='#0a0c15';C.beginPath();C.arc(792+i*46,yb+104,22*q,0,7);C.fill();C.fillStyle=a[0];C.beginPath();C.arc(792+i*46,yb+104,18*q,0,7);C.fill();C.fillStyle='#11131f';for(const e of[2,9]){C.beginPath();C.ellipse(792+i*46+e-2,yb+103,2.3*q,4.4*q,0,0,7);C.fill()}}});E.texte('Vu',728,yb+104,42,'#aab4d8',{poids:700,a:seg(t,10.3,10.5)*Math.min(1,k)})}}
  if(bm&&t>ASK)bulle('Et toi, ça va ?',bm.t[0]-10,bm.t[1]-250,outBack(seg(t,ASK,ASK+.28)),{sz:58});
 },.24);E.sol(SOL,-60,1140);X.restore();
 const fl=Math.max(0,1-Math.abs(t0-HK)*9);if(fl>0){X.fillStyle=`rgba(255,240,214,${.75*fl})`;X.fillRect(0,0,1080,1920)}
 const bloc=(a,b,f)=>{if(t0>=a&&t0<b){X.save();X.globalAlpha=a?1-S(seg(t0,b-.13,b)):1;f(a?outBack(seg(t0,a,a+.25)):1);X.restore()}};
 bloc(0,HK,k=>{E.ligne([['IL LUI RESTE ',BLANC],['2 %.','#ff5f57']],540,235,108,{k});E.ligne([['Il vient d’en donner 35.',BLANC]],540,345,66,{k:outBack(seg(t0,.3,.55))})});
 bloc(HK,3.85,k=>{E.ligne([['CE MATIN : ',BLANC],['100 %.','#54d98c']],540,235,104,{k})});
 bloc(3.9,SEUL,k=>{E.ligne([['Il dit toujours ',BLANC],['oui.',ORANGE]],540,235,100,{k})});
 bloc(SEUL+.1,ASK-.1,k=>E.ligne([['Il est à plat. ',BLANC]],540,235,100,{k}));
 bloc(9.95,ASK-.1,k=>E.ligne([['Personne ne répond.','#ff7a74']],540,345,72,{k}));
 bloc(15.0,99,k=>E.ligne([['Demande-lui',BLANC]],540,235,124,{k}));bloc(15.4,99,k=>E.ligne([['si ça va.','#ffb35c']],540,365,124,{k}));bloc(16,99,k=>E.texte('Écris son prénom.',540,478,58,BLANC,{poids:700,k}));
 E.signature();E.grain(t0)}}})();
