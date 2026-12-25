'use strict';
/* Commun aux pages site-internet, flyers-menus et video */
const $=(s,p=document)=>p.querySelector(s),$$=(s,p=document)=>[...p.querySelectorAll(s)];
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
if(!calme)document.documentElement.classList.add('anime');
const pi=(b,l)=>l.forEach(e=>e.setAttribute('aria-pressed',e==b));
/* L'offre de fin d'année s'arrête toute seule le 31/12/2026 */
if(Date.now()<=Date.parse('2026-12-31T23:59:59+01:00')){
 $$('.montant[data-promo]').forEach(e=>{e.innerHTML=`<s>${e.dataset.prix} €</s>${e.dataset.promo} €`});
 $$('[data-texte-promo]').forEach(e=>e.textContent=e.dataset.textePromo)}
/* Appelle f(true) à l'arrivée à l'écran, f(false) à la sortie */
const guette=(e,f,s=.4)=>new IntersectionObserver(v=>f(v.at(-1).isIntersecting),{threshold:s}).observe(e);
