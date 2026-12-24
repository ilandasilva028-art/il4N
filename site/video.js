/* Aperçu vidéo : reprend le nom écrit, change de version, se met en pause hors de l'écran */
(()=>{const t=document.querySelector('.mobile'),n=document.getElementById('nom-video'),h=document.getElementById('nom-essai'),s=document.querySelector('.stop');if(!t)return;
const ecrire=v=>t.querySelectorAll('.v-nom,.v-qui').forEach(e=>e.textContent=v.trim()||'Votre nom');
n.addEventListener('input',()=>ecrire(n.value));
h.addEventListener('input',()=>{n.value=h.value;ecrire(h.value)});
if(h.value){n.value=h.value;ecrire(h.value)}
document.querySelectorAll('.modes button').forEach(b=>b.addEventListener('click',()=>{t.dataset.mode=b.dataset.mode;document.querySelectorAll('.modes button').forEach(x=>x.setAttribute('aria-pressed',x===b))}));
s.addEventListener('click',()=>{const f=t.classList.toggle('fige');s.setAttribute('aria-pressed',f);s.textContent=f?'Lecture':'Pause'});
new IntersectionObserver(v=>t.classList.toggle('joue',v[0].isIntersecting)).observe(t)})();
