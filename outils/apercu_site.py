"""Un seul fichier HTML avec tout site-luxe/ (toutes les pages), pour le montrer sans le mettre en ligne. Usage : apercu_site.py <sortie.html> [--leger] (--leger : images à la place des vidéos)"""
import base64,json,re,sys,pathlib,mimetypes
R=pathlib.Path(__file__).parent.parent/"site-luxe";mimetypes.add_type("font/woff2",".woff2");mimetypes.add_type("image/webp",".webp")
B={};LEGER='--leger' in sys.argv
def uri(p):
    k=p.lstrip("/");f=R/k
    if not f.exists():return None
    if LEGER and k.endswith('.mp4'):return '@@vide@@'
    B.setdefault(k,f"data:{mimetypes.guess_type(k)[0]};base64,"+base64.b64encode(f.read_bytes()).decode());return "@@"+k+"@@"
CSS=(R/"style.css").read_text()+(".film .vid{grid-column:1/-1;width:min(100%,460px);margin:auto}" if LEGER else "")
css=re.sub(r"url\((/?[\w./-]+)\)",lambda m:f"url({uri(m[1])})" if (R/m[1].lstrip('/')).exists() else m[0],CSS)
app=(R/"app.js").read_text().replace("location.search","(window.__q||'')").replace("'relief.webp'","'"+uri("relief.webp")+"'")
app=re.sub(r"const r=await fetch\('/'.*?;if\(!r\.ok\)throw 0;f\.reset\(\);aller\(1,false\);etat\.textContent='[^']*'","f.reset();aller(1,false);etat.textContent='Aperçu : rien n’est envoyé. Sur le vrai site, la demande arrive chez Ilan.'",app);assert "Aperçu : rien" in app
pj=(R/"pages.js").read_text().replace("`/films/${o.dataset.film}.webp`","window.__b['films/'+o.dataset.film+'.webp']").replace("`/films/${o.dataset.film}.mp4`","window.__b['films/'+o.dataset.film+'.mp4']")
if LEGER:pj="document.querySelectorAll('[data-film]').forEach(o=>o.addEventListener('click',()=>{document.querySelectorAll('[data-film]').forEach(x=>x.setAttribute('aria-pressed',x===o));document.querySelector('.vid').src=window.__b['films/'+o.dataset.film+'.webp']}))"
P={}
for f in R.glob("*.html"):
    t=f.read_text();t=re.sub(r'<link rel="(icon|apple-touch-icon|preload|canonical)"[^>]*>','',t);t=re.sub(r'<script type="application/ld\+json">.*?</script>','',t,flags=re.S)
    t=re.sub(r'<link rel="stylesheet"[^>]*>',lambda m:"<style>"+css+"</style>",t);t=re.sub(r'<script src="/?app.js" defer></script>',lambda m:"<script>"+app+"</script>",t)
    if "pages.js" in t:
        [uri(f"films/{n}.{e}") for n in("restaurant","coiffure","artisan") for e in("mp4","webp")]
        t=t.replace('<script src="/pages.js" defer></script>',"<script>window.__b=parent.__b;"+pj+"</script>")
    t=re.sub(r'(src|poster)="(/?[\w./-]+\.(?:webp|mp4|png|jpg))"',lambda m:f'{m[1]}="{uri(m[2])}"',t)
    t=t.replace("</body>","""<script>addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href');if(h[0]==='/'){e.preventDefault();parent.aller(h)}else if(h[0]==='#'){e.preventDefault();const c=h.length>1&&document.getElementById(h.slice(1));c&&c.scrollIntoView({behavior:'smooth'})}else a.target='_blank'});if(window.__h)setTimeout(()=>document.getElementById(window.__h)?.scrollIntoView({behavior:'instant'}),250)</script></body>""")
    if LEGER:t=re.sub(r'<video[^>]*?poster="([^"]+)"[^>]*>(?:.*?</video>)?',lambda m:f'<img class="vid" src="{m[1]}" alt="">',t,flags=re.S);t=re.sub(r'<button[^>]*class="(?:pause|son)"[^>]*>.*?</button>','',t)
    P[f.stem]=t
js=lambda o:json.dumps(o,ensure_ascii=False).replace("</","<\\/")
pathlib.Path(sys.argv[1]).write_text(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0b0a11"><title>Aperçu du nouveau site il4n</title><style>html,body{{margin:0;height:100%;background:#0b0a11;overflow:hidden}}iframe{{position:fixed;inset:0;width:100%;height:100%;border:0}}</style></head><body><script>
var __b={js(B)},P={js(P)},f=null;
function aller(u,garder){{var m=u.match(/^\\/([^?#]*)(\\?[^#]*)?(?:#(.*))?$/),n=P[m[1]||'index']?m[1]||'index':'404',t=P[n].replace(/@@([^@]+)@@/g,function(_,k){{return __b[k]}}).replace('<head>',function(){{return '<head><script>window.__q='+JSON.stringify(m[2]||'')+';window.__h='+JSON.stringify(m[3]||'')+'<\\/script>'}}),g=document.createElement('iframe');g.title='Aperçu du site';g.srcdoc=t;if(f)f.remove();f=g;document.body.appendChild(g);if(!garder)try{{history.pushState(u,'')}}catch(e){{}}}}
onpopstate=function(e){{aller(e.state||'/',1)}};aller('/',1);</script></body></html>''')
print(round(pathlib.Path(sys.argv[1]).stat().st_size/1e6,1),"Mo,",len(P),"pages")
