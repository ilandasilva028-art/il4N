/* Moteur de rendez-vous il4n, sans dépendance. À copier dans une maquette, l'habillage se refait à chaque client.
   Extrait de la maquette testée le 30/12/2026 (chevauchements, délai, pause, congés, passé, annulation).
   const M=Moteur({cle:'nom-client-1', h:{jours:[0,1,1,1,1,1,0],ouvre:540,ferme:1110,pause:[720,780],delai:15,pas:15,avance:120}}); minutes depuis minuit, lundi en premier. */
(function(g){g.Moteur=function(o){
 let mem=null;const neuf=()=>({h:{...o.h},bloques:[],rdv:[],notifs:[],...structuredClone(o.plus||{})});
 const lire=()=>{try{return JSON.parse(localStorage.getItem(o.cle))||mem}catch{return mem}},garder=()=>{mem=M.D;try{localStorage.setItem(o.cle,JSON.stringify(M.D))}catch{}};
 const maintenant=o.maintenant||(()=>{const p=Object.fromEntries(new Intl.DateTimeFormat('fr-CA',{timeZone:'Europe/Paris',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).map(x=>[x.type,x.value]));return{jour:`${p.year}-${p.month}-${p.day}`,min:+p.hour*60+ +p.minute}});
 const dt=j=>new Date(j+'T12:00:00Z'),plus=(j,n)=>{const d=dt(j);d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)},hasard=n=>[...crypto.getRandomValues(new Uint8Array(n))].map(x=>x.toString(16).padStart(2,'0')).join('');
 function libre(j,m,d){const H=M.D.h,p=maintenant(),f=m+d,croise=(a,b)=>m<b&&f>a;
  if(!H.jours[(dt(j).getUTCDay()+6)%7]||j<p.jour||m<H.ouvre||f>H.ferme||(j===p.jour&&m<p.min+H.avance))return false;
  if(H.pause&&H.pause[1]>H.pause[0]&&croise(...H.pause))return false;
  if(M.D.bloques.some(b=>j>=b.de&&j<=b.a&&(b.m0==null||croise(b.m0,b.m1))))return false;
  return !M.D.rdv.some(r=>r.etat!=='annulé'&&r.jour===j&&m<r.min+r.duree+H.delai&&f+H.delai>r.min)}
 const heures=(j,d)=>{const l=[];for(let m=M.D.h.ouvre;m+d<=M.D.h.ferme;m+=M.D.h.pas)if(libre(j,m,d))l.push(m);return l};
 function reserver(r){M.D=lire()||M.D;if(!libre(r.jour,r.min,r.duree))return null;r={...r,id:(o.prefixe||'RV')+'-'+hasard(3).toUpperCase(),cle:hasard(16),etat:'à confirmer'};M.D.rdv.push(r);M.D.notifs.unshift({t:r,lu:false});garder();return r}
 function annuler(id){M.D=lire()||M.D;const r=M.D.rdv.find(x=>x.id===id);if(!r||r.etat==='annulé')return false;r.etat='annulé';garder();return true}
 const M={libre,heures,reserver,annuler,garder,plus,maintenant,D:null};M.D=lire()||neuf();return M}})(typeof window==='undefined'?globalThis:window);
