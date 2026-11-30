import sys
# Autocollant vitrine 10 x 14 cm (format fini), fond perdu optionnel en mm
BL = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
out = sys.argv[2] if len(sys.argv) > 2 else 'autocollant.html'
W = 100 + 2 * BL
H = 140 + 2 * BL
qr = open('qr-commande.svg', encoding='utf-8').read()
qr = qr[qr.index('<svg'):]
copper = 'linear-gradient(180deg,#f0bd98 0%,#d89a73 45%,#b9744d 100%)'
tools = '''<svg viewBox="0 0 60 44" width="100%" height="100%" fill="none" stroke="#e9e9e9" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
<g transform="rotate(-38 20 22)"><path d="M20 4c-7 0-10 8-10 16 0 6 4 10 10 10s10-4 10-10c0-8-3-16-10-16z"/><path d="M13 12h14M12 20h16"/><path d="M20 30v14"/></g>
<g transform="rotate(38 40 22)"><rect x="33" y="2" width="14" height="18" rx="3.5"/><path d="M37 7v9M40 7v9M43 7v9" stroke-width="1.6"/><path d="M40 20v24"/></g></svg>'''
css = f'''
@font-face{{font-family:Script;src:url(GreatVibes.ttf)}}
@font-face{{font-family:Inter;font-weight:400;src:url(Inter-Regular.ttf)}}
@font-face{{font-family:Inter;font-weight:600;src:url(Inter-SemiBold.ttf)}}
@page{{size:{W}mm {H}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#555}}
.s{{width:{W}mm;height:{H}mm;position:relative;overflow:hidden;background:#131212;color:#ececec}}
.in{{position:absolute;inset:{BL}mm;text-align:center}}
.cu{{background:{copper};-webkit-background-clip:text;background-clip:text;color:transparent}}
.frame{{position:absolute;inset:6mm;border:.5mm solid #c98a63}}
.tools{{position:absolute;left:50%;top:2mm;transform:translateX(-50%);width:20mm;height:15mm;background:#131212;padding:0 2mm}}
.name{{position:absolute;left:0;right:0;top:17mm;font-family:Script;font-size:13mm;line-height:.95}}
.band{{position:absolute;left:6mm;right:6mm;top:44mm;height:2.2mm;background:repeating-linear-gradient(135deg,#7a4a30 0 .7mm,#c98a63 .7mm 1.4mm)}}
.h{{position:absolute;left:10mm;right:10mm;top:50mm;font:600 6.2mm Inter;line-height:1.2;color:#f4ede4}}
.qr{{position:absolute;left:50%;top:66mm;transform:translateX(-50%);width:46mm;background:#f4ede4;border-radius:3mm;padding:3.5mm}}
.qr svg{{display:block;width:100%;height:auto}}
.cta{{position:absolute;left:0;right:0;top:115mm;font-family:Script;font-size:8.5mm;line-height:1}}
.ig{{position:absolute;left:0;right:0;bottom:10mm;font:600 3.2mm Inter;color:#cdbfb4}}
'''
html = f'''<!doctype html><html lang="fr"><meta charset="utf-8"><title>Autocollant vitrine, Les Gourmandises Pellegrino</title><style>{css}</style><body>
<div class="s"><div class="in"><div class="frame"></div>
<div class="tools">{tools}</div>
<div class="name cu">Les Gourmandises<br>Pellegrino</div>
<div class="band"></div>
<div class="h">Mes biscuits,<br>livrés chez vous</div>
<div class="qr">{qr}</div>
<div class="cta cu">Scannez &amp; commandez</div>
<div class="ig">@lesgourmandisespellegrino</div>
</div></div></body></html>'''
open(out, 'w', encoding='utf-8').write(html)
