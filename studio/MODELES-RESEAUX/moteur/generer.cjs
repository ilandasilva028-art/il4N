// Générateur de posts réseaux IL4N
// Usage : NODE_PATH=$(npm root -g) node studio/MODELES-RESEAUX/moteur/generer.cjs brief.json [dossier_sortie] [--formats post,story,carre]
// Lit un brief JSON (voir ../exemples/), contrôle qu'aucune info n'est inventée, rend chaque post dans chaque format,
// vérifie le rendu (débordement, zones sûres story, contraste, taille mini) et écrit un rapport + une planche.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {execFileSync}=require('child_process');
const args=process.argv.slice(2);const fichier=args.find(a=>a.endsWith('.json'));
if(!fichier){console.error('Usage : node generer.cjs brief.json [sortie] [--formats post,story,carre]');process.exit(1)}
const iF=args.indexOf('--formats');const formatsForces=iF>=0?args[iF+1].split(','):null;
const briefDir=path.dirname(path.resolve(fichier));
const brief=JSON.parse(fs.readFileSync(fichier,'utf8'));
const slug=s=>String(s).normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const sortie=path.resolve(args.find((a,i)=>!a.endsWith('.json')&&!a.startsWith('--')&&args[i-1]!=='--formats')||path.join(__dirname,'../sortie',slug(brief.client||'client')));
fs.mkdirSync(sortie,{recursive:true});
const modele='file://'+path.resolve(__dirname,'modele.html');
const abs=p=>!p?p:(/^(https?:|data:|file:)/.test(p)?p:'file://'+path.resolve(briefDir,p));

const REQUIS={choc:['titre'],photo:['photo','titre'],evenement:['date.jour','date.mois','titre'],offre:['offre','conditions','titre'],
 nouveau:['produit','titre'],couv:['titre'],etape:['titre'],fin:['titre'],liste:['titre','items'],avis:['citation','auteur','source_avis'],info:['titre']};
const get=(o,k)=>k.split('.').reduce((a,b)=>a&&a[b],o);
const mots=s=>String(s||'').replace(/\*/g,'').trim().split(/\s+/).filter(Boolean).length;

const erreurs=[],avert=[],faits=[];
if(!brief.fictif&&!brief.source) erreurs.push('BRIEF : champ "source" obligatoire (d\'où viennent les infos ? message, capture, site…). Sinon "fictif": true.');
for(const champ of ['tel','adresse','web']) if(brief.contact&&brief.contact[champ]&&!brief.fictif&&!brief.source) erreurs.push('contact.'+champ+' sans source');

// carrousel : { "modele":"carrousel", "sur_titre", "titre", "etapes":[{titre,texte}], "fin":{titre,cta} } -> couverture + étapes + page finale
const bruts=[];(brief.posts||[]).forEach((p,i)=>{
 if(p.modele!=='carrousel'){bruts.push({...p,_i:i+1});return}
 const et=p.etapes||[];const total=1+et.length+(p.fin?1:0);const nn=String(i+1).padStart(2,'0');
 bruts.push({...p,modele:'couv',etapes:undefined,fin:undefined,idx:1,total,_n:nn+'-1',formats:p.formats||['post'],_carr:true});
 et.forEach((e,k)=>bruts.push({...p,...e,modele:'etape',sur_titre:undefined,texte:e.texte,etapes:undefined,fin:undefined,idx:k+2,total,num:k+1,_n:nn+'-'+(k+2),formats:p.formats||['post'],_carr:true}));
 if(p.fin) bruts.push({...p,...p.fin,modele:'fin',sur_titre:undefined,texte:p.fin.texte,etapes:undefined,idx:total,total,_n:nn+'-'+total,formats:p.formats||['post'],_carr:true});
});
const posts=bruts.map((p,i)=>({...brief,...p,posts:undefined,n:p._n||String(p._i||i+1).padStart(2,'0')}));
posts.forEach(p=>{
 for(const k of REQUIS[p.modele]||[]) if(!get(p,k)||(Array.isArray(get(p,k))&&!get(p,k).length)) erreurs.push(`post ${p.n} (${p.modele}) : « ${k} » manquant. Ne pas l'inventer : le demander au client.`);
 if(!REQUIS[p.modele]) erreurs.push(`post ${p.n} : modèle inconnu « ${p.modele} » (choc, photo, evenement, offre, nouveau, liste, avis, info)`);
 if(mots(p.titre)>8) avert.push(`post ${p.n} : titre de ${mots(p.titre)} mots. Viser 2 à 6 mots (lu en 3 secondes).`);
 if(mots(p.texte)>22) avert.push(`post ${p.n} : texte de ${mots(p.texte)} mots. Le détail va dans la légende, pas sur l'image.`);
 if(p.modele==='offre'&&!brief.fictif) avert.push(`post ${p.n} : offre « ${p.offre} » — vérifier qu'elle vient bien du client (source : ${brief.source}).`);
 if(p.modele==='avis'&&!brief.fictif) avert.push(`post ${p.n} : avis — recopié mot pour mot depuis ${p.source_avis}, avec l'accord du client ?`);
});
if(erreurs.length){console.error('ARRÊT :\n- '+erreurs.join('\n- '));process.exit(2)}

(async()=>{
 // QR codes (segno) : générés une fois par URL
 for(const p of posts){ if(p.qr){const q=path.join(sortie,'qr_'+slug(p.qr).slice(0,40)+'.png');
   if(!fs.existsSync(q)) execFileSync('python3',['-c','import segno,sys;segno.make(sys.argv[1],error="m").save(sys.argv[2],scale=12,border=1)',p.qr,q]);
   p.qr_img='file://'+q;} }
 const b=await chromium.launch();const rendus=[];
 for(const p of posts){
  const formats=formatsForces||p.formats||brief.formats||['post','story'];
  for(const f of formats){
   const data={...p,format:f,logo:abs(p.logo),photo:abs(p.photo),produit:abs(p.produit)};
   const [W,H]={post:[1080,1350],story:[1080,1920],carre:[1080,1080]}[f];
   const pg=await b.newPage({viewport:{width:W,height:H}});
   await pg.addInitScript(d=>{window.POST=d},data);
   await pg.goto(modele);await pg.evaluate(()=>document.fonts.ready);
   await pg.evaluate(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>{}))));
   await pg.evaluate(()=>ajuster());await pg.waitForTimeout(150);
   const ctl=await pg.evaluate(({f,H})=>{
    const res={err:[],av:[]};const z=document.querySelector('.zone');
    if(z.scrollHeight>z.clientHeight+1) res.err.push(`contenu trop long : déborde de ${z.scrollHeight-z.clientHeight}px`);
    document.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth) res.err.push('image introuvable : '+decodeURI(i.src))});
    const ph=document.querySelector('.photo');if(ph&&!ph.style.backgroundImage.includes('file')&&!ph.style.backgroundImage.includes('http')) res.err.push('photo manquante');
    document.querySelectorAll('[data-fit]').forEach(e=>{if(+e.dataset.taille<=+(e.dataset.min||44)) res.av.push('titre réduit au minimum : le raccourcir')});
    // taille de texte mini (lisible sur téléphone)
    const tw=document.createTreeWalker(document.getElementById('toile'),NodeFilter.SHOW_TEXT);let n;
    while(n=tw.nextNode()){if(!n.textContent.trim())continue;const el=n.parentElement;if(el.closest('.mention'))continue;const fs=parseFloat(getComputedStyle(el).fontSize);
     if(fs<21) res.av.push(`texte trop petit (${fs}px) : « ${n.textContent.trim().slice(0,30)} »`);
     if(f==='story'){const r=el.getBoundingClientRect();if(r.top<250||r.bottom>H-340) res.av.push(`story : « ${n.textContent.trim().slice(0,25)} » sous l'interface (zone ${Math.round(r.top)}-${Math.round(r.bottom)}px)`)}}
    // contraste WCAG
    const cs=getComputedStyle(document.documentElement);const hex=v=>{v=cs.getPropertyValue(v).trim().replace('#','');return [0,2,4].map(i=>parseInt(v.substr(i,2),16)/255)};
    const lum=c=>{const l=c.map(x=>x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4));return .2126*l[0]+.7152*l[1]+.0722*l[2]};
    const ratio=(a,b)=>{const A=lum(hex(a)),B=lum(hex(b));return (Math.max(A,B)+.05)/(Math.min(A,B)+.05)};
    const r1=ratio('--encre','--fond'),r2=ratio('--sur-accent','--accent');
    if(r1<4.5) res.av.push(`contraste texte/fond faible (${r1.toFixed(1)}:1, viser ≥ 4,5)`);
    if(r2<3) res.av.push(`contraste sur la couleur d'accent faible (${r2.toFixed(1)}:1)`);
    return res},{f,H});
   const nom=`${slug(brief.client||'client')}_${p.n}-${p.modele}_${f}.jpg`;
   await pg.screenshot({path:path.join(sortie,nom),type:'jpeg',quality:93});await pg.close();
   ctl.err.forEach(e=>erreurs.push(`${nom} : ${e}`));[...new Set(ctl.av)].forEach(e=>avert.push(`${nom} : ${e}`));
   rendus.push(nom);faits.push(nom);console.log((ctl.err.length?'✗ ':'✓ ')+nom);
  }
 }
 await b.close();
 // légendes : uniquement avec les infos du brief (rien d'inventé)
 const nu=s=>String(s||'').replace(/\*/g,'').replace(/\n/g,' ').trim();
 const hs=[...(brief.hashtags||[]),brief.ville,brief.activite].filter(Boolean).map(h=>'#'+String(h).replace(/^#/,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-zA-Z0-9]+/g,'').toLowerCase()).filter((h,i,a)=>h.length>2&&a.indexOf(h)===i);
 const C=brief.contact||{};const leg=[];const plan=[];
 for(const p of posts){ if(['etape','fin'].includes(p.modele)) continue;
  const L=[];const d=p.date||{};
  if(p.modele==='avis'){L.push('« '+nu(p.citation)+' »','— '+nu(p.auteur)+(p.source_avis?' ('+nu(p.source_avis)+')':''))}
  else{L.push(nu(p.titre).toUpperCase());if(p.modele==='offre')L.push([p.offre,p.offre_sous].filter(Boolean).join(' ')+(p.conditions?' · '+p.conditions:''));
   if(p.texte)L.push(nu(p.texte));
   if(d.jour)L.push('📅 '+[d.semaine,d.jour,d.mois].filter(Boolean).join(' '));if(p.heure)L.push('🕖 '+p.heure);if(p.lieu)L.push('📍 '+p.lieu);
   if(p.modele==='liste')(p.items||[]).forEach(i=>L.push('• '+i.nom+(i.prix?' : '+i.prix:'')));
   if(p.modele==='couv'){const et=posts.filter(x=>x.n.startsWith(p.n.split('-')[0]+'-')&&x.modele==='etape');et.forEach((e,k)=>L.push((k+1)+'. '+nu(e.titre)+(e.texte?' : '+nu(e.texte):'')));L.push('Glissez pour tout voir →')}}
  if(p.cta||(p.fin&&p.fin.cta))L.push('👉 '+(p.cta||p.fin.cta));
  const co=[C.tel&&'📞 '+C.tel,C.adresse&&'📍 '+C.adresse,C.web&&'🔗 '+C.web,C.insta&&C.insta].filter(Boolean);if(co.length)L.push(co.join(' · '));
  if(hs.length)L.push(hs.join(' '));
  leg.push(`=== Post ${p.n}${p.modele==='couv'?' (carrousel)':''} · ${p.modele}${p.jour?' · '+p.jour:''} ===\n`+L.join('\n\n'));
  if(p.jour)plan.push(`${p.jour} : post ${p.n} (${p.modele}) · ${nu(p.titre)}${p.heure_pub?' · à '+p.heure_pub:''}`);}
 fs.writeFileSync(path.join(sortie,'LEGENDES.txt'),(brief.fictif?'EXEMPLE · commerce imaginaire\n\n':'')+leg.join('\n\n')+'\n');
 if(plan.length)fs.writeFileSync(path.join(sortie,'PLANNING.txt'),'Planning proposé (rien n\'est publié sans accord)\n\n'+plan.join('\n')+'\n');
 // planche contact
 execFileSync('python3',['-c',`
import sys,os
from PIL import Image
d=sys.argv[1];fs=sys.argv[2:];h=640
ims=[Image.open(os.path.join(d,f)) for f in fs];ims=[i.resize((round(i.width*h/i.height),h)) for i in ims]
cols=min(6,len(ims));rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
W=max(sum(i.width for i in r)+20*(len(r)+1) for r in rows);c=Image.new('RGB',(W,len(rows)*(h+20)+20),(30,28,36))
y=20
for r in rows:
  x=20
  for i in r: c.paste(i,(x,y));x+=i.width+20
  y+=h+20
c.save(os.path.join(d,'_planche.jpg'),quality=85)`,sortie,...rendus]);
 const rap=[`Rapport ${brief.client} · ${new Date().toLocaleString('fr-FR')}`,`Source des infos : ${brief.fictif?'EXEMPLE FICTIF':brief.source}`,'',
  'Fichiers :',...faits.map(f=>'  '+f),'',erreurs.length?'ERREURS (à corriger avant livraison) :':'Aucune erreur.',...erreurs.map(e=>'  ✗ '+e),'',
  avert.length?'À vérifier :':'Rien à signaler.',...avert.map(e=>'  • '+e)].join('\n');
 fs.writeFileSync(path.join(sortie,'_rapport.txt'),rap);console.log('\n'+rap.split('\n').slice(-(erreurs.length+avert.length+3)).join('\n'));
 console.log('\n→ '+sortie);process.exit(erreurs.length?3:0);
})();
