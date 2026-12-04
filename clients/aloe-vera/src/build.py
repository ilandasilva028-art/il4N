import sys
BL=float(sys.argv[1]) if len(sys.argv)>1 else 0.0
out=sys.argv[2] if len(sys.argv)>2 else 'flyer.html'
W=148+2*BL; H=210+2*BL
leaf='''<svg viewBox="0 0 100 220" fill="none" stroke="#7fa37a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M50 218C34 160 22 100 50 6c28 94 16 154 0 212z" fill="#cfe3c4" fill-opacity=".55"/><path d="M50 6v212M50 70l-14 22M50 70l14 22M50 120l-18 26M50 120l18 26M50 170l-12 18M50 170l12 18"/><path d="M42 20l4 4M58 20l-4 4M40 44l5 3M60 44l-5 3" stroke-width="2"/></svg>'''
drop='''<svg viewBox="0 0 40 52" fill="#6fa36a"><path d="M20 2C12 16 4 26 4 35a16 16 0 0 0 32 0c0-9-8-19-16-33z"/></svg>'''
css=f'''
@font-face{{font-family:Pf;font-weight:600;src:url(Playfair-600.woff2)}}@font-face{{font-family:Pf;font-weight:400;src:url(Playfair-400.woff2)}}
@font-face{{font-family:Inter;font-weight:400;src:url(Inter-Regular.ttf)}}@font-face{{font-family:Inter;font-weight:600;src:url(Inter-SemiBold.ttf)}}@font-face{{font-family:Inter;font-weight:800;src:url(Inter-ExtraBold.ttf)}}
@page{{size:{W}mm {H}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{background:#777}}
.f{{width:{W}mm;height:{H}mm;position:relative;overflow:hidden;background:linear-gradient(180deg,#e9f3df 0%,#d3e6c6 55%,#bcd8ad 100%);color:#23331f;text-align:center;font-family:Inter,sans-serif}}
.in{{position:absolute;inset:{BL}mm}}
.l1{{position:absolute;left:-9mm;top:48mm;width:38mm;opacity:.75;transform:rotate(-14deg)}}
.l2{{position:absolute;right:-8mm;top:34mm;width:40mm;opacity:.75;transform:rotate(16deg)}}
.l3{{position:absolute;left:-6mm;bottom:20mm;width:30mm;opacity:.5;transform:rotate(-8deg)}}
.l4{{position:absolute;right:-7mm;bottom:12mm;width:34mm;opacity:.5;transform:rotate(12deg)}}
.top{{position:absolute;left:0;right:0;top:12mm}}
.kick{{font:800 3.4mm Inter;letter-spacing:.34em;text-transform:uppercase;color:#4d7a48}}
.drop{{width:6mm;margin:3mm auto 0}}
h1{{font:600 15mm/1.02 Pf,Georgia,serif;margin-top:3mm;color:#1f3a1c}}
h1 em{{font-style:italic;font-weight:400;color:#4d8a45}}
.sub{{font:600 4.6mm Inter;margin-top:5mm;color:#2e4a2a}}
.box{{position:absolute;left:14mm;right:14mm;top:100mm;background:#ffffffcc;border-radius:5mm;padding:7mm 6mm;box-shadow:0 2mm 6mm #3b5a3622}}
.box .lab{{font:800 2.8mm Inter;letter-spacing:.22em;text-transform:uppercase;color:#4d7a48}}
.box .v{{font:600 6.4mm/1.2 Pf,Georgia,serif;margin-top:1.4mm;color:#1f3a1c}}
.box .row+.row{{margin-top:5mm;padding-top:5mm;border-top:.3mm solid #4d7a4833}}
.ph{{display:inline-block;border-bottom:.5mm dashed #4d8a45;color:#4d8a45;padding:0 2mm}}
.pts{{position:absolute;left:12mm;right:12mm;top:155mm;display:flex;justify-content:center;gap:4mm;flex-wrap:wrap;font:600 3.6mm Inter;color:#2e4a2a}}
.pts span{{background:#ffffff99;border-radius:50px;padding:2.2mm 4.4mm}}
.cons{{position:absolute;left:14mm;right:14mm;bottom:11mm;background:#2f5a2a;color:#f2f8ec;border-radius:4mm;padding:4.6mm 6mm}}
.cons small{{display:block;font:600 2.8mm Inter;letter-spacing:.2em;text-transform:uppercase;opacity:.8}}
.cons b{{display:block;font:600 6mm Pf,Georgia,serif;margin-top:1mm}}
.cons span{{font:800 5mm Inter;letter-spacing:.04em}}
'''
html=f'''<!doctype html><html lang="fr"><meta charset="utf-8"><title>Flyer bien-être aloe vera, maquette</title><style>{css}</style><body>
<div class="f"><div class="in">
<div class="l1">{leaf}</div><div class="l2">{leaf}</div><div class="l3">{leaf}</div><div class="l4">{leaf}</div>
<div class="top"><div class="kick">Save the date</div><div class="drop">{drop}</div>
<h1>Découverte<br><em>bien-être</em><br>au naturel</h1>
<div class="sub">Aloe vera · Soins · Conseils · Convivialité</div></div>
<div class="box">
 <div class="row"><div class="lab">Quand</div><div class="v"><span class="ph">date et heure à confirmer</span></div></div>
 <div class="row"><div class="lab">Où</div><div class="v"><span class="ph">adresse à confirmer</span></div></div>
</div>
<div class="pts"><span>Ambiance conviviale</span><span>Échanges</span></div>
<div class="cons"><small>Votre conseillère</small><b>Régine Roux</b><span>06 67 28 43 24</span></div>
</div></div></body></html>'''
open(out,'w',encoding='utf-8').write(html)
