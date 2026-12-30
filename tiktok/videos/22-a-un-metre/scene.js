/* 22 · À un mètre : deux tunnels vus en coupe. BLEU lâche, ORANGE donne un coup de plus, puis il lui ramène sa pioche. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,rnd,P,mel,ap,mix}=E;
const T=400,H1=890,H2=1400,HT=425,MUR=720,X0=432,OR='#ffcf4a';
const JETTE=5.75,TOMBE=6.45,ASSIED=7.1,COUP=10.45,PERCE=11.35,METRE=12.7,MONTE=14.75,DONNE=16.3,FINAL=18.4,PERCE2=18.75,QUEST=19.7;
const inn=k=>k*k*k;
const CB=[0,1.15,2.3],CO=[0,.95,1.9,2.85,3.8,4.75,5.7,6.75,7.95,COUP];
const secousse=t=>{let m=0;for(const[c,g]of[[0,1],[.95,.3],[1.15,.3],[1.9,.35],[2.3,.35],[TOMBE,.6],[COUP,.7],[PERCE,1],[FINAL,.8],[PERCE2,1]])if(t>=c)m=Math.max(m,g*Math.exp(-(t-c)*8));return m};
/* pioche : m = mains, a = angle du manche (0 = devant, 90 = en haut), dir = sens */
const pioche=(x,y,a,dir=1,k=1)=>{const C=E.C;C.save();C.translate(x,y);C.scale(dir*k,k);C.rotate(-a);C.lineCap=C.lineJoin='round';
 for(const[w,c]of[[25,'#0a0c15'],[14,'#b67a45']]){C.beginPath();C.moveTo(-42,0);C.lineTo(138,0);C.lineWidth=w;C.strokeStyle=c;C.stroke()}
 C.strokeStyle='rgba(255,226,180,.5)';C.lineWidth=3;C.beginPath();C.moveTo(-38,-4);C.lineTo(118,-4);C.stroke();
 const f=()=>{C.beginPath();C.moveTo(108,-78);C.quadraticCurveTo(152,-40,150,0);C.quadraticCurveTo(152,40,106,82);C.quadraticCurveTo(126,36,124,0);C.quadraticCurveTo(126,-36,108,-78);C.closePath()};
 f();C.lineWidth=13;C.strokeStyle='#0a0c15';C.stroke();C.fillStyle='#cdd6ee';C.fill();C.fillStyle='#8792b8';C.beginPath();C.moveTo(124,0);C.quadraticCurveTo(126,36,106,82);C.quadraticCurveTo(136,38,137,0);C.fill();C.restore()};
/* un coup : lève, frappe, rebondit */
const HAUT={hx:-.06,hy:.42,lean:-.10,head:-.05,m1:[.05,.71],m2:[.02,.66],p1:[.12,0],p2:[-.14,0]},BAS={hx:.02,hy:.37,lean:.34,head:-.10,m1:[.38,.47],m2:[.30,.47],p1:[.16,0],p2:[-.18,0]};
const frappe=(t,L,lent=0)=>{let k=0;for(const c of L){k=Math.max(k,S(seg(t,c-.62-lent,c-.16))*(1-inn(seg(t,c-.16,c))))}return{p:mel(BAS,HAUT,k),a:lerp(-.10,1.95,k)}};
/* roche en couches */
const roche=()=>{const C=E.C;const g=C.createLinearGradient(0,350,0,1500);g.addColorStop(0,'#4c4678');g.addColorStop(.5,'#3d3966');g.addColorStop(1,'#2a2748');C.fillStyle=g;C.fillRect(-500,380,2100,1700);
 for(let i=0;i<9;i++){C.fillStyle=i%2?'rgba(255,255,255,.028)':'rgba(0,0,0,.10)';C.beginPath();C.moveTo(-500,420+i*150);for(let x=-500;x<1650;x+=70)C.lineTo(x,420+i*150+22*Math.sin(x*.006+i*1.7)+10*rnd(x+i));for(let x=1650;x>-550;x-=70)C.lineTo(x,482+i*150+20*Math.sin(x*.005+i));C.fill()}
 for(let i=0;i<120;i++){const x=-300+1700*rnd(i*3.3),y=430+1200*rnd(i*7.1),r=7+22*rnd(i*5);C.fillStyle=i%3?'rgba(120,114,170,.22)':'rgba(8,8,20,.34)';C.beginPath();for(let j=0;j<6;j++){const a=j/6*6.28;C.lineTo(x+Math.cos(a)*r*(.7+.5*rnd(i+j)),y+Math.sin(a)*r*(.55+.4*rnd(i*2+j)))}C.fill()}
 // surface
 C.fillStyle='#565084';C.beginPath();C.moveTo(-500,380);for(let x=-500;x<1650;x+=60)C.lineTo(x,384+9*Math.sin(x*.02));C.lineTo(1650,398);C.lineTo(-500,398);C.fill()};
const contour=(y,x1)=>{const C=E.C,h=y-HT;C.beginPath();C.moveTo(-300,h+14);for(let x=-260;x<x1-30;x+=62)C.lineTo(x,h+13*(rnd(x*1.3+y)-.5)*2);C.lineTo(x1-18,h+26);for(let i=1;i<7;i++)C.lineTo(x1+14*(rnd(i*4.4+y)-.5)*2,h+26+i*(HT-26)/7);C.lineTo(x1-6,y);C.lineTo(-300,y);C.closePath()};
const PIED=[230,1010];
const tunnel=(t,y,x1,li,or)=>{const C=E.C,h=y-HT;C.save();contour(y,x1);C.lineWidth=16;C.strokeStyle='#0b0a18';C.lineJoin='round';C.stroke();const g=C.createLinearGradient(0,h,0,y);g.addColorStop(0,mix('#1e1a38','#5a3a22',or));g.addColorStop(1,mix('#332c55','#9a6530',or));C.fillStyle=g;C.fill();C.clip();
 for(let i=0;i<26;i++){C.fillStyle='rgba(0,0,0,.16)';C.beginPath();C.ellipse(-100+rnd(i*3+y)*900,h+30+rnd(i*5+y)*330,30+40*rnd(i),14+18*rnd(i*2),rnd(i)*3,0,7);C.fill()}
 // étais en bois
 for(const x of[262,610]){C.fillStyle='#0b0a18';C.fillRect(x-17,h,34,HT);C.fillStyle='#6b4a35';C.fillRect(x-12,h,24,HT);C.fillStyle='rgba(255,215,160,.16)';C.fillRect(x-12,h,6,HT)}
 C.fillStyle='#0b0a18';C.fillRect(236,h+10,400,34);C.fillStyle='#7a543b';C.fillRect(240,h+14,392,25);
 // lampe qui tremble à chaque coup
 const q=secousse(t),a=.10*Math.sin(t*2.1+y)+.45*q*Math.sin(t*24);C.save();C.translate(436,h+38);C.rotate(a);C.strokeStyle='#0b0a18';C.lineWidth=5;C.beginPath();C.moveTo(0,0);C.lineTo(0,34);C.stroke();C.fillStyle='#0b0a18';C.beginPath();C.roundRect(-19,32,38,46,9);C.fill();C.fillStyle=mix('#5a4a3a','#ffe2a0',li);C.beginPath();C.roundRect(-13,38,26,34,6);C.fill();C.restore();
 E.lueur(436+Math.sin(-a)*60,h+92,330,'#ffc27a',.50*li*(1-.25*q));if(or>0)E.lueur(x1+30,y-HT/2,620,'#ffb84a',.75*or);C.restore()};
/* puits et échelle à gauche, qui relient les deux tunnels */
const puits=()=>{const C=E.C;C.fillStyle='#0b0a18';C.fillRect(42,H1-6,182,H2-HT-H1+34);C.fillStyle='#1c1932';C.fillRect(52,H1-8,162,H2-HT-H1+40)};
const echelle=()=>{const C=E.C;for(const[w,c]of[[18,'#0b0a18'],[9,'#9c6d46']]){C.strokeStyle=c;C.lineWidth=w;C.lineCap='round';C.beginPath();for(const x of[88,178]){C.moveTo(x,H1-120);C.lineTo(x,H2-6)}for(let y=H1-85;y<H2-20;y+=52){C.moveTo(88,y);C.lineTo(178,y)}C.stroke()}};
/* le filon : cristaux dorés, un mètre derrière la paroi */
const cristal=(x,y,l,w,a,b)=>{const C=E.C;C.save();C.translate(x,y);C.rotate(a);C.beginPath();C.moveTo(-w,0);C.lineTo(-w,-l*.7);C.lineTo(0,-l);C.lineTo(w,-l*.7);C.lineTo(w,0);C.closePath();C.lineWidth=9;C.strokeStyle='#3b1f0a';C.lineJoin='round';C.stroke();C.fillStyle=mix('#d98a1e','#ffcf4a',b);C.fill();C.fillStyle=mix('#ffc94f','#fff6d0',b);C.beginPath();C.moveTo(-w,0);C.lineTo(-w,-l*.7);C.lineTo(0,-l);C.lineTo(-w*.1,-l*.62);C.lineTo(-w*.1,0);C.fill();C.restore()};
const filon=(t,k)=>{if(k<=0)return;const C=E.C;C.save();C.globalAlpha*=k;C.beginPath();C.moveTo(840,440);for(let i=0;i<=12;i++)C.lineTo(838+26*Math.sin(i*1.9),440+i*82);for(let i=12;i>=0;i--)C.lineTo(1400,440+i*82);C.closePath();C.fillStyle='#4a2a16';C.lineWidth=12;C.strokeStyle='#0b0a18';C.stroke();C.fill();E.lueur(960,H1-200,330,'#ffb030',.6);E.lueur(960,H2-200,360,'#ffb030',.75);
 for(let i=0;i<26;i++){const y=500+i*37;cristal(905+130*rnd(i*3.7),y,58+58*rnd(i*2.2),14+12*rnd(i*9),(rnd(i*5)-.5)*2.3-.35,.5+.5*Math.sin(t*3+i*1.7))}C.restore();
 for(let i=0;i<9;i++){const s=Math.max(0,Math.sin(t*2.6+i*2.1))*k,x=880+160*rnd(i*8),y=500+rnd(i*6)*880;if(s<.2)continue;C.fillStyle='#fffbe6';C.beginPath();for(let j=0;j<8;j++){const r=(j%2?4:22)*s,a=j*Math.PI/4;C.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r)}C.fill()}};
const fissures=(t,y,t0,t1)=>{const k=S(seg(t,t0,t0+.55));if(k<=0||t>t1)return;const C=E.C;C.save();E.lueur(MUR,y-190,190*k,'#ffc23a',.9*k);for(let i=0;i<6;i++){const a=-1.35+i*.52+Math.PI*(i%2?0:0);C.beginPath();C.moveTo(MUR-4,y-190);for(let j=1;j<5;j++)C.lineTo(MUR+Math.cos(a)*j*30*k+10*(rnd(i+j)-.5),y-190+Math.sin(a)*j*42*k+22*(rnd(i*3+j)-.5));C.lineWidth=9;C.strokeStyle='#ffb52e';C.stroke();C.lineWidth=4;C.strokeStyle='#fff4c4';C.stroke()}C.restore()};
const eclats=(t,y,L,big)=>{const C=E.C;for(const c of L){const u=(t-c)/.75;if(u<0||u>1)continue;const n=big?30:9;for(let i=0;i<n;i++){const a=Math.PI*(.62+.76*rnd(i+c*3)),d=(big?330:120)*(.35+.65*rnd(i*3+c))*out(u),s=(big?17:9)*(.5+rnd(i*7))*(1-u*.5);C.save();C.translate(MUR-10+Math.cos(a)*d,y-190-Math.sin(a)*d*.75+u*u*(big?260:190));C.rotate(u*7*(rnd(i)-.5));C.globalAlpha*=1-u*u;C.fillStyle=big&&i%3===0?'#ffd15a':i%2?'#7d77ad':'#544e80';C.fillRect(-s,-s*.7,2*s,1.4*s);C.restore()}}};
const parle=(t,a,b)=>t>a&&t<b?.35+.65*Math.abs(Math.sin(t*15)):0;
const ASSIS=P.assisBas(.07);
window.FILM={duree:21.4,bpm:84,couverture:1.3,ambiance:{racine:46,style:'piano',creux:[COUP+.05,PERCE]},
sons:[...[0,.95,1.15,1.9,2.3,2.85,3.8,4.75,5.7,6.75,7.95].map((c,i)=>({t:c,type:'choc',g:i===0?.6:c<3?.42:.24})),{t:3.35,type:'pop',g:.4},{t:JETTE-.05,type:'souffle',g:.45},{t:TOMBE,type:'pose',g:.9},{t:TOMBE+.02,type:'tic',g:.8},{t:COUP-.3,type:'souffle',g:.5},{t:COUP,type:'choc',g:1},{t:COUP+.35,type:'tic',g:.5},{t:COUP+.6,type:'tic',g:.6},{t:PERCE,type:'choc',g:1},{t:PERCE+.05,type:'cloche',g:.7},{t:PERCE+.35,type:'cloche',g:.35},{t:METRE,type:'pop',g:.5},...[0,.22,.44,.66].map(d=>({t:MONTE+d,type:'pas',g:.5})),{t:DONNE,type:'pop',g:.45},{t:FINAL-.3,type:'souffle',g:.5},{t:FINAL,type:'choc',g:.8},{t:PERCE2,type:'choc',g:.8},{t:PERCE2+.05,type:'cloche',g:.6},{t:QUEST,type:'pop',g:.4}],
dessine(t){const X=E.X,q=t<.02?1:secousse(t),l2=S(seg(t,PERCE,PERCE+.5)),l1=S(seg(t,PERCE2,PERCE2+.4)),lum=Math.max(l2*.6,l1),vf=S(seg(t,PERCE+.05,PERCE+.9));
 E.fond(mix('#232c5c','#5a3b35',lum),mix('#0b0e1c','#1d1218',lum));X.save();
 const r0=S(seg(t,2.2,3.0)),zb=S(seg(t,4.9,5.5))*(1-S(seg(t,TOMBE+.1,ASSIED))),zo=S(seg(t,ASSIED,8.4))*(1-S(seg(t,PERCE,PERCE+.8))),zm=S(seg(t,METRE-.2,METRE+.5))*(1-S(seg(t,MONTE,MONTE+.7))),zd=S(seg(t,DONNE-.6,DONNE))*(1-S(seg(t,FINAL-.9,FINAL-.2)));
 const zf=S(seg(t,PERCE2+.1,PERCE2+.9)),z=lerp(1.34,1.05,r0)+.16*zf+.20*zb+.30*zo+.26*zm+.22*zd,k0=1-r0,px=540+k0*70+(-60)*zb+60*zo+130*zm-130*zd-50*zf,py=960+k0*-40-130*zb+185*zo-175*zm-160*zd-20*r0*(1-zf)-110*zf;
 X.translate(540+Math.sin(t*88)*12*q,lerp(960,1010,Math.max(zo,zb*.4,zm,zd))+Math.cos(t*71)*9*q);X.scale(z,z);X.translate(-px,-py);
 // ciel nocturne au-dessus du sol
 for(let i=0;i<26;i++){X.globalAlpha=.25+.4*rnd(i*3);X.fillStyle='#fff';X.beginPath();X.arc(-200+rnd(i)*1500,-250+rnd(i*5)*600,1.6+1.8*rnd(i*7),0,7);X.fill()}X.globalAlpha=1;
 roche();filon(t,vf);puits();
 const ouv2=S(seg(t,PERCE,PERCE+.18)),ouv1=S(seg(t,PERCE2,PERCE2+.18));
 tunnel(t,H1,lerp(MUR,838,ouv1),.95,Math.max(l1,.0));tunnel(t,H2,lerp(MUR,838,ouv2),.95-.25*S(seg(t,ASSIED,9)),l2);echelle();
 fissures(t,H2,COUP,PERCE);fissures(t,H1,FINAL,PERCE2);
 // « 1 mètre » : ce qui restait à creuser
 const km=ap(t,METRE,DONNE-.5);if(km>0){const C=E.C,y=H1-300;C.save();C.globalAlpha*=Math.min(1,km);C.strokeStyle='#fff';C.lineWidth=7;C.lineCap='round';C.setLineDash([]);C.beginPath();C.moveTo(MUR+6,y);C.lineTo(832,y);C.moveTo(MUR+6,y-24);C.lineTo(MUR+6,y+24);C.moveTo(832,y-24);C.lineTo(832,y+24);C.stroke();C.restore();E.pastille('1 MÈTRE',776,y-66,OR,{sz:40,k:km})}
 // --- BLEU, en haut
 const marcheG=S(seg(t,TOMBE-.1,ASSIED)),retour=S(seg(t,DONNE+.75,FINAL-.75));let xb=X0,db=1,pb,ab=null,hb={bouche:-.2,sourcils:.3};
 if(t<JETTE-.4){const f=frappe(t,CB,.2);pb=f.p;ab=f.a;if(t>2.6){const k=S(seg(t,2.6,3.0));pb=mel(pb,{...P.abattu,m1:[.24,.40],m2:[.20,.38]},k);ab=lerp(ab,-.75,k);hb={bouche:-.7,sourcils:-.6}}}
 else if(t<TOMBE-.1){const k=S(seg(t,JETTE-.4,JETTE-.08)),u=S(seg(t,JETTE-.08,JETTE+.15));db=-1;pb=mel(mel(P.abattu,{...HAUT,m1:[-.10,.72],m2:[-.12,.68]},k),{...P.lance,m1:[.33,.52]},u);ab=t<JETTE+.02?lerp(-.6,1.9,k):null;hb={bouche:-.8,sourcils:.9}}
 else if(t<DONNE+.75){db=-1;xb=lerp(X0,372,marcheG);const as=S(seg(t,ASSIED-.15,ASSIED+.3));pb=mel(P.marche((t-TOMBE)*2,{amp:.12,penche:.18}),ASSIS,as);hb={bouche:-.9,sourcils:-1};
  if(t>DONNE-.55){const k=S(seg(t,DONNE-.55,DONNE-.2));pb=mel(ASSIS,{...ASSIS,lean:.12,head:-.25,m1:[.24,.18]},k);hb={bouche:-.2,sourcils:-.7}}
  if(t>DONNE+.1){const k=S(seg(t,DONNE+.1,DONNE+.6));pb=mel({...ASSIS,lean:.12,head:-.25,m1:[.24,.18]},{...P.debout,m1:[.30,.50],m2:[.24,.46],lean:.06},k);hb={bouche:.5,sourcils:.2};if(k>.75)ab=1.25}}
 else{db=1;xb=lerp(372,X0,retour);const f=frappe(t,[FINAL]);pb=retour<1&&t<FINAL-.75?mel({...P.marche((t-DONNE)*2.4,{amp:.12}),m1:[.24,.52],m2:[.20,.48]},f.p,S(seg(t,FINAL-.9,FINAL-.75))):f.p;ab=t<FINAL-.75?lerp(1.25,f.a,S(seg(t,FINAL-.95,FINAL-.75))):f.a;hb={bouche:.2,sourcils:1};
  if(t>PERCE2){const k=S(seg(t,PERCE2+.1,PERCE2+.45));pb=mel(BAS,{...P.victoire,hy:.43+.02*Math.abs(Math.sin(t*7)),m1:[.17,1.00],m2:[-.17,1.00]},k);ab=k>.2?null:ab;hb={bouche:1,sourcils:-.3}}}
 // --- ORANGE, en bas puis en haut
 let xo=X0,yo=H2,dO=1,po,ao=null,ho={bouche:-.2,sourcils:.8},deux=false;
 if(t<PERCE+.25){const f=frappe(t,CO,t>6?.12:0);po=f.p;ao=f.a;if(t>8.15&&t<COUP-.75){const k=S(seg(t,8.15,8.6))*(1-S(seg(t,COUP-1.0,COUP-.75)));const s=.012*Math.sin(t*9);po=mel(po,{...P.abattu,hy:.42+s,lean:.34,head:.30,m1:[.25,.36],m2:[.20,.34]},k);ao=lerp(ao,-.75,k);ho={bouche:-.6,sourcils:-.7}}if(t>9.55)ho={bouche:-.1,sourcils:1};if(t>COUP+.35)ho={bouche:-.1,sourcils:-.5}}
 else if(t<13.3){const k=S(seg(t,PERCE+.25,PERCE+.6));po=mel(BAS,{...P.debout,lean:-.12,head:-.20,m1:[.16,.52],m2:[-.12,.50]},k);ho={bouche:1,sourcils:-.6}}
 else if(t<MONTE+1.35){dO=-1;const a=S(seg(t,13.4,14.45)),m=S(seg(t,MONTE,MONTE+.75)),s=S(seg(t,MONTE+.75,MONTE+1.35));xo=lerp(X0,142,a);yo=lerp(H2,H1,m);po=mel(P.marche((t-13.4)*2.1,{amp:.14}),{...P.debout,m1:[.10,.66+.10*Math.sin(t*16)],m2:[.08,.60-.10*Math.sin(t*16)],p1:[.05,.05+.05*Math.sin(t*16)],p2:[.02,.05-.05*Math.sin(t*16)]},S(seg(t,MONTE-.05,MONTE+.1))*(1-S(seg(t,MONTE+.72,MONTE+.85))));if(m>=1){dO=1;xo=lerp(142,176,s)}ho={bouche:.2,sourcils:.8};if(a>.98)deux=true}
 else{xo=176;yo=H1;const k=S(seg(t,DONNE-.3,DONNE));po=mel({...P.debout,m1:[.14,.46]},{...P.tend,m1:[.33,.54]},k*(1-S(seg(t,DONNE+.6,DONNE+.9))));ho={bouche:.8,sourcils:-.1};if(t<DONNE+.42)ao=1.25;if(t>PERCE2)po=mel(po,{...P.victoire,hy:.43+.02*Math.abs(Math.sin(t*7+1)),m1:[.17,1.00],m2:[-.17,1.00]},S(seg(t,PERCE2+.1,PERCE2+.4)))}
 E.panneau(-500,-200,1700,2200,H2,()=>{const C=E.C;
  const rb=E.perso(xb,H1,T,mix(BLEU,'#5a78ab',t>JETTE&&t<DONNE?.35:0),pb,{dir:db,...hb,parle:parle(t,3.35,4.4),clin:Math.sin(t*2.3+1)>.985?1:0});
  if(ab!=null){pioche(rb.main[0],rb.main[1],ab,db)}
  // la pioche jetée : rebondit dans le puits, atterrit en bas
  if(t>=JETTE+.02&&t<14.45){const u=seg(t,JETTE+.02,JETTE+.28),v=seg(t,JETTE+.28,TOMBE);let x=lerp(330,150,u),y=lerp(H1-290,H1-170,u)-40*Math.sin(u*3.14),a=1.9+u*4;if(v>0){x=lerp(150,132,v);y=lerp(H1-170,H2-42,v*v);a=5.9+v*3.6}if(t>TOMBE){const w=t-TOMBE,b=Math.exp(-w*7);y=H2-26-60*b*Math.abs(Math.sin(w*12));a=lerp(9.5,9.52,1)+.25*b*Math.sin(w*30);x=150}pioche(x,y,a,1)}
  const ro=E.perso(xo,yo,T,ORANGE,po,{dir:dO,...ho,parle:parle(t,DONNE,DONNE+.7),clin:t>8.4&&t<9.4?.75:Math.sin(t*2)>.985?1:0});
  if(ao!=null)pioche(ro.main[0],ro.main[1],ao,dO);if(deux)pioche(xo-20,ro.main[1]+30,1.4,1);
  eclats(t,H1,CB,0);eclats(t,H2,CO.slice(0,-1),0);eclats(t,H2,[COUP],0);eclats(t,H2,[PERCE],1);eclats(t,H1,[PERCE2],1);
  // gouttes de sueur
  if(t<9.4)for(let i=0;i<4;i++){const u=((t*1.1+i*.27)%1);C.fillStyle=`rgba(190,225,255,${.8*(1-u)})`;C.beginPath();C.arc(ro.tete[0]-34-26*u,ro.tete[1]-10+60*u*u+i*5,5,0,7);C.fill()}
  E.bulle('Y’a rien ici.',rb.tete[0]-10,rb.tete[1]-70,ap(t,3.35,5.15),{col:'#cfe3ff',sz:50});E.bulle('Tiens. T’y étais presque.',ro.tete[0]+12,ro.tete[1]-66,ap(t,DONNE-.05,FINAL-.75),{sz:44});
 },.10);
 X.restore();
 for(const c of[PERCE,PERCE2]){const fl=Math.max(0,1-Math.abs(t-c-.05)*4);if(fl>0){X.fillStyle=`rgba(255,236,190,${.65*fl})`;X.fillRect(0,0,1080,1920)}}
 {const g=X.createLinearGradient(0,0,0,480);g.addColorStop(0,'rgba(7,9,20,.86)');g.addColorStop(.75,'rgba(7,9,20,.55)');g.addColorStop(1,'rgba(7,9,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,480)}
 const b=(a,c,f)=>E.bloc(t,a,c,f);
 b(0,3.1,k=>{E.texte('100 jours à creuser.',540,195,68,BLANC,{k});if(t>2.44)E.texte('Rien.',540,320,120,OR,{k:outBack(seg(t,2.44,2.66))});else E.texte('L’un des deux va lâcher.',540,310,82,OR,{k})});
 b(FINAL,99,k=>E.texte('ENCORE UN COUP.',540,215,112,BLANC,{k}));b(QUEST,99,k=>E.texte('Envoie-la à celui qui veut lâcher.',540,335,56,OR,{k}));
 if(t>3.08&&t<FINAL-.05)E.soustitres(t,215,{sz:80,reste:.3});
 E.signature();E.grain(t)}}})();
