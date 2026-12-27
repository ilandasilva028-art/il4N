/* Habillage 2D (textes, niveau, sons) posé sur les images Blender du dossier 3d/ (15 images/s). */
(()=>{const FI=window.IMAGES_S||15,{X,S,seg,lerp,outBack,OR='#ffd23f'}=E,OR2='#ffd23f',B='#fffdf8';let pr=-1,im=null;const NI=Math.floor(20.8*FI);
 const charge=async t=>{const i=Math.min(NI-1,Math.max(0,Math.floor(t*FI+1e-4)));if(i===pr)return;const o=new Image();o.src='/videos/30-le-monstre/3d/'+String(i).padStart(5,'0')+'.png';await o.decode();im=o;pr=i};
 const gros=(s,x,y,sz,c,k=1)=>{X.save();X.translate(x,y);X.scale(k,k);X.font=`900 ${sz}px Inter`;X.letterSpacing=(-sz*.02)+'px';X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=sz*.2;X.strokeStyle='#111018';X.strokeText(s,0,0);X.fillStyle=c;X.fillText(s,0,0);X.restore()};
 // sous-titres mot à mot, gros et cernés ; le mot dit est jaune
 const sous=(t,y,sz)=>{const p=(window.MOTS||[]).find(p=>t>=p.a-.05&&t<p.b+.28);if(!p||t<3)return;X.font=`900 ${sz}px Inter`;X.letterSpacing=(-sz*.02)+'px';X.textAlign='left';const e=sz*.27,A=p.mots.map(m=>{const s=m.m.replace(/'/g,'’');return{...m,s,w:X.measureText(s).width}}),L=l=>l.reduce((s,m)=>s+m.w+e,-e);let R=[A];if(L(A)>940){let b=1e9;for(let i=1;i<A.length;i++){const w=Math.max(L(A.slice(0,i)),L(A.slice(i))),n=w+(w>980?1e4:0)-(/[,.]$/.test(A[i-1].s)?200:0);if(n<b){b=n;R=[A.slice(0,i),A.slice(i)]}}}
  R.forEach((l,j)=>{let x=540-L(l)/2;for(const m of l){if(t>=m.a-.04){const on=t<m.b,k=1+.14*(1-S(seg(t,m.a-.04,m.a+.1)));gros(m.s,x+m.w/2,y+(j-(R.length-1)/2)*sz*1.2,sz,on?OR2:B,k)}x+=m.w+e}})};
 const niv=(n,x,y,k)=>{if(k<=0)return;X.save();X.translate(x,y);X.scale(k,k);X.font='900 50px Inter';X.letterSpacing='0px';X.textAlign='center';X.textBaseline='middle';const w=X.measureText('NIV. '+n).width+56;X.beginPath();X.roundRect(-w/2,-42,w,84,20);X.fillStyle='#111018';X.fill();X.lineWidth=6;X.strokeStyle=OR2;X.stroke();X.fillStyle=OR2;X.fillText('NIV. '+n,0,3);X.restore()};
 const pop=(t,a)=>t<a?0:outBack(seg(t,a,a+.25)),MONSTRE=(window.MOTS?.[0]?.mots.at(-1).a)??2.1;
 const pas=[];for(let i=0;i<9;i++)pas.push({t:.1+i*.17,type:'pas',g:.9});for(let i=0;i<14;i++)pas.push({t:3.02+i*.13,type:'pas',g:.9});
 window.FILM={duree:20.8,fps:30,bpm:112,couverture:2.55,ambiance:{racine:49,drop:3.0,calme:[[6.65,13.05]]},sons:[...pas,{t:0,type:'choc',g:.35},{t:.05,type:'souffle',g:.25},{t:.75,type:'choc',g:.5},{t:MONSTRE,type:'choc',g:.95},{t:3,type:'choc',g:.45},{t:3.9,type:'choc',g:.45},{t:4.85,type:'souffle',g:.6},{t:5.35,type:'pop',g:.7},{t:6.65,type:'choc',g:.6},{t:8.4,type:'souffle',g:.4},{t:9.42,type:'tic',g:.9},
  {t:11,type:'pose',g:.9},...[0,1,2,3].map(i=>({t:11.12+i*.21,type:'tic',g:.8})),{t:11.92,type:'cloche',g:.7},{t:12.2,type:'souffle',g:.8},{t:12.6,type:'souffle',g:.8},{t:13.05,type:'choc',g:.9},{t:13.1,type:'cloche',g:.8},...[...Array(9)].map((_,i)=>({t:13.3+i*.08,type:'pop',g:.4})),{t:14.55,type:'souffle',g:.4},...[...Array(11)].map((_,i)=>({t:17+i*.17,type:'pose',g:.45+i*.04})),{t:18,type:'choc',g:.7}]};
 const pret0=window.pret;window.pret=(async()=>{await pret0;await charge(0)})();
 window.image=async(t,ty)=>{await charge(t);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.imageSmoothingQuality='high';X.drawImage(im,0,0,1080,1920);
  const g=X.createLinearGradient(0,0,0,640);g.addColorStop(0,'rgba(10,10,28,.5)');g.addColorStop(.65,'rgba(10,10,28,.24)');g.addColorStop(1,'rgba(10,10,28,0)');X.fillStyle=g;X.fillRect(0,0,1080,640);
  if(t<3){if(t<1.5){gros('Ici, un projet',540,235,104,B);gros('abandonné',540,360,116,OR2)}else{gros('devient un',540,1190,88,B);gros('MONSTRE',540,1325,186,OR2,t<MONSTRE?0.001:1+.35*(1-S(seg(t,MONSTRE,MONSTRE+.16))))}}
  else sous(t,t>4.9&&t<8?1400:300,t>16.8?80:98);
  if(t>=5.3&&t<6.65)niv(1,540,735,pop(t,5.35));
  if(t>=12.2&&t<14.55)niv(1+Math.floor(9*seg(t,13.3,14.02)),window.NX||210,window.NY||840,1+.12*Math.sin(Math.PI*seg(t,13.95,14.2)));
  const f=Math.max(0,1-Math.abs(t-13.07)*5);if(f>0){X.fillStyle=`rgba(255,238,200,${.9*f})`;X.fillRect(0,0,1080,1920)}
  return document.getElementById('c').toDataURL(ty||'image/jpeg',.95)}})();
