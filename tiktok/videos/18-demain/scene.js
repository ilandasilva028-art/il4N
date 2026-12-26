/* 18 · Demain (3D) : un caillou grossit à chaque « Demain. », puis il le poursuit. Son étiquette ne change jamais : « 5 min ». */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,inn,outBack,lerp,rnd,P,mel,ap,clamp}=E,{V}=E3,PI=Math.PI,ROUGE='#ff5f57';
const L=2.1,M=5.45,N=8.05,ROULE=10.55,STOP=12.75,CASSE=13.4,TOMBE=13.9,FIN=15.85,ZF=8.5;
const LUNDI={haut:'#2467b5',bas:'#bfe0ee',soleil:'#fff0d2',int:2.35,dir:[-7,10,7],ciel:'#cfe6ff',sol:'#7d8a55',hemi:.7,contre:'#bfe0ff',ci:.7,pres:20,loin:75,env:.25,expo:.92,nuages:.47,clairN:.75},
MARDI={haut:'#3b3f86',bas:'#ffb27a',soleil:'#ffb066',int:2.7,dir:[9,5.5,6],ciel:'#ffc9a0',sol:'#6d5a48',hemi:.8,contre:'#ff9d6b',ci:1.1,pres:18,loin:65,env:.28,expo:.94,nuages:.55,clairN:.30},
MERCREDI={haut:'#0f1230',bas:'#6d4a7d',soleil:'#b9b4ff',int:1.9,dir:[-6,9,7],ciel:'#8d8fd0',sol:'#2c2a40',hemi:.75,contre:'#ff8a5c',ci:2.6,pres:14,loin:52,env:.24,expo:1.02,nuages:.50,clairN:.10},
MATIN={haut:'#4a5fae',bas:'#ffd09a',soleil:'#ffe0a8',int:2.4,dir:[7,7,8],ciel:'#ffe6c8',sol:'#8a7650',hemi:.7,contre:'#ffb46b',ci:1.6,pres:20,loin:75,env:.25,expo:.98,nuages:.52,clairN:.45};
let O=null;const monde=()=>{const D=E3.jardin(),b=E3.perso('#4390f8',{cote:1}),o=E3.perso('#ff7a12',{cote:-1}),r=E3.rocher(),e=E3.etiquette('5 min'),p=E3.rocher();p.fis.visible=false;
 const g=new E3.T.IcosahedronGeometry(1,7),q=g.attributes.position;for(let i=0;i<q.count;i++){const x=q.getX(i),y=q.getY(i),z=q.getZ(i),k=1+.24*Math.sin(x*4+y*3)+.14*Math.sin(z*6+x)+.05*Math.sin(x*11+z*9);q.setXYZ(i,x*k,y*k*.8,z*k)}g.computeVertexNormals();g.setAttribute('color',new E3.T.Float32BufferAttribute(new Float32Array(q.count*3).fill(1),3));
 const ec=E3.semis(g,E3.pierreMat,64,i=>E.mix('#666b80','#a9acba',rnd(i)));ec.castShadow=true;
 const fe=new E3.T.PlaneGeometry(.16,.09);const feu=E3.semis(fe,new E3.T.MeshStandardMaterial({color:'#fff',side:2,roughness:.9}),46,i=>['#d98a3d','#c9572e','#e0b04a'][i%3],false);
 const ec2=new E3.T.PointLight('#ffc766',0,14,1.4);E3.scene.add(ec2);return{D,b,o,r,e,p,ec,feu,flash:ec2,d:new E3.T.Object3D()}};
const ang=(a,b,k)=>a+(b-a)*k;
window.FILM={duree:18.6,fps:30,bpm:86,couverture:.5,ambiance:{racine:55,style:'piano',creux:[STOP,CASSE-.05]},
sons:[{t:0,type:'choc',g:.9},{t:.02,type:'souffle',g:.6},...[.22,.44,.66,.88,1.1,1.32,1.54].map(t=>({t,type:'pas',g:.7})),{t:.72,type:'choc',g:.45},{t:1.4,type:'choc',g:.5},{t:1.85,type:'souffle',g:.8},{t:L+.05,type:'cloche',g:.3},{t:2.45,type:'pop',g:.4},{t:4.1,type:'pop',g:.5},{t:M-.35,type:'souffle',g:.5},{t:M,type:'pose',g:.8},{t:5.75,type:'pop',g:.4},{t:6.4,type:'pop',g:.5},{t:N-.35,type:'souffle',g:.5},{t:N,type:'choc',g:.85},{t:9.5,type:'tic',g:.4},{t:10.1,type:'pose',g:.4},{t:ROULE,type:'choc',g:.6},...[10.75,10.97,11.19,11.41,11.63,11.85,12.07,12.29].map(t=>({t,type:'pas',g:.7})),{t:11.35,type:'choc',g:.45},{t:12.05,type:'choc',g:.45},{t:11.25,type:'pop',g:.6},{t:STOP,type:'pose',g:.9},{t:13.0,type:'tic',g:.6},{t:13.2,type:'tic',g:.7},{t:CASSE,type:'choc',g:.8},{t:CASSE+.05,type:'cloche',g:.6},{t:TOMBE+.42,type:'pop',g:.6},{t:15.0,type:'pop',g:.4},{t:FIN,type:'choc',g:.35},{t:17,type:'pop',g:.4}],
dessine(t){if(!O)O=monde();const{D,b,o,r,e,p,ec,feu,flash,d}=O,X=E.X,cam=E3.cam;D.temps(t*2.2);
 const hook=t<L,course=t>=ROULE&&t<STOP;let A,R=0,rz=0,rx=0,roul=0,secoue=0,cible,fov=40;
 A=hook?MERCREDI:t<M-.3?LUNDI:t<M+.1?E3.AMB(LUNDI,MARDI,S(seg(t,M-.3,M+.1))):t<N-.3?MARDI:t<N+.1?E3.AMB(MARDI,MERCREDI,S(seg(t,N-.3,N+.1))):t<CASSE?MERCREDI:E3.AMB(MERCREDI,MATIN,S(seg(t,CASSE,CASSE+1.1)));
 if(t>L&&t<ROULE){const s=t<M?seg(t,L,M):t<N?seg(t,M,N):seg(t,N,ROULE);A={...A,dir:[A.dir[0]*(1-.35*s),A.dir[1],A.dir[2]]}}
 const imp=(a,f,v=7)=>t>=a?f*Math.exp(-(t-a)*v)*Math.sin((t-a)*58):0;
 let pb=P.debout,bx=0,by=0,bz=0,yb=-.6,hb=0,ob=null,rg=0,ecq=0, po=P.debout,ox=0,oz=0,yo=PI+.6,ho=0,vo=true,tag=[0,0,0],tr=0;
 const cyc=(k,tt)=>k; if(hook||course||(t>=STOP)){ // --- le rocher le poursuit
  const tt=hook?t:t-ROULE,u=hook?tt:Math.min(tt,STOP-ROULE),z=hook?-6+4.4*u:lerp(0,ZF,1-Math.pow(1-u/(STOP-ROULE),1.35)*(1))*1;
  const z0=hook?z:.9+(ZF-.9)*(1-Math.pow(1-u/(STOP-ROULE),1.3));bz=z0;R=1.9;const reb=hook?Math.abs(Math.sin(tt/.72*PI))*.42*(tt<.02?0:1):course?Math.abs(Math.sin(tt/.72*PI))*.25*seg(tt,.1,.5):0;
  const ec0=hook?lerp(3.7,3.0,seg(tt,0,1.5)):lerp(1.2+R*.55,R+.98,S(seg(tt,0,.6)));rz=bz-ec0;if(hook&&tt>1.45)rz+=9.5*inn(seg(tt,1.45,2.1));
  roul=(rz+20)/R*1.0;by=0;tag=[.62,R+.78+reb,rz+R*1.30];
  const ph=tt*2.25;pb=P.marche(ph,{amp:.20,penche:.24,course:1,leve:.15});by=.10*Math.abs(Math.sin(ph*2*PI));bx=(hook?-.55:-.45)+.10*Math.sin(tt*3);yb=-PI/2+(hook?.16:.10)*Math.sin(tt*2.2)-.10;hb=-1;ecq=1;{const w=Math.sin(tt*15)*.10;pb={...pb,m1:[.10+w,.99],m2:[.02-w,1.0]}}rg=.35*Math.sin(tt*4.1)*(hook?1:.6);
  if(hook&&tt>1.5){const k=S(seg(tt,1.5,1.95));bx-=2.6*k;by+=.7*Math.sin(PI*k);pb=mel(pb,{...P.lance,lean:.75,m1:[.42,.75],m2:[.40,.62]},k)}
  secoue=(hook?imp(0,.20)+imp(.72,.10)+imp(1.44,.12):imp(ROULE,.07)+imp(ROULE+.72,.06)+imp(ROULE+1.44,.06)+imp(STOP,.10));
  const cz=hook?bz+lerp(5.0,5.6,seg(tt,0,1.4))-(tt>1.45?0:0):bz+lerp(9.4,6.1,S(seg(tt,0,.7)));cam.position.set(hook?lerp(.45,.05,seg(tt,0,2)):lerp(0,.9,S(seg(tt,0,.7))),hook?.75:lerp(1.35,.9,S(seg(tt,0,.7))),cz);cible=[hook?.12:.05,hook?2.25:lerp(1.95,2.15,S(seg(tt,0,.7))),bz-1.4];fov=hook?46:lerp(40,45,S(seg(tt,0,.7)));
  vo=!hook;if(!hook){const f=S(seg(t,STOP-.2,STOP+.1));ox=lerp(1.0,1.45,f);oz=bz+.15;bx-=.18*(1-f);yo=lerp(-PI/2-.18,PI/2+.35,f);po=mel(P.marche(ph+.4,{amp:.19,penche:.16,course:1,leve:.13}),{...P.debout,head:-.1},f);ho=.5;tag=[lerp(-.30,-1.75,f),tag[1]+lerp(.55,-.05,f),lerp(tag[2],rz+2.0,f)]}
  if(t>=STOP-.25){ // il s'arrête et fait face
   const k=S(seg(t,STOP-.25,STOP+.02));yb=lerp(yb,PI/2-.0,k);const stop={...P.tend,lean:.10,head:-.12,m1:[.36,.66],m2:[-.06,.42],p1:[.14,0],p2:[-.14,0]};pb=mel(pb,stop,k);by*=1-k;hb=lerp(-1,1,k);ecq=1-k;rg*=1-k;bx=lerp(bx,-.05,k);
   const c=S(seg(t,STOP-.3,STOP+.45)),a=lerp(0,-1.02,c);const dist=lerp(6.1,7.9,c);;cam.position.set(lerp(.9,Math.sin(a)*dist+.25,c),lerp(.9,1.25,c),bz-.9+Math.cos(a)*dist);cible=[lerp(.05,-.1,c),2.0,bz-lerp(1.4,1.25,c)];fov=lerp(45,44,c)}
 }else{ // --- lundi, mardi, mercredi
  const j=t<M?0:t<N?1:2,j0=[L,M,N][j];R=j===0?.17:j===1?lerp(.17,.66,outBack(seg(t,M,M+.32))):lerp(.66,1.62,outBack(seg(t,N,N+.38)));rz=0;roul=1.2;
  if(j===2){const w=S(seg(t,9.9,ROULE));roul+=.10*Math.sin((t-9.9)*14)*w;rz=.35*w*w}
  bx=-1.42;bz=j===2?lerp(.3,.95,S(seg(t,N,N+.2))):.3;{const e=j===2?S(seg(t,N,N+.2)):0;ox=1.42+.10*e;oz=bz+.75*e}yb=-.55;yo=PI+.55;
  const v=(a,c)=>S(seg(t,a,a+.2))*(1-S(seg(t,c-.2,c)));pb={...P.debout,lean:.02,head:.08};
  const non={...P.debout,lean:-.07,head:-.12,m1:[.25,.66]};pb=mel(pb,non,v(4.05,5.2)+v(6.35,7.6));rg=-.5*(v(3.5,5.3)+v(6.0,7.7));
  po=mel(po,{...P.tend,lean:.22,head:.25,m1:[.30,.36]},v(2.4,4.2));po=mel(po,{...P.tend,lean:.06,head:.05,m1:[.32,.56]},v(5.7,7.0));ho=v(5.7,7.6)*-.4;
  if(j===2){const k=S(seg(t,N,N+.2));pb=mel(pb,{...P.debout,lean:-.20,head:-.55,hy:.41,m1:[.13,.60],m2:[.09,.56],p1:[.12,0],p2:[-.10,0]},k);hb=-k;ecq=k;po=mel(po,{...P.debout,lean:-.12,head:-.55},k);ho=-k*.7;yb=lerp(-.55,.35,k);yo=lerp(PI+.55,PI-.35,k);
   const f=S(seg(t,10.15,ROULE));yb=lerp(yb,-PI/2,f);pb=mel(pb,{...P.debout,lean:.1,head:-.05,m1:[.12,.55],m2:[-.1,.5]},f);bx=lerp(bx,-1.35,f);bz=lerp(bz,2.0,f)}
  tag=j===0?[.62,.74,.12]:[lerp(.2,.28,seg(R,.66,1.6)),R*1.52,R*1.27+rz+.05];tr=j===0?-.12:0;
  secoue=imp(L,.0)+imp(M,.05)+imp(N,.16);const s=seg(t,j0,[M,N,ROULE][j]);const plan=[[[1.1,2.0,8.6],[.3,1.9,8.9]],[[-1.2,1.7,9.1],[-.3,1.6,8.8]],[[.8,.8,10.6],[0,1.35,11.2]]][j].map(q=>V(...q));cam.position.lerpVectors(plan[0],plan[1],S(s));cible=[0,j===2?2.15:1.85,0]}
 // --- finale
 const fin=t>=CASSE;if(fin){const k=S(seg(t,CASSE+.5,TOMBE+.75));yb=lerp(PI/2,-.62,k);bx=lerp(-.05,-.55,k);const tient={...P.debout,lean:.02,head:.16,m1:[.30,.56],m2:[-.04,.41]};pb=mel(pb,mel(tient,{...tient,head:-.02,m1:[.30,.60]},S(seg(t,14.9,15.3))),S(seg(t,CASSE+.15,CASSE+.5)));hb=lerp(1,.15,k);ecq=.5*S(seg(t,14.3,14.6));rg=-.35*S(seg(t,15.3,15.7));
  const m=S(seg(t,14.1,15));ox=lerp(1.45,1.12,m);oz=lerp(ZF+.15,ZF,m);yo=lerp(PI/2+.35,PI+.62,S(seg(t,13.5,14.3)));po=m>0&&m<1?mel(P.debout,P.marche((t-14.1)*2,{amp:.12}),Math.sin(PI*m)):P.debout;po=mel(po,{...P.debout,head:.12},m);ho=.2;
  const c=S(seg(t,CASSE+.1,14.9)),dep=cam.position.clone(),q=V(.15,1.75,ZF+8.2-.35*seg(t,14.9,18.6));cam.position.lerpVectors(dep,q,c);cible=[lerp(cible[0],.1,c),lerp(cible[1],1.75,c),lerp(cible[2],ZF,c)];fov=lerp(fov,40,c);secoue+=imp(CASSE,.12)}
 cam.position.x+=secoue*.5;cam.position.y+=secoue;cam.fov=fov;cam.updateProjectionMatrix();cam.lookAt(...cible);cam.rotation.z+=secoue*.05;cam.updateMatrixWorld();{const dv=V(0,0,0);cam.getWorldDirection(dv);const pr=q=>V(...q).sub(cam.position).dot(dv);E3.coupe(cam.position.x<-2.5?Math.max(.1,Math.min(pr([bx,1,bz]),fin?99:pr(tag))-.7):0)}
 const cl=(f,g)=>Math.sin(t*f+g)>.985?1:0;b.pose(pb,bx,by,bz,yb,{humeur:hb,regard:rg,ecarquille:ecq,clin:ecq>.5?0:cl(2,1)});o.g.visible=vo;if(vo)o.pose(po,ox,0,oz,yo,{humeur:ho,clin:cl(2.3,0)});
 // rocher
 const reb=tag[1]-(R+.78);r.g.visible=!fin;r.g.position.set(0,(hook||course)?R*.97+Math.max(0,reb):R*.93,rz);r.g.scale.setScalar(R);const gel=t>=STOP?0:0;r.m.rotation.set(0,0,0);r.g.rotation.set(t>=STOP?0:roul,.4*0,0);r.fissure(seg(t,STOP+.12,CASSE));if(r.fis.visible){r.g.rotation.set(0,PI,0)}else if(t>=STOP-.05)r.g.rotation.set(0,PI,0);
 // caillou dans la main
 const main=b.main(0);p.g.visible=fin;let py=0,pp=[0,0,0];if(fin){const k=seg(t,CASSE,TOMBE+.42),h=k<1?1:0;pp=[lerp(0,main.x,S(k)),lerp(1.9,main.y+.17,k)+1.1*Math.sin(PI*k),lerp(rz,main.z,S(k))];p.g.position.set(...pp);p.g.scale.setScalar(.135);p.g.rotation.set(k*9,k*5,.3)}
 const te=fin?[pp[0]+.0,pp[1]-.10,pp[2]+.18]:tag;e.position.set(te[0],te[1],te[2]);e.scale.setScalar(fin?.6:hook?1.25:course?1.15:t>=STOP?1.05:1);e.lookAt(cam.position.x,te[1],cam.position.z);e.rotateZ(tr+Math.sin(t*(hook||course?9:2.3))*(hook||course?.16:.05));
 // éclats
 const kk=t-CASSE;for(let i=0;i<64;i++){if(kk<0){d.position.set(0,-9,0);d.scale.setScalar(.001)}else{const a=rnd(i*2.1)*PI*2,h=rnd(i*4.7),q=R*.8*Math.sqrt(rnd(i*3.3)),v=2.2+4.6*rnd(i*8.1),sz=.10+.26*rnd(i*6.6),y0=.3+h*3.1,vy=2+5*rnd(i*9.7),yy=y0+vy*kk-7.5*kk*kk,sol=sz*.55,x=Math.cos(a)*(q+v*Math.min(kk,.95)),z=rz+Math.sin(a)*(q*.8+v*.8*Math.min(kk,.95))-.6*Math.min(kk,1);d.position.set(z>ZF-1.2&&Math.abs(x)<2?Math.sign(x)*(2+Math.abs(x)*.3):x,Math.max(sol,yy),Math.min(z,ZF+1.3));d.rotation.set(rnd(i)*6+(yy>sol?kk*7:4),rnd(i*2)*6+(yy>sol?kk*5:2),0);d.scale.setScalar(sz)}d.updateMatrix();ec.setMatrixAt(i,d.matrix)}ec.instanceMatrix.needsUpdate=true;
 // feuilles emportées par le vent (mercredi)
 const ven=hook||(t>N-.2&&t<CASSE+.6);feu.visible=ven;if(ven){for(let i=0;i<46;i++){const u=(rnd(i)+t*(.22+.2*rnd(i*3)))%1;d.position.set(-6+12*u,.4+4.6*rnd(i*5)+.5*Math.sin(t*3+i),cam.position.z-5-8*rnd(i*7));d.rotation.set(t*5+i,t*3+i*2,i);d.scale.setScalar(1);d.updateMatrix();feu.setMatrixAt(i,d.matrix)}feu.instanceMatrix.needsUpdate=true}
 const nuit=hook?1:t<N?0:t<CASSE?S(seg(t,N-.2,N+.3)):1-S(seg(t,CASSE,CASSE+1));D.vitre.emissiveIntensity=.15+2.4*nuit+.5*S(seg(t,M,N));D.ampoule.emissiveIntensity=3.2*nuit;D.lampe.intensity=16*nuit;D.mNuage.color.set(E.mix(A.bas,'#ffffff',.55-.4*nuit));
 flash.position.set(0,1.9,rz+.9);flash.intensity=t>STOP?(fin?90*Math.exp(-(t-CASSE)*3.2):26*seg(t,STOP+.1,CASSE)):0;
 A={...A};E3.lumiere(A,0,(hook||t>=ROULE)?bz-1:0);
 // soleil, lune, étoiles peints dans le ciel
 A.avant=X=>{const n=nuit;if(n>0)for(let i=0;i<90;i++){X.globalAlpha=n*(.3+.6*rnd(i*3))*(.7+.3*Math.sin(t*3+i));X.fillStyle='#fff';X.beginPath();X.arc(rnd(i)*1080,rnd(i*1.7)*760,1.2+1.8*rnd(i*9),0,7);X.fill()}X.globalAlpha=1;
  const astre=(x,y,r,c,a)=>{if(a<=0)return;X.save();X.globalAlpha=a;E.lueur(x,y,r*5,c,.55);X.fillStyle=E.mix(c,'#ffffff',.45);X.beginPath();X.arc(x,y,r,0,7);X.fill();X.restore()};
  if(!hook&&t<M+.1)astre(lerp(170,330,seg(t,L,M)),lerp(640,560,seg(t,L,M)),46,'#ffe9a8',1-S(seg(t,M-.3,M)));if(t>M-.1&&t<N+.1)astre(lerp(800,900,seg(t,M,N)),lerp(600,730,seg(t,M,N)),58,'#ff9a4d',S(seg(t,M-.1,M+.15))*(1-S(seg(t,N-.3,N))));if(n>0)astre(870,560,44,'#cfd4ff',n);if(fin)astre(820,lerp(820,640,seg(t,CASSE,FIN)),64,'#ffd07a',S(seg(t,CASSE+.2,CASSE+1.1)))};
 E3.rendre(A,.30+.12*nuit);
 // traînées de vitesse et poussière
 const pous=(x,y,z,s,a)=>{const q=E3.ecran(V(x,y,z));if(q[2]>1)return;const dd=cam.position.distanceTo(V(x,y,z)),rr=s*1500/dd/(fov/40);E.lueur(q[0],q[1],rr,hook||nuit>.5?'#b9a3c9':'#efdcbb',a)};
 const nuage=(a,z,l,n)=>{const k=seg(t,a,a+.9);if(k>0&&k<1)for(let i=0;i<n;i++)pous((i%2?1:-1)*(l+1.6*out(k)*rnd(i*3)),.2+.7*rnd(i)*k,z+.8*(rnd(i*5)-.2),.45+.5*k,.5*(1-k))};
 nuage(M,.4,.5,8);nuage(N,.8,1.3,16);nuage(CASSE,ZF-1,.4,26);if(hook||course)for(let i=0;i<14;i++){const k=(t*1.6+rnd(i))%1;pous((rnd(i*3)-.5)*4.6,.15+.9*k*rnd(i*7),rz+R*.7-1.8*k,.35+.7*k,.42*(1-k))}if(hook)nuage(0,rz+1.2,.9,14);
 const vite=hook?1:course?S(seg(t,ROULE+.1,ROULE+.5)):0;if(vite){X.save();X.translate(540,1010);for(let i=0;i<26;i++){const a=rnd(i+Math.floor(t*20)*7)*PI*2,r0=640+220*rnd(i*3+Math.floor(t*20)),l=160+260*rnd(i*5);X.strokeStyle=`rgba(255,240,225,${.17*vite})`;X.lineWidth=3+4*rnd(i);X.beginPath();X.moveTo(Math.cos(a)*r0,Math.sin(a)*r0*1.45);X.lineTo(Math.cos(a)*(r0+l),Math.sin(a)*(r0+l)*1.45);X.stroke()}X.restore()}
 if(fin&&t<CASSE+.5){X.fillStyle=`rgba(255,238,200,${.75*(1-S(seg(t,CASSE,CASSE+.45)))})`;X.fillRect(0,0,1080,1920)}
 if(hook){const f=S(seg(t,L-.16,L));X.fillStyle=`rgba(6,7,14,${f})`;X.fillRect(0,0,1080,1920)}else{const f=1-S(seg(t,L,L+.22));if(f>0){X.fillStyle=`rgba(255,250,235,${f*.9})`;X.fillRect(0,0,1080,1920)}}
 // lisibilité du titre
 const g=X.createLinearGradient(0,0,0,560);g.addColorStop(0,'rgba(8,10,24,.58)');g.addColorStop(.65,'rgba(8,10,24,.26)');g.addColorStop(1,'rgba(8,10,24,0)');X.fillStyle=g;X.fillRect(0,0,1080,560);const g2=X.createLinearGradient(0,1430,0,1920);g2.addColorStop(0,'rgba(6,7,14,0)');g2.addColorStop(1,'rgba(6,7,14,.72)');X.fillStyle=g2;X.fillRect(0,1430,1080,490);
 const qb=E3.ecran(b.tete()),qo=vo?E3.ecran(o.tete()):0,B={col:'#cfe3ff'};
 if(!hook){E.bulle('Tu le ramasses ?',qo[0],qo[1]-12,ap(t,2.45,5.1),{sz:46});E.bulle('Demain.',qb[0],qb[1]-12,ap(t,4.1,M-.1),{...B,sz:60});E.bulle('Et maintenant ?',qo[0],qo[1]-12,ap(t,5.75,7.5),{sz:46});E.bulle('Demain.',qb[0],qb[1]-12,ap(t,6.4,N-.1),{...B,sz:60});
  if(t>11.2&&t<12.6)E.bulle('Arrête de fuir !',qo[0],qo[1]-12,ap(t,11.25,12.5),{sz:54});E.bulle('C’était que ça ?',qb[0],qb[1]-12,ap(t,15.0),{...B,sz:52})}
 const T=(a,c,f)=>E.bloc(t,a,c,f);
 T(0,L-.12,k=>{E.texte('Ça devait prendre',540,205,104,BLANC,{k});E.texte('5 minutes.',540,335,146,ROUGE,{k})});
 [[L,M-.25,'LUNDI','UN CAILLOU'],[M,N-.25,'MARDI','UNE PIERRE'],[N,ROULE-.05,'MERCREDI','UN ROCHER']].forEach(([a,c,h,s])=>T(a+.05,c,k=>{E.texte(h,540,225,136,'#ffd27d',{k});E.texte(s,540,340,58,BLANC,{k,poids:700})}));
 T(FIN,99,k=>E.ligne([['C’est l’attente ',BLANC],['qui pèse.','#ffc067']],540,230,84,{k}));T(17,99,k=>E.texte('Tu repousses quoi ?',540,348,68,BLANC,{poids:700,k}));
 E.signature();E.grain(t)}}})();
