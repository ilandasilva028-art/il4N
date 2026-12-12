# Génère logo + 3 supports pour "Maison Garance" (commerce FICTIF, exemple)
C=dict(cream="#F6EEDF",ter="#B5472A",green="#23392F",wheat="#D9A441",ink="#2A211B")
def mark(bg,c1,c2):
    g=""
    for y in (72,60,48,36,24):
        for sx in(-1,1):
            g+=f'<ellipse cx="{50+sx*7}" cy="{y}" rx="4.6" ry="9" transform="rotate({sx*30} {50+sx*7} {y})" fill="{c1}"/>'
    g+=f'<ellipse cx="50" cy="15" rx="4.6" ry="9" fill="{c1}"/><path d="M50 90 V40" stroke="{c1}" stroke-width="2.6" stroke-linecap="round"/>'
    return f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="48" fill="{bg}" stroke="{c1}" stroke-width="2"/><g transform="translate(50 52) scale(.78) translate(-50 -52)">{g}</g></svg>'
BASE="""<!doctype html><html lang="fr"><meta charset="utf-8"><style>
@page{size:%(w)smm %(h)smm;margin:0}*{box-sizing:border-box;margin:0}
html,body{width:%(w)smm;height:%(h)smm;overflow:hidden}
body{font-family:Inter,sans-serif;color:%(ink)s}
.s{position:relative;width:%(w)smm;height:%(h)smm;overflow:hidden;background:%(cream)s}
.serif{font-family:'DejaVu Serif',serif}
%(css)s</style><body><div class="s">%(body)s</div></html>"""
def page(name,w,h,css,body):
    d=dict(C);d.update(w=w,h=h,css=css,body=body)
    open(name,"w").write(BASE%d)
# ---- logo seul
open("logo-maison-garance.svg","w").write(mark(C["green"],C["wheat"],C["cream"]).replace('<svg ','<svg width="512" height="512" ',1))
# ---- flyer A5 154x216 (bleed 3)
page("flyer-a5.html",154,216,"""
.top{position:absolute;left:0;top:0;right:0;height:92mm;background:%(green)s}
.top svg{position:absolute;left:50%%;transform:translateX(-50%%);top:22mm;width:36mm}
.ex{position:absolute;top:8mm;left:0;right:0;text-align:center;font-size:2.6mm;letter-spacing:.35em;color:%(wheat)s;text-transform:uppercase}
.brand{position:absolute;top:63mm;left:0;right:0;text-align:center;color:%(cream)s;font-size:11mm;letter-spacing:.02em}
.sub{position:absolute;top:79mm;left:0;right:0;text-align:center;color:%(wheat)s;font-size:2.9mm;letter-spacing:.3em;text-transform:uppercase}
.of{position:absolute;top:106mm;left:0;right:0;text-align:center}
.of small{display:block;font-size:3.2mm;letter-spacing:.28em;text-transform:uppercase;color:%(ter)s;font-weight:700}
.of b{display:block;font-size:19mm;line-height:1.05;color:%(ter)s;margin:3mm 0 2mm}
.of span{font-size:4.6mm;color:%(ink)s}
.rule{position:absolute;left:30mm;right:30mm;top:152mm;border-top:.4mm solid %(wheat)s}
.inf{position:absolute;top:158mm;left:0;right:0;text-align:center;font-size:3.6mm;line-height:1.7}
.foot{position:absolute;left:0;right:0;bottom:0;height:20mm;background:%(ter)s;color:%(cream)s;text-align:center;font-size:2.6mm;padding-top:6mm;letter-spacing:.06em}
"""%C,
f'''<div class="top"><div class="ex">exemple · commerce imaginaire</div>{mark(C["green"],C["wheat"],C["cream"])}
<div class="brand serif">Maison Garance</div><div class="sub">Boulangerie · Vaucluse</div></div>
<div class="of"><small>Offre de la semaine (exemple)</small><b class="serif">- XX %</b><span>sur votre pain au levain, valeur à compléter</span></div>
<div class="rule"></div>
<div class="inf"><b>Adresse : à compléter</b><br>Horaires : à compléter<br>Téléphone : à compléter</div>
<div class="foot">Maquette de démonstration · aucune donnée réelle · offre valable : à compléter</div>''')
# ---- carte 91x61
page("carte-85x55.html",91,61,"""
.l{position:absolute;left:0;top:0;bottom:0;width:30mm;background:%(green)s}
.l svg{position:absolute;left:5mm;top:50%%;transform:translateY(-50%%);width:20mm}
.t{position:absolute;left:36mm;top:13mm}
.t h1{font-size:5.6mm;color:%(green)s;font-weight:400}
.t p{font-size:2.2mm;letter-spacing:.22em;text-transform:uppercase;color:%(ter)s;margin-top:1mm;font-weight:700}
.t div{margin-top:8mm;font-size:2.5mm;line-height:1.8}
.ex{position:absolute;right:6mm;bottom:5mm;font-size:1.7mm;letter-spacing:.2em;text-transform:uppercase;color:%(ter)s}
"""%C,
f'''<div class="l">{mark(C["green"],C["wheat"],C["cream"])}</div>
<div class="t"><h1 class="serif">Maison Garance</h1><p>Boulangerie · Vaucluse</p>
<div>Nom : à compléter<br>Tél. : à compléter<br>Adresse : à compléter</div></div>
<div class="ex">exemple · commerce imaginaire</div>''')
# ---- réseaux 1080x1350 px (CSS px, pas de bleed)
page("reseaux-1080x1350.html","285.75","357.19","",'')  # placeholder, remplacé ci-dessous
open("reseaux-1080x1350.html","w").write(f'''<!doctype html><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:Inter,sans-serif}}.serif{{font-family:'DejaVu Serif',serif}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;background:{C["green"]};color:{C["cream"]}}}
.ring{{position:absolute;right:-300px;top:200px;width:700px;height:700px;border-radius:50%;border:2px solid {C["wheat"]};opacity:.5}}
.logo{{position:absolute;left:90px;top:90px;width:130px}}
.ex{{position:absolute;right:90px;top:120px;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:{C["wheat"]}}}
.tag{{position:absolute;left:90px;top:470px;font-size:30px;letter-spacing:.3em;text-transform:uppercase;color:{C["wheat"]}}}
h1{{position:absolute;left:90px;top:530px;width:900px;font-size:128px;line-height:1.08;font-weight:400}}
h1 em{{color:{C["wheat"]};font-style:italic}}
.p{{position:absolute;left:90px;top:960px;width:760px;font-size:36px;line-height:1.5;opacity:.9}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:150px;background:{C["ter"]};padding:0 90px;display:flex;align-items:center;justify-content:space-between;font-size:30px}}
.bar b{{font-family:'DejaVu Serif',serif;font-weight:400;font-size:40px}}
</style><div class="s">
<div class="logo">{mark(C["green"],C["wheat"],C["cream"])}</div><div class="ex">exemple · commerce imaginaire</div>
<div class="tag">Fait chaque matin</div>
<h1 class="serif">Le pain du <em>matin</em>, sorti du four.</h1>
<div class="p">Texte d'accroche à compléter par le commerce. Horaires et adresse : à compléter.</div>
<div class="bar"><b>Maison Garance</b><span>Boulangerie · Vaucluse</span></div></div>''')
