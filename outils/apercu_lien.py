"""Copie de site-luxe/ pour un lien privé claude.ai (chemins relatifs, formulaire neutralisé). Usage : apercu_lien.py <dossier vide>"""
import base64,re,sys,shutil,pathlib
R=pathlib.Path(__file__).parent.parent/"site-luxe";D=pathlib.Path(sys.argv[1]);D.mkdir(parents=True,exist_ok=True)
for n in("fonts","realisations","films","kits"):shutil.copytree(R/n,D/n,dirs_exist_ok=True)
for n in("nuit.webp","favicon.svg"):shutil.copy(R/n,D/n)
rel=lambda t:re.sub(r'((?:src|poster|href)=")/([\w./-]+\.(?:webp|mp4|png|svg|css|js|woff2))"',r'\1\2"',t)
(D/"style.css").write_text(re.sub(r"url\(/","url(",(R/"style.css").read_text()))
(D/"pages.js").write_text((R/"pages.js").read_text().replace("`/films/","`films/"))
a=(R/"app.js").read_text();d="data:image/webp;base64,"+base64.b64encode((R/"relief.webp").read_bytes()).decode()
assert "'relief.webp'" in a;a=a.replace("'relief.webp'","'"+d+"'")
a,n=re.subn(r"const r=await fetch\('/'.*?;if\(!r\.ok\)throw 0;f\.reset\(\);aller\(1,false\);etat\.textContent='[^']*'","f.reset();aller(1,false);etat.textContent='Aperçu : rien n’est envoyé. Sur le vrai site, la demande arrive chez Ilan.'",a);assert n==1
(D/"app.js").write_text(a)
# l'accueil reste ouvert ; les autres pages s'ouvrent par-dessus
ACC='''<script>{let f=null;const net=s=>s.normalize('NFD').replace(/[^a-z]/gi,'').toLowerCase();function aller(u){const m=u.match(/^\\/([^?#]*)(?:\\?pour=([^#]*))?(?:#(.*))?$/);if(!m)return;if(f){f.remove();f=null;document.documentElement.style.overflow=''}if(m[1]){f=document.createElement('iframe');f.title='Page du site';f.src=m[1]+'.html';f.style.cssText='position:fixed;inset:0;width:100%;height:100%;border:0;z-index:99;background:#0b0a11';document.documentElement.style.overflow='hidden';document.body.append(f);return}if(m[2])document.querySelectorAll('[name=prestation]').forEach(c=>{if(net(c.value).startsWith(net(m[2])))c.checked=true});const c=m[3]&&document.getElementById(m[3]);c?c.scrollIntoView({behavior:'instant'}):scrollTo({top:0,behavior:'instant'})}
addEventListener('click',e=>{const a=e.target.closest('a');if(a&&a.getAttribute('href')[0]==='/'){e.preventDefault();aller(a.getAttribute('href'))}});addEventListener('message',e=>{if(f&&e.source===f.contentWindow&&typeof e.data==='string')aller(e.data)})}</script>'''
SOUS='''<script>addEventListener('click',e=>{const a=e.target.closest('a');if(a&&a.getAttribute('href')[0]==='/'){e.preventDefault();parent.postMessage(a.getAttribute('href'),'*')}})</script>'''
for f in R.glob("*.html"):
    t=f.read_text();t=re.sub(r'<link rel="(?:canonical|apple-touch-icon)"[^>]*>|<script type="application/ld\+json">.*?</script>|<meta property="og:[^>]*>','',t,flags=re.S)
    t=re.sub(r'<link rel="icon" href="/?favicon-32.png"[^>]*>','',rel(t)).replace("</body>",(ACC if f.stem=="index" else SOUS)+"</body>")
    if f.stem=="index":t=t.replace("</title>",'</title>\n<meta name="claude:search" content="Aperçu privé du nouveau site d’il4n Studio, graphiste à Sarrians. Accueil de nuit avec le Mont Ventoux, dépliant à ouvrir, prix, pages sites, vidéos et flyers, pages légales. Formulaire inactif dans cet aperçu.">',1)
    (D/f.name).write_text(t)
print(sum(x.stat().st_size for x in D.rglob("*") if x.is_file())//1024,"Ko")
