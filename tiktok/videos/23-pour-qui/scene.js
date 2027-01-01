/* 23 · « Tu te prends pour qui ? » : BLEU gribouille le projet d'ORANGE. Un an après, il demande du travail. Au dos de la feuille : ils étaient deux depuis le début. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap,mix}=E;
const T=560,SOL=1400,TY=1150,ROUGE='#ff5148',OR='#ffcf4a',FX=540,FY=905,FW=410,FH=310;
const RIT=2.0,QUI=3.1,GARDE=4.95,AN=6.75,VIENT=8.0,DEM=9.3,SORT=11.35,VOIT=11.95,TOURNE=12.75,DOS=13.35,DEUX=15.4,MAIN=17.0,FIN=18.3,QUEST=19.75;
const boite=(x,y,w,h,r,c,b=5)=>{const C=E.C;C.fillStyle='#0a0c15';C.beginPath();C.roundRect(x-b,y-b,w+2*b,h+2*b,r+b);C.fill();C.fillStyle=c;C.beginPath();C.roundRect(x,y,w,h,r);C.fill()};
const parle=(t,a,b)=>t>a&&t<b?.35+.65*Math.abs(Math.sin(t*15)):0,rire=t=>.4+.6*Math.abs(Math.sin(t*13));
/* « MDR » au feutre rouge puis deux grandes ratures */
const TR=[[[-150,55],[-142,-62],[-108,12],[-72,-66],[-62,55]],[[-30,-60],[-32,54],[22,40],[44,-2],[20,-50],[-34,-60]],[[78,56],[80,-60],[130,-50],[132,-12],[82,-2],[146,58]],[[-178,92],[-60,72],[60,98],[172,70],[60,112],[-90,108],[150,118]]];
const PTS=[];TR.forEach((s,i)=>{for(let j=1;j<s.length;j++)for(let k=0;k<=6;k++)PTS.push([lerp(s[j-1][0],s[j][0],k/6),lerp(s[j-1][1],s[j][1],k/6),i])});
const gribou=(k)=>{const C=E.C,n=Math.floor(PTS.length*k);C.strokeStyle=ROUGE;C.lineWidth=17;C.lineCap=C.lineJoin='round';C.beginPath();let pi=-1;for(let i=0;i<n;i++){const[a,b,s]=PTS[i];s!==pi?C.moveTo(a,b):C.lineTo(a,b);pi=s}C.stroke();return PTS[Math.max(0,Math.min(PTS.length-1,n))]};
/* petit bonhomme dessiné au feutre */
const croquis=(x,y,s,c,bras)=>{const C=E.C;C.save();C.translate(x,y);C.scale(s,s);C.strokeStyle=c;C.lineWidth=10;C.lineCap=C.lineJoin='round';C.beginPath();C.arc(0,-82,24,0,7);C.moveTo(0,-58);C.lineTo(0,0);C.lineTo(-22,48);C.moveTo(0,0);C.lineTo(22,48);C.moveTo(0,-38);C.lineTo(bras[0],bras[1]);C.moveTo(0,-38);C.lineTo(bras[2],bras[3]);C.stroke();C.fillStyle=c;for(const e of[-8,8]){C.beginPath();C.arc(e,-87,3.6,0,7);C.fill()}C.lineWidth=5;C.beginPath();C.arc(0,-80,11,.3,2.84);C.stroke();C.restore()};
const ecrit=(s,x,y,sz,c,r=0)=>{const C=E.C;C.save();C.translate(x,y);C.rotate(r);C.font=`900 ${sz}px Inter`;C.letterSpacing='-1px';C.textAlign='center';C.textBaseline='middle';C.fillStyle=c;C.fillText(s,0,0);C.restore()};
/* la feuille : tour 0 = face, 1 = dos */
const feuille=(t,x,y,ech,rot,tour,k,plis)=>{const C=E.C,sx=Math.cos(Math.PI*tour),dos=sx<0;C.save();C.translate(x,y);C.rotate(rot);C.scale(ech*Math.max(.03,Math.abs(sx)),ech);
 C.fillStyle='rgba(5,7,16,.45)';C.beginPath();C.roundRect(-FW/2+12,-FH/2+16,FW,FH,8);C.fill();boite(-FW/2,-FH/2,FW,FH,6,dos?'#fff6dc':'#fbf7ec',6);
 if(plis>0){C.strokeStyle=`rgba(90,80,110,${.28*plis})`;C.lineWidth=3;C.beginPath();C.moveTo(0,-FH/2);C.lineTo(4,FH/2);C.moveTo(-FW/2,4);C.lineTo(FW/2,-5);C.stroke();C.fillStyle=`rgba(90,80,110,${.07*plis})`;C.fillRect(0,-FH/2,FW/2,FH);C.fillRect(-FW/2,0,FW,FH/2)}
 let p=[0,0];if(!dos){ecrit('MON PROJET',0,-112,44,'#2a2d44');C.strokeStyle='#2a2d44';C.lineWidth=8;C.lineJoin='round';C.beginPath();C.rect(-40,-40,170,130);C.moveTo(-58,-40);C.lineTo(-34,-76);C.lineTo(124,-76);C.lineTo(148,-40);C.closePath();C.moveTo(20,90);C.lineTo(20,20);C.lineTo(70,20);C.lineTo(70,90);C.stroke();C.fillStyle=OR;C.fillRect(-26,-22,34,34);C.fillRect(84,-22,34,34);croquis(-112,56,.88,'#e8762c',[-34,-66,34,-60]);p=gribou(k)}
 else{ecrit('NOUS DEUX',0,-112,54,'#2a2d44',-.02);croquis(-66,62,1.15,'#e8762c',[-36,-70,54,-18]);croquis(66,62,1.15,'#2f7fe0',[-54,-18,36,-70]);C.fillStyle=ROUGE;const b=1+.10*Math.sin(t*7);C.save();C.translate(0,-38);C.scale(b,b);C.beginPath();C.moveTo(0,16);C.bezierCurveTo(-34,-8,-16,-32,0,-14);C.bezierCurveTo(16,-32,34,-8,0,16);C.fill();C.restore()}
 C.restore();return[x+(p[0]*Math.cos(rot)-p[1]*Math.sin(rot))*ech,y+(p[0]*Math.sin(rot)+p[1]*Math.cos(rot))*ech]};
/* la pièce : nue, puis devenue atelier un an après */
const piece=(t,an)=>{const X=E.X,C=E.C;for(let i=0;i<9;i++){X.fillStyle=`rgba(255,255,255,${i%2?.018:.035})`;X.fillRect(-260+i*180,-200,90,SOL+200)}
 // fenêtre : les saisons défilent
 const wx=390,wy=480,ww=300,wh=250,f=S(seg(t,AN,VIENT)),cyc=f>0&&f<1?f*4%1:f>=1?.45:.95,jour=Math.sin(Math.PI*cyc);boite(wx-14,wy-14,ww+28,wh+28,10,'#4b4263');C.save();C.beginPath();C.rect(wx,wy,ww,wh);C.clip();const g=C.createLinearGradient(0,wy,0,wy+wh);g.addColorStop(0,mix('#141a3c','#5fa8ea',jour));g.addColorStop(1,mix('#2c2a58','#ffdca0',jour));C.fillStyle=g;C.fillRect(wx,wy,ww,wh);
 C.fillStyle=jour>.4?'#fff2c0':'#e6ebff';C.beginPath();C.arc(wx+ww*cyc,wy+150-100*jour,26,0,7);C.fill();for(let i=0;i<5;i++){C.fillStyle=mix('#151a33','#54618f',jour);const h=50+70*rnd(i*3);C.fillRect(wx+i*62,wy+wh-h,54,h)}
 if(f>0&&f<1)for(let i=0;i<22;i++){const q=Math.floor(f*4),u=(rnd(i)+t*(q===1?1.5:.7))%1;C.fillStyle=['#ff9838','#dfe8ff','#ffb7d4','#8fe0a0'][q%4];C.beginPath();C.arc(wx+rnd(i*7)*ww+20*Math.sin(t*4+i),wy+u*wh,5,0,7);C.fill()}C.restore();C.fillStyle='#4b4263';C.fillRect(wx+ww/2-6,wy,12,wh);C.fillRect(wx,wy+wh/2-6,ww,12);
 if(an>0){C.save();C.globalAlpha*=an;for(let i=0;i<12;i++){const x=-20+i*102,y=440+34*Math.sin(i*1.05)**2;C.fillStyle='#2a2440';C.fillRect(x-60,y-14,104,4);E.lueur(x,y+6,60,'#ffc46b',.6);C.fillStyle='#ffe9b0';C.beginPath();C.arc(x,y+4,9,0,7);C.fill()}
  for(const[x,y,w,h]of[[860,1290,190,110],[880,1190,150,100],[895,1105,112,85]].map(a=>a)){boite(x+80*(1-outBack(an)),y,w,h,6,'#c9955f');C.fillStyle='#a9743f';C.fillRect(x+w/2-10,y,20,h)}C.restore()}};
const table=(an)=>{const C=E.C;for(const x of[300,760]){boite(x,TY+20,24,SOL-TY-24,4,mix('#5b4a5e','#8a5f43',an))}boite(232,TY,616,30,8,mix('#7d6a80','#c08a5e',an));C.fillStyle='rgba(255,255,255,.2)';C.fillRect(238,TY+3,604,5)};
const D=P.debout;
window.FILM={duree:21.2,bpm:92,couverture:.9,ambiance:{racine:48,style:'piano',creux:[10.9,TOURNE]},
sons:[{t:0,type:'choc',g:.9},...[.02,.14,.26,.38,.5,.62].map(t=>({t,type:'souffle',g:.35})),{t:.8,type:'choc',g:.5},{t:RIT,type:'pop',g:.45},{t:QUI,type:'pop',g:.4},{t:GARDE,type:'souffle',g:.45},{t:GARDE+.5,type:'pose',g:.4},{t:AN,type:'souffle',g:.5},...[0,.3,.6,.9].map(d=>({t:AN+d,type:'tic',g:.55})),{t:VIENT,type:'cloche',g:.35},...[8.1,8.4,8.7,9].map(t=>({t,type:'pas',g:.4})),{t:DEM,type:'pop',g:.35},{t:SORT,type:'souffle',g:.5},{t:VOIT,type:'pose',g:.9},{t:TOURNE,type:'souffle',g:.6},{t:DOS,type:'choc',g:.7},{t:DOS+.04,type:'cloche',g:.8},{t:DEUX,type:'cloche',g:.4},{t:MAIN+.45,type:'choc',g:.55},{t:FIN,type:'choc',g:.7},{t:QUEST,type:'pop',g:.4}],
dessine(t){const X=E.X,an=S(seg(t,AN+.5,VIENT+.2)),q=t<.9?Math.exp(-t*5):Math.exp(-Math.max(0,t-DOS)*6)*(t>=DOS)*.7;
 E.fond(mix('#565199','#b0705a',an),mix('#1d1d42','#3a2438',an));X.save();
 const z1=1-S(seg(t,2.5,3.1)),zd=S(seg(t,TOURNE-.1,DOS+.5))*(1-S(seg(t,MAIN-.55,MAIN))),zs=S(seg(t,10.6,11.3))*(1-S(seg(t,TOURNE-.1,TOURNE+.3))),z=1.13+.15*z1+.20*zd+.06*zs,px=540,py=1010-70*z1-75*zd;
 X.translate(540+Math.sin(t*90)*11*q,1010+Math.cos(t*73)*9*q);X.scale(z,z);X.translate(-px,-py);
 E.panneau(-200,-60,1480,2100,SOL,()=>{const C=E.C;piece(t,an);E.projecteur(540,-120,SOL+20,760,mix('#b9c4ff','#ffd29a',an),.20);
  // --- BLEU
  const sh=Math.abs(Math.sin(t*13))*.02;let xb=lerp(226,206,S(seg(t,RIT-.9,RIT-.2))),pb,hb,voila=true;const grib=lerp(.30,1,seg(t,0,.85));
  // feuille : tenue par ORANGE, rangée, ressortie, retournée
  let fx=FX+12,fy=FY,fe=1,fr=.05+.03*Math.sin(t*40)*Math.max(0,1-t),tour=0,pl=S(seg(t,GARDE,GARDE+.5)),vue=true;
  if(t>GARDE-.1){const k=S(seg(t,GARDE-.1,GARDE+.55));fx=lerp(FX+12,800,k);fy=lerp(FY,1010,k);fe=lerp(1,.30,k);fr=lerp(.05,-.12,k)}
  if(t>AN+.45)vue=false;
  if(t>SORT){vue=true;const k=outBack(seg(t,SORT,VOIT));fx=lerp(800,FX,k);fy=lerp(1030,FY-6,k);fe=lerp(.2,1.0,k);fr=lerp(-.5,-.03,k);tour=S(seg(t,TOURNE,DOS));if(t>DOS)fr=.02*Math.sin(t*1.6)}
  if(t>MAIN-.5){const k=S(seg(t,MAIN-.5,MAIN+.1));fy=lerp(FY-6,640,k);fe=lerp(1,.74,k)}
  if(t<1.1){pb={...D,hx:.02,lean:.16,head:.05,m1:[.38,.58],m2:[-.06,.42]};hb={bouche:1,sourcils:.9,parle:rire(t)*.7}}
  else if(t<AN+.6){pb=mel({...D,lean:-.10+sh,head:-.22+sh*3,m1:[.17,.47+sh],m2:[.13,.45+sh]},{...P.tend,lean:.06,head:-.04,m1:[.33,.66]},S(seg(t,QUI-.15,QUI+.1))*(1-S(seg(t,4.6,4.9))));hb={bouche:1,sourcils:-.3,parle:t<QUI?rire(t):parle(t,QUI,4.5)||rire(t)*.6}}
  else if(t<VIENT){voila=false}
  else{const k=out(seg(t,VIENT,VIENT+1.1));xb=lerp(-160,200,k);pb=k<.97?{...P.marche((t-VIENT)*2,{amp:.13}),head:.35}:{...P.abattu,lean:.16,head:.34};hb={bouche:-.5,sourcils:-.8,parle:parle(t,DEM,10.6)};
   pb=mel(pb,{...D,lean:.06,head:.02,m1:[.16,.48]},S(seg(t,DEM-.15,DEM+.1))*(1-S(seg(t,10.7,11))));
   if(t>VOIT)pb=mel(pb,{...P.abattu,lean:.24,head:.62},S(seg(t,VOIT,VOIT+.35)));
   if(t>DOS){pb=mel({...P.abattu,lean:.24,head:.62},{...D,lean:.10,head:-.10,m1:[.20,.52],m2:[.14,.48]},S(seg(t,DOS+.1,DOS+.5)));hb={bouche:t<DEUX?-.2:.9,sourcils:-.9,parle:t<DOS+1.2&&t>DOS+.2?.5:0}}
   if(t>MAIN-.3){const m=S(seg(t,MAIN-.1,MAIN+.45));xb=lerp(200,368,m);pb=mel(pb,{...P.tend,lean:.06,head:-.05,m1:[.30,.60]},m);hb={bouche:1,sourcils:-.3}}}
  let rb=null;if(voila)rb=E.perso(xb,SOL,T,BLEU,pb,{dir:1,...hb,clin:Math.sin(t*2+1)>.985||(t>VOIT+.3&&t<TOURNE)?1:0});
  // --- ORANGE
  let xo=866,po={...D,lean:.06,head:.05,m1:[.24,.60],m2:[.22,.52]},ho={bouche:-.5,sourcils:-.8};
  if(t<1.1)po={...po,lean:-.05,head:-.08};else if(t<GARDE)po=mel(po,{...po,lean:.12,head:.38},S(seg(t,1.1,1.6)));
  else if(t<AN+.5){po=mel({...po,lean:.12,head:.38},{...D,lean:0,head:-.02,m1:[.12,.62],m2:[.10,.56]},S(seg(t,GARDE,GARDE+.5)));ho={bouche:-.1,sourcils:.9}}
  else if(t<SORT-.35){po={...D,lean:0,head:-.05,m1:[.20,.46+.03*Math.sin(t*6)],m2:[.16,.44-.03*Math.sin(t*6)]};ho={bouche:t<9?.6:0,sourcils:.3}}
  else{po=mel({...D,m1:[.02,.44]},{...D,lean:.08,head:0,m1:[.24,.60],m2:[.22,.50]},S(seg(t,SORT-.3,SORT+.3)));ho={bouche:t<DOS?-.1:.9,sourcils:t<DOS?.5:-.2}
   if(t>MAIN-.3){const m=S(seg(t,MAIN-.1,MAIN+.45));xo=lerp(866,712,m);po=mel(po,{...P.tend,lean:.06,head:-.05,m1:[.30,.60]},m);ho={bouche:1,sourcils:-.3}}}
  const ro=E.perso(xo,SOL,T,ORANGE,po,{dir:-1,...ho,clin:Math.sin(t*2.3)>.985?1:0});
  table(an);
  if(t>=DOS)E.lueur(fx,fy,420,'#ffcf7a',.55*S(seg(t,DOS,DOS+.3)));
  if(vue){const p=feuille(t,fx,fy,fe,fr,tour,grib,pl);
   if(t<1.1){const C=E.C,u=S(seg(t,.9,1.1)),m=rb.main;let gx=lerp(p[0],m[0],u),gy=lerp(p[1],m[1]-50,u);for(const[w,c]of[[26,'#0a0c15'],[17,ROUGE]]){C.strokeStyle=c;C.lineWidth=w;C.lineCap='round';C.beginPath();C.moveTo(gx,gy);C.lineTo(m[0],m[1]);C.stroke()}}
   // pouces par-dessus la feuille
   if(t<GARDE||(t>VOIT&&t<MAIN-.5)){C.fillStyle='#0a0c15';const hx=fx+FW/2*fe*Math.max(.1,Math.abs(Math.cos(Math.PI*tour)));C.beginPath();C.arc(hx,fy+70,29,0,7);C.fill();C.fillStyle=ORANGE;C.beginPath();C.arc(hx,fy+70,23,0,7);C.fill()}}
  if(t>MAIN+.4){const u=seg(t,MAIN+.45,MAIN+1);if(u<1)for(let i=0;i<12;i++){const a=i/12*6.28,C=E.C;C.strokeStyle=`rgba(255,226,150,${1-u})`;C.lineWidth=8;C.lineCap='round';C.beginPath();C.moveTo(540+Math.cos(a)*(40+70*out(u)),1062+Math.sin(a)*(40+70*out(u)));C.lineTo(540+Math.cos(a)*(60+120*out(u)),1062+Math.sin(a)*(60+120*out(u)));C.stroke()}}
  if(rb){E.bulle('Tu te prends pour qui ?',rb.tete[0]+85,rb.tete[1]-165,ap(t,QUI,4.85),{col:'#cfe3ff',sz:50});E.bulle('Tu recrutes ?',rb.tete[0]+40,rb.tete[1]-78,ap(t,DEM,SORT-.2),{col:'#cfe3ff',sz:50});
   if(t>1.2&&t<QUI-.1)for(let i=0;i<3;i++){const u=((t-1.2)*.9+i/3)%1;ecrit('HA',rb.tete[0]+70+i*40+30*u,rb.tete[1]-90-90*u,46,`rgba(207,227,255,${Math.sin(Math.PI*u)})`,-.15+.2*i)}}
 },.14);
 X.restore();
 {const g=X.createLinearGradient(0,0,0,500);g.addColorStop(0,'rgba(7,9,20,.86)');g.addColorStop(.75,'rgba(7,9,20,.5)');g.addColorStop(1,'rgba(7,9,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,500)}
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,QUI-.05,k=>{E.texte('BLEU A RI.',540,205,128,BLANC,{k});E.texte('TROP VITE.',540,335,118,ROUGE,{k})});
 b(AN,DEM-.25,k=>E.texte('UN AN APRÈS',540,345,76,OR,{k}));
 b(FIN,99,k=>E.texte('GARDE LA FEUILLE.',540,215,104,BLANC,{k}));b(QUEST,99,k=>E.texte('Qui a rigolé de ton idée ?',540,335,62,OR,{k}));
 if(t>QUI-.03&&t<FIN-.05)E.soustitres(t,215,{sz:80,reste:.3});
 E.signature();E.grain(t)}}})();
