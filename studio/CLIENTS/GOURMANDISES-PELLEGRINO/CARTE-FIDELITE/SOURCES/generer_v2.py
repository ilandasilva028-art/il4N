"""Pellegrino · carte de fidélité v2 « l'étal ». Tout en SVG, coordonnées en mm -> px (pas d'arrondi au pixel).
python3 generer_v2.py  -> recto_v2.html, verso_v2.html"""
import re, math
K=96/25.4
NUIT,CUIVRE,ROSE,CREME,BLANC="#1a1412","#c98a63","#d89a73","#f4ece2","#fffaf3"
def m(v): return f"{v*K:.3f}"
def pt(v): return f"{v*96/72:.3f}"
def txt(x,y,s,size,fill,font="Inter",w=700,anchor="start",ls=0):
    return f'<text x="{m(x)}" y="{m(y)}" font-family="{font}" font-weight="{w}" font-size="{pt(size)}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}em" style="{'font-variant-numeric:tabular-nums;' if '&#160;61' in s else ''}color:{fill}">{s}</text>'
def icone(f,x,y,w,recol=None,op=None):
    s=open(f).read(); vb=re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s); vw=float(vb[1])
    inner=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',s,flags=re.S)
    if recol:
        for a,b in recol.items(): inner=inner.replace(a,b)
    k=w*K/vw
    return f'<g transform="translate({m(x)} {m(y)}) scale({k:.5f})">{inner}</g>'
def page(nom,titre,bg,corps):
    open(nom,'w').write(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>
<link rel="stylesheet" href="print-base.css"><style>
@font-face{{font-family:Script;src:url(fonts/GreatVibes-Regular.ttf);font-weight:400}}
@font-face{{font-family:Inter;src:url(fonts/Inter-600.ttf);font-weight:600}}
@font-face{{font-family:Inter;src:url(fonts/Inter-700.ttf);font-weight:700}}
@font-face{{font-family:Inter;src:url(fonts/Inter-800.ttf);font-weight:800}}
:root{{--w:85mm;--h:55mm;--bleed:3mm;--safe:4mm;--bg:{bg}}}
svg.p{{position:absolute;left:0;top:0;width:91mm;height:61mm;display:block}}</style></head><body><div class="page">
<svg class="p" viewBox="0 0 {m(91)} {m(61)}">{corps}</svg></div></body></html>''')
# coordonnées AVEC fond perdu : 0..91 × 0..61, coupe à 3
def store(h,pas=7.0,dy=0,ombre=None):
    s='';n=int(91/pas)
    for i in range(n):
        x=i*pas; c=ombre or (CUIVRE if i%2==0 else CREME)
        s+=f'<path d="M{m(x)} 0H{m(x+pas+(.05 if ombre else 0))}V{m(h+dy)}A{m(pas/2)} {m(pas/2)} 0 0 1 {m(x)} {m(h+dy)}Z" fill="{c}"/>'
    return s
# ---------- RECTO
r=f'<rect width="{m(91)}" height="{m(61)}" fill="{NUIT}"/>'
r+=store(9.3,dy=1.1,ombre="#0c0908")+store(9.3)
r+=icone('icone_fouet_spatule.svg',45.5-5.6,15.6,11.2)
r+=txt(45.5,27.2,'Les Gourmandises',21,CREME,'Script',400,'middle')
r+=txt(45.5,38.6,'Pellegrino',37,ROSE,'Script',400,'middle')
r+=f'<path d="M{m(7.4)} {m(47.1)}H{m(27)}M{m(64)} {m(47.1)}H{m(83.6)}" stroke="{CUIVRE}" stroke-width="{m(.25)}"/>'
r+=txt(45.5,48.6,'06&#160;73&#160;61&#160;57&#160;65',11.5,CREME,w=800,anchor='middle',ls=.03)
r+=txt(45.5,53.4,'lesgourmandisespellegrino@gmail.com',7.4,ROSE,w=600,anchor='middle',ls=.01)
page('recto_v2.html','Pellegrino fidélité recto v2',NUIT,r)
# ---------- VERSO
v=f'<rect width="{m(91)}" height="{m(61)}" fill="{CREME}"/>'
v+=txt(7.6,11.7,'Carte de fidélité',17,'#96532f','Script',400)
R=4.9; x0=7.4+R; dx=(83.1-R-x0)/4
for i in range(10):
    cx=x0+(i%5)*dx; cy=19.6+(i//5)*11.2
    if i<9:
        v+=f'<circle cx="{m(cx)}" cy="{m(cy)}" r="{m(R)}" fill="{BLANC}" stroke="{CUIVRE}" stroke-width="{m(.32)}"/>'
        v+=icone('icone_cupcake.svg',cx-3.1,cy-3.35,6.2,{'#e9e9e9':'#e4c6af'}|{c:'#f3dfd0' for c in ('#d89a73','#c98a63')})
        v+=f'<circle cx="{m(cx+3.75)}" cy="{m(cy-3.75)}" r="{m(1.95)}" fill="{NUIT}"/>'+txt(cx+3.75,cy-3.75+.9,str(i+1),6.9,CREME,w=800,anchor='middle')
    else:
        v+=f'<circle cx="{m(cx)}" cy="{m(cy)}" r="{m(R+.35)}" fill="{NUIT}"/><circle cx="{m(cx)}" cy="{m(cy)}" r="{m(R-.35)}" fill="none" stroke="{ROSE}" stroke-width="{m(.22)}" stroke-dasharray="{m(.6)} {m(.5)}"/>'
        p=' '.join(f'{m(cx+rr*math.cos(a))},{m(cy+rr*math.sin(a))}' for k in range(10) for a in [math.pi*k/5-math.pi/2] for rr in [1.4 if k%2 else 3.3])
        v+=f'<polygon points="{p}" fill="{ROSE}"/>'
# bandeau marchés
yb=37.6
v+=f'<rect y="{m(yb)}" width="{m(91)}" height="{m(61-yb)}" fill="{NUIT}"/><rect y="{m(yb)}" width="{m(91)}" height="{m(.7)}" fill="{CUIVRE}"/>'
J=[('','Retrouvez-moi'),('MAR','Vaison-la-Romaine'),('','soir&#160;: Velleron'),('MER','Saint-Rémy-de-Provence'),
   ('JEU','Nyons'),('VEN','soir&#160;: Velleron'),('SAM','Uzès'),('DIM','L’Isle-sur-la-Sorgue')]
for i,(j,a) in enumerate(J):
    x=[7.4,49.9][i//4]; y=yb+4.7+(i%4)*3.85
    if i==0: v+=txt(x,y+.5,a,13,ROSE,'Script',400); continue
    if j: v+=txt(x,y,j,6.8,ROSE,w=800,ls=.06)
    v+=txt(x+7.9,y,a,7.2,CREME if 'soir' not in a else '#e6cdb8',w=700)
v+=f'<path d="M{m(47.9)} {m(yb+2.8)}V{m(yb+17.2)}" stroke="#5a4232" stroke-width="{m(.2)}"/>'
# instagram, en haut à droite
ix=83.6
v+=txt(ix,11.2,'@lesgourmandisespellegrino',7.2,NUIT,w=700,anchor='end')
g=2.9/24
v+=f'<g transform="translate({m(ix-39.6)} {m(8.8)}) scale({m(g)})" fill="none" stroke="#96532f" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".8" fill="#96532f" stroke="none"/></g>'
page('verso_v2.html','Pellegrino fidélité verso v2',CREME,v)
