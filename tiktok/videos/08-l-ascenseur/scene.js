/* 08 · L'ascenseur : Bleu attend qu'il remarche, Orange monte à pied. L'ascenseur repart, le double… et retombe en panne. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,rnd,P,mel}=E;
const T=210,FH=300,NB=7,XG=520,XD=950,XA=250,ROUGE='#ff5a4f';
const DING=9.1,PART=10.05,STOP=11.3,HAUT=6.07,ARR=13.05;
const cle=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],seg(t,k[i-1][0],k[i][0]));return k[k.length-1][1]};
const hO=t=>cle(t,[[0,0],[1.35,0],[5.1,3],[6.6,3.5],[8.9,4.6],[9.9,4.72],[11.15,4.72],[ARR,7]]);
const jour=t=>Math.round(cle(t,[[0,1],[1.35,1],[5.1,30],[6.6,38],[8.9,62],[11.15,64],[ARR,100]]));
const posO=h=>{if(h>=NB)return{x:XD,y:-FH*NB,s:-1,pente:0};const f=Math.floor(h),k=h-f,s=f%2?-1:1;return{x:s>0?lerp(XG,XD,k):lerp(XD,XG,k),y:-FH*h,s,pente:1}};
const cab=t=>t<PART?0:HAUT*(1-Math.pow(1-seg(t,PART,STOP),1.25));
const volee=(f,av)=>{const C=E.C,n=10,s=f%2?-1:1,x0=s>0?XG:XD,y0=-FH*f,dx=s*(XD-XG)/n,dy=FH/n;C.beginPath();C.moveTo(x0-s*34,y0);C.lineTo(x0,y0);for(let i=0;i<n;i++){C.lineTo(x0+dx*i,y0-dy*(i+1));C.lineTo(x0+dx*(i+1),y0-dy*(i+1))}const x1=x0+dx*n,y1=y0-FH;C.lineTo(x1+s*34,y1);C.lineTo(x1+s*34,y1+24);C.lineTo(x1,y1+24);C.lineTo(x0+s*24,y0+24);C.lineTo(x0-s*34,y0+24);C.closePath();
 C.fillStyle=s>0?'#4a5680':'#38426a';C.strokeStyle='#0a0c15';C.lineWidth=7;C.lineJoin='round';C.stroke();C.fill();
 C.strokeStyle=s>0?'#a9b8ea':'#7f8dc0';C.lineWidth=4;C.beginPath();for(let i=0;i<n;i++){C.moveTo(x0+dx*i,y0-dy*(i+1));C.lineTo(x0+dx*(i+1),y0-dy*(i+1))}C.stroke()};
const panne=(x,y,k,rot=0,cl=1)=>{const C=E.C;C.save();C.translate(x,y);C.rotate(rot);C.scale(k,k);C.globalAlpha*=cl;C.fillStyle='#0a0c15';C.beginPath();C.roundRect(-91,-29,182,58,11);C.fill();C.fillStyle=ROUGE;C.beginPath();C.roundRect(-86,-24,172,48,8);C.fill();C.font='900 31px Inter';C.letterSpacing='1px';C.textAlign='center';C.textBaseline='middle';C.fillStyle='#fff';C.fillText('EN PANNE',0,2);C.restore()};
const bulle=(s,x,y,k)=>{if(k<=0)return;const C=E.C;C.save();C.translate(x,y);C.scale(k,k);C.font='700 31px Inter';const w=C.measureText(s).width+48;C.fillStyle=BLANC;C.beginPath();C.roundRect(-46,-64,w,64,20);C.fill();C.beginPath();C.moveTo(-14,-4);C.lineTo(-8,24);C.lineTo(20,-4);C.fill();C.fillStyle='#12141f';C.textBaseline='middle';C.fillText(s,-22,-31);C.restore()};
const pas=[];for(let h=.05;h<NB;h+=.17){let a=0,b=ARR;for(let i=0;i<24;i++){const m=(a+b)/2;hO(m)<h?a=m:b=m}if(!(a>5.15&&a<6.6)&&!(a>8.9&&a<11.15))pas.push({t:+a.toFixed(3),type:'pas',g:.5})}
window.FILM={duree:17,bpm:116,couverture:11.0,ambiance:{racine:55,drop:1.35,calme:[[5.1,6.65],[8.9,10.05],[11.3,11.7]]},
sons:[{t:.25,type:'tic',g:.7},{t:.55,type:'tic',g:.7},{t:.85,type:'tic',g:.7},{t:5.0,type:'souffle',g:.5},{t:5.5,type:'pop',g:.5},{t:6.55,type:'souffle',g:.5},{t:8.85,type:'souffle',g:.5},{t:DING,type:'cloche',g:.8},{t:PART+.35,type:'souffle',g:.9},{t:STOP,type:'choc',g:.9},{t:STOP+.05,type:'eteint',g:.5},{t:ARR,type:'choc',g:.6},{t:ARR+.05,type:'cloche',g:.4},{t:13.9,type:'pop',g:.5},{t:14.6,type:'pose',g:.7},{t:15.4,type:'pop',g:.6},...pas],
dessine(t){const X=E.X,h=hO(t),o=posO(h),aube=S(seg(h,4.7,7));
 /* caméra */
 const wB=Math.max(1-S(seg(t,1.35,2.1)),S(seg(t,4.95,5.25))*(1-S(seg(t,6.5,6.8))),S(seg(t,8.8,9.08))*(1-S(seg(t,PART,PART+.32))));
 const toit=S(seg(t,12.1,13.3));const co=[545,o.y-95-lerp(0,150,toit),lerp(1.08,1.04,toit)],cb=[432,-150,1.42+.03*Math.sin(t*.8)];
 const cx=lerp(co[0],cb[0],wB),cy=lerp(co[1],cb[1],wB),z=lerp(co[2],cb[2],wB),sec=t>STOP?Math.exp(-(t-STOP)*7)*Math.sin((t-STOP)*70)*13:0,sy=lerp(1020,1130,wB);
 E.fond(E.mix('#1a2444','#7c4a63',aube),E.mix(E.NUIT,'#e08a55',aube*.75));
 for(let i=0;i<60;i++){X.fillStyle=`rgba(255,255,255,${(.15+.4*rnd(i*3))*(1-aube)})`;X.fillRect(rnd(i)*1080,(rnd(i*2.1)*1500+(-cy)*.12)%1500,3,3)}
 X.save();X.translate(540,sy+sec);X.scale(z,z);X.translate(-cx,-cy);
 if(aube>0){const ys=-FH*NB+60-150*aube;E.lueur(560,ys,760,'#ffc46b',.75*aube);X.fillStyle='#ffe3a6';X.globalAlpha=aube;X.beginPath();X.arc(560,ys,120,0,7);X.fill();X.globalAlpha=1}
 /* immeuble */
 X.fillStyle='#0a0c15';X.fillRect(62,-FH*NB-8,966,FH*NB+30);X.fillStyle='#1b2340';X.fillRect(70,-FH*NB,950,FH*NB+10);
 for(let f=0;f<NB;f++){const y=-FH*f;if(y-cy>1000||y-cy<-1300)continue;X.fillStyle=f%2?'#1f2848':'#222c50';X.fillRect(70,y-FH,950,FH);
  for(const x of[590,735,880]){const al=rnd(f*7+x)>.45;X.fillStyle=al?'rgba(255,205,130,.17)':'rgba(130,160,230,.10)';X.beginPath();X.roundRect(x-46,y-238,92,120,8);X.fill()}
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
 if(yB){const vit=t>PART&&t<STOP;let p=mel(P.debout,{...P.victoire,m1:[.20,.98],m2:[-.17,.98]},S(seg(t,PART-.2,PART+.15)));if(casse)p=mel(p,{...P.abattu,m1:[.12,.86],m2:[-.02,.86],head:.35,lean:.12},S(seg(t,STOP+.25,STOP+.6)));
  const xB=lerp(345,XA-6,S(seg(t,DING+.5,DING+.8)));if(t<DING+.8)p=P.marche(t*2.2,{amp:.14});
  E.perso(xB,yc-3+(vit?Math.sin(t*50)*1.2:0),T,BLEU,p,{dir:t<DING+.8?-1:1,humeur:casse?'triste':'',ombre:0});}
 X.restore();if(casse)panne(XA,yc+42,.95*outBack(seg(t,STOP+.25,STOP+.55)),0,.72+.28*Math.sin(t*9));
 /* porte du rez-de-chaussée */
 if(cy>-1500){const C=X;X.save();X.beginPath();X.rect(XA-118,-262,236,262);X.clip();for(const s of[-1,1]){const x=XA+s*(59+ouv*104);X.fillStyle='#0a0c15';X.fillRect(x-60,-262,120,264);const g=X.createLinearGradient(x-56,0,x+56,0);g.addColorStop(0,'#7583b5');g.addColorStop(1,'#525f92');X.fillStyle=g;X.fillRect(x-57,-262,114,262)}X.restore();
  X.lineWidth=12;X.strokeStyle='#0a0c15';X.strokeRect(XA-121,-265,242,268);X.lineWidth=5;X.strokeStyle='#9aa8dc';X.strokeRect(XA-121,-265,242,268);
  const ch=seg(t,DING,DING+.5);panne(XA+ch*30,-172+ch*ch*420,.98,-.07+ch*1.1,1-S(seg(t,DING+.3,DING+.5)));
  const ap=Math.max(0,Math.sin(t*21))*(t<1.3);X.fillStyle='#0a0c15';X.beginPath();X.roundRect(392,-148,34,62,8);X.fill();X.fillStyle=t>DING?'#54d98c':ap>.3?'#fff':ROUGE;X.beginPath();X.arc(409,-117,10,0,7);X.fill()}
 /* escalier */
 for(let f=NB-1;f>=0;f--)if(f%2)volee(f);for(let f=NB-1;f>=0;f--)if(!(f%2))volee(f);
 X.fillStyle='#0a0c15';X.fillRect(44,-FH*NB-12,1002,22);X.fillStyle='#5a679a';X.fillRect(50,-FH*NB-8,990,13);
 X.fillStyle='#0c1122';X.fillRect(-900,4,3000,900);X.fillStyle='#4a5788';X.fillRect(-900,0,3000,5);
 /* BLEU au rez-de-chaussée */
 if(!yB){let p,x=470,dir=-1,tel=0;if(t<4){const a=Math.max(0,Math.sin(t*21))*(t<1.3);p={...P.debout,m1:[.23+.035*a,.53],lean:.06,head:.05}}else if(t<DING){x=338;dir=1;tel=1;p={hx:0,hy:.075,lean:-.10,head:.62,m1:[.20,.30],m2:[.16,.12],p1:[.27,0],p2:[.20,0]}}else{x=338;const k=S(seg(t,DING,DING+.35));p=mel({hx:0,hy:.075,lean:-.1,head:.1,m1:[.2,.3],m2:[.16,.12],p1:[.27,0],p2:[.2,0]},{...P.victoire,m1:[.2,.95],m2:[-.18,.95]},k)}
  if(cy>-1500)E.perso(x,0,T,BLEU,p,{dir,tel,clin:Math.sin(t*2.3)>.985?1:0});
  if(t>5)bulle('Demain, ça remarche.',404,-176,outBack(seg(t,5.4,5.65))*(1-S(seg(t,DING-.3,DING))))}
 /* ORANGE */
 {const repos=t>8.9&&t<11.15,fat=S(seg(h,2.2,4.7))*(1-S(seg(t,11.1,11.4)));let p,dir=o.s,x=o.x,y=o.y;
  if(t<1.35){dir=t<.75?-1:1;x=lerp(590,XG,S(seg(t,.8,1.35)));p=t<.8?{...P.debout,head:.05+.05*Math.sin(t*16)}:P.marche(t*2,{amp:.12});if(t>.75&&x>XG+4)dir=-1;}
  else if(h>=NB){p=mel(P.debout,P.victoire,outBack(seg(t,ARR+.05,ARR+.4)));x=lerp(XD,760,S(seg(t,ARR-.02,ARR+.35)))}
  else{const c=P.marche(h*3,{amp:.13,penche:.16+.16*fat,leve:.11,course:t>11.15?.7:.15}),q=FH/(XD-XG);p={...c,head:.05+.35*fat,hy:c.hy-.015,p1:[c.p1[0],c.p1[1]+c.p1[0]*q],p2:[c.p2[0],c.p2[1]+c.p2[0]*q]};
   if(repos||t<11.35&&t>8.7){const cab_=S(seg(t,10.5,10.75));const r={...P.abattu,lean:.42,head:.45,hy:.40,m1:[.20,.27],m2:[.13,.26],p1:[.10,.08],p2:[-.06,-.03]},reg={...P.debout,head:-.4,lean:-.02,p1:[.10,.08],p2:[-.06,-.03]};p=mel(p,mel(r,reg,cab_),S(seg(t,8.7,9))*(1-S(seg(t,11.12,11.35))));if(cab_>.4&&t<11.2)dir=-1}}
  if(!(wB>.98&&t>3)){E.perso(x,y,T,ORANGE,p,{dir,clin:Math.sin(t*2)>.985?1:0,ombre:o.pente&&t>1.35?0:1});
   if(fat>.3&&t<11.3)for(let i=0;i<3;i++){const k=(t*1.6+i/3)%1;X.globalAlpha=(1-k)*fat;X.fillStyle='#a9d6ff';X.beginPath();X.ellipse(x-dir*(34+k*26),y-T*.98+k*46-i*6,4,7,.4*dir,0,7);X.fill();X.globalAlpha=1}}}
 X.restore();
 /* passage de la cabine : traits de vitesse */
 const ti=1-S(seg(t,13.5,13.8));if(ti>0){X.save();X.globalAlpha=ti;const g=X.createLinearGradient(0,0,0,560);g.addColorStop(0,'rgba(8,10,20,.88)');g.addColorStop(.62,'rgba(8,10,20,.62)');g.addColorStop(1,'rgba(8,10,20,0)');X.fillStyle=g;X.fillRect(0,0,1080,560);
  E.ligne([['L’ASCENSEUR ',BLANC],['EST EN PANNE.','#ff7a70']],540,200,58);E.ligne([['Un seul prend ',BLANC],['l’escalier.',ORANGE]],540,280,52);E.texte('JOUR '+jour(t),540,392,82,BLANC,{mono:1,k:1+.05*Math.max(0,1-seg(t,ARR,ARR+.3))*(t>=ARR)});X.restore()}
 const k=seg(t,13.8,14.1);if(k>0){X.fillStyle=`rgba(7,9,18,${.16*S(k)})`;X.fillRect(0,0,1080,1920);E.ligne([['Arrête d’attendre.',BLANC]],540,300,100,{k:outBack(k)});if(t>14.6)E.ligne([['Prends ',BLANC],['l’escalier.',ORANGE]],540,418,100,{k:outBack(seg(t,14.6,14.9))});
  if(t>15.4){const q=1+.03*Math.sin(t*7);E.pastille('BLEU',290,575,BLEU,{sz:54,k:outBack(seg(t,15.4,15.7))*q});E.texte('ou',456,575,46,BLANC,{a:seg(t,15.5,15.7)});E.pastille('ORANGE ?',712,575,ORANGE,{sz:54,k:outBack(seg(t,15.55,15.85))*q})}}
 E.signature();E.grain(t)}}})();
