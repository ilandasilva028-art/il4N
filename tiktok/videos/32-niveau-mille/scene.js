/* 32 · Niveau mille (suite du 31). Habillage 2D (mot énorme au centre, titre, sons) posé sur les images Blender du dossier 3d/. */
(()=>{const FI=window.IMAGES_S||15,{X,S,seg,outBack}=E,OR='#ffd23f',B='#fffdf8',RO='#ff3b30',D=20.6,NI=Math.floor(D*FI);let pr=-1,im=null;
 const charge=async t=>{const i=Math.min(NI-1,Math.max(0,Math.floor(t*FI+1e-4)));if(i===pr)return;const o=new Image();o.src='/videos/32-niveau-mille/3d/'+String(i).padStart(5,'0')+'.png';await o.decode();im=o;pr=i};
 const gros=(s,x,y,sz,c,k=1,rot=0)=>{X.save();X.translate(x,y);X.rotate(rot);X.scale(k,k);X.font=`900 ${sz}px Inter`;X.letterSpacing=(-sz*.03)+'px';const w=X.measureText(s).width;if(w>850)X.scale(850/w,850/w);X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=sz*.24;X.strokeStyle='#111018';X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=20;X.shadowOffsetY=8;X.strokeText(s,0,0);X.shadowColor='transparent';X.fillStyle=c;X.fillText(s,0,0);X.restore()};
 // un seul mot à la fois, énorme, au centre ; les petits mots restent collés au suivant
 const PETIT=/^(le|la|les|un|une|il|ne|se|son|sa|dans|cette|l'|s'|la|de|puis|plus|mais)$/i,FORT=/exprès|poing|géant|moitié|épée|casse|écroule|raté|neuf|cent|quatre|dix|ville|applaudit|mille/i;
 const G=[];for(const p of window.MOTS||[]){let c=null;p.mots.forEach((m,i)=>{const s=m.m.replace(/'/g,'’').replace(/[.,:]$/,'');if(c&&c.petit&&(c.s+' '+s).length<13){c.s+=' '+s;c.b=m.b;c.petit=PETIT.test(m.m)}else{c={s,a:m.a,b:m.b,petit:PETIT.test(m.m)};G.push(c)}})}
 G.forEach((m,i)=>{m.f=Math.min(G[i+1]?G[i+1].a-.03:99,m.b+.30)});
 const mot=t=>{const m=G.find(m=>t>=m.a-.04&&t<m.f);if(!m)return;const k=1+.22*(1-S(seg(t,m.a-.04,m.a+.09)));gros(m.s.toUpperCase(),540,t>18.05?1490:1250,150,FORT.test(m.s)?OR:B,k)};
 const pop=(t,a)=>t<a?0:outBack(seg(t,a,a+.22)),claps=[];for(let t=15.55;t<18.9;t+=1/2.1)claps.push({t:+(Math.ceil(t*2.1-.5)/2.1+.5/2.1).toFixed(2),type:'pose',g:t<16.3?.45:.75});
 window.FILM={duree:D,fps:30,bpm:120,couverture:.35,ambiance:{racine:45,drop:4.95,calme:[[8.25,9.8],[15.35,18.5]]},
 sons:[{t:0,type:'souffle',g:.9},{t:.05,type:'choc',g:.5},{t:1.2,type:'souffle',g:.7},{t:2.1,type:'cloche',g:.35},{t:4.5,type:'souffle',g:.9},{t:4.95,type:'choc',g:1},{t:4.97,type:'tic',g:1},{t:5.05,type:'cloche',g:.6},...[5.5,5.7,5.85,6.05].map(t=>({t,type:'pose',g:.6})),{t:6.7,type:'souffle',g:.6},{t:7.5,type:'choc',g:1},{t:7.62,type:'pose',g:.9},{t:8.4,type:'pop',g:.35},...[...Array(14)].map((_,i)=>({t:10.15+i*.125,type:'tic',g:.3+.03*i})),{t:11.9,type:'cloche',g:.7},...[[13.48],[13.83],[14.18]].map(([t])=>({t,type:'choc',g:.55})),...[13.55,13.9,14.25].map(t=>({t,type:'cloche',g:.35})),...claps,{t:18.05,type:'souffle',g:.6},{t:18.6,type:'choc',g:1},{t:18.62,type:'cloche',g:.5},{t:19.6,type:'souffle',g:.9},{t:20.05,type:'choc',g:1}]};
 const p0=window.pret;window.pret=(async()=>{await p0;await charge(0)})();
 window.image=async(t,ty)=>{await charge(t);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.imageSmoothingQuality='high';X.drawImage(im,0,0,1080,1920);
  const g=X.createRadialGradient(540,900,620,540,960,1250);g.addColorStop(0,'rgba(8,8,20,0)');g.addColorStop(1,'rgba(8,8,20,.5)');X.fillStyle=g;X.fillRect(0,0,1080,1920);
  if(t<2.0){gros('UNE DEMI-ÉPÉE.',540,190,124,OR);gros('CONTRE ÇA.',540,318,112,B)}
  if(t>=10.05&&t<12.95)gros('ÉCHECS',540,235,130,B,pop(t,10.1));
  if(t>=18.6)gros('NIVEAU',540,235,130,B,pop(t,18.6));
  if(t<19.6&&!(t>=10.4&&t<12.95))mot(t);
  for(const c of[4.95,7.5,18.6]){const f=Math.max(0,1-Math.abs(t-c-.03)*9);if(f>0){X.fillStyle=`rgba(255,244,214,${(c===4.95?.9:.4)*f})`;X.fillRect(0,0,1080,1920)}}
  if(t>=20.05){X.fillStyle='#0b0a14';X.fillRect(0,0,1080,1920)}
  if(t>=19.6){gros('C’EST QUI ?',540,1250,172,OR,pop(t,19.6));gros('Dis ton idée 👇'.replace(' 👇',''),540,1395,84,B,pop(t,19.75))}
  return document.getElementById('c').toDataURL(ty||'image/jpeg',.95)}})();
