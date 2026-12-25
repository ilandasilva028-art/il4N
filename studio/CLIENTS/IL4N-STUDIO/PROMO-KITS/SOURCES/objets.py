# Objets de démonstration (commerces IMAGINAIRES) rendus en PNG transparents → objets/
import math, random, pathlib, subprocess, os
ICI = pathlib.Path(__file__).resolve().parent
F = (ICI / '../../../../MODELES-RESEAUX/fonts').resolve()
FACES = ''.join(f"@font-face{{font-family:'{n}';src:url('file://{F}/{f}');font-weight:{w};font-style:{s}}}" for n, f, w, s in [
 ('Inter','Inter-500.ttf',500,'normal'),('Inter','Inter-700.ttf',700,'normal'),('Inter','Inter-900.ttf',900,'normal'),
 ('Fraunces','fraunces-latin-600-normal.woff2',600,'normal'),('Fraunces','fraunces-latin-800-normal.woff2',800,'normal'),
 ('Fraunces','fraunces-latin-400-italic.woff2',400,'italic'),('Jost','jost-latin-500-normal.woff2',500,'normal'),
 ('Brico','bricolage-grotesque-latin-800-normal.woff2',800,'normal'),('Brico','bricolage-grotesque-latin-600-normal.woff2',600,'normal'),
 ('DM','dm-serif-display-latin-400-normal.woff2',400,'normal')])

def fleur(cx, cy, r, c1, c2, coeur, rot=0, n=8):
    p = ''.join(f'<ellipse cx="{cx}" cy="{cy-r*.62}" rx="{r*.42}" ry="{r*.62}" fill="{c1}" transform="rotate({rot+i*360/n} {cx} {cy})"/>' for i in range(n))
    p += ''.join(f'<ellipse cx="{cx}" cy="{cy-r*.36}" rx="{r*.27}" ry="{r*.38}" fill="{c2}" transform="rotate({rot+180/n+i*360/n} {cx} {cy})"/>' for i in range(n))
    return p + f'<circle cx="{cx}" cy="{cy}" r="{r*.19}" fill="{coeur}"/>'
def feuille(x, y, l, a, c='#3f6b4a'):
    return f'<path d="M{x} {y}q{l*.5} {-l*.35} {l} 0q{-l*.5} {l*.35} {-l} 0z" fill="{c}" transform="rotate({a} {x} {y})"/>'
def bouquet(w, h, pts):
    s = ''
    for x, y, r, *_ in pts:
        for a in (25, 140, 230, 320): s += feuille(x, y, r*1.65, a + x % 37, '#35603f' if a % 2 else '#4a7a52')
    for i, (x, y, r, t) in enumerate(pts):
        c1, c2, co = [('#e8637a','#f48fa0','#ffd27a'),('#f3a07c','#ffc2a3','#8a3b2a'),('#fff3ea','#ffd9cf','#e0a13c'),('#c23e62','#e0657f','#ffd27a')][t]
        s += fleur(x, y, r, c1, c2, co, i*23)
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:0;top:0">{s}</svg>'

O = {}  # nom: (largeur, hauteur, html)
# ── Maison Pivoine (fleuriste imaginaire) ─────────────────────────
VERT, ROSE, CREME = '#1f3b2c', '#e8637a', '#fbf3ea'
O['flyer_recto'] = (420, 594, f'<div style="background:{VERT};width:100%;height:100%;position:relative;overflow:hidden">'
  + bouquet(420,594,[(60,70,66,0),(170,42,48,2),(352,84,78,1),(268,140,44,3),(38,188,40,2),(398,206,44,0)])
  + f'<div style="position:absolute;left:30px;right:30px;top:226px;text-align:center;color:{CREME}"><div style="font:500 15px Jost;letter-spacing:5px">MAISON PIVOINE</div><div style="font:800 74px/0.95 Fraunces;margin-top:16px">Atelier<br>bouquets</div><div style="font:400 30px Fraunces;font-style:italic;color:#ffc2a3;margin-top:14px">à composer soi-même</div></div>'
  + f'<div style="position:absolute;left:78px;right:78px;bottom:42px;background:{ROSE};border-radius:40px;text-align:center;font:500 18px Jost;letter-spacing:2px;color:#2a0d14;padding:13px 0">SUR RÉSERVATION</div></div>')
O['flyer_verso'] = (420, 594, f'<div style="background:{CREME};width:100%;height:100%;position:relative;overflow:hidden;color:{VERT}">'
  + bouquet(420,594,[(372,560,70,0),(298,590,46,2),(410,478,40,1)])
  + '<div style="position:absolute;left:38px;top:44px;right:38px"><div style="font:800 40px/1 Fraunces">Au programme</div><div style="width:56px;height:5px;background:#e8637a;margin:18px 0 8px"></div>'
  + ''.join(f'<div style="display:flex;gap:16px;border-bottom:1px solid #d9cdbf;padding:19px 0"><b style="font:800 30px Fraunces;color:#e8637a">{n}</b><div><div style="font:600 22px Fraunces">{a}</div><div style="font:500 15px Jost;opacity:.75">{b}</div></div></div>' for n,a,b in [('1','Choisir ses fleurs','Les fleurs de saison de l’atelier'),('2','Composer','Les bons gestes, pas à pas'),('3','Repartir','Avec son bouquet emballé')])
  + '</div></div>')
def post(fond, encre, haut, titre, sous, pts):
    return (420, 525, f'<div style="background:{fond};width:100%;height:100%;position:relative;overflow:hidden">' + bouquet(420,525,pts)
      + f'<div style="position:absolute;left:32px;right:32px;top:34px;color:{encre}"><div style="font:500 16px Jost;letter-spacing:4px">{haut}</div><div style="font:800 58px/0.98 Fraunces;margin-top:12px">{titre}</div><div style="font:400 28px Fraunces;font-style:italic;margin-top:10px">{sous}</div></div></div>')
O['post1'] = post(ROSE, '#2a0d14', 'MAISON PIVOINE', 'L’atelier<br>ouvre', 'venez fleurir', [(120,430,92,2),(300,470,104,1),(360,330,58,3)])
O['post2'] = post(CREME, VERT, 'MAISON PIVOINE', 'Offrez<br>un atelier', 'la bonne idée', [(330,440,100,0),(180,490,70,1),(68,420,46,3)])
O['post3'] = post(VERT, CREME, 'MAISON PIVOINE', 'Places<br>à réserver', 'écrivez-nous', [(110,450,86,1),(260,400,60,2),(350,490,82,0)])
O['story'] = (360, 640, f'<div style="background:{VERT};width:100%;height:100%;position:relative;overflow:hidden">' + bouquet(360,640,[(60,540,88,0),(196,590,76,2),(320,520,94,1),(326,34,42,3)])
  + f'<div style="position:absolute;left:28px;top:96px;right:28px;text-align:center;color:{CREME}"><div style="font:500 15px Jost;letter-spacing:4px">MAISON PIVOINE</div><div style="font:800 62px/0.98 Fraunces;margin-top:22px">Atelier<br>bouquets</div><div style="font:400 30px Fraunces;font-style:italic;color:#ffc2a3;margin-top:16px">à vos ciseaux !</div></div></div>')
O['banniere'] = (900, 300, f'<div style="background:{CREME};width:100%;height:100%;position:relative;overflow:hidden;color:{VERT}">' + bouquet(900,300,[(735,92,88,0),(852,205,96,1),(668,240,66,3),(878,30,50,2)])
  + '<div style="position:absolute;left:54px;top:70px"><div style="font:800 68px/1 Fraunces">Maison Pivoine</div><div style="font:400 32px Fraunces;font-style:italic;color:#c23e62;margin-top:12px">fleurs et ateliers</div></div></div>')

# ── Atelier Boisclair (menuisier imaginaire) ─────────────────────
NOIX, BOIS, LIN = '#2b1d14', '#b97f47', '#f2e8da'
def grain(w, h, seed, c1='#b97f47', c2='#8d5a2e'):
    r = random.Random(seed); s = f'<rect width="{w}" height="{h}" fill="{c1}"/>'
    for i in range(int(w/7)):
        x = i*7 + r.uniform(-3,3)
        s += f'<path d="M{x} -5C{x+r.uniform(-14,14)} {h*.3} {x+r.uniform(-14,14)} {h*.65} {x+r.uniform(-7,7)} {h+5}" fill="none" stroke="{c2}" stroke-width="{r.uniform(.6,2.6):.1f}" opacity="{r.uniform(.25,.75):.2f}"/>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:0;top:0;display:block">{s}</svg>'
def marque(c, t=64):  # monogramme : rabot / équerre
    return f'<svg width="{t}" height="{t}" viewBox="0 0 64 64" fill="none" stroke="{c}" stroke-width="5"><path d="M8 56V8l48 48H8z"/><path d="M20 44V36l8 8h-8z"/></svg>'
O['logo'] = (420, 420, f'<div style="background:{LIN};width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{NOIX}">{marque(BOIS,132)}<div style="font:400 52px/1 DM;margin-top:28px">Atelier Boisclair</div><div style="font:500 17px Jost;letter-spacing:7px;margin-top:14px">MENUISERIE</div>'
  + '<div style="display:flex;gap:12px;margin-top:34px">' + ''.join(f'<i style="width:38px;height:38px;border-radius:50%;background:{c}"></i>' for c in [NOIX,BOIS,'#6f7f5c','#d9c4a3']) + '</div></div>')
O['cdv_recto'] = (510, 330, f'<div style="background:{NOIX};width:100%;height:100%;display:flex;align-items:center;justify-content:center;gap:22px;color:{LIN}">{marque(BOIS,84)}<div><div style="font:400 40px/1 DM">Atelier Boisclair</div><div style="font:500 15px Jost;letter-spacing:6px;margin-top:10px;color:#d9a878">MENUISERIE</div></div></div>')
O['cdv_verso'] = (510, 330, f'<div style="background:{LIN};width:100%;height:100%;position:relative;overflow:hidden;color:{NOIX}"><div style="position:absolute;left:0;top:0;bottom:0;width:120px;overflow:hidden">{grain(120,330,4)}</div><div style="position:absolute;left:158px;top:64px"><div style="font:400 34px DM">Sur mesure</div><div style="width:44px;height:4px;background:{BOIS};margin:16px 0"></div><div style="font:500 19px/2 Jost">Cuisines · Rangements<br>Escaliers · Terrasses</div></div></div>')
O['plaquette'] = (420, 594, f'<div style="background:{LIN};width:100%;height:100%;position:relative;overflow:hidden;color:{NOIX}"><div style="position:absolute;left:0;top:0;width:420px;height:360px;overflow:hidden">{grain(420,360,7)}<div style="position:absolute;left:66px;top:84px;width:288px;height:236px;background:{LIN};box-shadow:0 14px 30px rgba(0,0,0,.35)"></div><div style="position:absolute;left:84px;top:102px;width:252px;height:92px;background:{NOIX}"></div><div style="position:absolute;left:84px;top:206px;width:120px;height:96px;background:#6f7f5c"></div><div style="position:absolute;left:216px;top:206px;width:120px;height:96px;background:#d9c4a3"></div><div style="position:absolute;left:192px;top:236px;width:6px;height:36px;background:{LIN};border-radius:3px"></div><div style="position:absolute;left:222px;top:236px;width:6px;height:36px;background:{NOIX};border-radius:3px"></div><div style="position:absolute;left:180px;top:145px;width:60px;height:6px;background:{BOIS};border-radius:3px"></div></div><div style="position:absolute;left:36px;top:390px;right:36px"><div style="font:400 48px/1.02 DM">Le bois,<br>sur mesure.</div><div style="font:500 16px Jost;margin-top:18px;letter-spacing:1px">Présentation de l’atelier</div></div><div style="position:absolute;right:30px;bottom:26px">{marque(BOIS,48)}</div></div>')
O['plaquette_int'] = (420, 594, f'<div style="background:#fffaf2;width:100%;height:100%;position:relative;color:{NOIX}"><div style="padding:42px 38px"><div style="font:400 36px DM">Nos savoir-faire</div><div style="width:44px;height:4px;background:{BOIS};margin:16px 0 20px"></div>'
  + ''.join(f'<div style="display:flex;gap:16px;margin-bottom:18px"><div style="width:104px;height:92px;position:relative;overflow:hidden;flex:none">{grain(104,92,k+11,c1,c2)}</div><div><div style="font:400 24px DM">{t}</div><div style="height:7px;background:#e3d6c2;margin-top:12px;width:190px"></div><div style="height:7px;background:#e3d6c2;margin-top:10px;width:160px"></div><div style="height:7px;background:#e3d6c2;margin-top:10px;width:176px"></div></div></div>' for k,(t,c1,c2) in enumerate([('Cuisines','#b97f47','#8d5a2e'),('Escaliers','#7a5233','#4d3220'),('Rangements','#d2a56f','#a87845'),('Terrasses','#9b6a40','#6e4727')]))
  + '</div></div>')

# ── Brûlerie Ocre (café imaginaire) ──────────────────────────────
OCRE, CAFE, MOUSSE = '#d98a2b', '#2a170d', '#f7ead6'
def tasse(cx, cy, r, soucoupe='#fff6e8'):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r*1.32}" fill="{soucoupe}"/><rect x="{cx+r*.86}" y="{cy-r*.17}" width="{r*.56}" height="{r*.34}" rx="{r*.17}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r*.82}" fill="#6b3a1c"/><circle cx="{cx}" cy="{cy}" r="{r*.6}" fill="#8a5129"/>'
            f'<path d="M{cx} {cy+r*.42}C{cx-r*.62} {cy} {cx-r*.34} {cy-r*.52} {cx} {cy-r*.18}C{cx+r*.34} {cy-r*.52} {cx+r*.62} {cy} {cx} {cy+r*.42}z" fill="#f3d9b4"/>')
def grains(n, seed, x0, y0, x1, y1, r=15, c='#4a2813'):
    g = random.Random(seed); s = ''
    for i in range(n):
        x, y, a = g.uniform(x0,x1), g.uniform(y0,y1), g.uniform(0,180)
        s += f'<g transform="rotate({a:.0f} {x:.0f} {y:.0f})"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r}" ry="{r*.68}" fill="{c}"/><path d="M{x-r*.8:.0f} {y:.0f}q{r*.8:.0f} {-r*.45:.0f} {r*1.6:.0f} 0" stroke="#b07a4c" stroke-width="2.4" fill="none"/></g>'
    return s
def tuile(fond, encre, titre, dessin):
    return (300, 375, f'<div style="background:{fond};width:100%;height:100%;position:relative;overflow:hidden"><svg width="300" height="375" style="position:absolute;left:0;top:0">{dessin}</svg><div style="position:absolute;left:24px;top:24px;right:20px;color:{encre}"><div style="font:800 40px/1 Brico">{titre}</div></div></div>')
O['t1'] = tuile(OCRE, CAFE, 'Le café<br>du matin', tasse(160,250,78))
O['t2'] = tuile(CAFE, MOUSSE, 'Grain par<br>grain', grains(34,3,10,140,290,370,21,'#a8652f'))
O['t3'] = tuile(MOUSSE, CAFE, 'À emporter', '<path d="M96 150h108l-14 188h-80z" fill="#d98a2b"/><rect x="88" y="128" width="124" height="24" rx="8" fill="#2a170d"/><path d="M103 212h94l-5 62h-84z" fill="#fff6e8"/><circle cx="150" cy="243" r="17" fill="#6b3a1c"/>')
O['t4'] = tuile('#7d3b1f', MOUSSE, 'Moulu<br>ou en grains', grains(12,9,30,190,270,340,30,'#3a1f0f'))
O['t5'] = tuile(MOUSSE, CAFE, 'Pause<br>gourmande', tasse(110,268,56,'#ead7bb') + '<circle cx="220" cy="190" r="56" fill="#d98a2b"/><circle cx="220" cy="190" r="56" fill="none" stroke="#a8652f" stroke-width="10"/><circle cx="204" cy="176" r="7" fill="#4a2813"/><circle cx="238" cy="182" r="6" fill="#4a2813"/><circle cx="214" cy="212" r="7" fill="#4a2813"/>')
O['t6'] = tuile(OCRE, CAFE, 'Notre<br>torréfaction', '<circle cx="150" cy="255" r="88" fill="#2a170d"/>' + grains(16,5,100,205,200,305,17,'#a8652f'))
tel_grid = ''.join(f'<img src="o_{k}.png" style="width:126px;height:157px;display:block">' for k in ['t1','t2','t3','t4','t5','t6','t2','t3','t1','t4','t5','t6'])
O['telephone'] = (420, 860, f'<div style="width:100%;height:100%;background:#0b0a0d;border-radius:58px;padding:14px;box-shadow:inset 0 0 0 2px #55505c"><div style="width:100%;height:100%;background:#fff;border-radius:46px;overflow:hidden;position:relative;color:#17131d"><div style="position:absolute;left:50%;top:12px;width:110px;height:30px;margin-left:-55px;background:#0b0a0d;border-radius:20px"></div><div style="padding:66px 22px 18px;display:flex;align-items:center;gap:16px"><div style="width:78px;height:78px;border-radius:50%;background:{OCRE};display:flex;align-items:center;justify-content:center;font:800 34px Brico;color:{CAFE}">BO</div><div><div style="font:700 24px Inter">Brûlerie Ocre</div><div style="font:500 17px Inter;color:#6a6672">Café torréfié</div></div></div><div style="display:flex;gap:10px;padding:0 22px 18px"><span style="flex:1;background:#17131d;color:#fff;border-radius:10px;text-align:center;font:700 16px Inter;padding:10px">Suivre</span><span style="flex:1;background:#eeecf0;border-radius:10px;text-align:center;font:700 16px Inter;padding:10px">Écrire</span></div><div style="display:grid;grid-template-columns:repeat(3,126px);gap:4px;padding-left:2px">{tel_grid}</div></div></div>')
O['s_cafe'] = (360, 640, f'<div style="background:{CAFE};width:100%;height:100%;position:relative;overflow:hidden"><svg width="360" height="640" style="position:absolute;left:0;top:0">{grains(20,8,0,540,360,640,19,"#a8652f")}{tasse(180,372,86)}</svg><div style="position:absolute;left:28px;right:28px;top:84px;text-align:center;color:{MOUSSE}"><div style="font:600 16px Brico;letter-spacing:4px">BRÛLERIE OCRE</div><div style="font:800 58px/1 Brico;margin-top:18px">Un petit<br>noir ?</div></div></div>')

html = lambda w,h,c: f'<!doctype html><meta charset="utf-8"><style>{FACES}*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{w}px;height:{h}px;background:transparent;overflow:hidden;font-family:Inter}}</style>{c}'
(ICI/'objets').mkdir(exist_ok=True)
for n,(w,h,c) in O.items(): (ICI/'objets'/f'{n}.html').write_text(html(w,h,c.replace('src="o_','src="')), encoding='utf-8')
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const L=%s;
for(const [n,w,h] of L){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});await p.goto('file://%s/objets/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(80);await p.screenshot({path:'%s/objets/'+n+'.png',omitBackground:true});await p.close()}await b.close()})();""" % (
  [[n,w,h] for n,(w,h,_) in O.items()], ICI, ICI)
env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm','root','-g'],text=True).strip())
subprocess.run(['node','-e',js], check=True, env=env)
for f in (ICI/'objets').glob('*.html'): f.unlink()
from PIL import Image, ImageDraw
noms = list(O); cell=260
c = Image.new('RGB',(cell*7, cell*((len(noms)+6)//7)),(120,120,130))
for i,n in enumerate(noms):
    im = Image.open(ICI/'objets'/f'{n}.png').convert('RGBA'); im.thumbnail((cell-12,cell-12)); c.paste(im,((i%7)*cell+6,(i//7)*cell+6),im)
c.save('/tmp/claude-0/s/731834297526/scratchpad/objets.jpg', quality=88)
print(len(noms),'objets')
