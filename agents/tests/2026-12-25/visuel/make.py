import math,random
random.seed(11)
F="/home/user/il4N/modeles/assets/fonts"
cx,cy,R=77,108,40
rays=""
for a in range(-174,-5,11):
    r1,r2=R+5,R+11+(4 if a%22==0 else 0)
    p=lambda r:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
    (x1,y1),(x2,y2)=p(r1),p(r2)
    rays+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
pep="".join(f'<circle cx="{x}" cy="{y+4}" r="{r}"/>' for x,y,r in [(62,88,6),(84,82,5.2),(96,100,6.2),(68,108,5),(88,114,5.5),(54,102,4.4),(76,96,3.6)])
basil="".join(f'<ellipse rx="5" ry="2.4" transform="translate({x+.7} {y+4.5}) rotate({r})"/>' for x,y,r in [(72,80,20),(90,92,-30),(60,96,60),(80,106,10),(98,84,-60)])
# village : maisons + clocher + cyprès, ligne de sol y=180
BASE=177; roofs=""; x=-2; PIZ=None
while x<156:
    w=random.choice([10,12,14,16]); h=random.choice([5,6,8]); rp=random.choice([2.5,3,3.5])
    if 112<=x<126: w=10; h=14; rp=0  # clocher
    roofs+=f'<path d="M{x} {BASE}V{BASE-h}'+(f'L{x+w/2} {BASE-h-rp}L{x+w} {BASE-h}' if rp else f'H{x+w}V{BASE-h-2.5}H{x}Z' if False else f'H{x+w}')+f'V{BASE}Z"/>'
    if abs(x-34)<8 and PIZ is None: PIZ=(x,w,h,rp)
    x+=w+random.choice([0,0,1])
# pizzeria à part (maison plus haute, fenêtre allumée)
px,pw,ph=36,20,9
piz=f'<path d="M{px} {BASE}V{BASE-ph}L{px+pw/2} {BASE-ph-4}L{px+pw} {BASE-ph}V{BASE}Z"/><rect x="{px+13}" y="{BASE-ph-5}" width="2" height="3.5"/>'
cyp="".join(f'<path d="M{x} {BASE}Q{x-2.4} {BASE-9} {x} {BASE-19}Q{x+2.4} {BASE-9} {x} {BASE}Z"/>' for x in (20,25.5,84))
win=f'<rect x="{px+3}" y="{BASE-6.2}" width="8" height="4.8" fill="#f4b82e"/><path d="M{px+7} {BASE-6.2}V{BASE-1.4}M{px+3} {BASE-3.8}H{px+11}" stroke="#1d4f6b" stroke-width=".5"/><rect x="{px+14}" y="{BASE-5}" width="3" height="3.6" fill="#f4b82e"/>'
small="".join(f'<rect x="{x}" y="{y}" width="1.8" height="2.4" fill="#f4b82e"/>' for x,y in [(8,BASE-5),(70,BASE-4.6),(104,BASE-5.2),(139,BASE-4.2)])
smoke=f'<path d="M{px+14} {BASE-ph-5}C{px+19} {BASE-ph-12} {px+8} {BASE-ph-18} {px+16} {BASE-ph-25}S{px+24} {BASE-ph-34} {px+20} {BASE-ph-40}" fill="none" stroke="#f3e8cd" stroke-width="1.3" stroke-linecap="round" opacity=".8"/>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fr;src:url("file://{F}/fraunces-latin-700-normal.woff2");font-weight:700}}
@font-face{{font-family:BC;src:url("file://{F}/barlow-condensed-latin-800-normal.woff2");font-weight:800}}
@font-face{{font-family:WS;src:url("file://{F}/work-sans-latin-600-normal.woff2");font-weight:600}}
@page{{size:154mm 216mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:154mm;height:216mm}}
.page{{width:154mm;height:216mm;position:relative;overflow:hidden;background:#f3e8cd}}
svg.art{{position:absolute;left:0;top:0;width:154mm;height:216mm}}
.mx{{mix-blend-mode:multiply}}
.t{{position:absolute;left:0;width:154mm;text-align:center;white-space:nowrap}}
.titre{{top:17mm;font:700 68pt/1 Fr;color:#d8412f;letter-spacing:-.5pt;transform:translate(.9mm,.8mm)}}
.titre.o{{color:#1d4f6b;transform:none}}
.sous{{top:47mm;font:800 15pt/1 BC;letter-spacing:2.4pt;text-transform:uppercase;color:#1d4f6b}}
.b1{{top:180.5mm;font:800 20pt/1 BC;letter-spacing:2pt;text-transform:uppercase;color:#f3e8cd}}
.b2{{top:189.5mm;font:600 14pt/1 WS;color:#f3e8cd}}
.b3{{top:196.8mm;font:600 18pt/1 WS;color:#f4b82e}}
.b4{{top:205mm;font:600 5.5pt/1 WS;letter-spacing:.8pt;text-transform:uppercase;color:#f3e8cd;opacity:.8}}
</style></head><body><div class="page">
<svg class="art" viewBox="0 0 154 216" xmlns="http://www.w3.org/2000/svg">
<defs>
<pattern id="dot" width="2.2" height="2.2" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="1.1" cy="1.1" r=".62" fill="#d8412f"/></pattern>
<pattern id="dotL" width="1.7" height="1.7" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx=".85" cy=".85" r=".5" fill="#f3e8cd"/></pattern>
<clipPath id="pz"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>
</defs>
<g class="mx" transform="translate(.7 .5)" fill="#f4b82e"><circle cx="{cx}" cy="{cy}" r="{R+2}"/></g>
<g class="mx" fill="#d8412f">
 <g clip-path="url(#pz)">{pep}<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#d8412f" stroke-width="7"/></g>
 <g stroke="#d8412f" stroke-width="2.3" stroke-linecap="round">{rays}</g>
</g>
<circle class="mx" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="url(#dot)" stroke-width="6"/>
<g class="mx" fill="#1d4f6b">{basil}</g>
<path d="M0 216V158L26 150L52 140L70 128L86 114L96 110L106 113L118 126L136 142L154 150V216Z" fill="#1d4f6b"/>
<path d="M70 128L86 114L96 110L106 113L118 126L100 131L82 127Z" fill="url(#dotL)"/>
<!-- ombre de la montagne : encre rouge sur bleu -->
<path class="mx" d="M96 110L106 113L118 126L136 142L154 150V170H118L110 150L100 128Z" fill="#d8412f" opacity=".55"/>
<!-- colline en trame claire, finit derrière les toits -->
<path d="M0 179V164Q40 156 80 161T154 157V179Z" fill="url(#dotL)" opacity=".45"/>
<g fill="none" stroke="#f3e8cd" stroke-linecap="round" opacity=".55"><path d="M0 170Q45 158 85 165T154 160" stroke-width=".7" stroke-dasharray="1.2 2.2"/></g>
{smoke}
<!-- village : toits en encore rouge sur bleu -->
<g class="mx" fill="#d8412f">{roofs}{piz}{cyp}</g>
<path d="M0 {BASE}H154V{BASE+.4}H0Z" fill="#1d4f6b"/>
{win}{small}
</svg>
<div class="t titre">Chez Coco</div><div class="t titre o">Chez Coco</div>
<div class="t sous">La pizza se lève sur le Ventoux</div>
<div class="t b1">Pizzeria · Carpentras</div>
<div class="t b2">Ouverture : date à compléter</div>
<div class="t b3">Tél. : à compléter</div>
<div class="t b4">Commerce imaginaire, exemple</div>
</div></body></html>'''
open('flyer.html','w').write(html)
