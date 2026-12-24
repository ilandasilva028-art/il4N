/* Aperçu vidéo : reprend le nom écrit, change de version, se met en pause hors de l'écran */
(()=>{const t=document.querySelector('.mobile'),h=document.getElementById('nom-essai'),s=document.querySelector('.stop');if(!t)return;
const ecrire=v=>t.querySelectorAll('.v-nom,.v-qui').forEach(e=>e.textContent=v.trim()||'Votre nom');
h.addEventListener('input',()=>ecrire(h.value));
if(h.value)ecrire(h.value);
s.addEventListener('click',()=>{const f=t.classList.toggle('fige');s.setAttribute('aria-pressed',f);s.textContent=f?'Lecture':'Pause'});
new IntersectionObserver(v=>t.classList.toggle('joue',v[0].isIntersecting)).observe(t)})();
