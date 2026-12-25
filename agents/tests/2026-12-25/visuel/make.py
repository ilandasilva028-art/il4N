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
# village provençal au petit jour : murs crème, toits rouges, volets bleus ; la pizzeria est allumée
BASE=177.2; roofs=""; x=-3
CREME,ROUGE,BLEU,JAUNE,VERT="#f3e8cd","#d8412f","#1d4f6b","#f4b82e","#1b3a1c"
def maison(x,w,h,rp,fen=2,allume=False):
    m=f'<path d="M{x} {BASE+1}V{BASE-h}H{x+w}V{BASE+1}Z" fill="{CREME}"/><path d="M{x+w*.72:.1f} {BASE+1}V{BASE-h}H{x+w}V{BASE+1}Z" fill="url(#dotB)"/>'
    m+=f'<path d="M{x-.7} {BASE-h}L{x+w*.22:.1f} {BASE-h-rp}H{x+w*.78:.1f}L{x+w+.7} {BASE-h}Z" fill="{ROUGE}"/>'
    if not allume:
        for k in range(fen):
            fx=x+w*(k+1)/(fen+1)-.7
            m+=f'<rect x="{fx:.1f}" y="{BASE-h+1.6}" width="1.4" height="2" fill="{BLEU}"/>'
    return m
for i,(w,h) in enumerate([(12,6),(9,8),(14,5.5),(24,10),(11,7),(13,5.5),(10,8.5),(9,6),(15,7),(11,5.5),(12,8),(13,6),(12,7)]):
    if x>156: break
    if i==3: px,pw,ph=x,w,h
    roofs+=maison(x,w,h,2.8 if i!=3 else 4,2,i==3); x+=w
# clocher
tx=112; roofs+=f'<rect x="{tx}" y="{BASE-17}" width="7" height="18" fill="{CREME}"/><rect x="{tx+4.8}" y="{BASE-17}" width="2.2" height="18" fill="url(#dotB)"/><path d="M{tx-.8} {BASE-17}L{tx+3.5} {BASE-23}L{tx+7.8} {BASE-17}Z" fill="{ROUGE}"/><path d="M{tx+2.2} {BASE-10.5}V{BASE-13}a1.3 1.3 0 0 1 2.6 0V{BASE-10.5}Z" fill="{BLEU}"/>'
piz=f'<rect x="{px+16}" y="{BASE-ph-6}" width="2.6" height="4.5" fill="{CREME}"/><rect x="{px+15.6}" y="{BASE-ph-6.6}" width="3.4" height="1" fill="{ROUGE}"/>'
cyp="".join(f'<path d="M{x} {BASE+1}Q{x-2.6} {BASE-7} {x} {BASE-h}Q{x+2.6} {BASE-7} {x} {BASE+1}Z" fill="{VERT}"/>' for x,h in ((9,17),(13.4,13),(82,18),(108,14),(147,16)))
# devanture : store rayé, vitrine allumée, porte
win=f'<rect x="{px+2}" y="{BASE-5.4}" width="12" height="5" fill="{JAUNE}"/><path d="M{px+8} {BASE-5.4}V{BASE-.4}" stroke="{BLEU}" stroke-width=".5"/><rect x="{px+16}" y="{BASE-5.4}" width="4" height="6.6" fill="{BLEU}"/><circle cx="{px+5}" cy="{BASE-2}" r="1.3" fill="{ROUGE}"/><circle cx="{px+11}" cy="{BASE-2}" r="1.3" fill="{ROUGE}"/>'
win+="".join(f'<path d="M{px+1+k*2.2:.1f} {BASE-8}h2.2v2.2a1.1 1.1 0 0 1 -2.2 0Z" fill="{ROUGE if k%2==0 else JAUNE}"/>' for k in range(9))
small=""
smoke=f'<path d="M{px+17.3} {BASE-ph-7}C{px+19} {BASE-ph-12} {px+8} {BASE-ph-18} {px+16} {BASE-ph-25}S{px+24} {BASE-ph-34} {px+20} {BASE-ph-40}" fill="none" stroke="#f3e8cd" stroke-width="1.3" stroke-linecap="round" opacity=".8"/>'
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
.b1{{top:181.5mm;font:800 20pt/1 BC;letter-spacing:2pt;text-transform:uppercase;color:#f3e8cd}}
.b2{{top:190.3mm;font:600 14pt/1 WS;color:#f3e8cd}}
.b3{{top:197.3mm;font:600 18pt/1 WS;color:#f4b82e}}
.b4{{top:205mm;font:600 5.5pt/1 WS;letter-spacing:.8pt;text-transform:uppercase;color:#f3e8cd;opacity:.8}}
</style></head><body><div class="page">
<svg class="art" viewBox="0 0 154 216" xmlns="http://www.w3.org/2000/svg">
<defs>
<pattern id="dot" width="2.2" height="2.2" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="1.1" cy="1.1" r=".62" fill="#d8412f"/></pattern>
<pattern id="dotL" width="1.7" height="1.7" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx=".85" cy=".85" r=".5" fill="#f3e8cd"/></pattern>
<pattern id="dotB" width="1.3" height="1.3" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx=".65" cy=".65" r=".36" fill="#1d4f6b"/></pattern>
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
<path d="M0 176V164Q40 156 80 161T154 157V176Z" fill="url(#dotL)" opacity=".45"/>
<g fill="none" stroke="#f3e8cd" stroke-linecap="round" opacity=".55"><path d="M0 170Q45 158 85 165T154 160" stroke-width=".7" stroke-dasharray="1.2 2.2"/></g>
{smoke}
<!-- village -->
{piz}{roofs}{cyp}
<path d="M0 {BASE+.8}H154V216H0Z" fill="#1d4f6b"/>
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
