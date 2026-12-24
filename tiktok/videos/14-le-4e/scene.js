/* 14 · Immeuble, épisode 1 : le 4e, « À quoi bon ? ». Une porte fermée un soir, et il n'a jamais réessayé. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,P,mel}=E,{FH,NB,XG,XD,place,monte}=I;
const K=1.07,GRIS='#8b93b5',VIF='#ff5252',T=195,XH=893,YT=-FH*NB;
const cle=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],seg(t,k[i-1][0],k[i][0]));return k[k.length-1][1]};
const HV=t=>cle(t,[[3.15,4],[5.35,7]]),HD=t=>cle(t,[[7.75,7],[9.35,4]]),HO=t=>cle(t,[[11.25,4.02],[12.0,4.55],[13.05,7]]),OUV=13.45;
const gris=t=>t<2.35?1:t<2.8?1-S(seg(t,2.35,2.8)):t<13.9?S(seg(t,6.6,9.3)):1-S(seg(t,14.15,15.2));
/* caméra : [t, cx, cy, z] ; 'v' suit le voisin, 'd' la descente, 'o' Orange */
const LARGE=[545,-1050,.5],DEBUT=[560,-1215,.74],CHEZ=[715,-1345,1.62],PORTE=[800,YT-150,1.55];
const suivi=(h)=>{const o=place(h);return[570,o.y-110,1.12]};
const CAM=[[0,DEBUT],[.18,DEBUT],[1.0,CHEZ],[2.35,CHEZ],[2.85,'v'],[4.95,'v'],[5.45,PORTE],[7.7,PORTE],[8.2,'d'],[9.1,'d'],[9.55,CHEZ],[11.85,CHEZ],[12.25,'o'],[12.85,'o'],[13.2,PORTE],[14.0,PORTE],[14.35,CHEZ],[15.9,CHEZ],[16.75,LARGE],[99,LARGE]];
const vue=(c,t)=>c==='v'?suivi(HV(t)):c==='d'?suivi(HD(t)):c==='o'?suivi(HO(t)):c;
const cam=t=>{let i=1;while(i<CAM.length-1&&t>=CAM[i][0])i++;const a=vue(CAM[i-1][1],t),b=vue(CAM[i][1],t),k=S(seg(t,CAM[i-1][0],CAM[i][0]));return[lerp(a[0],b[0],k),lerp(a[1],b[1],k),a[2]*Math.pow(b[2]/a[2],k)]};
const COUPS=[5.75,6.0,6.25,6.75];
const son=[{t:.1,type:'tic',g:.8},{t:.15,type:'cloche',g:.35},{t:.35,type:'souffle',g:.6},{t:1.1,type:'pop',g:.5},...[0,1,2,3,4,5,6].map(i=>({t:2.35+i*.06,type:'tic',g:.55})),{t:2.4,type:'souffle',g:.8},...Array.from({length:15},(_,i)=>({t:2.9+i*.165,type:'pas',g:.6})),...COUPS.map((t,i)=>({t,type:i<3?'pose':'choc',g:i<3?.9:.8})),{t:7.0,type:'eteint',g:.35},...Array.from({length:7},(_,i)=>({t:7.9+i*.24,type:'pas',g:.35})),{t:9.95,type:'choc',g:.5},{t:10.4,type:'choc',g:.5},{t:10.85,type:'choc',g:.5},{t:11.4,type:'pop',g:.5},...Array.from({length:8},(_,i)=>({t:12+i*.14,type:'pas',g:.5})),{t:OUV,type:'choc',g:.6},{t:OUV+.05,type:'cloche',g:.7},{t:14.6,type:'pop',g:.4},{t:15.25,type:'pas',g:.6},{t:15.5,type:'pas',g:.6},{t:16.1,type:'souffle',g:.5},{t:17.0,type:'pop',g:.5}];
const titres=[[0,1.35,[['« À quoi bon ? »',BLANC]],[['Il dit ça à tout le monde.','#aab2d6']]],[1.35,2.4,[['« À quoi bon ? »',BLANC]],[['Voilà pourquoi.',VIF]]],[2.8,5.4,[['3 ANS PLUS TÔT',BLANC]],[['Il montait ',BLANC],['en courant.',VIF]]],[5.55,7.6,[['Un soir, la porte',BLANC]],[['était fermée.','#ff7a70']]],[7.75,9.8,[['Il n’a jamais',BLANC]],[['réessayé.','#ff7a70']]],[9.9,11.2,null,null],[11.35,13.0,[['Et ce soir…',ORANGE]],null],[OUV,14.15,[['Elle est ',BLANC],['ouverte.','#ffd166']],null],[14.45,16.2,[['Fermée un soir.',BLANC]],[['Pas pour toujours.','#ffd166']]],[16.75,99,[['Quelle fenêtre',BLANC]],[['on ouvre demain ?','#ffd166']]]];
window.FILM={duree:18.6/K,bpm:88,couverture:1.0,ambiance:{racine:55,style:'piano',creux:[7/K,13.3/K]},sons:son.map(s=>({...s,t:s.t/K})),
dessine(t0){const t=t0*K,X=E.X,[cx,cy,z]=cam(t),aube=S(seg(t,13.1,14.2))*.95,g=gris(t),passe=t>2.55&&t<9.6,retour=t>2.35&&t<2.8;
 const sy=lerp(1010,1065,S(clamp((1.1-z)/.6)));
 I.ciel(aube,cy);X.save();X.translate(540,sy);X.scale(z,z);X.translate(-cx,-cy);
 E.lueur(150,YT-330,330,'#cfdcff',.32*(1-aube));X.globalAlpha=1-aube;X.fillStyle='#e8edff';X.beginPath();X.arc(150,YT-330,54,0,7);X.fill();X.globalAlpha=1;
 if(aube>0){E.lueur(430,YT-40,900,'#ffc46b',.8*aube);X.globalAlpha=aube;X.fillStyle='#ffe3a6';X.beginPath();X.arc(430,YT-60,125,0,7);X.fill();X.globalAlpha=1}
 I.ville(aube);
 const chez=t<2.6?(t>.10&&t<.17||t>.24&&t<.29?.25:1)*1.25:t<9.3?.0:S(seg(t,13.7,14.6));
 const lum=f=>{if(f===4)return Math.max(chez,passe&&t<8.8?S(seg(HV(t),4.02,4.2)):0);if(passe)return t<8?S(seg(HV(t),f+.02,f+.2)):S(seg(HD(t),f-.05,f+.15));if(t>12&&f>4)return S(seg(HO(t),f+.02,f+.2));return 0};
 I.batiment({t,cy,lum});if(t<2.6)E.lueur(735,-FH*4-140,520,'#ffb45c',.5*chez*(1-S(seg(t,.6,1.2))*.7));
 I.chat(600,-FH*5-7,t,.95,1);
 I.cabanon({cadenas:t<9.6,ouvre:outBack(seg(t,OUV,OUV+.4))*.999,tremble:COUPS.reduce((a,c)=>a+(t>c&&t<c+.25?Math.sin((t-c)*90)*5*(1-(t-c)*4):0),0)});
 // chez lui : fauteuil, cadre du toit au mur, toile
 {const y=-FH*4-6;I.bloc('#c9a26b',600,y-190,84,62,4);X.fillStyle='#e58a58';X.fillRect(606,y-184,72,50);X.fillStyle='#ffe3a6';X.beginPath();X.arc(642,y-148,14,Math.PI,0);X.fill();X.fillStyle='#4a2f4c';X.fillRect(606,y-148,72,14);if(!passe||t>9.35)I.toile(604,y-186,t<2.6?58:58*seg(t,9.9,11.2),.7);}
 // les gens qui passent pendant 3 ans
 [[9.95,BLEU],[10.4,'#4fd19a'],[10.85,'#ffd166']].forEach(([d,c])=>{const k=(t-d)/.62;if(k<=0||k>=1)return;const h=4+k*.98,o=place(h);X.globalAlpha=.8*Math.sin(Math.PI*k)**.4;E.perso(o.x,o.y,T,c,monte(h*1.4,{course:.5}),{ombre:0});X.globalAlpha=1});
 // ORANGE
 {let h=null;if(t<2.45)h=lerp(4.12,4.46,seg(t,0,2.4));else if(t>11.2)h=HO(t);
  if(h!==null){const o=place(h);let p=monte(h*(t<2.45?1.6:1.25),{course:t>12?.6:.1}),x=o.x,y=o.y,dir=o.s;
   if(h>=NB){x=lerp(XD,935,seg(t,13.05,13.2));dir=-1;y=YT-8;p=mel(P.debout,{...P.lance,m1:[.33,.60],m2:[.30,.52]},S(seg(t,13.15,OUV)));if(t>OUV+.15){const k=S(seg(t,OUV+.2,OUV+.95));x=lerp(935,640,k);p=mel(P.marche(t*2.2,{amp:.16}),P.victoire,S(seg(t,OUV+.75,OUV+1)))}if(t>16)x=640}
   E.perso(x,y,205,ORANGE,p,{dir,ombre:0})}}
 // LE VOISIN DU 4e
 {const col=E.mix(VIF,GRIS,g),yh=-FH*4-6;let x=XH,y=yh,dir=-1,p={...P.debout,lean:.12*g,head:.05+.35*g,m1:[.10,.42]},hum=g>.6?'triste':'',clin=Math.sin(t*2)>.985?1:0;
  if(t>1&&t<2.35)p={...p,head:.05+.10*Math.sin(t*9),m1:[.15,.52]};
  if(t>=2.55&&t<3.15){const k=seg(t,2.6,3.15);x=lerp(XH,XG,k);dir=-1;p=P.marche(t*3,{amp:.2,penche:.2,course:.7})}
  else if(t>=3.15&&t<5.35){const h=HV(t),o=place(h);x=o.x;y=o.y;dir=o.s;p=monte(h*1.35,{course:.8,penche:.22})}
  else if(t>=5.35&&t<7.75){x=lerp(XD,936,seg(t,5.35,5.5));y=YT-8;dir=-1;const c=COUPS.reduce((a,c)=>Math.max(a,t>c-.1&&t<c+.12?1-Math.abs(t-c)/.12:0),0);
   p=mel(P.debout,{...P.lance,m1:[.27,.66],m2:[.24,.52],lean:.08},S(seg(t,5.45,5.65)));p={...p,m1:[p.m1[0]+.07*Math.max(0,c),p.m1[1]],lean:p.lean+.14*Math.max(0,c)};
   p=mel(p,{...P.abattu,lean:.2,head:.7},S(seg(t,6.95,7.35)))}
  else if(t>=7.75&&t<9.35){const h=HD(t),o=place(h);x=h>=NB?XD:o.x;y=o.y;dir=-o.s;p={...monte(-h*1.1,{amp:.1,penche:.16},-1),head:.6};hum='triste'}
  else if(t>=9.35&&t<9.9){const k=S(seg(t,9.35,9.9));x=lerp(XG,XH,k);dir=1;p={...P.marche(t*2,{amp:.11,penche:.15}),head:.55};hum='triste'}
  else if(t>=13.9){const q=S(seg(t,14.35,14.8));p=mel(p,{...P.debout,head:-.38,lean:-.03,m1:[.08,.41]},q);if(t>=15.05&&t<15.9){x=lerp(XH,XG+4,seg(t,15.05,15.9));p=P.marche(t*2.2,{amp:.16,penche:.1})}else if(t>=15.9){const h=4+.95*S(seg(t,15.9,18.4)),o=place(h);x=o.x;y=o.y;dir=1;p=monte(h*1.4,{course:.3})}}
  if(t>13.9&&t<16.6){const a=S(seg(t,14.1,14.6))*(1-S(seg(t,16,16.6)));X.save();X.globalCompositeOperation='lighter';const gr=X.createLinearGradient(XD,-FH*5,XG,-FH*4);gr.addColorStop(0,`rgba(255,190,100,${.5*a})`);gr.addColorStop(1,'rgba(255,190,100,0)');X.fillStyle=gr;X.beginPath();X.moveTo(1015,-FH*5);X.lineTo(900,-FH*5);X.lineTo(560,-FH*4-6);X.lineTo(1015,-FH*4-6);X.fill();X.restore()}
  E.perso(x,y,T,col,p,{dir,humeur:hum,clin:t>6.95&&t<7.7?1:clin,ombre:0});
  if(t<2.4)I.bulle('À quoi bon ?',XH-4,yh-T-12,outBack(seg(t,1,1.25))*(1-S(seg(t,2.25,2.4))),1);
  if(t>9.9&&t<11.25)I.bulle('À quoi bon ?',XH-4,yh-T-12,outBack(seg((t-9.95)%.45,0,.16)),1);
  if(t>11.3&&t<12.4)I.bulle('C’est fermé, là-haut.',XH-4,yh-T-12,outBack(seg(t,11.4,11.65))*(1-S(seg(t,12.2,12.4))),1);}
 // choix du public
 if(t>17)[1,2,3,5,6].forEach((f,i)=>{const k=outBack(seg(t,17+i*.09,17.25+i*.09))*(1+.05*Math.sin(t*6+i));E.pastille(f===1?'1er':f+'e',250,-FH*f-FH/2,'#ffd166',{sz:100,k})});
 X.restore();
 if(retour){for(let i=0;i<46;i++){X.fillStyle=`rgba(255,255,255,${.05+.12*E.rnd(i+Math.floor(t0*60))})`;X.fillRect(0,E.rnd(i*3.1+Math.floor(t0*60)*1.7)*1920,1080,2+E.rnd(i)*12)}E.texte('◀◀',540,900,190,BLANC,{a:.85})}
 {const gd=X.createLinearGradient(0,0,0,600),a=.86*(1-.55*aube*clamp((1.2-z)/.6));gd.addColorStop(0,`rgba(8,10,20,${a})`);gd.addColorStop(.6,`rgba(8,10,20,${a*.72})`);gd.addColorStop(1,'rgba(8,10,20,0)');X.fillStyle=gd;X.fillRect(0,0,1080,600)}
 for(const[a,b,l1,l2]of titres){if(t<a||t>=b)continue;const k=a===0||a===1.35?1:outBack(seg(t,a,a+.28)),al=1-S(seg(t,b-.12,b));X.save();X.globalAlpha=(a===0?1:al);if(l1)E.ligne(l1,540,235,l2||a>13?100:104,{k});if(l2)E.ligne(l2,540,345,a===0||a===2.8?66:92,{k:a===0?1:outBack(seg(t,a+(a===1.35?0:.18),a+.45))});X.restore()}
 if(t>9.9&&t<11.25){const n=Math.min(3,1+Math.floor((t-9.95)/.45));E.ligne([[Math.max(1,n)+(n>1?' ans ':' an '),BLANC],['sans essayer.','#ff7a70']],540,270,90,{k:1+.06*(1-seg((t-9.95)%.45,0,.2))})}
 if(z>.8)E.signature();E.grain(t)}}})();
