"""Tous les sites d'IL4N dans une seule page. python3 assembler.py <vignettes> <sortie.html>
La sortie n'est PAS à mettre dans le dépôt (public) : elle contient des maquettes de clients."""
import base64, json, mimetypes, os, re, sys
RACINE = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/'
VIGN, SORTIE = sys.argv[1], sys.argv[2]
mimetypes.add_type('font/woff2', '.woff2')
mimetypes.add_type('image/webp', '.webp')
# clé, dossier, nom, métier, état, suite
SITES = [
    ('il4n', 'site', 'IL4N Studio', 'Ton site', 'Nouvelle version, pas encore en ligne', 'Reconnecter Netlify avec le bon compte, puis « c’est fait »'),
    ('la-fabrique', 'sites/la-fabrique', 'La Fabrique', 'Barbier à Lyon', 'Version compacte, pas en ligne (l’ancienne démo l’est)', 'Appeler le 28 ou le 29 décembre'),
    ('bils-hair', 'sites/bils-hair', 'Bil’s Hair', 'Coiffeur à Avignon', 'Maquette, pas en ligne', 'Passer au salon à partir du 29 décembre'),
    ('pellegrino', 'sites/gourmandises-pellegrino', 'Les Gourmandises Pellegrino', 'Gâteaux sur commande', 'Maquette, pas en ligne', 'Demander à Alex ses gâteaux, prix et allergènes'),
    ('garcin', 'sites/menuiseries-garcin', 'Menuiseries Garcin', 'Menuisier à Avignon', 'Maquette, pas en ligne', 'À lui proposer, avec son accord pour le logo et les photos'),
    ('bistrot', 'demos/bistrot', 'Le Petit Bistrot', 'Restaurant', '', ''),
    ('braise', 'demos/cinematique', 'Maison Braise', 'Restaurant', '', ''),
    ('ondine', 'demos/coiffeur', 'Atelier Ondine', 'Coiffure', '', ''),
    ('marin', 'demos/macon', 'Maçonnerie Marin', 'Maçon', '', ''),
    ('clocher', 'agents/tests/2026-12-12/sites/association', 'Les Amis du Clocher', 'Association', '', '')]
data = lambda f: f'data:{mimetypes.guess_type(f)[0] or "application/octet-stream"};base64,' + base64.b64encode(open(f, 'rb').read()).decode()


def paquet(d):
    """pages du site + fichiers vraiment cités, chacun une seule fois"""
    base = RACINE + d + '/'
    tous = sorted((os.path.relpath(os.path.join(r, f), base) for r, _, fs in os.walk(base) for f in fs), key=len, reverse=True)
    pages = {}
    for f in tous:
        if f.endswith('.html') and '/' not in f and f != '404.html':
            h = open(base + f, encoding='utf8').read()

            def css(m):
                c = re.search(r'href="([^"]+)"', m[0])[1].split('?')[0].lstrip('/')
                if not os.path.isfile(base + c):
                    return m[0]
                t = open(base + c, encoding='utf8').read()
                # chemins de la feuille ramenés à la racine du site
                t = re.sub(r'url\((["\']?)(?!data:|#|https?:)([^)"\']+)\1\)', lambda u: 'url(' + os.path.normpath(os.path.join(os.path.dirname(c), u[2])) + ')', t)
                return '<style>' + t + '</style>'
            h = re.sub(r'<link[^>]*rel="stylesheet"[^>]*>', css, h)
            h = re.sub(r'<link[^>]*rel="(?:preload|manifest|apple-touch-icon)"[^>]*>', '', h)

            def js(m):
                j = m[1].split('?')[0].lstrip('/')
                if not os.path.isfile(base + j):
                    return m[0]
                return '<script>' + open(base + j, encoding='utf8').read().replace('</script', '<\\/script') + '</script>'
            fins = []
            h = re.sub(r'<script[^>]*src="([^"]+)"[^>]*></script>', lambda m: (fins.append(js(m)), '')[1], h)
            pages[f] = h.replace('</body>', ''.join(fins) + '</body>')
    texte = ''.join(pages.values())
    fich = {f: data(base + f) for f in tous if not f.endswith(('.html', '.css', '.js', '.md', '.txt', '.xml')) and f in texte}
    return dict(pages=pages, fich=fich)


P = {k: paquet(d) for k, d, *_ in SITES}
for k, v in P.items():
    print(k, list(v['pages']), len(v['fich']), 'fichiers', len(json.dumps(v)) // 1024, 'Ko')
carte = lambda s, g: f'<li><button type="button" data-k="{s[0]}" class="{g}"><img src="{data(VIGN + "/" + s[0] + ".webp")}" width="800" height="500" alt=""><span class="n">{s[2]}</span><span class="m">{s[3]}</span></button>' + (f'<p><b>{s[4]}</b><br>{s[5]}</p>' if s[4] else '') + '</li>'
font = data(RACINE + 'site/fonts/archivo.woff2')
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Tous mes sites · IL4N Studio</title><style>
@font-face{{font-family:Archivo;src:url({font}) format("woff2");font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box;margin:0}}body{{font:450 17px/1.45 Archivo,system-ui,sans-serif;background:#111014;color:#f5efe2}}
main{{width:min(1320px,100% - 40px);margin:auto;padding:44px 0 60px}}h1{{font-size:clamp(34px,5vw,62px);font-weight:850;font-stretch:115%;letter-spacing:-.02em;line-height:1}}h1 i,h2 i{{font-style:normal;color:#d9ad5b}}h2{{font-size:27px;font-weight:800;margin:52px 0 16px}}
ul{{list-style:none;padding:0;display:grid;gap:34px 26px;grid-template-columns:repeat(6,1fr);margin-top:32px}}li{{grid-column:span 2}}li:nth-child(-n+2){{grid-column:span 3}}
.p{{grid-template-columns:repeat(5,1fr);gap:18px;margin-top:0}}.p li{{grid-column:auto!important}}
li button{{display:block;width:100%;padding:0;border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}}li img{{display:block;width:100%;height:auto;border-radius:8px;transition:transform .3s}}li button:hover img{{transform:translateY(-6px)}}
.n{{display:block;font-weight:800;font-size:23px;line-height:1.15;margin-top:13px}}.m{{color:#d9ad5b;font-weight:600}}.p .n{{font-size:17px;margin-top:9px}}.p .m{{font-size:15px}}li p{{margin-top:6px;font-size:15.500px;color:#cfc8ba}}li p b{{color:#f5efe2}}
:focus-visible{{outline:3px solid #d9ad5b;outline-offset:4px;border-radius:8px}}
#vue{{position:fixed;inset:0;background:#111014;display:flex;flex-direction:column}}#vue[hidden]{{display:none}}
.bar{{display:flex;gap:8px;align-items:center;padding:8px 12px}}.bar b{{margin:0 auto;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.bar button{{min-height:44px;padding:0 15px;border:0;border-radius:7px;background:#2a2830;color:#fff;font:600 15px Archivo,sans-serif;cursor:pointer;white-space:nowrap}}.bar button:hover{{background:#45424e}}.bar button[aria-pressed=true]{{background:#d9ad5b;color:#111014}}
.cadre{{flex:1;min-height:0;display:flex;justify-content:center}}iframe{{border:0;width:100%;height:100%;background:#fff}}.tel iframe{{width:390px;max-width:100%;border-radius:22px;max-height:844px;margin-top:8px}}
@media(max-width:900px){{main{{width:calc(100% - 32px);padding-top:28px}}ul{{grid-template-columns:1fr;gap:28px}}li,li:nth-child(-n+2){{grid-column:auto}}.p{{grid-template-columns:1fr 1fr}}.for{{display:none}}.bar button{{padding:0 12px}}}}
@media(prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
</style></head><body><main><h1>Tous mes sites<i>.</i></h1><ul>{''.join(carte(s, 'g') for s in SITES if s[4])}</ul><h2>Exemples, commerces imaginaires<i>.</i></h2><ul class="p">{''.join(carte(s, 'g') for s in SITES if not s[4])}</ul></main>
<div id="vue" role="dialog" aria-modal="true" aria-label="Site" hidden><div class="bar"><button type="button" id="ret">Retour</button><b id="nom"></b><button type="button" class="for" data-t="" aria-pressed="true">Ordinateur</button><button type="button" class="for" data-t="tel" aria-pressed="false">Téléphone</button><button type="button" id="sui">Suivant</button></div><div class="cadre"></div></div>
<script type="application/json" id="d">{json.dumps(dict(noms={s[0]: s[2] for s in SITES}, sites=P), ensure_ascii=False).replace('</', '<\\/')}</script>
<script>(()=>{{const $=s=>document.querySelector(s),D=JSON.parse($('#d').textContent),K=Object.keys(D.noms),V=$('#vue'),C=$('.cadre'),M=$('main');let k=null,avant=null;
const AIDE='<script>window.fetch=()=>Promise.reject(new Error("aperçu"));document.addEventListener("click",e=>{{const a=e.target.closest("a[href]");if(!a||e.defaultPrevented)return;const h=a.getAttribute("href");if(/^(https?:|\\\\/\\\\/)/.test(h)){{a.target="_blank";a.rel="noopener";return}}if(/^(tel|mailto|sms):/.test(h)||h.startsWith("data:")||h.startsWith("blob:")||a.hasAttribute("download"))return;e.preventDefault();if(h[0]==="#"){{const c=h.length>1&&document.getElementById(decodeURIComponent(h.slice(1)));c?c.scrollIntoView():scrollTo(0,0)}}else parent.postMessage({{il4nPage:h}},"*")}});addEventListener("keydown",e=>{{if(e.key==="Escape"&&!e.defaultPrevented)parent.postMessage({{il4nPage:"!"}},"*")}})<\\/script>';
function page(f){{let h=D.sites[k].pages[f];for(const[c,u]of Object.entries(D.sites[k].fich))h=h.split(c).join(u);const i=document.createElement('iframe');i.title=D.noms[k];i.srcdoc=/<head[^>]*>/.test(h)?h.replace(/<head[^>]*>/,m=>m+AIDE):AIDE+h;C.replaceChildren(i)}}
function ouvre(x){{k=x;V.hidden=false;M.inert=true;document.body.style.overflow='hidden';$('#nom').textContent=D.noms[k];page('index.html')}}
function ferme(){{V.hidden=true;M.inert=false;document.body.style.overflow='';C.replaceChildren();avant&&avant.focus()}}
document.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{{avant=b;ouvre(b.dataset.k);$('#ret').focus()}});
$('#ret').onclick=ferme;$('#sui').onclick=()=>ouvre(K[(K.indexOf(k)+1)%K.length]);
document.querySelectorAll('.for').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.for').forEach(x=>x.setAttribute('aria-pressed',x===b));C.classList.toggle('tel',b.dataset.t==='tel')}});
addEventListener('keydown',e=>{{if(e.key==='Escape'&&!V.hidden)ferme()}});
addEventListener('message',e=>{{const h=e.data&&e.data.il4nPage;if(!h||V.hidden||e.source!==C.firstChild?.contentWindow)return;if(h==='!')return ferme();let f=h.replace(/^(\\.?\\/)+/,'').split(/[?#]/)[0]||'index.html';if(!D.sites[k].pages[f]&&D.sites[k].pages[f+'.html'])f+='.html';if(D.sites[k].pages[f])page(f)}});
}})()</script></body></html>'''
open(SORTIE, 'w', encoding='utf8').write(html)
print('total', len(html.encode()) // 1024, 'Ko')
