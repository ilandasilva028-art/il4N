/* Version Internet : lit outils/bureau/direct.json dans le dépôt GitHub, toutes les 65 secondes. Aucun nom de client ni chiffre privé dans ce fichier. */
(()=>{const CHEMIN="ilandasilva028-art/il4n",BRANCHE="claude/il4n-studio-direction-yjilkc",FICHIER="outils/bureau/direct.json";
const API=`https://api.github.com/repos/${CHEMIN}/contents/${FICHIER}?ref=${encodeURIComponent(BRANCHE)}`,BRUT=`https://raw.githubusercontent.com/${CHEMIN}/${BRANCHE}/${FICHIER}`;
const abonnes={};let etat=null,vu="";
const docs=n=>Object.entries(etat?.[n]||{}).map(([id,d])=>({id,data:()=>d,ref:{update:async()=>{throw 0}}}));
async function lire(){if(document.hidden&&etat)return;let t=null;
 for(const [u,h] of [[API,{Accept:"application/vnd.github.raw+json"}],[BRUT,{}]]){try{const r=await fetch(u,{headers:h,cache:"no-cache"});if(r.ok){t=await r.text();break}}catch{}}
 if(t===null){if(!etat)document.getElementById("fil").textContent="Suivi injoignable pour le moment. Nouvel essai dans une minute.";return}
 if(t===vu)return;try{etat=JSON.parse(t)}catch{return}vu=t;Object.entries(abonnes).forEach(([n,f])=>f({docs:docs(n)}))}
const db={internet:true,collection:n=>({onSnapshot:f=>{abonnes[n]=f;if(etat)f({docs:docs(n)})}})};
const fichiers={save:async({filename,data})=>{const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([data],{type:"text/markdown"}));a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5e3)}};
window.claude={use:async n=>{if(n==="db"){setTimeout(lire);return db}if(n==="downloads")return fichiers;throw 0}};
setInterval(lire,65e3);document.addEventListener("visibilitychange",()=>!document.hidden&&lire())})();
