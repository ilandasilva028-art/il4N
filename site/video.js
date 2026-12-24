/* Le nom du visiteur dans la vidéo et dans la fenêtre du site ; rien ne tourne hors de l'écran */
(()=>{const h=document.getElementById('nom-essai'),t=document.querySelector('.mobile');if(!t)return;
const ecrire=()=>{const v=h.value.trim()||'Votre nom',n=Math.max(...v.split(/[\s-]+/).map(m=>m.length),5);
 document.querySelectorAll('.v-nom').forEach(e=>{e.textContent=v;e.style.setProperty('--n',Math.max(n,Math.ceil(v.length/3)))})};
h.addEventListener('input',ecrire);document.getElementById('nom-bis').addEventListener('input',ecrire);ecrire();
new IntersectionObserver(v=>t.classList.toggle('joue',v[0].isIntersecting)).observe(t);
const vu=new IntersectionObserver((v,o)=>v.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vu');o.unobserve(e.target)}}),{threshold:.2});
document.querySelectorAll('.t-site,.t-flyer,.petits>li,.couvs').forEach(e=>vu.observe(e))})();
