/* 31 · Chaque échec rapporte un niveau. Habillage 2D (mot énorme au centre, titre, sons) posé sur les images Blender du dossier 3d/. */
(()=>{const FI=window.IMAGES_S||15,{X,S,seg,outBack}=E,OR='#ffd23f',B='#fffdf8',RO='#ff3b30',D=20.6,NI=Math.floor(D*FI);let pr=-1,im=null;
 const charge=async t=>{const i=Math.min(NI-1,Math.max(0,Math.floor(t*FI+1e-4)));if(i===pr)return;const o=new Image();o.src='/videos/31-niveau-zero/3d/'+String(i).padStart(5,'0')+'.png';await o.decode();im=o;pr=i};
 const gros=(s,x,y,sz,c,k=1,rot=0)=>{X.save();X.translate(x,y);X.rotate(rot);X.scale(k,k);X.font=`900 ${sz}px Inter`;X.letterSpacing=(-sz*.03)+'px';const w=X.measureText(s).width;if(w>850)X.scale(850/w,850/w);X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=sz*.24;X.strokeStyle='#111018';X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=20;X.shadowOffsetY=8;X.strokeText(s,0,0);X.shadowColor='transparent';X.fillStyle=c;X.fillText(s,0,0);X.restore()};
 // un seul mot à la fois, énorme, au centre ; les petits mots restent collés au suivant
 const PETIT=/^(le|la|les|un|une|il|ne|se|son|sa|dans|cette|l'|s'|la|de|puis|plus|mais)$/i,FORT=/échec|niveau|sait|rate|casse|rit|géant|enfuient|neuf|cent|quatre|dix|moitié|épée/i;
 const G=[];for(const p of window.MOTS||[]){let c=null;p.mots.forEach((m,i)=>{const s=m.m.replace(/'/g,'’').replace(/[.,:]$/,'');if(c&&c.petit&&(c.s+' '+s).length<13){c.s+=' '+s;c.b=m.b;c.petit=PETIT.test(m.m)}else{c={s,a:m.a,b:m.b,petit:PETIT.test(m.m)};G.push(c)}})}
 G.forEach((m,i)=>{m.f=Math.min(G[i+1]?G[i+1].a-.03:99,m.b+.30)});
 const mot=t=>{const m=G.find(m=>t>=m.a-.04&&t<m.f);if(!m)return;const k=1+.22*(1-S(seg(t,m.a-.04,m.a+.09)));gros(m.s.toUpperCase(),540,1250,150,FORT.test(m.s)?OR:B,k)};
 const pop=(t,a)=>t<a?0:outBack(seg(t,a,a+.22)),pas=[];for(let i=0;i<13;i++)pas.push({t:10.6+i*.14,type:'pas',g:.8});
 window.FILM={duree:D,fps:30,bpm:120,couverture:15.2,ambiance:{racine:45,drop:8.95,calme:[[12.45,14.1],[16.6,17.2]]},
 sons:[{t:.05,type:'souffle',g:.3},{t:.13,type:'choc',g:.55},{t:.58,type:'cloche',g:.5},{t:1.95,type:'cloche',g:.45},{t:3.1,type:'pas',g:.6},{t:3.5,type:'pas',g:.6},{t:3.9,type:'pas',g:.6},{t:4.3,type:'pas',g:.6},...[5.15,5.25,5.33,5.42,5.5].map(t=>({t,type:'pose',g:.8})),{t:5.52,type:'cloche',g:.45},{t:6.5,type:'souffle',g:.5},{t:6.75,type:'choc',g:.8},{t:6.77,type:'tic',g:1},{t:7.35,type:'pop',g:.5},{t:7.7,type:'pop',g:.35},{t:8.1,type:'pop',g:.35},{t:9.07,type:'choc',g:1},{t:9.8,type:'choc',g:1},...pas,{t:11.4,type:'choc',g:.7},{t:12.45,type:'souffle',g:.4},...[...Array(12)].map((_,i)=>({t:13+i*(.13-.004*i),type:'tic',g:.35+.04*i})),{t:14.2,type:'choc',g:1},{t:14.22,type:'cloche',g:.8},{t:14.5,type:'cloche',g:.4},{t:17.32,type:'cloche',g:.6},{t:17.75,type:'souffle',g:.6},{t:18.35,type:'choc',g:.6},{t:19.45,type:'souffle',g:.9},{t:20.05,type:'choc',g:1}]};
 const p0=window.pret;window.pret=(async()=>{await p0;await charge(0)})();
 window.image=async(t,ty)=>{await charge(t);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.imageSmoothingQuality='high';X.drawImage(im,0,0,1080,1920);
  const g=X.createRadialGradient(540,900,620,540,960,1250);g.addColorStop(0,'rgba(8,8,20,0)');g.addColorStop(1,'rgba(8,8,20,.5)');X.fillStyle=g;X.fillRect(0,0,1080,1920);
  if(t<2.15){gros('IL EST NUL.',540,190,132,RO);gros('REGARDE SON NIVEAU.',540,308,84,OR)}
  if(t>=14.2&&t<16.6)gros('NIVEAU',540,235,130,B,pop(t,14.25));
  if(t<19.45&&!(t>=14.2&&t<16.6))mot(t);
  for(const c of[.13,6.75,14.2]){const f=Math.max(0,1-Math.abs(t-c-.03)*9);if(f>0){X.fillStyle=`rgba(255,244,214,${(c>14?.85:.45)*f})`;X.fillRect(0,0,1080,1920)}}
  if(t>=20.05){X.fillStyle='#0b0a14';X.fillRect(0,0,1080,1920)}
  if(t>=19.45){gros('LA SUITE ?',540,1250,172,OR,pop(t,19.45));gros('Écris « 999 »',540,1395,84,B,pop(t,19.65))}
  return document.getElementById('c').toDataURL(ty||'image/jpeg',.95)}})();
