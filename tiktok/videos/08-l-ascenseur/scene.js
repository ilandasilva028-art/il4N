/* 08 · L'ascenseur : Bleu attend qu'il remarche, Orange monte à pied. L'ascenseur repart, le double… et retombe en panne. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,rnd,P,mel}=E;
const T=210,FH=300,NB=7,XG=520,XD=950,XA=250,ROUGE='#ff5a4f';
const DING=9.1,PART=10.05,STOP=11.3,HAUT=6.07,ARR=13.05;
const cle=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],seg(t,k[i-1][0],k[i][0]));return k[k.length-1][1]};
const hO=t=>cle(t,[[0,0],[1.35,0],[5.5,3.42],[6.6,3.7],[8.9,4.6],[9.9,4.72],[11.15,4.72],[ARR,7]]);
const jour=t=>Math.round(cle(t,[[0,1],[1.35,1],[5.5,30],[6.6,38],[8.9,62],[11.15,64],[ARR,100]]));
const posO=h=>{if(h>=NB)return{x:XD,y:-FH*NB,s:-1,pente:0};const f=Math.floor(h),k=h-f,s=f%2?-1:1;return{x:s>0?lerp(XG,XD,k):lerp(XD,XG,k),y:-FH*h,s,pente:1}};
const cab=t=>t<PART?0:HAUT*(1-Math.pow(1-seg(t,PART,STOP),1.25));
const volee=(f,av)=>{const C=E.C,n=10,s=f%2?-1:1,x0=s>0?XG:XD,y0=-FH*f,dx=s*(XD-XG)/n,dy=FH/n;C.beginPath();C.moveTo(x0-s*34,y0);C.lineTo(x0,y0);for(let i=0;i<n;i++){C.lineTo(x0+dx*i,y0-dy*(i+1));C.lineTo(x0+dx*(i+1),y0-dy*(i+1))}const x1=x0+dx*n,y1=y0-FH;C.lineTo(x1+s*34,y1);C.lineTo(x1+s*34,y1+24);C.lineTo(x1,y1+24);C.lineTo(x0+s*24,y0+24);C.lineTo(x0-s*34,y0+24);C.closePath();
 C.fillStyle=s>0?'#4a5680':'#38426a';C.strokeStyle='#0a0c15';C.lineWidth=7;C.lineJoin='round';C.stroke();C.fill();
 C.strokeStyle=s>0?'#a9b8ea':'#7f8dc0';C.lineWidth=4;C.beginPath();for(let i=0;i<n;i++){C.moveTo(x0+dx*i,y0-dy*(i+1));C.lineTo(x0+dx*(i+1),y0-dy*(i+1))}C.stroke()};
const panne=(x,y,k,rot=0,cl=1)=>{const C=E.C;C.save();C.translate(x,y);C.rotate(rot);C.scale(k,k);C.globalAlpha*=cl;C.fillStyle='#0a0c15';C.beginPath();C.roundRect(-91,-29,182,58,11);C.fill();C.fillStyle=ROUGE;C.beginPath();C.roundRect(-86,-24,172,48,8);C.fill();C.font='900 31px Inter';C.letterSpacing='1px';C.textAlign='center';C.textBaseline='middle';C.fillStyle='#fff';C.fillText('EN PANNE',0,2);C.restore()};
const bulle=(s,x,y,k)=>{if(k<=0)return;const C=E.C;C.save();C.translate(x,y);C.scale(k,k);C.font='700 31px Inter';const w=C.measureText(s).width+48;C.fillStyle=BLANC;C.beginPath();C.roundRect(-46,-64,w,64,20);C.fill();C.beginPath();C.moveTo(-14,-4);C.lineTo(-8,24);C.lineTo(20,-4);C.fill();C.fillStyle='#12141f';C.textBaseline='middle';C.fillText(s,-22,-31);C.restore()};
const pas=[];for(let h=.05;h<NB;h+=.17){let a=0,b=ARR;for(let i=0;i<24;i++){const m=(a+b)/2;hO(m)<h?a=m:b=m}if(!(a>5.45&&a<6.6)&&!(a>8.9&&a<11.15))pas.push({t:+a.toFixed(3),type:'pas',g:.5})}
const HK=1.6,RW=2.05,U0=.35,V=1.15,TF=RW+(13.5-U0)/V;
const U=t=>t<HK?lerp(10.42,11.13,t/HK):t<RW?lerp(11.13,U0,S(seg(t,HK,RW))):t<TF?U0+(t-RW)*V:13.5+t-TF;
const D=u=>u<13.5?RW+(u-U0)/V:TF+u-13.5;
const FIL=[];
/* ---------- la vie de l'immeuble : une excuse par étage ---------- */
const VOISINS={1:['Reste avec nous !','#ff7fae'],2:['Encore un épisode ?','#9d8bff'],3:['Dors encore…','#4fd19a'],4:['À quoi bon ?','#8b93b5'],6:['Allez, tu y es !','#ffd166']};
const petitB=(s,x,y,k,dr)=>{if(k<=0)return;const C=E.C;C.save();C.translate(x,y);C.scale(k,k);C.font='700 34px Inter';C.letterSpacing='0px';const w=C.measureText(s).width+40,g=dr?-w+46:-46;C.fillStyle='#0a0c15';C.beginPath();C.roundRect(g-4,-64,w+8,62,20);C.fill();C.fillStyle=BLANC;C.beginPath();C.roundRect(g,-60,w,54,17);C.fill();C.beginPath();C.moveTo(-13,-8);C.lineTo(0,16);C.lineTo(13,-8);C.fill();C.fillStyle='#12141f';C.textBaseline='middle';C.fillText(s,g+20,-32);C.restore()};
const etage=(f,t,h)=>{const v=VOISINS[f],C=E.C;if(!v)return;const y=-FH*f-6,dr=f%2===0,s=dr?-1:1,x=dr?885:585,c=v[1],Q=150;
 const meuble=(col,a)=>{C.fillStyle='#0a0c15';C.beginPath();C.roundRect(a[0]-4,a[1]-4,a[2]+8,a[3]+8,a[4]+3);C.fill();C.fillStyle=col;C.beginPath();C.roundRect(...a);C.fill()};
 if(f===1){['#ffd166','#6fb0ff','#ff7a70','#54d98c','#ffd166'].forEach((k,i)=>{const a=535+i*34;E.lueur(a,y-232+Math.sin(i*1.6)*7,22,k,.5+.4*Math.sin(t*9+i*2));C.fillStyle=k;C.beginPath();C.arc(a,y-232+Math.sin(i*1.6)*7,5,0,7);C.fill()});
  const d=Math.sin(t*11);E.perso(552,y,Q,'#4fd19a',{...P.victoire,hy:.43+.02*d,m1:[.2,.9+.1*d],m2:[-.2,.6]},{dir:1,ombre:0});E.perso(622,y,Q,c,{...P.debout,hy:.43-.02*d,m1:[.22,.72],lean:.04*d},{dir:1,ombre:0})}
 if(f===2){E.lueur(800,y-70,130,'#8fc6ff',.42+.12*Math.sin(t*23));meuble('#5b4a8c',[850,y-46,104,46,12]);meuble('#6b58a3',[918,y-92,36,92,12]);E.perso(892,y-6,Q,c,{...P.assis(.24),head:.1},{dir:-1,ombre:0});meuble('#1a1f33',[770,y-84,14,62,4]);C.fillStyle='#bfe0ff';C.fillRect(784,y-80,4,54);meuble('#39456f',[764,y-20,34,20,4])}
 if(f===3){meuble('#7a4f3a',[515,y-34,176,34,6]);meuble('#f0ece2',[520,y-58,50,28,12]);C.beginPath();C.arc(560,y-60,18,0,7);C.fillStyle='#0a0c15';C.fill();C.beginPath();C.arc(560,y-60,15.5,0,7);C.fillStyle=c;C.fill();C.strokeStyle='#11131f';C.lineWidth=2.5;C.beginPath();C.moveTo(562,y-61);C.lineTo(569,y-61);C.stroke();meuble('#3f7f68',[574,y-66+2*Math.sin(t*3),114,38,14]);for(let i=0;i<3;i++){const k=(t*.6+i/3)%1;E.texte('z',586+k*34,y-84-k*72,20+k*16,'#bfe8d8',{a:Math.sin(k*3.14)})}}
 if(f===4){E.perso(x,y,Q,c,{...P.debout,head:.05+.1*Math.sin(t*8),m1:[.15,.55],m2:[.12,.5]},{dir:-1,ombre:0})}
 if(f===6){const d=.05*Math.sin(t*20);E.perso(x,y,Q,c,{...P.debout,m1:[.20+d,.72],m2:[.20-d,.70]},{dir:-1,ombre:0})}
 const k=outBack(seg(h,f-.2,f-.08))*(1-S(seg(h,f+.52,f+.64)));petitB(v[0],x,y-Q-18,f===3?k:k,dr)};
const fils=(x,y,R,a)=>{const C=E.C;C.save();C.translate(x,y);C.strokeStyle=`rgba(225,232,255,${a})`;C.lineWidth=1.6;C.beginPath();for(let i=0;i<=4;i++){const q=i*Math.PI/8;C.moveTo(0,0);C.lineTo(Math.cos(q)*R,Math.sin(q)*R)}for(let j=1;j<4;j++)for(let i=0;i<4;i++){const q=i*Math.PI/8,w=q+Math.PI/8,m=(q+w)/2,z=R*j/4;C.moveTo(Math.cos(q)*z,Math.sin(q)*z);C.quadraticCurveTo(Math.cos(m)*z*.86,Math.sin(m)*z*.86,Math.cos(w)*z,Math.sin(w)*z)}C.stroke();C.restore()};
window.FILM={duree:17.4,bpm:116,couverture:.95,ambiance:{racine:55,drop:RW,calme:[[D(5.5),D(6.65)],[D(8.9),D(10.05)],[D(11.3),D(11.7)]]},
sons:[{t:0,type:'choc',g:.8},{t:.55,type:'souffle',g:1},{t:.95,type:'souffle',g:.7},...[0,1,2,3,4,5,6,7].map(i=>({t:HK+i*.055,type:'tic',g:.6})),{t:HK+.05,type:'souffle',g:.8},{t:RW,type:'choc',g:.7},...[1,2,3,4,6].map(f=>{let a=0,b=ARR;for(let i=0;i<24;i++){const m=(a+b)/2;hO(m)<f-.15?a=m:b=m}return{t:D(a),type:'pop',g:f===3?0:.45}}),...[{t:.55,type:'tic',g:.7},{t:.85,type:'tic',g:.7},{t:5.35,type:'souffle',g:.5},{t:5.75,type:'pop',g:.5},{t:6.55,type:'souffle',g:.5},{t:8.85,type:'souffle',g:.5},{t:DING,type:'cloche',g:.8},{t:PART+.35,type:'souffle',g:.9},{t:STOP,type:'choc',g:.9},{t:STOP+.05,type:'eteint',g:.5},{t:ARR,type:'choc',g:.6},{t:ARR+.05,type:'cloche',g:.4},{t:13.9,type:'pop',g:.5},{t:14.6,type:'pose',g:.7},{t:15.4,type:'pop',g:.6},...pas].map(x=>({...x,t:D(x.t)}))],
dessine(t0){const t=U(t0),retour=t0>=HK&&t0<RW,X=E.X,h=hO(t),o=posO(h),aube=S(seg(h,4.7,7));
 /* caméra */
 const wB=retour?S(seg(t0,RW-.2,RW)):Math.max(1-S(seg(t,1.35,2.1)),S(seg(t,5.35,5.62))*(1-S(seg(t,6.5,6.8))),S(seg(t,8.8,9.08))*(1-S(seg(t,PART,PART+.32))));
 const toit=S(seg(t,12.1,13.3));const co=[545,o.y-95-lerp(0,150,toit),lerp(1.08,1.04,toit)+(t0<HK?.10+.06*t0/HK:0)],cb=[432,-150,1.42+.03*Math.sin(t*.8)];
 const cx=lerp(co[0],cb[0],wB),cy=lerp(co[1],cb[1],wB),z=lerp(co[2],cb[2],wB),sec=t>STOP?Math.exp(-(t-STOP)*7)*Math.sin((t-STOP)*70)*13:0,sy=lerp(1020,1130,wB);
 E.fond(E.mix('#1a2444','#7c4a63',aube),E.mix(E.NUIT,'#e08a55',aube*.75));
 for(let i=0;i<60;i++){X.fillStyle=`rgba(255,255,255,${(.15+.4*rnd(i*3))*(1-aube)})`;X.fillRect(rnd(i)*1080,(rnd(i*2.1)*1500+(-cy)*.12)%1500,3,3)}
 X.save();X.translate(540,sy+sec);X.scale(z,z);X.translate(-cx,-cy);
 if(aube>0){const ys=-FH*NB+60-150*aube;E.lueur(560,ys,760,'#ffc46b',.75*aube);X.fillStyle='#ffe3a6';X.globalAlpha=aube;X.beginPath();X.arc(560,ys,120,0,7);X.fill();X.globalAlpha=1}
 if(aube>0){X.save();X.globalAlpha=aube;for(let i=0;i<24;i++){const x=-140+i*58,hh=50+rnd(i*3.3)*150;X.fillStyle=i%2?'#4a2f4c':'#3b2742';X.fillRect(x,-FH*NB-hh,60,hh+10);X.fillStyle='rgba(255,214,140,.55)';for(let j=0;j<6;j++)if(rnd(i*7+j)>.45)X.fillRect(x+10+(j%3)*15,-FH*NB-hh+14+Math.floor(j/3)*26,7,11)}
  X.strokeStyle='#2a1c30';X.lineWidth=5;X.lineCap='round';for(let i=0;i<7;i++){const k=seg(t,ARR-.1,ARR+3),x=700+i*38+k*(260+i*60)*(i%2?1:-1.3),y=-FH*NB-20-k*(210+i*34)-i*6,w=Math.sin(t*17+i)*11;if(k>0){X.beginPath();X.moveTo(x-19,y-w);X.quadraticCurveTo(x-8,y-7,x,y);X.quadraticCurveTo(x+8,y-7,x+19,y-w);X.stroke()}}X.restore()}
 /* immeuble */
 X.fillStyle='#0a0c15';X.fillRect(62,-FH*NB-8,966,FH*NB+30);X.fillStyle='#1b2340';X.fillRect(70,-FH*NB,950,FH*NB+10);
 for(let f=0;f<NB;f++){const y=-FH*f;if(y-cy>1000||y-cy<-1300)continue;X.fillStyle=f%2?'#1f2848':'#222c50';X.fillRect(70,y-FH,950,FH);
  const lum=S(seg(h,f+.02,f+.2));if(lum>0){X.fillStyle=`rgba(255,176,92,${.20*lum})`;X.fillRect(376,y-FH,644,FH)}
  for(const x of[590,735,880]){X.fillStyle=lum>.5?`rgba(255,214,140,${.42*lum})`:'rgba(130,160,230,.10)';X.beginPath();X.roundRect(x-46,y-238,92,120,8);X.fill()}
  X.fillStyle='#0e1326';X.fillRect(70,y-7,950,9)}
 /* cage d'ascenseur */
 X.fillStyle='#0a0d1a';X.fillRect(XA-125,-FH*NB,250,FH*NB);X.strokeStyle='#39456f';X.lineWidth=5;for(const x of[XA-104,XA+104]){X.beginPath();X.moveTo(x,-FH*NB);X.lineTo(x,0);X.stroke()}
 for(let f=0;f<NB;f++){X.fillStyle='#39456f';X.fillRect(XA-125,-FH*f-5,250,6);if(f)E.texte(String(f),XA+158,-FH*f-212,46,'#8d9bcf',{a:.85})}
 /* cabine */
 const yc=-FH*cab(t),casse=t>STOP,ouv=S(seg(t,DING+.1,DING+.45)),clig=casse?(t<STOP+.7?(Math.sin(t*60)>0?.9:.25):.35):1;
 if(ouv>0&&t<PART+.2)E.lueur(XA,-120,330,'#ffd98f',.5*ouv);
 X.strokeStyle='#8794c4';X.lineWidth=5;X.beginPath();X.moveTo(XA,-FH*NB);X.lineTo(XA,yc-252);X.stroke();
 X.save();if(casse){X.translate(XA,yc);X.rotate(.045*outBack(seg(t,STOP,STOP+.25)));X.translate(-XA,-yc)}
 X.fillStyle='#0a0c15';X.beginPath();X.roundRect(XA-106,yc-258,212,264,12);X.fill();X.fillStyle=E.mix('#2a2030','#ffd98f',clig);X.beginPath();X.roundRect(XA-98,yc-250,196,248,7);X.fill();X.fillStyle='rgba(120,70,20,.28)';X.fillRect(XA-98,yc-90,196,8);
 const yB=t>=DING+.5;                                   // Bleu dans la cabine
 const SORT=14.75,sorti=t>=SORT+.35;if(yB&&!sorti){const vit=t>PART&&t<STOP;let p=mel(P.debout,{...P.victoire,m1:[.20,.98],m2:[-.17,.98]},S(seg(t,PART-.2,PART+.15)));if(casse)p=mel(p,{...P.abattu,m1:[.12,.86],m2:[-.02,.86],head:.35,lean:.12},S(seg(t,STOP+.25,STOP+.6)));if(t>SORT-.25)p=mel(p,{...P.debout,head:-.3},S(seg(t,SORT-.25,SORT+.05)));
  const xB=lerp(345,XA-6,S(seg(t,DING+.5,DING+.8)));if(t<DING+.8)p=P.marche(t*2.2,{amp:.14});
  E.perso(xB,yc-3+(vit?Math.sin(t*50)*1.2:0),T,BLEU,p,{dir:t<DING+.8?-1:1,humeur:casse?'triste':'',ombre:0});}
 X.restore();if(casse)panne(XA,yc+42,.95*outBack(seg(t,STOP+.25,STOP+.55)),0,.72+.28*Math.sin(t*9));
 if(casse&&t<STOP+.8)for(let i=0;i<22;i++){const k=(t-STOP)/(.35+.45*rnd(i)),a=-Math.PI*rnd(i*2.7),v=90+190*rnd(i*5);if(k<1){X.globalAlpha=1-k;X.strokeStyle='#ffe08a';X.lineWidth=4;const x=XA+(i%2?98:-98)+Math.cos(a)*v*k,y=yc-250+Math.sin(a)*v*k+230*k*k;X.beginPath();X.moveTo(x,y);X.lineTo(x-Math.cos(a)*14,y-Math.sin(a)*14);X.stroke();X.globalAlpha=1}}
 if(t>PART+.2&&t<STOP){X.strokeStyle='rgba(255,226,160,.5)';X.lineWidth=4;for(let i=0;i<9;i++){const x=XA-92+i*23,l=90+160*rnd(i+Math.floor(t*30));X.beginPath();X.moveTo(x,yc+14);X.lineTo(x,yc+14+l);X.stroke()}}
 /* porte du rez-de-chaussée */
 if(cy>-1500){const C=X;X.save();X.beginPath();X.rect(XA-118,-262,236,262);X.clip();for(const s of[-1,1]){const x=XA+s*(59+ouv*104);X.fillStyle='#0a0c15';X.fillRect(x-60,-262,120,264);const g=X.createLinearGradient(x-56,0,x+56,0);g.addColorStop(0,'#7583b5');g.addColorStop(1,'#525f92');X.fillStyle=g;X.fillRect(x-57,-262,114,262)}X.restore();
  X.lineWidth=12;X.strokeStyle='#0a0c15';X.strokeRect(XA-121,-265,242,268);X.lineWidth=5;X.strokeStyle='#9aa8dc';X.strokeRect(XA-121,-265,242,268);
  const ch=seg(t,DING,DING+.5);panne(XA+ch*30,-172+ch*ch*420,.98,-.07+ch*1.1,1-S(seg(t,DING+.3,DING+.5)));
  const ap=Math.max(0,Math.sin(t*21))*(t<1.3);X.fillStyle='#0a0c15';X.beginPath();X.roundRect(392,-148,34,62,8);X.fill();X.fillStyle=t>DING?'#54d98c':ap>.3?'#fff':ROUGE;X.beginPath();X.arc(409,-117,10,0,7);X.fill()}
 if(cy>-1500){const j=jour(t),nb=Math.min(9,Math.floor(j/6));for(let i=0;i<nb;i++){const c=i<4?0:i<7?1:2,n=[0,4,7][c],x=404+(i-n)*27+c*13,y=-c*31;X.fillStyle='#0a0c15';X.beginPath();X.moveTo(x-13,y-32);X.lineTo(x+13,y-32);X.lineTo(x+10,y);X.lineTo(x-10,y);X.fill();X.fillStyle='#f0ece2';X.beginPath();X.moveTo(x-10,y-28);X.lineTo(x+10,y-28);X.lineTo(x+7.5,y-3);X.lineTo(x-7.5,y-3);X.fill();X.fillStyle='#c98a55';X.fillRect(x-9,y-20,18,8)}
  if(j>25&&t<DING+.3)fils(XA-117,-262,30+70*seg(j,25,55),.6)}
 /* escalier */
 for(let f=NB-1;f>=0;f--)if(f%2)volee(f);for(let f=NB-1;f>=0;f--)if(!(f%2))volee(f);
 for(const f of[1,2,3,4,6])if(Math.abs(-FH*f-cy)<1250)etage(f,t,h);
 X.strokeStyle='#0a0c15';X.lineWidth=7;X.beginPath();X.moveTo(120,-FH*NB);X.lineTo(120,-FH*NB-150);X.moveTo(88,-FH*NB-140);X.lineTo(152,-FH*NB-140);X.moveTo(98,-FH*NB-112);X.lineTo(142,-FH*NB-112);X.stroke();X.fillStyle='#0a0c15';X.fillRect(300,-FH*NB-52,92,52);X.fillStyle=Math.sin(t*6)>0?'#ff5a4f':'#6b2a2a';X.beginPath();X.arc(120,-FH*NB-154,6,0,7);X.fill();
 X.fillStyle='#0a0c15';X.fillRect(44,-FH*NB-12,1002,22);X.fillStyle='#5a679a';X.fillRect(50,-FH*NB-8,990,13);
 X.fillStyle='#0c1122';X.fillRect(-900,4,3000,900);X.fillStyle='#4a5788';X.fillRect(-900,0,3000,5);
 /* BLEU au rez-de-chaussée */
 if(!yB){let p,x=470,dir=-1,tel=0;if(t<4){const a=Math.max(0,Math.sin(t*21))*(t<1.3);p={...P.debout,m1:[.23+.035*a,.53],lean:.06,head:.05}}else if(t<DING){x=338;dir=1;tel=1;p={hx:0,hy:.075,lean:-.10,head:.62,m1:[.20,.30],m2:[.16,.12],p1:[.27,0],p2:[.20,0]}}else{x=338;const k=S(seg(t,DING,DING+.35));p=mel({hx:0,hy:.075,lean:-.1,head:.1,m1:[.2,.3],m2:[.16,.12],p1:[.27,0],p2:[.2,0]},{...P.victoire,m1:[.2,.95],m2:[-.18,.95]},k)}
  if(cy>-1500)E.perso(x,0,T,BLEU,p,{dir,tel,clin:Math.sin(t*2.3)>.985?1:0});
  if(t>5.5)bulle('Demain, ça remarche.',404,-176,outBack(seg(t,5.7,5.92))*(1-S(seg(t,DING-.3,DING))))}
 /* ORANGE */
 {const repos=t>8.9&&t<11.15,fat=S(seg(h,2.2,4.7))*(1-S(seg(t,11.1,11.4)));let p,dir=o.s,x=o.x,y=o.y;
  if(t<1.35){dir=t<.75?-1:1;x=lerp(590,XG,S(seg(t,.8,1.35)));p=t<.8?{...P.debout,head:.05+.05*Math.sin(t*16)}:P.marche(t*2,{amp:.12});if(t>.75&&x>XG+4)dir=-1;}
  else if(h>=NB){dir=t>15.3?-1:o.s;p=mel(P.debout,P.victoire,outBack(seg(t,ARR+.05,ARR+.4)));x=lerp(XD,760,S(seg(t,ARR-.02,ARR+.35)))}
  else{const c=P.marche(h*3,{amp:.13,penche:.16+.16*fat,leve:.11,course:t>11.15?.7:.15}),q=FH/(XD-XG);p={...c,head:.05+.35*fat,hy:c.hy-.015,p1:[c.p1[0],c.p1[1]+c.p1[0]*q],p2:[c.p2[0],c.p2[1]+c.p2[0]*q]};
   if(repos||t<11.35&&t>8.7){const cab_=S(seg(t,10.5,10.75));const r={...P.abattu,lean:.42,head:.45,hy:.40,m1:[.20,.27],m2:[.13,.26],p1:[.10,.08],p2:[-.06,-.03]},reg={...P.debout,head:-.4,lean:-.02,p1:[.10,.08],p2:[-.06,-.03]};p=mel(p,mel(r,reg,cab_),S(seg(t,8.7,9))*(1-S(seg(t,11.12,11.35))));if(cab_>.4&&t<11.2)dir=-1}}
  if(!(wB>.98&&t>3)){E.perso(x,y,T,ORANGE,p,{dir,clin:Math.sin(t*2)>.985?1:0,ombre:o.pente&&t>1.35?0:1});
   if(fat>.3&&t<11.3)for(let i=0;i<3;i++){const k=(t*1.6+i/3)%1;X.globalAlpha=(1-k)*fat;X.fillStyle='#a9d6ff';X.beginPath();X.ellipse(x-dir*(34+k*26),y-T*.98+k*46-i*6,4,7,.4*dir,0,7);X.fill();X.globalAlpha=1}}}
 if(t>=14.75+.35){const a=15.1,x1=seg(t,a,a+.85),hb=.36*seg(t,a+.85,a+2.5);let x=lerp(XA-6,XG,x1),y=lerp(yc,-FH*6,S(seg(x1,.15,.45))),c=P.marche(t*2.1,{amp:.14,penche:.12});if(hb>0){const o=posO(6+hb);x=o.x;y=o.y;const q=FH/(XD-XG);c={...P.marche(hb*7,{amp:.13,penche:.2,leve:.11}),head:-.15};c.p1=[c.p1[0],c.p1[1]+c.p1[0]*q];c.p2=[c.p2[0],c.p2[1]+c.p2[0]*q];c.hy-=.015}E.perso(x,y,T,BLEU,c,{dir:1,ombre:0})}
 X.restore();
 /* passage de la cabine : traits de vitesse */
 const ti=t0<HK?0:(1-S(seg(t,13.5,13.8)))*(retour?S(seg(t0,RW-.2,RW)):1);
 const voile=a=>{const g=X.createLinearGradient(0,0,0,620);g.addColorStop(0,`rgba(8,10,20,${a})`);g.addColorStop(.66,`rgba(8,10,20,${a*.8})`);g.addColorStop(1,'rgba(8,10,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,620)};
 if(t0<HK+.12){voile(.94);E.ligne([['4 ÉTAGES ',ORANGE],['À PIED.',BLANC]],540,250,106,{k:1+.05*Math.max(0,1-t0*5)});if(t0>.35)E.ligne([['Doublé en ',BLANC],['1 seconde.',BLEU]],540,372,78,{k:outBack(seg(t0,.35,.6))})}
 if(retour){for(let i=0;i<46;i++){X.fillStyle=`rgba(${i%3?'255,255,255':'111,176,255'},${.05+.13*rnd(i+Math.floor(t0*60))})`;X.fillRect(0,rnd(i*3.1+Math.floor(t0*60)*1.7)*1920,1080,2+rnd(i)*12)}E.texte('◀◀',540,900,190,BLANC,{a:.85})}
 if(ti>0){X.save();X.globalAlpha=ti;const g=X.createLinearGradient(0,0,0,560);g.addColorStop(0,'rgba(8,10,20,.88)');g.addColorStop(.62,'rgba(8,10,20,.62)');g.addColorStop(1,'rgba(8,10,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,560);
  E.ligne([['L’ASCENSEUR ',BLANC],['EST EN PANNE.','#ff7a70']],540,200,58);E.ligne([['Un seul prend ',BLANC],['l’escalier.',ORANGE]],540,280,52);E.texte('JOUR '+jour(t),540,392,82,BLANC,{mono:1,k:1+.05*Math.max(0,1-seg(t,ARR,ARR+.3))*(t>=ARR)});X.restore()}
 const k=seg(t,13.8,14.1);if(k>0){X.fillStyle=`rgba(7,9,18,${.16*S(k)})`;X.fillRect(0,0,1080,1920);E.ligne([['Arrête d’attendre.',BLANC]],540,300,100,{k:outBack(k)});if(t>14.6)E.ligne([['Prends ',BLANC],['l’escalier.',ORANGE]],540,418,100,{k:outBack(seg(t,14.6,14.9))});
  if(t>15.4){const q=1+.03*Math.sin(t*7);E.pastille('BLEU',290,575,BLEU,{sz:54,k:outBack(seg(t,15.4,15.7))*q});E.texte('ou',456,575,46,BLANC,{a:seg(t,15.5,15.7)});E.pastille('ORANGE ?',712,575,ORANGE,{sz:54,k:outBack(seg(t,15.55,15.85))*q})}}
 E.signature();E.grain(t)}}})();
