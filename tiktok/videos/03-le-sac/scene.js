/* 03 · Ce que tu portes. Même côte ; l'un garde tout, l'autre pose ses pierres une par une. */
(()=>{const {BLEU,ORANGE,BLANC,seg,S,out,outBack,inn,lerp,clamp,P,suite,mel,rnd}=E;
const T=250, PENTE=.20;
const MOTS=['REGRETS','RANCUNE','LA PEUR','HIER'],MOTB=['L’AVIS DES GENS','VIEILLES HISTOIRES','« ET SI… »'];
const LACHE=[2.0,4.1,6.2,8.3];                     // orange pose
const PREND=[1.4,3.5,5.6];                         // bleu ramasse
const V=(t,o)=>{let d=0,v=95;const n=60,dt=t/n;for(let i=0;i<n;i++){const u=i*dt;v=o?95+75*LACHE.filter(l=>u>l+.35).length:Math.max(0,[105,72,42,20][PREND.filter(l=>u>l+.35).length]*(1-S(seg(u,8.6,9.4))));const pause=(o?LACHE:PREND).some(l=>u>l-.3&&u<l+.3)?.25:1;d+=v*pause*dt}return d};
const pierre=(x,y,s,mot,a=1,col='#59627f')=>{const C=E.C;C.save();C.translate(x,y);C.globalAlpha*=a;C.fillStyle='#0a0c15';const f=(k)=>{C.beginPath();for(let i=0;i<8;i++){const g=i/8*6.283,r=s*(.86+.2*rnd(i*3+mot.length))*k;C.lineTo(Math.cos(g)*r*1.12,Math.sin(g)*r*.9)}C.closePath()};C.lineJoin='round';f(1.1);C.fill();f(1);C.fillStyle=col;C.fill();f(.6);C.fillStyle='rgba(255,255,255,.1)';C.fill();C.restore()};
function scene(t,sol,o){const C=E.C,d=V(t,o),col=o?ORANGE:BLEU,temps=o?LACHE:PREND;const x=o?lerp(300,560,S(seg(t,2,10))):lerp(330,250,S(seg(t,2,10)));
 const yy=X=>sol-(X-540)*PENTE;
 // montagnes en parallaxe
 for(const [v,h,cc] of[[.12,190,'#161d36'],[.3,110,'#1c2442']]){C.fillStyle=o?E.mix(cc,'#4a2f2a',.35):cc;C.beginPath();C.moveTo(-60,sol+260);for(let X=-60;X<=1140;X+=20){const w=X+d*v;C.lineTo(X,yy(X)-h*(.55+.32*Math.sin(w*.0071)+.18*Math.sin(w*.017+2)))}C.lineTo(1140,sol+260);C.fill()}
 // pente
 C.fillStyle=o?'#241a1c':'#141a30';C.beginPath();C.moveTo(-60,yy(-60));C.lineTo(1140,yy(1140));C.lineTo(1140,sol+300);C.lineTo(-60,sol+300);C.fill();C.strokeStyle=E.hexa(col,.6);C.lineWidth=3;C.beginPath();C.moveTo(-60,yy(-60));C.lineTo(1140,yy(1140));C.stroke();
 for(let i=0;i<14;i++){const X=((i*97-d)%1260+1260)%1260-60;C.strokeStyle=E.hexa(col,.22);C.lineWidth=3;C.beginPath();C.moveTo(X,yy(X)+16+rnd(i)*50);C.lineTo(X+26+rnd(i*3)*30,yy(X)+14+rnd(i)*50-6);C.stroke()}
 // nombre de pierres dans le sac
 const n=o?4-temps.filter(l=>t>l).length:1+temps.filter(l=>t>l+.25).length;
 const ph=d/(T*.62);const lourd=o?(n/4):(n/4);
 let p=P.marche(ph,{amp:o?.13+.045*(1-lourd):.13-.05*lourd,penche:.08+.42*lourd,leve:.05+.06*(1-lourd),course:o?S(seg(t,8.6,9.2)):0});
 if(o){temps.forEach(l=>{const a=S(seg(t,l-.3,l))*(1-S(seg(t,l+.05,l+.35)));p=mel(p,{...p,m1:[-.30,.62],lean:p.lean*.5},a)})}
 else{temps.forEach(l=>{const a=S(seg(t,l-.3,l))*(1-S(seg(t,l+.1,l+.4)));p=mel(p,P.accroupi,a)});if(t>8.8)p=mel(p,{...P.accroupi,m1:[.24,.02],m2:[.2,.02],head:.6,hy:.2},S(seg(t,8.8,9.5)))}
 // pierres au sol
 temps.forEach((l,i)=>{const mot=o?MOTS[i]:['L’AVIS DES GENS','VIEILLES HISTOIRES','ET SI…'][i];
  if(o){if(t<l)return;const f=seg(t,l,l+.35),X=x-.26*T-(V(t,1)-V(l,1)),y=lerp(yy(x)-.62*T,yy(X)-24,inn(f));if(X>-260){pierre(X,y,34,mot);}}
  else{const X=x+.30*T+(V(l,0)-V(t,0)),y=yy(X)-22;if(t<l+.05&&X<1150){pierre(X,y,34,mot,i?S(seg(t,temps[i-1]+.5,temps[i-1]+.9)):1)}else if(t<l+.35){const f=S(seg(t,l+.05,l+.35));pierre(lerp(x+.3*T,x-.2*T,f),lerp(y,yy(x)-.62*T,f)-60*Math.sin(3.14*f),34*(1-.4*f),mot)}}});
 E.perso(x,yy(x),T,col,p,{ombre:0,humeur:!o&&t>5?'triste':'',clin:Math.sin(t*2+(o?1:0))>.98?1:0,dos:(q,ep,hip,TT,dir)=>{const s=.075+.032*n,cx=(ep[0]+hip[0])/2-Math.cos(p.lean)*(.055+s),cy=(ep[1]+hip[1])/2+.06+Math.sin(p.lean)*(.05+s);const r=q(cx,cy);C.save();C.translate(...r);C.rotate(p.lean);C.fillStyle='#0a0c15';C.beginPath();C.roundRect(-s*TT-5,-s*1.35*TT-5,2*s*TT+10,2.7*s*TT+10,s*TT*.6);C.fill();C.fillStyle=n?'#c94f45':'#8a433e';C.beginPath();C.roundRect(-s*TT,-s*1.35*TT,2*s*TT,2.7*s*TT,s*TT*.55);C.fill();C.fillStyle='rgba(0,0,0,.22)';C.beginPath();C.roundRect(-s*TT*.7,-s*.1*TT,1.4*s*TT,s*TT,s*TT*.25);C.fill();C.restore()}});
 if(!o&&t>4){for(let i=0;i<2;i++){const f=(t*1.4+i*.5)%1;const hx=x+.27*T,hy=yy(x)-.82*T;C.fillStyle=E.hexa('#bfe0ff',.8*(1-f));C.beginPath();C.arc(hx+f*24,hy-14+f*46*f,5,0,7);C.fill()}}
 // le mot : pris (bleu) ou posé (orange)
 temps.forEach((l,i)=>{const t0=l+(o?.05:.2),a=S(seg(t,t0,t0+.15))*(1-S(seg(t,t0+1.45,t0+1.75)));if(a<=0)return;const mot=o?MOTS[i]:MOTB[i],yb=sol-(o?345:320);E.texte((o?'– ':'+ ')+mot,690,yb,o?52:50,o?ORANGE:BLEU,{a,k:.8+.2*outBack(seg(t,t0,t0+.25))})});
 // sommet lumineux pour l'orange
 if(o){const k=S(seg(t,7.8,10.6));if(k>0)E.lueur(1010,yy(1010)-170,120+420*k,'#ffd08a',.75*k)}
}
window.FILM={duree:15,bpm:108,couverture:4.0,ambiance:{drop:60/108*4,racine:52},
sons:[{t:0,type:'choc',g:.7},...LACHE.flatMap(t=>[{t,type:'souffle',g:.3},{t:t+.33,type:'pose',g:.9}]),...PREND.map(t=>({t:t+.2,type:'pose',g:.5,p:-.3})),...[...Array(24)].map((_,i)=>({t:.3+i*.42,type:'pas',g:.35,p:i%2?-.3:.3})),{t:9.3,type:'choc',g:.7},{t:10.2,type:'cloche',g:.6},{t:11.4,type:'choc',g:1},{t:11.8,type:'pop',g:.6},{t:12.4,type:'choc',g:.7}],
dessine(t){const X=E.X;E.fond();
 E.panneau(0,325,1080,865,760,()=>scene(t,770,0),0);E.panneau(0,875,1080,1440,1300,()=>scene(t,1295,1),0);
 let g=X.createLinearGradient(0,1330,0,1450);g.addColorStop(0,'rgba(6,7,14,0)');g.addColorStop(1,'rgba(6,7,14,1)');X.fillStyle=g;X.fillRect(0,1330,1080,121);X.fillStyle='#06070e';X.fillRect(0,1440,1080,480);X.fillStyle='#090b14';X.fillRect(0,863,1080,14);
 E.ligne([['TU NE MANQUES PAS DE FORCE.',BLANC]],540,180,62);E.ligne([['TU ',BLANC],['PORTES TROP.',ORANGE]],540,264,82);
 E.pastille('GARDE TOUT',60,378,BLEU,{al:'left',sz:36});E.pastille('LAISSE DERRIÈRE',60,930,ORANGE,{al:'left',sz:36});
 E.fin(t,11.4,[['Et toi, tu dois',BLANC]],[['poser quoi ',ORANGE],['?',BLANC]],'',{sz:104});
 if(t>12.4)E.texte('Un mot en commentaire',540,960,58,BLANC,{k:outBack(seg(t,12.4,12.7)),poids:700});
 E.signature();E.grain(t)}}})();
