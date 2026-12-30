/* pages intérieures : les films se lancent quand on les voit, un bouton les arrête, les onglets changent de métier */
(()=>{const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
document.querySelectorAll('.film').forEach(f=>{const v=f.querySelector('video'),b=f.querySelector('.pause'),s=f.querySelector('.son');let voulu=!calme,vu=false;
 const maj=()=>{b.textContent=v.paused?'Lire':'Pause'};const lire=()=>v.play().then(maj,maj);v.addEventListener('play',maj);v.addEventListener('pause',maj);
 new IntersectionObserver(e=>{vu=e[0].isIntersecting;if(vu&&voulu)lire();else v.pause()},{threshold:.35}).observe(v);
 b.addEventListener('click',()=>{voulu=v.paused;voulu?lire():v.pause()});
 if(s)s.addEventListener('click',()=>{v.muted=!v.muted;s.setAttribute('aria-pressed',!v.muted);s.textContent=v.muted?'Mettre le son':'Couper le son';if(!v.muted){v.currentTime=0;voulu=true;lire()}});
 document.querySelectorAll('[data-film]').forEach(o=>o.addEventListener('click',()=>{if(o.getAttribute('aria-pressed')==='true')return;document.querySelectorAll('[data-film]').forEach(x=>x.setAttribute('aria-pressed',x===o));f.classList.add('passe');setTimeout(()=>{v.poster=`/films/${o.dataset.film}.webp`;v.src=`/films/${o.dataset.film}.mp4`;f.classList.remove('passe');if(voulu)lire()},calme?0:320)}))})})();
