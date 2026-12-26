/* 21 · La porte : le premier de la famille. ORANGE pousse une porte que personne chez lui n'a ouverte. Au moment de lâcher, il découvre les traces de son père. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap,mix}=E;
const T=470,SOL=1330,DX=610,DW=350,DY=590,XO=425,XB=165,ROUGE='#ff5f57',OR='#ffcf4a';
const REC=3.0,J1=5.95,J100=8.25,J1000=10.8,TOMBE=12.0,TRACE=13.9,DEBOUT=17.2,AIDE=17.7,CHARGE=18.75,OUVRE=19.15,FIN=20.6,LACHE=23.05;
const COUPS=[0,6.35,7.25,8.7,9.6,10.95,11.55,CHARGE];
const choc=t=>COUPS.reduce((m,c)=>t>=c?Math.max(m,Math.exp(-(t-c)*9)*(c===0||c===CHARGE?1:.55)):m,0);
const trait=(pts,w,c)=>{const C=E.C;for(const[l,s]of[[w+10,'#0a0c15'],[w,c]]){C.beginPath();pts.forEach((p,i)=>i?C.lineTo(...p):C.moveTo(...p));C.lineWidth=l;C.strokeStyle=s;C.lineCap=C.lineJoin='round';C.stroke()}};
const main=(x,y,s,rot,col,a,m=1)=>{if(a<=0)return;const C=E.C;C.save();C.translate(x,y);C.rotate(rot);C.scale(s*m,s);C.globalAlpha*=a;C.fillStyle=col;C.beginPath();C.ellipse(0,8,17,19,0,0,7);C.fill();C.strokeStyle=col;C.lineCap='round';C.lineWidth=8.5;for(const[q,l]of[[-.42,31],[-.14,37],[.12,36],[.38,29]]){C.beginPath();C.moveTo(Math.sin(q)*15,8-Math.cos(q)*15);C.lineTo(Math.sin(q)*(l+4),8-Math.cos(q)*(l+4));C.stroke()}C.beginPath();C.moveTo(13,12);C.lineTo(29,-1);C.stroke();C.restore()};
/* mur, cadre, et ce qu'il y a derrière */
const mur=(t,lum)=>{const X=E.X;for(let r=0;r<17;r++)for(let i=0;i<10;i++){const x=-260+i*170+(r%2)*85,y=250+r*64;X.fillStyle=E.hexa('#8fa0dc',.022+.045*rnd(i*7+r*13));X.beginPath();X.roundRect(x+3,y+3,164,58,5);X.fill()}
 for(const x of[95,1035]){E.lueur(x,640,250,'#ffc27a',.16)}};
const derriere=(t,k)=>{const C=E.C;C.save();C.beginPath();C.rect(DX,DY,DW,SOL-DY);C.clip();const g=C.createLinearGradient(0,DY,0,SOL);g.addColorStop(0,'#ff9f5a');g.addColorStop(.45,'#ffd98a');g.addColorStop(1,'#fff3cf');C.fillStyle=g;C.fillRect(DX,DY,DW,SOL-DY);
 E.lueur(DX+DW/2,DY+250,300,'#ffffff',.75);C.fillStyle='#fffbe9';C.beginPath();C.arc(DX+DW/2,DY+250,62,0,7);C.fill();
 for(let i=6;i>=0;i--){const w=DW*(1-.11*i),y=SOL-i*44;C.fillStyle=mix('#e8a35c','#fff0c8',i/7);C.fillRect(DX+DW/2-w/2,y-44,w,46);C.fillStyle='rgba(255,255,255,.55)';C.fillRect(DX+DW/2-w/2,y-44,w,7)}C.restore()};
/* porte blindée : la lumière passe un peu plus à chaque étape */
const porte=(t,ov,fente)=>{const C=E.C,h=SOL-DY,ch=choc(t),dx=ch*7*Math.sin(t*95);
 C.fillStyle='#0a0c15';C.beginPath();C.roundRect(DX-42,DY-44,DW+84,h+50,[20,20,0,0]);C.fill();C.fillStyle='#4a5274';C.beginPath();C.roundRect(DX-36,DY-38,DW+72,h+40,[16,16,0,0]);C.fill();C.fillStyle='#0a0c15';C.fillRect(DX-8,DY-10,DW+16,h+12);
 if(ov>0)derriere(t,ov);
 if(fente>0){E.lueur(DX+4,DY+h/2,210,'#ffd27a',.6*fente,1.9);C.fillStyle=mix('#7a5a30','#fff0bf',fente);C.fillRect(DX-8,DY-6,2+8*fente,h+4);C.fillRect(DX-8,DY-9,DW+12,1+4*fente)}
 const w=DW*(1-.80*ov);C.save();C.translate(DX+DW+dx,DY);C.transform(w/DW,-.10*ov,0,1+0*ov,0,0);C.translate(-DW,0);
 const g=C.createLinearGradient(0,0,DW,h);g.addColorStop(0,'#5d6890');g.addColorStop(.5,'#3c4569');g.addColorStop(1,'#2a3150');C.fillStyle='#0a0c15';C.fillRect(-4,-4,DW+8,h+8);C.fillStyle=g;C.fillRect(2,2,DW-4,h-4);
 C.strokeStyle='rgba(10,12,21,.55)';C.lineWidth=5;C.strokeRect(24,24,DW-48,h-48);C.strokeStyle='rgba(255,255,255,.10)';C.lineWidth=3;C.strokeRect(28,29,DW-56,h-58);
 for(let i=0;i<9;i++)for(const x of[13,DW-13]){const y=30+i*(h-60)/8;C.fillStyle='#0a0c15';C.beginPath();C.arc(x,y+1,8,0,7);C.fill();C.fillStyle='#8b97c4';C.beginPath();C.arc(x-1,y-1,5.5,0,7);C.fill()}
 // plaque dorée
 C.fillStyle='#0a0c15';C.beginPath();C.roundRect(36,62,DW-72,142,12);C.fill();const p=C.createLinearGradient(40,66,DW-40,200);p.addColorStop(0,'#ffe39a');p.addColorStop(.5,'#d9a84a');p.addColorStop(1,'#f6cf78');C.fillStyle=p;C.beginPath();C.roundRect(41,67,DW-82,132,9);C.fill();
 C.fillStyle='#2a1a08';C.textAlign='center';C.textBaseline='middle';C.letterSpacing='-1px';C.font='900 34px Inter';C.fillText('1er millionnaire',DW/2,112);C.font='900 34px Inter';C.fillText('de la famille',DW/2,155);
 // ses propres traces, de plus en plus nombreuses
 const np=t<J1?1:t<J100?2:t<J1000?6:11;for(let i=0;i<np;i++)main(32+70*rnd(i*3.7),h-425+150*rnd(i*8.1),.78,(rnd(i*5)-.5)*.8,ORANGE,.30,i%2?1:-1);
 // les traces du père, sous la poussière
 const a=S(seg(t,TRACE,TRACE+.5)),br=a*(1+.25*Math.sin(t*3));if(a>0){E.lueur(188,h-215,170,'#bcd4ff',.38*br*(1-ov));main(144,h-222,1.2,-.16,'#dfe8ff',.95*a,-1);main(238,h-218,1.2,.16,'#dfe8ff',.95*a);C.save();C.globalAlpha*=a;C.translate(190,h-138);C.rotate(-.04);C.fillStyle='#dfe8ff';C.font='700 50px Inter';C.fillText('PAPA',0,0);C.restore()}
 E.lueur(188,h-205,165,'#aab2d2',.26*(1-a),.8);
 // poignée
 C.restore()};
const poussiere=(t)=>{const C=E.C;for(const c of COUPS){const u=(t-c)/.9;if(u<0||u>1)continue;for(let i=0;i<14;i++){const an=rnd(i+c)*6.28,d=(40+130*rnd(i*3+c))*out(u);C.fillStyle=`rgba(200,208,235,${.38*(1-u)})`;C.beginPath();C.arc(DX+20+Math.cos(an)*d*.7,1060+Math.sin(an)*d+u*u*60,3+7*rnd(i*9+c),0,7);C.fill()}}
 if(t>TRACE-.15&&t<TRACE+1.6)for(let i=0;i<46;i++){const u=seg(t,TRACE-.1+.35*rnd(i),TRACE+.7+.8*rnd(i*2));if(u<=0||u>=1)continue;C.fillStyle=`rgba(196,204,232,${.6*(1-u)})`;C.beginPath();C.arc(DX+85+210*rnd(i*5.3)+Math.sin(u*5+i)*8,SOL-290+130*rnd(i*7.7)+u*u*170,2+5*rnd(i*4),0,7);C.fill()}};
const POUSSE={hx:-.04,hy:.37,lean:.50,head:-.12,m1:[.45,.62],m2:[.43,.54],p1:[.02,0],p2:[-.30,0]},PREND={hx:-.14,hy:.40,lean:.16,head:-.05,m1:[.18,.62],m2:[.14,.56],p1:[.06,0],p2:[-.24,0]};
const ASSIS={hx:.02,hy:.085,lean:.16,head:.55,m1:[.24,.20],m2:[.22,.18],p1:[.36,0],p2:[.30,0]};
const pous=t=>{let p={...POUSSE};for(const c of COUPS){p=mel(p,PREND,S(seg(t,c-.42,c-.16))*(1-inn(seg(t,c-.16,c))));}const e=choc(t);return {...p,hy:p.hy-.02*e,lean:p.lean+.06*e}};const inn=k=>k*k*k;
const parle=(t,a,b)=>t>a&&t<b?.35+.65*Math.abs(Math.sin(t*15)):0;
const jour=t=>t<J100-.25?1:t<J100+.25?Math.round(lerp(1,100,S(seg(t,J100-.25,J100+.25)))):t<J1000-.25?100:t<J1000+.3?Math.round(lerp(100,1000,S(seg(t,J1000-.25,J1000+.3)))):1000;
window.FILM={duree:25.8,bpm:80,couverture:1.4,ambiance:{racine:49,style:'piano',creux:[TOMBE-.1,OUVRE]},
sons:[...COUPS.flatMap((c,i)=>[{t:c,type:'choc',g:i===0||c===CHARGE?1:.55},{t:c,type:'pose',g:i===0?.9:.5}]),{t:REC-.2,type:'souffle',g:.35},{t:4.0,type:'pop',g:.4},{t:J100-.2,type:'souffle',g:.3},{t:9.0,type:'pop',g:.4},{t:J1000-.2,type:'souffle',g:.3},{t:TOMBE+.35,type:'pose',g:.5},{t:12.65,type:'pop',g:.35},{t:TRACE,type:'eteint',g:.35},{t:TRACE+.3,type:'cloche',g:.3},{t:15.9,type:'pop',g:.35},...[AIDE,AIDE+.2,AIDE+.4].map(t=>({t,type:'pas',g:.7})),{t:AIDE+.15,type:'pop',g:.45},{t:CHARGE-.4,type:'souffle',g:.6},{t:OUVRE,type:'souffle',g:.8},{t:OUVRE+.1,type:'cloche',g:.7},{t:OUVRE+.3,type:'cloche',g:.35},{t:FIN,type:'pose',g:.4},{t:LACHE,type:'choc',g:.8},{t:24.1,type:'pop',g:.4}],
dessine(t){const X=E.X,ov=outBack(seg(t,OUVRE,OUVRE+.7))*.98,lum=S(seg(t,OUVRE,OUVRE+.8)),triste=S(seg(t,TOMBE,TOMBE+.6))*(1-S(seg(t,TRACE,TRACE+1.2))),ch=choc(t);
 const fente=t<J1?.10:t<J100?.16:t<J1000?.38:t<TOMBE?.62:lerp(.62,.30,triste);
 E.fond(mix(mix('#2a3464','#12172e',triste),'#7a5236',lum),mix('#0b0e1c','#2a1a18',lum));X.save();
 const re=S(seg(t,REC-.25,REC+.4)),z0=lerp(1.50,1.38,S(t/REC)),zt=S(seg(t,TRACE-.9,TRACE+.4))*(1-S(seg(t,DEBOUT,DEBOUT+.6))),zf=S(seg(t,OUVRE+.2,24)),z=lerp(z0,1,re)+.42*zt+.07*zf,px=lerp(600,lerp(540,620,zt),re),py=lerp(960,lerp(1130,1190,zt),re),q=t<.02?1:ch;
 X.translate(lerp(540,px,re)+Math.sin(t*88)*13*q,lerp(960,lerp(1130,1165,zt),re)+Math.cos(t*71)*10*q);X.scale(z,z);X.translate(-px,-py);
 mur(t,lum);X.fillStyle=mix('#0a0d1a','#1c1110',lum);X.fillRect(-500,SOL,2100,900);
 E.projecteur(430,-80,SOL+20,760,'#ffd9a0',.19);
 // rayons quand la porte s'ouvre
 if(lum>0){X.save();X.globalCompositeOperation='lighter';for(let i=0;i<9;i++){const a=Math.PI*(.80+.055*i)+.02*Math.sin(t*1.2+i);X.fillStyle=`rgba(255,205,120,${(.05+.03*Math.sin(t*2+i*2))*lum})`;X.beginPath();X.moveTo(DX+DW/2,DY+300);X.lineTo(DX+DW/2+Math.cos(a)*1500,DY+300+Math.sin(a)*1500);X.lineTo(DX+DW/2+Math.cos(a+.075)*1500,DY+300+Math.sin(a+.075)*1500);X.fill()}X.restore();E.lueur(DX+130,1000,900,'#ffb85c',.40*lum)}
 for(let i=0;i<34;i++){const x=540+(rnd(i)-.5)*1080,y=(rnd(i*3.1)*1100+300-t*(10+18*rnd(i*7)))%1100+260;X.globalAlpha=(.10+.35*rnd(i*5))*(1-.7*triste);X.fillStyle='#ffe6bd';X.beginPath();X.arc(x,y,1.5+2.6*rnd(i*9),0,7);X.fill()}X.globalAlpha=1;
 E.panneau(-260,-60,1340,1980,SOL,()=>{
  porte(t,ov,ov>0?1:fente);
  // BLEU : d'abord il se moque, à la fin il pousse aussi
  let rb=null;if(t>REC-.3){let x=XB,p={...P.debout,m1:[.10,.42]},h={bouche:.1,sourcils:0};
   const rire=(a,b)=>t>a&&t<b?1:0;if(t>3.9&&t<5.7){p=mel(p,{...P.debout,lean:-.03,m1:[.24,.62]},S(seg(t,3.9,4.15))*(1-S(seg(t,5.3,5.6))));h={bouche:-.2,sourcils:-.4}}
   if(rire(8.8,10.7)){const s=Math.abs(Math.sin(t*13));p={...P.debout,lean:.16+.05*s,head:-.15,m1:[.16,.44],hy:.43+.012*s,m2:[.10,.42]};h={bouche:1,sourcils:.2,parle:.4+.5*s}}
   if(t>J1000&&t<AIDE){p=mel(p,{...P.debout,head:.18},S(seg(t,TOMBE,TOMBE+.5)));h={bouche:-.5,sourcils:-.7}}
   if(t>AIDE){x=lerp(XB,268,S(seg(t,AIDE,AIDE+.55)));p=mel(P.marche((t-AIDE)*2.6,{amp:.17,penche:.15}),{...POUSSE,lean:.40,m1:[.36,.60],m2:[.34,.52]},S(seg(t,AIDE+.4,AIDE+.6)));p=mel(p,PREND,S(seg(t,CHARGE-.42,CHARGE-.16))*(1-inn(seg(t,CHARGE-.16,CHARGE))));h={bouche:.2,sourcils:.9}}
   if(t>OUVRE+.2){x=lerp(268,225,S(seg(t,OUVRE+.2,OUVRE+.7)));p=mel(p,{...P.debout,lean:-.06,head:-.18,m1:[.10,.44]},S(seg(t,OUVRE+.15,OUVRE+.5)));h={bouche:1,sourcils:-.3};if(t>21.4)p=mel(p,{...P.tend,lean:.03,head:-.08,m1:[.30,.68]},S(seg(t,21.4,21.8)))}
   rb=E.perso(x,SOL,T*.98,mix(BLEU,'#4f6390',.35*triste),p,{dir:1,...h,parle:h.parle||parle(t,4.0,5.2)||parle(t,AIDE+.15,AIDE+.85),clin:Math.sin(t*2.3+1)>.985?1:0})}
  // ORANGE
  let x=XO,p,h={bouche:-.2,sourcils:.9};
  if(t<REC||t>=J1-.1&&t<TOMBE)p=pous(t);
  else if(t<J1)p=mel(P.debout,pous(t),S(seg(t,J1-.45,J1-.1)));
  if(t>=REC&&t<J1-.1){p=mel(pous(t),{...P.debout,head:-.05,lean:.05},S(seg(t,REC,REC+.4))*(1-S(seg(t,J1-.45,J1-.1))));h={bouche:-.3,sourcils:-.5}}
  if(t>=J1000&&t<TOMBE)h={bouche:-.7,sourcils:-.8};
  if(t>=TOMBE&&t<DEBOUT+.6){const a=S(seg(t,TOMBE,TOMBE+.45));x=lerp(XO,XO+60,a);p=mel(pous(t),ASSIS,a);p=mel(p,{...ASSIS,lean:.10,head:-.02,m1:[.30,.40]},S(seg(t,TRACE+.3,TRACE+.8)));if(t>15.5)p=mel(p,{...ASSIS,lean:.26,head:-.05,m1:[.40,.42]},S(seg(t,15.3,15.8)));h=t<TRACE+.3?{bouche:-1,sourcils:-1}:{bouche:t>16.3?.4:-.2,sourcils:-.6}}
  if(t>=DEBOUT){const a=S(seg(t,DEBOUT,DEBOUT+.55));x=lerp(XO+60,XO,a);p=mel({...ASSIS,lean:.26,head:-.05,m1:[.40,.42]},pous(t),a);h={bouche:-.1,sourcils:1}}
  if(t>=OUVRE){const a=S(seg(t,OUVRE,OUVRE+.35));p=mel(pous(t),{...P.debout,lean:-.05,head:-.16,m1:[.12,.46]},a);x=lerp(XO,XO+20,a);h={bouche:1,sourcils:-.3};if(t>21.5)p=mel(p,{...P.victoire,lean:-.06},S(seg(t,LACHE-.1,LACHE+.15)))}
  const ro=E.perso(x,SOL,T,mix(ORANGE,'#7c5a48',.42*triste),p,{dir:1,...h,parle:parle(t,12.65,13.3)||parle(t,15.9,16.4),clin:t>TOMBE+.6&&t<TRACE-.1?.9:Math.sin(t*2)>.985?1:0});
  poussiere(t);
  const b=rb?[rb.tete[0],rb.tete[1]-80]:0,o=[ro.tete[0],ro.tete[1]-80],BL={col:'#cfe3ff'};
  if(b){E.bulle('C’est pas pour nous.',b[0],b[1],ap(t,4.0,5.75),BL);E.bulle('T’es encore là ?!',b[0],b[1],ap(t,9.0,10.6),BL);E.bulle('Attends. J’arrive.',b[0],b[1],ap(t,AIDE+.15,CHARGE-.05),BL)}
  E.bulle('J’arrête.',o[0],o[1],ap(t,12.65,TRACE-.15),{sz:44});E.bulle('Papa…',o[0]-10,o[1],ap(t,15.9,DEBOUT+.1),{sz:44});
 },.24);E.sol(SOL,-160,1240,lum>.5?'#ffcf8a':'#8ea2d8');
 X.restore();
 const fl=Math.max(0,1-Math.abs(t-OUVRE-.08)*3.2);if(fl>0){X.fillStyle=`rgba(255,240,208,${.8*fl})`;X.fillRect(0,0,1080,1920)}
 {const g=X.createLinearGradient(0,0,0,560);g.addColorStop(0,'rgba(7,9,20,.78)');g.addColorStop(.7,'rgba(7,9,20,.42)');g.addColorStop(1,'rgba(7,9,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,560)}
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,REC,k=>{E.texte('Personne de sa famille',540,200,86,BLANC,{k});E.texte('n’a ouvert cette porte.',540,310,86,OR,{k})});
 b(J1-.05,TOMBE+.9,k=>E.texte('JOUR '+jour(t),540,215,138,OR,{k}));
 b(LACHE,99,k=>E.texte('LÂCHE PAS.',540,240,160,BLANC,{k}));b(24.1,99,k=>E.texte('Le premier, c’est toi ?',540,390,66,OR,{k}));
 if(t>REC&&t<LACHE-.05){const j=t>=J1&&t<TOMBE+.95;E.soustitres(t,j?352:225,{sz:j?60:84,reste:.3})}
 E.signature();E.grain(t)}}})();
