# ANCIEN générateur (v1, trame commune). Ne plus lancer : les 3 sites sont désormais des index.html autonomes écrits à la main.
import sys; sys.exit("Générateur v1 retiré : modifier directement demos/<site>/index.html")
import os
FONTS='''@font-face{font-family:Pf;font-weight:400;src:url(../Playfair-400.woff2)}@font-face{font-family:Pf;font-weight:600;src:url(../Playfair-600.woff2)}
@font-face{font-family:Inter;font-weight:400;src:url(../Inter-Regular.ttf)}@font-face{font-family:Inter;font-weight:600;src:url(../Inter-SemiBold.ttf)}@font-face{font-family:Inter;font-weight:800;src:url(../Inter-ExtraBold.ttf)}
*{box-sizing:border-box;margin:0}body{font-family:Inter,sans-serif;line-height:1.55}a{color:inherit;text-decoration:none}.w{width:min(1060px,100% - 36px);margin:0 auto}
h1,h2,h3{font-family:Pf,Georgia,serif;font-weight:600}
.badge{position:fixed;right:10px;bottom:10px;background:#000c;color:#fff;font:600 11px Inter;padding:6px 10px;border-radius:50px;z-index:9}'''
SITES={
'bistrot':dict(title='Le Petit Bistrot · Cuisine du marché',bg='#fbf6ee',fg='#2a2118',ac='#b5472f',ac2='#e9ddc8',
 nav='Carte|Formules|Infos',name='Le Petit Bistrot',tag='Cuisine du marché · Provence',
 hero='Une cuisine simple, de saison, faite maison.',sub='Produits du marché, plats du jour et desserts maison. Réservez votre table en un clic.',cta='Réserver une table',cta2='Voir la carte',
 cards=[('Entrées','Soupe de saison · Œuf mimosa · Terrine maison','6 à 9 €'),('Plats','Daube provençale · Poisson du jour · Risotto','15 à 21 €'),('Desserts','Tarte du moment · Crème brûlée · Fondant','6 à 8 €')],
 band='Formule midi · 2 plats · 16 €',info=('Mardi au samedi','12h – 14h · 19h – 22h')),
'coiffeur':dict(title='Atelier Ondine · Salon de coiffure',bg='#14121a',fg='#f1ece6',ac='#d6a96a',ac2='#221f2b',
 nav='Prestations|Tarifs|Contact',name='Atelier Ondine',tag='Salon de coiffure · Mixte',
 hero='Votre style, votre rythme, votre salon.',sub='Coupe, couleur, soins et conseils personnalisés. Prenez rendez-vous en ligne, sans attendre.',cta='Prendre rendez-vous',cta2='Voir les tarifs',
 cards=[('Coupes','Femme · Homme · Enfant · Barbe','dès 18 €'),('Couleurs','Balayage · Couleur · Patine · Soin','dès 45 €'),('Soins','Soin profond · Lissage · Brushing','dès 25 €')],
 band='Offre bienvenue · −20 % première visite',info=('Mardi au samedi','9h – 18h30')),
'macon':dict(title='Maçonnerie Marin · Rénovation et extensions',bg='#f3f5f7',fg='#14202b',ac='#e07b1f',ac2='#dfe6ed',
 nav='Réalisations|Services|Devis',name='Maçonnerie Marin',tag='Rénovation · Extensions · Terrasses',
 hero='Votre projet, bien construit, du début à la fin.',sub='Extensions, murs, terrasses et rénovation. Devis gratuit sous 48 h, chantier propre et délais tenus.',cta='Demander un devis gratuit',cta2='Voir les réalisations',
 cards=[('Extensions','Agrandissez votre maison, ouverture de murs','Sur devis'),('Terrasses','Dalles, béton désactivé, murets, escaliers','Sur devis'),('Rénovation','Façades, enduits, reprise de maçonnerie','Sur devis')],
 band='Devis gratuit sous 48 h',info=('Lundi au vendredi','7h30 – 18h')),
}
for key,s in SITES.items():
    os.makedirs(key,exist_ok=True)
    nav=''.join(f'<a href="#">{n}</a>' for n in s['nav'].split('|'))
    cards=''.join(f'<article class="c"><h3>{a}</h3><p>{b}</p><b>{c}</b></article>' for a,b,c in s['cards'])
    dark = s['bg'].startswith('#14')
    html=f'''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{s['title']}</title><style>{FONTS}
body{{background:{s['bg']};color:{s['fg']}}}
header{{border-bottom:1px solid {s['ac']}33}}.hd{{display:flex;justify-content:space-between;align-items:center;min-height:70px;gap:16px}}
.logo{{font:600 24px Pf,Georgia,serif;color:{s['ac']}}}nav{{display:flex;gap:26px;font-weight:600;font-size:14px}}
.btn{{display:inline-block;background:{s['ac']};color:{'#1a1410' if dark else '#fff'};font-weight:800;padding:14px 26px;border-radius:50px;font-size:15px}}
.btn.o{{background:none;border:2px solid {s['ac']};color:{s['ac']}}}
.hero{{padding:72px 0 64px;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}}
.eb{{font:800 12px Inter;letter-spacing:.2em;text-transform:uppercase;color:{s['ac']}}}
h1{{font-size:clamp(34px,5.4vw,58px);line-height:1.08;margin:14px 0 16px}}.sub{{font-size:18px;opacity:.82;max-width:30em}}
.cta{{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}}
.vis{{aspect-ratio:1;border-radius:22px;background:linear-gradient(135deg,{s['ac']},{s['ac2']});display:grid;place-items:center;position:relative;overflow:hidden}}
.vis:after{{content:"";position:absolute;width:62%;aspect-ratio:1;border-radius:50%;background:{s['bg']}55;right:-8%;bottom:-10%}}
.vis i{{font:400 clamp(60px,10vw,120px) Pf,Georgia,serif;color:{'#1a1410' if dark else '#fff'};font-style:normal;opacity:.92}}
.band{{background:{s['ac']};color:{'#1a1410' if dark else '#fff'};text-align:center;font-weight:800;padding:14px}}
section{{padding:60px 0}}h2{{font-size:clamp(28px,4vw,40px);margin-bottom:22px}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}.c{{background:{s['ac2']};border-radius:16px;padding:24px;display:flex;flex-direction:column;gap:8px}}
.c h3{{font-size:22px}}.c p{{opacity:.8;font-size:15px;flex:1}}.c b{{color:{s['ac']}}}
.inf{{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;background:{s['ac2']};border-radius:16px;padding:26px 28px}}.inf b{{display:block;font:600 22px Pf,Georgia,serif}}
footer{{padding:30px 0;opacity:.7;font-size:14px;text-align:center}}
@media(max-width:760px){{nav{{display:none}}.hero,.g{{grid-template-columns:1fr}}.hero{{padding:40px 0}}.vis{{aspect-ratio:16/9}}}}
</style><body>
<header><div class="w hd"><span class="logo">{s['name']}</span><nav>{nav}</nav><a class="btn" href="#" style="padding:10px 18px;font-size:13px">{s['cta'].split()[0]}</a></div></header>
<div class="w hero"><div><p class="eb">{s['tag']}</p><h1>{s['hero']}</h1><p class="sub">{s['sub']}</p><div class="cta"><a class="btn" href="#">{s['cta']}</a><a class="btn o" href="#">{s['cta2']}</a></div></div><div class="vis"><i>{s['name'][0]}</i></div></div>
<div class="band">{s['band']}</div>
<section><div class="w"><h2>{s['nav'].split('|')[0]}</h2><div class="g">{cards}</div></div></section>
<section style="padding-top:0"><div class="w"><div class="inf"><div><b>{s['info'][0]}</b>{s['info'][1]}</div><div><b>Contact</b>Exemple · coordonnées fictives</div><a class="btn" href="#">{s['cta']}</a></div></div></section>
<footer>Site d'exemple pour un commerce imaginaire · créé par il4n Studio</footer>
</body></html>'''
    open(f'{key}/index.html','w',encoding='utf-8').write(html)
print('ok',list(SITES))
