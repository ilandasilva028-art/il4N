/* 24 · Zéro vue : deux chambres, un mur. ORANGE parle dans le vide. Son seul spectateur, c'était BLEU, qui avait tout supprimé. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,inn,lerp,rnd,P,mel,ap,mix}=E;
const T=560,SOL=1400,ROUGE='#ff5148',OR='#ffcf4a',XB=212,XO=868;
const DIX=2.3,UNE=3.3,SIEN=4.05,SUPP=5.1,CASSE=5.75,NOIR=6.45,ONZE=7.0,VUE=9.2,MSG=11.5,GRACE=13.3,REVE=16.25,FIN=18.3,QUEST=19.6;
const D=P.debout;
const boite=(x,y,w,h,r,c,b=5)=>{const C=E.C;C.fillStyle='#0a0c15';C.beginPath();C.roundRect(x-b,y-b,w+2*b,h+2*b,r+b);C.fill();C.fillStyle=c;C.beginPath();C.roundRect(x,y,w,h,r);C.fill()};
const ecrit=(s,x,y,sz,c,al='center',r=0,w=900)=>{const C=E.C;C.save();C.translate(x,y);C.rotate(r);C.font=`${w} ${sz}px Inter`;C.letterSpacing='-1px';C.textAlign=al;C.textBaseline='middle';C.fillStyle=c;C.fillText(s,0,0);C.restore()};
const trait=(pts,w,c,b=7)=>{const C=E.C;for(const[l,k]of[[w+b*2,'#0a0c15'],[w,c]]){C.strokeStyle=k;C.lineWidth=l;C.lineCap=C.lineJoin='round';C.beginPath();pts.forEach((p,i)=>i?C.lineTo(...p):C.moveTo(...p));C.stroke()}};
/* tête ronde du compte : gris « ? », orange, bleu */
const avatar=(x,y,r,c,dir=1)=>{const C=E.C;C.fillStyle='#0a0c15';C.beginPath();C.arc(x,y,r+4,0,7);C.fill();C.fillStyle=c||'#8b90ab';C.beginPath();C.arc(x,y,r,0,7);C.fill();if(c){C.fillStyle='#11131f';for(const e of[.12,.5]){C.beginPath();C.ellipse(x+dir*r*e,y-r*.1,r*.11,r*.22,0,0,7);C.fill()}C.strokeStyle='#11131f';C.lineWidth=r*.1;C.lineCap='round';C.beginPath();C.arc(x+dir*r*.3,y+r*.22,r*.26,.3,2.84);C.stroke()}else ecrit('?',x,y+2,r*1.35,BLANC)};
/* panneau compteur : œil + nombre + qui regarde */
const compteur=(x,y,n,qui,rot=0,coul=BLANC,sec=1,cordes=1)=>{const C=E.C;C.save();C.translate(x,y);if(cordes){C.strokeStyle='#2b2f4a';C.lineWidth=6;C.beginPath();C.moveTo(-80,-60);C.lineTo(-80,-420);C.moveTo(80,-60);C.lineTo(80,-420);C.stroke()}C.rotate(rot);boite(-128,-62,256,124,20,'#171b33',6);
 C.strokeStyle='#9aa3cc';C.lineWidth=7;C.beginPath();C.moveTo(-104,0);C.quadraticCurveTo(-66,-42,-28,0);C.quadraticCurveTo(-66,42,-104,0);C.stroke();C.fillStyle='#9aa3cc';C.beginPath();C.arc(-66,0,13,0,7);C.fill();
 C.save();C.translate(qui===undefined?50:24,4);C.scale(1,sec);ecrit(String(n),0,0,104,coul);C.restore();if(qui!==undefined)avatar(86,0,27,qui,-1);C.restore()};
/* trépied + téléphone + anneau lumineux, tourné vers dir */
const trepied=(x,dir,on,rot=0)=>{const C=E.C;C.save();C.translate(x,SOL);C.rotate(rot);const h=-352;for(const q of[-52,6,52])trait([[0,-170],[q,0]],9,'#5a6088',5);trait([[0,-170],[0,h+60]],12,'#6a7199',5);
 C.save();C.translate(0,h);C.scale(.46,1);C.strokeStyle='#0a0c15';C.lineWidth=34;C.beginPath();C.arc(0,0,82,0,7);C.stroke();C.strokeStyle=on>.3?'#fff3cf':'#767b98';C.lineWidth=22;C.beginPath();C.arc(0,0,82,0,7);C.stroke();C.restore();boite(-9,h-46,18,92,6,'#20253f',5);if(on>.3){C.fillStyle=ROUGE;C.beginPath();C.arc(0,h-64,7,0,7);C.fill()}C.restore();if(on>.02&&!rot)E.lueur(x-dir*30,SOL+h,230,'#ffe9b8',.55*on)};
const parle=(t,f=14)=>.25+.6*Math.abs(Math.sin(t*f)*Math.cos(t*5.3));
/* une chambre : x0..x1 */
const chambre=(x0,x1,c1,c2,lum,cote)=>{const C=E.C,g=C.createLinearGradient(0,0,0,SOL);g.addColorStop(0,c2);g.addColorStop(1,c1);C.fillStyle=g;C.fillRect(x0,-300,x1-x0,SOL+300);for(let i=0;i<5;i++){C.fillStyle=`rgba(255,255,255,${i%2?.02:.045})`;C.fillRect(x0+i*(x1-x0)/5,-300,(x1-x0)/5,SOL+300)}
 // affiche, étagère, plante ou pile de cahiers : chaque chambre a la sienne
 const m=cote<0?60:776;if(cote<0){boite(m-30,600,150,112,6,'#3a4f86');C.fillStyle='#8fb4f0';C.beginPath();C.moveTo(m-20,702);C.lineTo(m+30,640);C.lineTo(m+62,675);C.lineTo(m+82,652);C.lineTo(m+112,702);C.fill()}else{boite(m+60,640,190,12,4,'#a86a3c');for(const[i,w,h,c]of[[0,26,70,'#e8d9b8'],[32,22,86,'#d8693f'],[60,30,62,'#f0b64e'],[96,20,78,'#8a5fae']])boite(m+72+i,640-h,w,h-4,3,c,4);C.fillStyle='#5fae6c';for(let i=0;i<5;i++){C.beginPath();C.ellipse(m+226,592,8,34,-.8+i*.4,0,7);C.fill()}boite(m+206,608,40,28,5,'#f2e6cf',4)}
 C.fillStyle='rgba(8,10,24,.35)';C.fillRect(x0,SOL-22,x1-x0,22)};
window.FILM={duree:21.2,bpm:90,couverture:.5,ambiance:{racine:50,style:'piano',creux:[6.5,9.1]},
sons:[{t:0,type:'souffle',g:.6},{t:.2,type:'choc',g:1},{t:.72,type:'choc',g:.7},{t:1.08,type:'pose',g:.7},{t:1.34,type:'pose',g:.5},{t:DIX,type:'souffle',g:.4},...[0,.12,.24].map(d=>({t:DIX+.1+d,type:'tic',g:.5})),{t:UNE,type:'cloche',g:.7},{t:SIEN,type:'pop',g:.5},{t:SUPP,type:'souffle',g:.6},{t:SUPP+.35,type:'choc',g:.8},{t:CASSE,type:'choc',g:.9},{t:CASSE+.08,type:'tic',g:.8},{t:NOIR,type:'pose',g:.8},{t:ONZE,type:'souffle',g:.4},{t:ONZE+.35,type:'pop',g:.45},{t:VUE+.15,type:'cloche',g:.8},{t:MSG,type:'pop',g:.8},{t:MSG+.04,type:'cloche',g:.5},...[0,.3,.6,.9].map(d=>({t:MSG+.4+d,type:'tic',g:.3})),{t:GRACE,type:'pop',g:.5},{t:REVE,type:'choc',g:.7},{t:REVE+.05,type:'cloche',g:.9},{t:REVE+.3,type:'souffle',g:.6},{t:FIN,type:'choc',g:.6},{t:FIN+.12,type:'cloche',g:.8},{t:QUEST,type:'pop',g:.4}],
dessine(t){const X=E.X,rev=S(seg(t,REVE,REVE+.35)),mur=S(seg(t,REVE+.25,REVE+1.05)),lb=t<NOIR?1:Math.max(0,rev),q=Math.max(Math.exp(-Math.max(0,t-.2)*7)*(t>=.2),Math.exp(-Math.max(0,t-CASSE)*7)*(t>=CASSE)*.9,Math.exp(-Math.max(0,t-REVE)*7)*(t>=REVE)*.5);
 E.fond('#20264a','#0d1024');X.save();
 // cadrage : ORANGE, puis BLEU, puis ORANGE, puis les deux
 const kB=S(seg(t,SUPP-.35,SUPP+.05))*(1-S(seg(t,ONZE-.35,ONZE+.1))),kD=S(seg(t,REVE-.25,REVE+.5)),kM=S(seg(t,MSG-.2,MSG+.35));
 let px=lerp(lerp(735,345,kB),540,Math.max(kD,kM*.62)),py=lerp(1030,985,Math.max(kM,kD)),z=lerp(1.27,1.06,Math.max(kM*.68,kD))+.05*S(seg(t,VUE,MSG))*(1-kM)+.04*seg(t,FIN,21.2);
 X.translate(540+Math.sin(t*90)*11*q,1010+Math.cos(t*73)*9*q);X.scale(z,z);X.translate(-px,-py);
 const C0=E.C;
 {// décor sans reflet (bords larges), puis personnages avec reflet
  chambre(-300,540,'#4b64a8','#2a3568',lb,-1);chambre(540,1380,'#b8693e','#5c3350',1,1);const g=X.createLinearGradient(0,SOL,0,SOL+420);g.addColorStop(0,'#1a1c38');g.addColorStop(1,'#080a16');X.fillStyle=g;X.fillRect(-300,SOL,1680,900);
 }
 E.lueur(XO-60,1080,520,'#ffb870',.30);if(lb>0)E.lueur(XB+60,1080,520,'#8fbaff',.26*lb);
 // --- compteurs
 const ycO=768,yBt=t>CASSE-.35?inn(seg(t,CASSE-.35,CASSE)):0,ycB=lerp(ycO,SOL-66,yBt);
 const nO=t<UNE?0:t<ONZE+.35?1:t<VUE+.15?0:1,fl=t0=>1-.9*Math.sin(Math.PI*seg(t,t0,t0+.22)),secO=fl(UNE-.1)*fl(ONZE+.25)*fl(VUE+.05);
 const qui=t<SIEN?undefined:t<ONZE+.35?ORANGE:t<VUE+.15?undefined:t<REVE+.1?null:BLEU;
 const tomb=t<.2;compteur(716,ycO+(t<.5?8*Math.sin(t*50)*(1-t*2):0),t<.45&&t<UNE?'':nO,qui,.0,nO?OR:BLANC,secO);
 if(nO&&(t<ONZE||t>VUE))E.lueur(716,ycO,260,t>REVE?'#8fc0ff':'#ffd98a',.2);
 if(t<REVE)compteur(364,ycB,0,undefined,t>CASSE-.35?.34*yBt+.05*Math.sin(t*30)*Math.exp(-Math.max(0,t-CASSE)*6):0,BLANC,1,t<CASSE-.35);else{const u=t>FIN+.1;compteur(364,ycO-380*(1-outBack(rev)),u?1:0,u?ORANGE:undefined,0,u?OR:BLANC,fl(FIN));if(u)E.lueur(364,ycO,230,'#ffd98a',.22)}
 // --- trépieds
 const ko=S(seg(t,SUPP+.25,CASSE-.05)),deb=S(seg(t,REVE-.05,REVE+.3));trepied(432,-1,t<SUPP+.35?1:deb*.9,-ko*(1-deb)*1.42);trepied(648,1,t>4.9&&t<ONZE?0:1);
 // --- BLEU
 let pb,hb={},tel=false,xb=XB,tb=T;
 if(t<SUPP-.1){pb={...D,lean:.03*Math.sin(t*3),head:-.04,m1:[.20+.05*Math.sin(t*7),.50+.05*Math.sin(t*5)],m2:[.12,.44]};hb={bouche:.3,sourcils:0,parle:parle(t,12)}}
 else if(t<NOIR+.2){const k=S(seg(t,SUPP,SUPP+.3))*(1-S(seg(t,SUPP+.45,SUPP+.8)));pb=mel({...D,lean:.06,head:.05,m1:[.10,.42]},{...P.lance,lean:-.14,p1:[.34,.30],m1:[-.05,.62],m2:[-.20,.55]},k);pb=mel(pb,{...P.abattu},S(seg(t,SUPP+.9,NOIR)));hb={bouche:-1,sourcils:1}}
 else if(t<REVE){pb={...P.assisBas(.02)};pb={hx:-.04,hy:.10,lean:.30,head:.42,m1:[.27,.30],m2:[.25,.26],p1:[.30,0],p2:[.22,0]};hb={bouche:t>GRACE-1.6?.6:-.3,sourcils:-.4};tel=true}
 else{const k=S(seg(t,REVE,REVE+.35));pb=mel({hx:-.04,hy:.10,lean:.30,head:.42,m1:[.27,.30],m2:[.25,.26],p1:[.30,0],p2:[.22,0]},{...D,lean:-.02,head:-.04,m1:[.24+.05*Math.sin(t*11)*(t>REVE+.9),.92],m2:[.12,.48]},k);hb={bouche:1,sourcils:-.3};if(t<REVE+.15)tel=true}
 const rb=E.perso(xb,SOL,tb,BLEU,pb,{dir:1,...hb,tel,clin:Math.sin(t*2+1)>.985?1:0});
 // chambre de BLEU dans le noir : seul son écran l'éclaire
 if(lb<1){const a=(1-lb)*S(seg(t,NOIR-.05,NOIR+.1))*.74;X.save();X.beginPath();X.rect(-300,-300,840,2400);X.clip();X.fillStyle=`rgba(6,8,22,${a})`;X.fillRect(-300,-300,840,SOL+300);if(tel){const p=1+.08*Math.sin(t*9);E.lueur(rb.main[0]-20,rb.main[1]-40,210*p,'#9fd0ff',.62*(1-lb));E.lueur(rb.main[0],rb.main[1],70,'#e6f4ff',.8*(1-lb))}X.restore()}
 // --- ORANGE
 let po,ho={},to=false;const coup=Math.exp(-Math.max(0,t-.2)*3.5)*(t>=.2);
 if(t<DIX-.1){po={...D,lean:-.02+.20*coup,hy:.44-.06*coup,head:.10+.35*coup,m1:[.10+.14*coup,.46+.34*coup],m2:[.08+.06*coup,.44+.34*coup]};ho={bouche:-1,sourcils:-.9}}
 else if(t<ONZE-.1){po=mel({...D,lean:0,head:0,m1:[.20+.05*Math.sin(t*8),.52],m2:[.14,.46]},{...P.victoire,m1:[.22,1.0+.03*Math.sin(t*16)],m2:[-.18,1.0-.03*Math.sin(t*16)]},S(seg(t,UNE,UNE+.18))*(1-S(seg(t,SIEN-.05,SIEN+.2))));ho={bouche:t>UNE&&t<SIEN?1:.2,sourcils:-.4,parle:t<UNE?parle(t):t<SIEN?.9:0};
  if(t>SIEN-.05){to=true;po=mel(po,{...D,lean:.02,head:.34,m1:[.23,.62],m2:[.02,.42]},S(seg(t,SIEN-.05,SIEN+.25)));ho={bouche:-.35,sourcils:-.9}}}
 else if(t<VUE+.1){const b=S(seg(t,ONZE-.1,ONZE+.35));po=mel({...D,head:.3},{...D,lean:.08+.04*Math.sin(t*6),head:-.10,m1:[.26+.07*Math.sin(t*9),.62+.09*Math.sin(t*6.3)],m2:[.18-.06*Math.sin(t*7),.52+.07*Math.cos(t*8)]},b);ho={bouche:.6,sourcils:.8,parle:parle(t)}}
 else if(t<MSG-.05){const k=S(seg(t,VUE+.1,VUE+.35));po=mel({...D,lean:.08,m1:[.26,.62],m2:[.18,.52]},{...D,lean:-.10,head:-.26,m1:[.19,.66],m2:[.14,.62]},k);ho={bouche:0,sourcils:-.9,parle:.55*k}}
 else if(t<REVE){const k=S(seg(t,MSG-.05,MSG+.35)),e=S(seg(t,GRACE+.9,GRACE+1.5));to=t<GRACE+2.2;po=mel({...D,lean:-.10,head:-.26,m1:[.19,.66],m2:[.14,.62]},{...D,lean:.03,head:.20-.25*e,m1:[.22,.64],m2:[.10+.02*e,.46+.18*e]},k);ho={bouche:lerp(-.1,1,e),sourcils:-.9,parle:0}}
 else{const k=S(seg(t,REVE+.1,REVE+.5)),s=S(seg(t,REVE+.95,REVE+1.3));po=mel({...D,lean:.03,head:-.05,m1:[.22,.64],m2:[.12,.64]},{...D,lean:-.12,head:-.12,m1:[.16,.62],m2:[.12,.60]},k);po=mel(po,{...D,lean:.02,head:-.02,m1:[.24+.05*Math.sin(t*11+1),.92],m2:[.10,.46]},s);ho={bouche:s>.3?1:0,sourcils:-.6,parle:s>.3?0:.8*k}}
 const ro=E.perso(XO,SOL,T,ORANGE,po,{dir:-1,...ho,tel:to,clin:Math.sin(t*2.3)>.985?1:0});
 // --- le mur qui les sépare, et qui se lève
 if(mur<1){X.save();X.translate(0,-2000*mur);const g=X.createLinearGradient(510,0,570,0);g.addColorStop(0,'#3a4274');g.addColorStop(.5,'#5d5f8c');g.addColorStop(1,'#7c5266');X.fillStyle='#0a0c15';X.fillRect(504,-400,72,SOL+404);X.fillStyle=g;X.fillRect(511,-400,58,SOL+398);X.fillStyle='rgba(10,12,21,.35)';for(let i=0;i<24;i++)X.fillRect(511,-380+i*76,58,4);X.restore()}
 // --- le zéro géant qui lui tombe dessus
 if(t<2.15){const C=E.C;let x=XO-20,y,r=0,sx=1,sy=1;const H=SOL-172;if(t<.2){y=lerp(636,668,inn(t/.2))}else if(t<.72){const u=(t-.2)/.52;x=lerp(XO-20,690,u);y=lerp(668,H,u)-230*Math.sin(Math.PI*u)*(1-u*.3);r=-.5*u}else if(t<1.08){const u=(t-.72)/.36;x=lerp(690,664,u);y=H-110*Math.sin(Math.PI*u);r=-.5+.35*u}else if(t<1.34){const u=(t-1.08)/.26;x=664;y=H-34*Math.sin(Math.PI*u);r=-.15+.12*u}else{x=664;y=H;r=-.03}
  for(const c of[.2,.72,1.08]){const d=Math.exp(-Math.max(0,t-c)*14)*(t>=c);sy-=.24*d;sx+=.16*d}C.save();C.globalAlpha*=1-S(seg(t,1.95,2.15));C.translate(x,y+ (1-sy)*200);C.rotate(r);C.scale(sx,sy);C.font='900 470px Inter';C.textAlign='center';C.textBaseline='middle';C.lineJoin='round';C.strokeStyle='#0a0c15';C.lineWidth=34;C.strokeText('0',0,18);C.fillStyle=ROUGE;C.fillText('0',0,18);C.fillStyle='rgba(255,255,255,.16)';C.restore();
  for(const[c,a,b]of[[.2,XO-20,850],[.72,690,SOL]]){const u=seg(t,c,c+.4);if(u>0&&u<1)for(let i=0;i<9;i++){const g=-Math.PI*i/8;C.strokeStyle=`rgba(255,235,200,${1-u})`;C.lineWidth=9;C.lineCap='round';C.beginPath();C.moveTo(a+Math.cos(g)*(120+90*out(u)),b+Math.sin(g)*(40+60*out(u)));C.lineTo(a+Math.cos(g)*(150+130*out(u)),b+Math.sin(g)*(55+90*out(u)));C.stroke()}}}
 // --- étiquettes de vidéo
 const et=(s,x,a,b)=>{const k=ap(t,a,b);if(k>0){X.save();X.translate(x,ycO-104);X.scale(k,k);ecrit(s,0,0,40,'#d9def5');X.restore()}};et('VIDÉO 1',716,.35,DIX-.05);et('VIDÉO 10',716,DIX+.05,SUPP-.2);et('VIDÉO 11',716,ONZE+.25,MSG-.1);
 // « supprimé »
 {const k=ap(t,CASSE+.02,ONZE-.25);if(k>0){X.save();X.translate(364,760);X.rotate(-.07);X.scale(k,k);boite(-178,-46,356,92,14,ROUGE,7);ecrit('SUPPRIMÉ',0,3,60,BLANC);X.restore()}}
 // --- le message
 {const k=outBack(seg(t,MSG,MSG+.28));if(k>0){const x=540,y=560,C=E.C;X.save();X.translate(x,y);X.scale(k,k);E.lueur(0,0,430,'#cfe3ff',.35);C.fillStyle='#0a0c15';C.beginPath();C.roundRect(-306,-88,612,176,40);C.fill();C.fillStyle='#fffdf8';C.beginPath();C.roundRect(-298,-80,596,160,34);C.fill();avatar(-226,0,46,t<REVE+.1?null:BLEU,1);
   if(t<GRACE-.05)for(let i=0;i<3;i++){C.fillStyle='#8b90ab';C.beginPath();C.arc(-60+i*56,-10*Math.max(0,Math.sin(t*8-i*.9)),14,0,7);C.fill()}else{const f="Grâce à toi,|j’ai recommencé.".split('|'),n=Math.floor(28*seg(t,GRACE-.05,GRACE+1.35));ecrit(f[0].slice(0,n),-158,-31,49,'#1b2036','left');ecrit(f[1].slice(0,Math.max(0,n-f[0].length)),-158,31,49,'#1b2036','left')}X.restore()}}
 X.restore();
 {const g=X.createLinearGradient(0,0,0,470);g.addColorStop(0,'rgba(7,9,20,.94)');g.addColorStop(.7,'rgba(7,9,20,.72)');g.addColorStop(1,'rgba(7,9,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,470)}
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,DIX-.1,k=>{E.texte('PERSONNE NE REGARDE.',540,180,82,BLANC,{k});E.texte('SAUF UN.',540,292,118,OR,{k})});
 b(FIN,99,k=>E.texte('UNE PERSONNE SUFFIT.',540,205,86,BLANC,{k}));b(QUEST,99,k=>E.texte('Qui t’a donné envie ?',540,318,66,OR,{k}));
 if(t>DIX-.05&&t<FIN-.05)E.soustitres(t,215,{sz:80,reste:.3});
 E.signature();E.grain(t)}}})();
