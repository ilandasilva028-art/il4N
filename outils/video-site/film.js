// Film = fonction du temps : seek(t) en secondes.
const $=s=>document.querySelector(s),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,p)=>a+(b-a)*p;
const spring=(t,f=2.6,z=.62)=>{if(t<=0)return 0;const w=2*Math.PI*f,d=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(Math.cos(d*t)+z*w/d*Math.sin(d*t))};
const io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,oc=p=>1-Math.pow(1-p,3);
const S=window.TPS||{B:3.75,C:6.5625,D:8.90625,E:11.25,fin:15,v2:2.5,cta:11.45};
const M=.42; // durée de l'onglet qui s'agrandit, finit pile sur la coupe
const CL=[['A','nom',0,S.B,2,264,[86,76,85,46],'site-internet','#2fc7b6','Site'],['B','site',S.B,S.C,0,276,[177,11,85,46],'flyers-menus','#ffd23f','Flyers'],['C','flyer',S.C,S.D,14,309,[267,76,111,46],'video','#ff7fa5','Vidéo'],['D','video',S.D,S.E+.35,118,270]];
const T={A1:[-.25,S.v2-.12],A2:[.12,S.v2-.06],A3:[S.v2-.02,99],A4:[S.v2+.16,99],B1:[S.B,99],B2:[S.B+.62,99],C1:[S.C,99],C2:[S.C+.6,99],D1:[S.D,99],D2:[S.D+.62,99]};
const st=$('#st');for(let i=0;i<70;i++){const e=document.createElement('i');e.className='et';e.style.left=(i*397%1080)+'px';e.style.top=(i*i*31%1050)+'px';e.style.scale=.5+(i%5)/3;st.append(e)}
document.querySelectorAll('.t').forEach(e=>{e.style.top=e.dataset.y+'px';e.style.fontSize=e.dataset.s+'px'});
const cars=[...document.querySelectorAll('#E .ventoux g[transform]')].filter(g=>/translate\([\d. ]+\) scale/.test(g.getAttribute('transform')));cars.forEach(g=>g.dataset.b=g.getAttribute('transform'));
const im=$('#im'),tel=$('#tel'),mk=$('#mk'),on=$('#onglet');let vu='';
window.seek=async t=>{
 const c=CL.filter(x=>t>=x[2]).pop();
 for(const k of'ABCD')$('#'+k).style.visibility=c[0]==k&&t<S.E+.35?'visible':'hidden';
 const l=t-c[2],D=c[3]-c[2];
 // image du site
 let f=c[4]+(c[5]-c[4])*cl(l/(D-(c[0]=='D'?1:M*.5)));f=Math.round(f);const src=`f/${c[1]}/${String(f).padStart(4,'0')}.jpg`;if(src!=vu){im.src=src;vu=src;await im.decode()}
 // téléphone
 const e=c[0]=='A'?spring(t+.16,1.9,.7):spring(l+.02,2.1,.66),s=c[0]=='B'||c[0]=='D'?-1:1,z=1+.05*cl(l/D);
 let y=(1-e)*900,ry=s*(9*(1-e)+5*Math.cos(l*1.15)),rx=5-3*cl(l),rz=s*(-2.2+1.4*cl(l/D));
 tel.style.transform=`translateY(${y}px) rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg) scale(${z})`;
 // fonds vivants
 $('#A .bg').style.transform=`rotate(${t*7}deg) scale(1.5)`;$('#B .bg').style.transform=`translateX(${-t*50%180}px) `;$('#C .bg').style.transform=`translate(${-t*46%72}px,${-t*46%72}px)`;document.querySelectorAll('#D .perf i').forEach(i=>i.style.backgroundPosition=`50% ${-t*230%90}px`);
 // titres
 document.querySelectorAll('[data-k]').forEach((x,i)=>{const[a,b]=T[x.dataset.k],p=x.classList.contains('prix'),k=spring(t-a,p?2.5:2.9,p?.5:.68),o=oc(cl((t-b)/.13));x.style.visibility=t>=a&&o<1?'visible':'hidden';x.style.transform=p?`translateY(${(1-k)*60}px) rotate(${-3+(1-k)*-14}deg) scale(${Math.max(0,k)})`:`translateX(${(1-k)*-1000-o*1100}px) rotate(${-1.6}deg)`;const r=x.querySelector('s');if(r)r.style.transform=`rotate(-7deg) scaleX(${oc(cl((t-a-.34)/.2))})`});
 // l'onglet touché devient le décor suivant
 const p=(t-(c[3]-M))/M;if(c[6]&&p>0){const[X,Y,W,H]=c[6];mk.style.cssText+=`;left:${26+X*2}px;top:${26+Y*2}px;width:${W*2}px;height:${H*2}px`;const r=mk.getBoundingClientRect(),q=io(cl(p)),g=q;const L=mix(r.left,-80,g),Tt=mix(r.top,-80,g),R=mix(r.right,1160,g),Bb=mix(r.bottom,2000,g);
  on.style.cssText=`visibility:visible;left:${L}px;top:${Tt}px;width:${R-L}px;height:${Bb-Tt}px;background:${c[8]};border-radius:${mix(24,0,g)}px ${mix(24,0,g)}px 6px 6px;z-index:4`;const d=on.firstChild;if(d.dataset.n!=c[7]){d.dataset.n=c[7];d.innerHTML=IC[c[7]]+c[9]}d.style.fontSize=mix(31,186,g)+'px';d.style.opacity=1}
 else on.style.visibility='hidden';
 // fin : cinéma de plein air
 const E=$('#E'),u=t-(S.E-.3);E.style.visibility=u>0?'visible':'hidden';if(u>0){const q=1-Math.pow(1-cl(u/.55),4);E.style.transform=`translateY(${(1-q)*1920}px)`;const v=t-S.E;$('.ecr').style.transform=`translateY(${(1-spring(v+.12,2,.7))*260}px) rotate(${-1.2+.5*Math.sin(v*1.3)}deg)`;$('.ecr .lo').style.transform=`scale(${spring(v-.0,2.6,.55)})`;$('.ecr .u').style.transform=`translateY(${(1-spring(v-.22,2.6,.7))*120}px)`;$('.ecr .u').style.opacity=cl((v-.2)/.12);
  const b=t-S.cta,puls=b>.6?.022*Math.sin((b-.6)*7):0;$('.ecr .cta').style.transform=`translateX(-50%) scale(${Math.max(0,spring(b,2.6,.5))+puls})`;$('.ecr .off').style.opacity=cl((v-1.1)/.25);
  $('.ecr').style.backgroundImage=`repeating-conic-gradient(from ${v*9}deg at 50% 70%,#674acc 0 8deg,#7759dd 8deg 16deg)`;
  cars.forEach((g,i)=>{const h=Math.abs(Math.sin((v*2.133*Math.PI/2)+(i%2)*Math.PI/2))*9;g.setAttribute('transform',`translate(0 ${-h}) `+g.dataset.b)});[...st.children].forEach((e,i)=>e.style.opacity=.35+.6*Math.abs(Math.sin(v*1.6+i)))}
};
