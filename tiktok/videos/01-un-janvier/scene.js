/* 01 · « J'attends le 1er janvier » contre « je commence ce soir ». Un bloc par jour = un escalier vers la porte. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,lerp,clamp,P,suite,mel}=E;
const T=228, LM=72, HM=30, N=9, X0=205, PORTE=X0+N*LM+62;      // marches
const jours=['24','25','26','27','28','29','30','31'];
const T1=5.0;                                                   // 1er janvier
// cale : temps -> date
const date=t=>{if(t<T1){const i=Math.min(7,Math.floor(t/(T1/8)));return[jours[i],'DÉC']}const d=1+Math.floor(clamp((t-T1)/6.1)*30.99);return[String(d),'JANV']};
const poseO=[.35,1.6,2.85,4.1,5.35,6.45,7.5,8.55,9.6];          // un bloc posé
const poseB=[5.55,5.9,6.25];
const bloc=(x,y,col,k=1)=>{const C=E.C;C.save();C.translate(x+LM/2,y);C.scale(k,k);C.fillStyle=E.mix(col,'#0a0c15',.28);C.beginPath();C.roundRect(-LM/2+1.5,-HM+1.5,LM-3,HM-3,7);C.fill();C.fillStyle=E.hexa('#ffffff',.22);C.beginPath();C.roundRect(-LM/2+5,-HM+4,LM-10,6,3);C.fill();C.restore()};
const colonne=(i,sol,col,t,tp,chute=0)=>{for(let h=0;h<=i;h++){if(t<tp)continue;E.C.save();if(h<i)E.C.globalAlpha=S(seg(t,tp,tp+.18));bloc(X0+i*LM,sol-h*HM+chute,col);E.C.restore()}};
const porte=(sol,ouvre)=>{const C=E.C,y=sol-N*HM;E.lueur(PORTE+36,y-90,185,'#ffd08a',.28+.55*ouvre);C.fillStyle='#2a2f49';C.fillRect(PORTE-52,y,150,8);C.fillStyle=E.mix('#3a4061','#fff3d6',.35+.65*ouvre);C.beginPath();C.roundRect(PORTE-10,y-185,92,185,[46,46,0,0]);C.fill();C.fillStyle='#141829';const w=92*(1-ouvre*.86);C.beginPath();C.roundRect(PORTE-10+92-w,y-185,w,185,[Math.min(46,w),46,0,0]);C.fill()};
function monte(t,tab,sol,col){let i=-1;for(let k=0;k<tab.length;k++)if(t>=tab[k]+.12)i=k;            // marche atteinte
 const tp=i>=0?tab[i]+.12:0,k=i>=0?S(seg(t,tp,tp+.36)):1;const x=lerp(X0+(i-1)*LM,X0+i*LM,k)+(i<0?-LM+34+LM-LM:34),y=sol-(lerp(i,i+1,k))*HM-Math.sin(Math.PI*k)*14*(k<1?1:0);
 const nx=tab[i+1];return{i,x:i<0?X0-LM+34:x,y:i<0?sol:y,k,nx}}
function orange(t,sol){porte(sol,S(seg(t,10.0,10.5)));for(let i=0;i<N;i++)colonne(i,sol,ORANGE,t,poseO[i]);
 const m=monte(t,poseO,sol),fini=t>9.95;let p,x=m.x,y=m.y;
 if(fini){const k=seg(t,10.25,11.0);x=lerp(m.x,PORTE+36,S(k));p=k<=0?P.debout:k<1?P.marche(t*1.9,{amp:.12}):P.victoire;if(k>=1)p=suite(t,[[11,P.debout],[11.3,P.victoire]]);}
 else{const r=m.k<1&&m.i>=0?P.marche(m.k*.5+.55,{amp:.12,leve:.16}):P.porte;p=m.nx?mel(r,P.accroupi,S(seg(t,m.nx-.32,m.nx-.02))*(t<m.nx+.02?1:1-S(seg(t,m.nx+.02,m.nx+.12)))):r;
  if(m.nx&&t<m.nx&&m.k>=1){const a=S(seg(t,m.nx-.32,m.nx));const g=outBack(seg(t,m.nx-.62,m.nx-.4));if(g>0)E.avecBloc=[lerp(x+.12*T,X0+(m.i+1)*LM,a),lerp(y-.52*T,sol-(m.i+1)*HM,a),g]}else E.avecBloc=null}
 if(fini)E.avecBloc=null;
 E.perso(x,y,T,ORANGE,p,{clin:Math.sin(t*2.1)>.985?1:0});if(E.avecBloc)bloc(E.avecBloc[0],E.avecBloc[1],ORANGE,E.avecBloc[2]);}
function bleu(t,sol){porte(sol,0);const eff=seg(t,8.0,8.5);for(let i=0;i<3;i++)colonne(i,sol,E.mix(BLEU,'#39435f',eff*.55),t,poseB[i]);
 const C=E.C;C.fillStyle='#2c3350';C.beginPath();C.roundRect(96,sol-36,96,36,8);C.fill();
 const assis=P.assis(36/T);let p,x=138,y=sol,o={tel:t<T1-.1||t>8.75,clin:Math.sin(t*1.7+1)>.98?1:0};
 if(t<T1)p=suite(t,[[0,assis],[T1-.02,P.victoire]],.3);
 else if(t<5.45){p=mel(P.victoire,P.marche(t*3,{course:1,penche:.2,amp:.18}),S(seg(t,5.15,5.35)));}
 else if(t<6.75){const m=monte(t,poseB,sol);x=m.x;y=m.y;p=m.k<1&&m.i>=0?P.marche(t*4,{amp:.14,penche:.2,course:1}):P.accroupi}
 else{const m=monte(9,poseB,sol);const k=S(seg(t,7.75,8.5));x=lerp(m.x,138,k);y=lerp(m.y,sol,E.inn(seg(t,7.75,8.4)));p=suite(t,[[6.75,P.porte],[7.2,P.abattu],[7.75,P.abattu],[7.85,q=>P.marche(-q*1.8,{amp:.1,penche:.2})],[8.7,assis]],.2);o.humeur='triste'}
 E.perso(x,y,T,BLEU,p,o)}
window.FILM={duree:15.6,bpm:112,couverture:3.4,ambiance:{drop:T1,racine:55},
sons:[{t:0,type:'choc',g:.7},...poseO.map((t,i)=>({t,type:'pose',g:.6+.03*i})),...poseB.map(t=>({t,type:'pose',g:.5,p:-.3})),...[...Array(8)].map((_,i)=>({t:i*T1/8,type:'tic',g:.4})),{t:T1,type:'cloche',g:.6},{t:7.1,type:'eteint',g:.4},{t:10.05,type:'cloche',g:.8},{t:12,type:'choc',g:1},{t:12.4,type:'pop',g:.6},{t:13,type:'choc',g:.7},{t:13.15,type:'pop',g:.6},{t:13.3,type:'pop',g:.6}],
dessine(t){const X=E.X;E.fond();
 // caméra : légère poussée continue
 X.save();const z=1+.018*t/15;X.translate(540,800);X.scale(z,z);X.translate(-540,-800);
 E.projecteur(300,330,858,520,BLEU,.13);E.projecteur(560,890,1420,620,ORANGE,.13);
 const s1=850,s2=1395;
 E.panneau(-40,300,1120,885,s1,()=>bleu(t,s1),.16);E.sol(s1,40,1040,BLEU);
 E.panneau(-40,890,1120,1520,s2,()=>orange(t,s2),.2);E.sol(s2,40,1040,ORANGE);
 const [j,m]=date(t),f=T1/8,pu=t<T1?1+.07*(1-out(seg(t%f,0,.18))):1+.14*(1-out(seg(t,T1,T1+.4)));
 E.pastille('« J’ATTENDS JANVIER »',70,372,BLEU,{al:'left',sz:33});E.pastille('« JE COMMENCE CE SOIR »',70,925,ORANGE,{al:'left',sz:33});
 X.restore();
 E.ligne([['MÊME BUT. ',BLANC]],405,178,82,{k:1});E.ligne([['PAS LE MÊME ',BLANC],['JOUR.',ORANGE]],405,266,66);
 E.calendrier(j,m,880,226,1.28*pu,t<T1?'#5d6787':'#ff5a4f');
 E.fin(t,12.0,[['Le bon moment,',BLANC]],[['c’est un ',BLANC],['mensonge.',ORANGE]]);
 E.signature();E.grain(t)}}})();
