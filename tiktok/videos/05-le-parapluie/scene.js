/* 05 · Le parapluie : il abrite tout le monde, il finit trempé… puis quelqu'un se mouille pour lui. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,rnd,P,mel}=E;
const T=360,SOL=1310,XO=395,ROUGE='#ff5a4f';
const AMIS=[['#9d8bff',.75,548],['#4fd19a',2.45,664],['#ff7fae',4.05,780]];   // couleur, arrivée, place
const DON=6.75, SEUL=8.6, BL=10.6, ABRI=11.45;
const etapes=(t,v)=>AMIS.reduce((x,a,i)=>lerp(x,v[i+1],S(seg(t,a[1]-.25,a[1]+.25))),v[0]);
const trempe=t=>{let n=lerp(0,14,seg(t,.8,2.4));n=lerp(n,52,seg(t,2.5,4.1));n=lerp(n,100,seg(t,4.1,6.5));if(t>ABRI)n=lerp(100,38,S(seg(t,ABRI+.3,13.6)));return Math.round(n)};
const trempeB=t=>Math.round(64*S(seg(t,BL+.7,13.6)));
/* parapluie : m = main, (cx,cy) = centre du bord, R, tilt */
const toile=(u,x)=>{const d=(x-u.cx)/u.R;return Math.abs(d)>=.985?1e9:u.cy+Math.tan(u.tilt)*(x-u.cx)-u.R*.56*Math.sqrt(1-d*d)};
const parapluie=(u,col)=>{const C=E.C,R=u.R;C.save();C.lineCap='round';
 for(const[w,s]of[[15,'#0a0c15'],[7,'#d8cfc0']]){C.lineWidth=w;C.strokeStyle=s;C.beginPath();C.moveTo(u.m[0]-(u.cx-u.m[0])*.09,u.m[1]+22);C.lineTo(u.cx,u.cy-R*.4);C.stroke()}
 C.translate(u.cx,u.cy);C.rotate(u.tilt);
 C.lineWidth=12;C.strokeStyle='#0a0c15';C.beginPath();C.moveTo(0,-R*.55);C.lineTo(0,-R*.66);C.stroke();C.lineWidth=6;C.strokeStyle='#d8cfc0';C.stroke();
 const forme=()=>{C.beginPath();C.moveTo(-R,0);C.bezierCurveTo(-R*.92,-R*.74,R*.92,-R*.74,R,0);for(let i=0;i<5;i++){const a=R-i*R*.4;C.quadraticCurveTo(a-R*.2,-R*.13,a-R*.4,0)}C.closePath()};
 forme();C.lineWidth=11;C.lineJoin='round';C.strokeStyle='#0a0c15';C.stroke();const g=C.createLinearGradient(-R,-R*.5,R,0);g.addColorStop(0,E.mix(col,'#ffffff',.22));g.addColorStop(.5,col);g.addColorStop(1,E.mix(col,'#101424',.38));C.fillStyle=g;C.fill();
 C.save();forme();C.clip();C.lineWidth=4;C.strokeStyle='rgba(10,12,21,.42)';for(const k of[-.6,-.2,.2,.6]){C.beginPath();C.moveTo(k*R,0);C.quadraticCurveTo(k*R*.95,-R*.4,0,-R*.56);C.stroke()}C.restore();C.restore()};
/* goutte-jauge au-dessus de la tête */
const goutte=(x,y,n,k,t)=>{if(k<=0)return;const C=E.C;C.save();C.translate(x,y);C.scale(k,k);const f=()=>{C.beginPath();C.moveTo(0,-44);C.bezierCurveTo(12,-18,32,-4,32,16);C.arc(0,16,32,0,Math.PI);C.bezierCurveTo(-32,-4,-12,-18,0,-44);C.closePath()};
 f();C.fillStyle='#0b0e1a';C.fill();C.save();C.clip();const h=lerp(50,-46,n/100);C.fillStyle='#4db4ff';C.beginPath();C.moveTo(-40,60);for(let i=-40;i<=40;i+=8)C.lineTo(i,h+4*Math.sin(i*.12+t*7));C.lineTo(40,60);C.fill();C.restore();f();C.lineWidth=6;C.lineJoin='round';C.strokeStyle=BLANC;C.stroke();C.restore();
 E.texte(n+' %',x+46*k,y+8*k,40*k,n>=80?'#8fd0ff':BLANC,{al:'left'})};
window.FILM={duree:17,bpm:84,couverture:5.6,ambiance:{racine:55,style:'piano',creux:[6.9,11.1]},
sons:[...Array.from({length:17},(_,i)=>({t:i,type:'pluie',g:i>=4&&i<11?.62:.36})),...AMIS.flatMap(a=>[{t:a[1],type:'pop',g:.5}]),...[7,7.35,7.7,8.05].map(t=>({t,type:'pas',g:.4})),{t:SEUL,type:'choc',g:.7},{t:ABRI,type:'pop',g:.7},{t:ABRI+.1,type:'cloche',g:.5},{t:13.9,type:'choc',g:.6},{t:14.4,type:'pop',g:.5}],
dessine(t){const X=E.X,seul=S(seg(t,7.2,8.8)),chaud=S(seg(t,ABRI,12.8));
 E.fond(E.mix(E.mix('#22345a','#141a2c',seul),'#43344c',chaud),'#080a13');
 // ville floue
 X.save();const z=1.01+.02*seg(t,0,7)+.2*S(seg(t,7.2,9.6)),ox=lerp(0,75,S(seg(t,7.2,9.6)));X.translate(XO+ox*.35,1150);X.scale(1+(z-1)*.4,1+(z-1)*.4);X.translate(-XO,-1150);
 for(let i=0;i<26;i++){const x=rnd(i+3)*1250-80,y=640+rnd(i*2.7)*560,r=20+rnd(i*5.1)*34;X.globalAlpha=(.10+.13*rnd(i*9))*(1-.55*seul+.3*chaud);X.fillStyle=['#ffc277','#8db7ff','#ff9a80','#ffe2a8'][i%4];X.beginPath();X.arc(x,y,r,0,7);X.fill()}X.restore();
 X.save();X.translate(XO+ox,1180);X.scale(z,z);X.translate(-XO,-1180);
 E.lueur(XO+120,SOL+30,620,chaud>0?E.mix('#7fa6ff','#ffb45c',chaud):'#7fa6ff',.26-.1*seul+.2*chaud,.42);
 E.panneau(-160,-60,1240,1980,SOL,()=>{const C=E.C;
  /* positions */
  const n=trempe(t),mouille=n/100,frisson=t>5&&t<ABRI+.4?Math.sin(t*46)*1.8*seg(t,5,6):0;
  const part=t>DON+.25?Math.pow(t-DON-.25,1.6)*330:0;
  let u={cx:etapes(t,[425,495,580,672]),cy:848+4*Math.sin(t*2.1),R:225,tilt:etapes(t,[.02,.07,.13,.2])};
  const tendu=etapes(t,[0,.35,.7,1]);const lache=S(seg(t,DON-.05,DON+.3));
  let pO=mel({...P.debout,m1:[.15,.62]},{...P.tend,m1:[.31,.80],lean:.13,p1:[.09,0]},tendu);
  const las={...P.frileux,hy:.415,lean:.20,head:.75,m1:[.09,.38],m2:[-.02,.38]};
  pO=mel(pO,las,S(seg(t,DON,DON+.9)));
  if(t>ABRI)pO=mel(pO,{...P.debout,head:-.32,lean:-.03,m1:[.07,.40]},S(seg(t,ABRI+.15,ABRI+.75)));
  if(t>12.6)pO=mel(pO,{...P.debout,head:0,lean:.05,m1:[.24,.50]},S(seg(t,12.6,13.1)));
  /* BLEU et son petit parapluie */
  let ub=null,xb=lerp(1240,XO+212,out(seg(t,BL,ABRI)));
  if(t>BL){const arr=S(seg(t,ABRI-.25,ABRI+.1));ub={cx:lerp(xb-20,XO+18,arr),cy:868+3*Math.sin(t*2.3),R:158,tilt:lerp(0,-.12,arr)}}
  /* passants pressés, chacun son parapluie */
  const pas=[];if(t>8.7&&t<11.2)[[8.8,1,'#59658c'],[9.45,-1,'#4c5679']].forEach(([d,s,c])=>{const k=(t-d)*620;if(k<0)return;const x=s>0?-170+k:1270-k;if(x<-260||x>1330)return;pas.push({x,s,c,u:{cx:x+s*24,cy:985,R:112,tilt:0}})});
  /* pluie */
  if(t>DON)u.tilt=lerp(u.tilt,.03,S(seg(t,DON,DON+.7)));
  const ug={...u,cx:u.cx+part};const abris=[ug,...(ub?[ub]:[])];
  const obst=(x)=>{let y=SOL+4,c=0;for(const a of abris){const v=toile(a,x);if(v<y){y=v;c=1}}
   if(Math.abs(x-XO-12)<T*.115){const v=SOL-T*.995+Math.pow(Math.abs(x-XO-12)/40,2)*16;if(v<y){y=v;c=2}}
   if(t>BL&&Math.abs(x-xb)<T*.11){const v=SOL-T*.985;if(v<y){y=v;c=2}}return[y,c]};
  const N=620;for(let g=0;g<3;g++){C.beginPath();for(let i=g;i<N;i+=3){const v=1500+500*rnd(i*1.9)+g*250,L=34+g*20,per=1500/v,ph=(t/per+rnd(i*3.3)),cyc=Math.floor(ph),x=rnd(i*7.7+cyc*1.31)*1420-170,y=-90+(ph-cyc)*1500,[s]=obst(x);if(y-L>s)continue;C.moveTo(x,y-L);C.lineTo(x,Math.min(y,s))}C.lineWidth=[1.6,2.3,3.2][g];C.strokeStyle=`rgba(178,208,255,${[.2,.34,.5][g]})`;C.stroke()}
  C.fillStyle='rgba(205,226,255,.8)';for(let i=0;i<120;i++){const p=(t*3.2+rnd(i*4.4)),c=Math.floor(p),k=p-c,x=rnd(i*2.9+c*1.7)*1420-170,[s,q]=obst(x);if(s>SOL&&i%2)continue;for(const d of[-1,1]){const r=(q?3.4:2.7)*(1-k);C.beginPath();C.arc(x+d*(4+k*17),s-26*k*(1-k)*2.4*(q?1.4:1),r,0,7);C.fill()}}
  /* passants */
  pas.forEach(({x,s,c,u})=>{C.save();C.globalAlpha=.5;const r=E.perso(x,SOL-30,T*.72,c,{...P.marche(t*2.1,{amp:.18}),m1:[.12,.62],head:.2},{dir:s});C.restore();C.save();C.globalAlpha=.55;parapluie({...u,m:r.main},'#66719a');C.restore()});
  /* les amis */
  let mainA=null;AMIS.forEach(([c,d,place],i)=>{const q=t-(d-.85);if(q<0&&i>0)return;const v=seg(t,d-.85,d),x0=lerp(1230,place,i?out(v):lerp(.35,1,out(clamp((t+.45)/1.2)))),x=x0+part;if(x>1330)return;
   const sec=S(seg(t,d,d+.6)),court=v<.92&&x0-place>14;let p=court?{...P.marche(t*2.7+i*.3,{amp:.2,penche:.24,course:.6}),m1:[.12,.98],m2:[.02,.97],head:.35}:mel({...P.frileux},{...P.debout,head:-.03,m1:[.10,.45]},sec);
   if(part>0)p={...P.marche(t*2.1+i*.37,{amp:.15}),...(i===0?{m1:[.17,.64]}:{})};
   if(i===0&&t>DON-.4&&part<=0)p=mel(p,{...P.debout,m1:[.17,.64]},S(seg(t,DON-.4,DON)));
   const dir=part>0||(i===0&&t>DON-.45)?1:-1;
   const r=E.perso(x,SOL,T*.93,E.mix(c,'#5d6a86',.42*(1-sec)),p,{dir,clin:Math.sin(t*2.2+i*2)>.985?1:0});if(i===0)mainA=r.main});
  /* ORANGE */
  if(t<DON+.02||!mainA){}
  if(mouille>.5){const k=mouille;C.save();C.globalAlpha=.5*(k-.5)*2;C.fillStyle='#5f8fd0';C.beginPath();C.ellipse(XO+6,SOL+9,150*k,13*k,0,0,7);C.fill();C.restore()}
  const col=E.mix(ORANGE,'#7d5a4c',.62*mouille);
  const r=E.perso(XO+frisson,SOL,T,col,pO,{humeur:t>3&&t<12?'triste':'',clin:t>SEUL&&t<ABRI-.1?1:Math.sin(t*2)>.985?1:0});
  // gouttes qui coulent de lui
  if(mouille>.3)for(let i=0;i<9;i++){const k=((t*1.25+rnd(i*8.1))%1),ax=r.tete[0]-34+rnd(i*3.7)*72,ay=r.tete[1]+26+rnd(i*6.3)*140;C.globalAlpha=(1-k)*Math.min(1,mouille*1.2);C.fillStyle='#a9d6ff';C.beginPath();C.ellipse(ax,ay+k*k*170,3.6,7.5,0,0,7);C.fill();C.globalAlpha=1}
  if(ug.cx<1400){const m=lache<=0||!mainA?r.main:[lerp(r.main[0],mainA[0],lache),lerp(r.main[1],mainA[1],lache)];parapluie({...ug,m},ROUGE);
   if(lache<.5){/* main devant le manche */C.fillStyle=col;C.strokeStyle='#0a0c15';C.lineWidth=4;C.beginPath();C.arc(r.main[0],r.main[1],15,0,7);C.fill();C.stroke()}}
  /* BLEU */
  if(ub){const marche=t<ABRI-.12;let p=marche?{...P.marche(t*2.4,{amp:.17}),m1:[.16,.66]}:{...P.tend,m1:[.31,.72],lean:.1,head:.04};if(!marche)p=mel({...P.debout,m1:[.16,.66]},p,S(seg(t,ABRI-.12,ABRI+.2)));
   const cb=E.mix(BLEU,'#4b678f',.6*trempeB(t)/100);const q=E.perso(xb,SOL,T,cb,p,{dir:-1,clin:Math.sin(t*2.4)>.985?1:0});parapluie({...ub,m:q.main},'#ffd166');C.fillStyle=cb;C.strokeStyle='#0a0c15';C.lineWidth=4;C.beginPath();C.arc(q.main[0],q.main[1],15,0,7);C.fill();C.stroke();
   goutte(xb+22,q.tete[1]-98,trempeB(t),outBack(seg(t,ABRI+.35,ABRI+.65)),t)}
  /* jauge d'ORANGE : à gauche de sa tête */
  goutte(r.tete[0]-lerp(208,234,S(seg(t,DON,DON+.6))*(1-S(seg(t,ABRI,ABRI+.6)))),r.tete[1]-20,n,1+.1*Math.max(0,...AMIS.map(a=>Math.sin(Math.PI*seg(t,a[1],a[1]+.4)))),t);
 },.26);E.sol(SOL,-60,1140);X.restore();
 const eclair=Math.max(0,1-Math.abs(t-SEUL)*9);if(eclair>0){X.fillStyle=`rgba(190,212,255,${.3*eclair})`;X.fillRect(0,0,1080,1920)}
 const ti=1-S(seg(t,13.5,13.8));if(ti>0){X.save();X.globalAlpha=ti;E.ligne([['UN SEUL ',BLANC],['PARAPLUIE.','#ff7a70']],540,205,74); E.texte('Regarde qui prend la pluie.',540,292,52,BLANC,{poids:700,a:.92});X.restore()}
 const k=seg(t,13.8,14.1);if(k>0){X.fillStyle=`rgba(7,9,18,${.42*S(k)})`;X.fillRect(0,0,1080,1920);E.ligne([['Qui s’est ',BLANC],['mouillé','#6fc3ff']],540,365,104,{k:outBack(k)});if(t>14.3)E.ligne([['pour toi ?',ORANGE]],540,483,104,{k:outBack(seg(t,14.3,14.6))});if(t>15)E.texte('Envoie-lui cette vidéo.',540,598,60,BLANC,{poids:700,k:outBack(seg(t,15,15.3))})}
 E.signature();E.grain(t)}}})();
