/* 15 · Je te rappelle : 4 fils entre une mère et son fils. À chaque « Je te rappelle », un fil casse. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap}=E;
const T=480,SOL=1330,XM=290,XF=815,HK=1.7,GRIS='#aab4d8';
const J=[[1.75,'LUNDI','Tu manges bien ?','Je te rappelle.'],[4.1,'JEUDI','T’as 2 minutes ?','Je te rappelle.'],[6.45,'DIMANCHE','J’ai fait ton gâteau.','Plus tard.']];
const CASSE=J.map(j=>j[0]+1.55),SEUL=8.8,APP=10.9,ALLO=13.0;
const lampe=(l)=>{const C=E.C,x=105;C.strokeStyle='#0a0c15';C.lineCap='round';C.lineWidth=16;C.beginPath();C.moveTo(x,SOL-4);C.lineTo(x,870);C.stroke();C.lineWidth=8;C.strokeStyle='#6d7592';C.stroke();C.fillStyle='#0a0c15';C.beginPath();C.ellipse(x,SOL-3,58,12,0,0,7);C.fill();if(l>0)E.lueur(x,860,360,'#ffca7d',.62*l);
 C.beginPath();C.moveTo(x-40,770);C.lineTo(x+40,770);C.lineTo(x+76,884);C.lineTo(x-76,884);C.closePath();C.fillStyle=E.mix('#39405e','#ffdf9c',l);C.strokeStyle='#0a0c15';C.lineWidth=8;C.lineJoin='round';C.stroke();C.fill()};
const table=(g,l)=>{const C=E.C,x=535,y=1192;C.strokeStyle='#0a0c15';C.lineCap='round';C.lineWidth=20;C.beginPath();C.moveTo(x,y);C.lineTo(x,SOL-6);C.stroke();C.lineWidth=11;C.strokeStyle='#7a5a49';C.stroke();C.fillStyle='#0a0c15';C.beginPath();C.roundRect(x-104,y-13,208,26,13);C.fill();C.fillStyle='#a87a5c';C.beginPath();C.roundRect(x-98,y-8,196,16,8);C.fill();
 if(g>0){C.save();C.translate(x,y-13);C.scale(g,g);C.lineWidth=7;C.strokeStyle='#0a0c15';C.fillStyle='#f0e6da';C.beginPath();C.ellipse(0,-3,82,8,0,0,7);C.stroke();C.fill();C.fillStyle='#8a4f33';C.beginPath();C.roundRect(-60,-62,120,57,9);C.stroke();C.fill();C.fillStyle='#ffd9e4';C.beginPath();C.roundRect(-60,-66,120,25,11);C.fill();for(const i of[-42,-12,22,44]){C.beginPath();C.roundRect(i-8,-52,16,24+8*rnd(i),8);C.fill()}
  C.fillStyle='#f6f3ec';C.fillRect(-4,-100,8,34);if(l>.3){E.lueur(0,-112,90,'#ffcf70',.8*l);C.fillStyle='#ffcf5a';C.beginPath();C.ellipse(0,-113,7,14*l,0,0,7);C.fill()}C.restore()}};
/* 4 brins ; brin cassé = deux bouts qui tombent */
const fils=(a,b,t,rev,vib)=>{const C=E.C,ord=[0,3,1];C.lineCap='round';for(let i=0;i<4;i++){const c=ord.indexOf(i),tc=c<0?99:CASSE[c],k=c<0?1:Math.max(t<tc?1:0,S(seg(rev,.1*c,.1*c+.55))),oy=(i-1.5)*20,sag=58+i*5+Math.sin(t*2+i)*5+(vib?Math.sin(t*60)*7*vib:0),mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2+sag+oy;
  const pt=u=>{const q=1-u;return[q*q*a[0]+2*q*u*mx+u*u*b[0],q*q*(a[1]+oy)+2*q*u*my+u*u*(b[1]+oy)]};
  const tr=(u0,u1,al,dy)=>{for(const[w,s]of[[13,'#0a0c15'],[7,E.mix('#ffcf7a','#ffffff',.2)]]){C.save();C.globalAlpha=al;C.lineWidth=w;C.strokeStyle=s;if(w<9){C.shadowColor='#ffb84d';C.shadowBlur=16}C.beginPath();for(let j=0;j<=16;j++){const u=lerp(u0,u1,j/16),p=pt(u);p[1]+=dy*(u0?1-u:u)*2;j?C.lineTo(...p):C.moveTo(...p)}C.stroke();C.restore()}};
  if(k>=1)tr(0,1,1,0);else if(k>0){tr(0,k*.5,1,0);tr(1-k*.5,1,1,0)}
  if(c>=0&&t>tc&&k<=0){const d=seg(t,tc,tc+.9),al=1-S(d);if(al>0){tr(0,.48-.12*d,al,260*d*d);tr(.52+.12*d,1,al,260*d*d);const p=pt(.5);E.lueur(p[0],p[1],110*(1-d),'#fff0c0',.9*(1-d))}}
  if(i===2&&k>=1)for(let j=0;j<3;j++){const p=pt((t*.5+j/3)%1);E.lueur(p[0],p[1],26,'#fff0b8',.8*(t>SEUL&&t<ALLO?.25:1))}}};
window.FILM={duree:17.6,bpm:80,couverture:.45,ambiance:{racine:53,style:'piano',creux:[SEUL,ALLO-.1]},
sons:[{t:0,type:'choc',g:.8},{t:0,type:'tic',g:.9},{t:.02,type:'cloche',g:.25},{t:.9,type:'eteint',g:.4},{t:HK,type:'souffle',g:.6},...J.flatMap((j,i)=>[{t:j[0]+.25,type:'pop',g:.5},{t:j[0]+1.05,type:'pop',g:.4},{t:CASSE[i],type:'pose',g:.7},{t:CASSE[i]+.02,type:'tic',g:.7}]),{t:SEUL+.1,type:'eteint',g:.4},{t:SEUL+.35,type:'choc',g:.45},...[APP+.35,APP+.55,APP+1.25,APP+1.45].map(t=>({t,type:'tic',g:.6})),{t:ALLO,type:'pop',g:.7},{t:ALLO+.05,type:'cloche',g:.6},{t:13.9,type:'pop',g:.5},{t:15,type:'choc',g:.5},{t:15.75,type:'pop',g:.4},{t:16.4,type:'pop',g:.4}],
dessine(t0){const X=E.X,acc=t0<HK,t=acc?lerp(8.03,9.5,t0/HK):t0,ch=S(seg(t,ALLO,ALLO+.9)),nb=CASSE.filter(c=>t>c).length,vie=t<ALLO?1-S(seg(t,SEUL,SEUL+.6))*.9-.0*nb:lerp(.1,1,ch);
 E.fond(E.mix('#121728',ch>0?'#4f3a4b':'#2d3560',vie),E.mix('#070910','#0e1122',vie));X.save();
 const z=acc?1.36-.10*S(t0/HK):1+.04*S(seg(t,SEUL,11)),px=acc?550:540;X.translate(px,1120);X.scale(z,z);X.translate(-px,-1120);
 E.projecteur(XM+20,-80,SOL+20,700,'#ffd9a0',.20);
 if(ch>0)E.lueur(540,SOL-230,720,'#ffb45c',.30*ch);
 for(let i=0;i<26;i++){const x=XM+(rnd(i)-.5)*620,y=(rnd(i*3.1)*1100+300-t*(10+18*rnd(i*7)))%1100+260;X.globalAlpha=(.1+.35*rnd(i*5))*(.2+vie*.8);X.fillStyle='#ffe6bd';X.beginPath();X.arc(x,y,1.5+2.6*rnd(i*9),0,7);X.fill()}X.globalAlpha=1;
 let hm,hf;
 E.panneau(-160,-60,1240,1980,SOL,()=>{
  lampe(vie*.95);table(t>J[2][0]+.2?ap(t,J[2][0]+.2):0,vie);
  // MÈRE (orange, chignon)
  const tel={...P.debout,head:-.03,m1:[.17,.66],m2:[-.05,.40]};let pm=tel;const las=S(seg(t,3,8.5));pm=mel(pm,{...tel,lean:.12,head:.12},las);
  if(t>SEUL)pm=mel(pm,{...P.abattu,head:.62,m1:[.20,.40],m2:[.15,.40]},S(seg(t,SEUL,SEUL+.6)));
  if(t>ALLO-.35)pm=mel(pm,{...tel,lean:-.04,head:-.14},S(seg(t,ALLO-.35,ALLO+.05)));
  if(t>14.2)pm=mel(pm,{...tel,lean:.05,head:-.10},S(seg(t,14.2,14.6)));
  const chignon=p=>(q,ep,hip,TT,dir)=>{const C=E.C,ha=p.lean+p.head*.6,c=q(ep[0]+Math.sin(ha)*.165-.10*Math.cos(ha),ep[1]+Math.cos(ha)*.165+.085+.10*Math.sin(ha));C.beginPath();C.arc(c[0],c[1],TT*.058+5,0,7);C.fillStyle='#0a0c15';C.fill();C.beginPath();C.arc(c[0],c[1],TT*.058,0,7);C.fillStyle='#ffc58d';C.fill()};
  const colm=E.mix(ORANGE,'#7a6256',.55*(1-vie));
  // FILS (bleu) : dos tourné, puis il se retourne
  const dir=t<APP-.05?1:-1;let pf;const u=(t*1.0)%1;const occ={...P.debout,lean:.10,head:.32,m1:[.20,.52],m2:[.05+.015*Math.sin(t*9),.42]};pf=occ;
  J.forEach(j=>{pf=mel(pf,{...occ,head:.05,m1:[.16,.66]},S(seg(t,j[0]+.85,j[0]+1.05))*(1-S(seg(t,j[0]+1.75,j[0]+1.95))))});
  if(t>9.6)pf=mel(pf,{...occ,head:.5},S(seg(t,9.6,9.9)));
  if(t>=APP-.05)pf=mel(occ,{...P.debout,lean:.06,head:.08,m1:[.16,.66]},S(seg(t,APP,APP+.3)));
  if(t>ALLO)pf=mel(pf,{...P.debout,lean:.03,head:-.08,m1:[.16,.66]},S(seg(t,ALLO+.1,ALLO+.4)));
  const xf=t>14.2?lerp(XF,775,S(seg(t,14.2,15))):XF;if(t>14.2&&t<15)pf=mel(pf,{...P.marche((t-14.2)*2,{amp:.12}),m1:[.16,.66]},.9);
  // fils d'or derrière les personnages
  const y=SOL-.655*T;fils([XM+30,y],[xf-(dir>0?40:20),y],t,t-ALLO,t>APP&&t<ALLO?1:0);
  const rm=E.perso(XM,SOL,T*.94,colm,pm,{dir:1,tel:1,humeur:t>4&&t<ALLO?'triste':'',clin:t>SEUL+.9&&t<ALLO-.3&&!acc?.8:Math.sin(t*2)>.985?1:0,dos:chignon(pm)});
  const rf=E.perso(xf,SOL,T,BLEU,pf,{dir,tel:1,clin:Math.sin(t*2.3+1)>.985?1:0});hm=rm.tete;hf=rf.tete;
  const m=[hm[0]+0,hm[1]-82],f=[hf[0],hf[1]-78];
  J.forEach((j,i)=>{if(!acc)E.bulle(j[2],m[0],m[1],ap(t,j[0]+.25,j[0]+2.25));E.bulle(j[3],f[0]-(acc?58:0),f[1],ap(t,j[0]+1.05,j[0]+2.25),{col:'#cfe3ff'})});
  // notification
  const kn=acc?0:ap(t,9.5,APP+.1);if(kn>0&&t>9.3){const C=E.C;C.save();C.translate(Math.min(f[0]-25,acc?735:790),f[1]-75);C.scale(kn,kn);C.fillStyle='#f6f3ec';C.beginPath();C.roundRect(-215,-68,430,136,34);C.fill();C.fillStyle='#ff4d4d';C.beginPath();C.roundRect(-190,-42,84,84,24);C.fill();C.fillStyle='#fff';C.font='900 54px Inter';C.textAlign='center';C.textBaseline='middle';C.fillText('3',-148,3);C.textAlign='left';C.fillStyle='#12141f';C.font='900 44px Inter';C.fillText('Maman',-84,-20);C.fillStyle='#6a7088';C.font='700 32px Inter';C.fillText('appels manqués',-84,25);C.restore()}
  if(t>APP+.3&&t<ALLO)E.bulle('Ça sonne'+'.'.repeat(1+Math.floor((t-APP)*3)%3),f[0],f[1],ap(t,APP+.3,ALLO-.1),{col:'#cfe3ff'});
  E.bulle('Allô ?',m[0],m[1],ap(t,ALLO,14.9),{sz:64});E.bulle('J’arrive, Maman.',f[0],f[1],ap(t,13.9),{col:'#cfe3ff',sz:50});
 },.24);E.sol(SOL,-60,1140);X.restore();
 const fl=Math.max(0,1-Math.abs(t0-HK)*9);if(fl>0){X.fillStyle=`rgba(255,240,214,${.75*fl})`;X.fillRect(0,0,1080,1920)}
 const b=(a,c,f)=>E.bloc(t0,a,c,f);
 b(0,HK,k=>{E.texte('Sa mère',540,215,120,BLANC,{k});E.texte('n’appelle plus.',540,345,120,'#ff5f57',{k})});
 J.forEach((j,i)=>b(j[0],i<2?J[i+1][0]-.02:SEUL,k=>{E.texte((4-nb)+(4-nb>1?' LIENS.':' LIEN.'),540,225,130*(1+.12*Math.max(0,Math.sin(Math.PI*seg(t0,CASSE[i],CASSE[i]+.3)))),'#ffcf7a',{k});E.texte(j[1],540,340,58,BLANC,{k,poids:700})}));
 b(SEUL+.15,APP,k=>E.texte('Depuis, plus rien.',540,235,100,BLANC,{k}));
 b(APP+.1,ALLO-.05,k=>E.ligne([['Il ne reste ',BLANC],['qu’un lien.','#ffcf7a']],540,235,92,{k}));
 b(15,99,k=>E.texte('Rappelle-la.',540,225,150,BLANC,{k}));b(15.75,99,k=>E.texte('Tant qu’elle décroche.',540,360,84,'#ffb35c',{k}));b(16.4,99,k=>E.texte('Qui tu rappelles ce soir ?',540,470,56,BLANC,{poids:700,k}));
 E.signature();E.grain(t0)}}})();
