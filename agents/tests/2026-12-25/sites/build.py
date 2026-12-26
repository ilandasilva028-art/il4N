#!/usr/bin/env python3
"""Glaces Mistral (commerce imaginaire) : fabrique glaces-mistral/index.html.
Source de la page : modifier CE fichier, jamais le HTML final. Usage : python3 build.py"""
import os, math
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "glaces-mistral", "index.html")

def hasard(g=7):
    def f(a=0, b=1):
        nonlocal g
        g = g * 16807 % 2147483647
        return a + (b - a) * g / 2147483647
    return f

# ---------- les parfums : une seule liste, tout le reste la lit ----------
PARFUMS = [
    # id, nom, couleur, ombre
    ("citron", "Citron", "#ffe15a", "#d9b400"),
    ("fraise", "Fraise", "#ff7b95", "#d6456a"),
    ("pistache", "Pistache", "#a6d36b", "#6f9a36"),
    ("chocolat", "Chocolat", "#7a4228", "#4a2414"),
    ("melon", "Melon", "#ffb066", "#e8812c"),
    ("lavande", "Lavande", "#b79be0", "#8466bd"),
]
P = {p[0]: p for p in PARFUMS}
NAVY, CREME, TOMETTE = "#1b2540", "#fff6e4", "#d9573a"

def detail(fid, seed):
    """Petits morceaux dans la boule, toujours les mêmes d'une visite à l'autre."""
    h = hasard(seed); s = ""
    def pt(r=36):
        a = h(0, 6.283); d = r * math.sqrt(h())
        return d * math.cos(a), d * math.sin(a) - 6
    if fid == "citron":
        for _ in range(9):
            x, y = pt(); s += f'<path d="M{x:.1f} {y:.1f}q4-6 9 0" stroke="#e0a800" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
        for _ in range(6):
            x, y = pt(); s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="2.6" ry="1.5" fill="#b9d94a"/>'
    elif fid == "fraise":
        for _ in range(11):
            x, y = pt(); s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="1.6" ry="2.4" fill="#ffe9a8" transform="rotate({h(0,180):.0f} {x:.1f} {y:.1f})"/>'
        for _ in range(4):
            x, y = pt(); s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="#e24b6c"/>'
    elif fid == "pistache":
        for _ in range(8):
            x, y = pt(); s += f'<rect x="{x:.1f}" y="{y:.1f}" width="7" height="4.4" rx="2" fill="#5a8a2a" transform="rotate({h(0,180):.0f} {x:.1f} {y:.1f})"/>'
        for _ in range(6):
            x, y = pt(); s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="#efe3b4"/>'
    elif fid == "chocolat":
        for _ in range(8):
            x, y = pt(); s += f'<rect x="{x:.1f}" y="{y:.1f}" width="7.5" height="5" rx="1.4" fill="#2a130a" transform="rotate({h(0,180):.0f} {x:.1f} {y:.1f})"/>'
        for _ in range(4):
            x, y = pt(); s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="#a56a45"/>'
    elif fid == "melon":
        for _ in range(7):
            x, y = pt(); s += f'<path d="M{x:.1f} {y:.1f}q6-7 13-2" stroke="#e8812c" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".7"/>'
        for _ in range(8):
            x, y = pt(); s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="1.4" ry="2.3" fill="#ffe8c4"/>'
    elif fid == "lavande":
        for _ in range(9):
            x, y = pt(); s += f'<g fill="#6f4bb3"><circle cx="{x:.1f}" cy="{y:.1f}" r="2.1"/><circle cx="{x+3.4:.1f}" cy="{y-2:.1f}" r="2.1"/><circle cx="{x+1:.1f}" cy="{y+3:.1f}" r="2.1"/></g>'
    return s

def boule(fid, seed=3):
    _, nom, c, d = P[fid]
    skirt = "M-50 12C-50-30-30-50 0-50C30-50 50-30 50 12" + "a10 10 0 0 1-20 0" * 5 + "Z"
    return (f'<path d="{skirt}" fill="{c}"/><path d="M-50 12" fill="none"/>'
            f'<path d="M-46 14a10 10 0 0 0 20 0M-26 14a10 10 0 0 0 20 0M-6 14a10 10 0 0 0 20 0M14 14a10 10 0 0 0 20 0" stroke="{d}" stroke-width="2.2" fill="none" opacity=".45"/>'
            f'{detail(fid, seed)}'
            f'<ellipse cx="-19" cy="-30" rx="11" ry="6" fill="#fff" opacity=".42" transform="rotate(-32 -19 -30)"/>')

DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
    '<clipPath id="cc"><path d="M-52 0H52L0 160Z"/></clipPath>'
    '<symbol id="cornet" viewBox="-60 -10 120 170"><g clip-path="url(#cc)"><path d="M-52 0H52L0 160Z" fill="#e8b062"/>'
    + "".join(f'<path d="M{-60+i*16} 0L{20+i*16} 170M{60-i*16} 0L{-20-i*16} 170" stroke="#b9772c" stroke-width="2.4" opacity=".6"/>' for i in range(0, 8)) +
    '</g><rect x="-57" y="-9" width="114" height="17" rx="8" fill="#d6933f"/><rect x="-57" y="-9" width="114" height="6" rx="3" fill="#f0c27d"/></symbol>'
    + "".join(f'<g id="s-{p[0]}">{boule(p[0], 11 + i * 5)}</g>' for i, p in enumerate(PARFUMS)) +
    '</defs></svg>')

def use_boule(fid, x=0, y=0, k=1, cls=""):
    return f'<g transform="translate({x} {y}) scale({k})"><g class="{cls}"><use href="#s-{fid}"/></g></g>'

# ---------- 1. haut de page : le mistral, la colline de lavande, le cornet ----------
DEFAUT = ["pistache", "fraise"]
def vent():
    h = hasard(5); s = ""
    for i in range(7):
        y = 70 + i * 62 + h(-12, 12); x = h(-100, 500); L = h(260, 420)
        s += (f'<path class="v" style="animation-delay:-{h(0,6):.1f}s" d="M{x:.0f} {y:.0f}c{L*.25:.0f}-24 {L*.5:.0f}-24 {L*.7:.0f}-6s{L*.28:.0f} 20 {L*.3:.0f} 2'
              f'c-6-22-34-20-30-4" pathLength="1" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" opacity=".6"/>')
    return s

def feuilles():
    h = hasard(9); s = ""
    for i in range(6):
        y = h(60, 420); t = h(9, 17); d = h(0, 14)
        s += (f'<g class="f" style="--y:{y:.0f}px;animation-duration:{t:.1f}s;animation-delay:-{d:.1f}s"><g class="ft" style="animation-duration:{h(1.4,3):.1f}s">'
              f'<path d="M0 0c8-14 24-14 30 0c-6 4-8 14-14 14c-4-8-12-6-16-14Z" fill="{["#e9a63a","#d9573a","#c98a22"][i%3]}"/><path d="M2 2l24 6" stroke="#8a4a14" stroke-width="1.4"/></g></g>')
    return s

def colline():
    h = hasard(21); s = ""
    for k, (y0, col, rang) in enumerate([(120, "#7a5cc0", 6), (150, "#6a4aae", 8), (186, "#5b3d9c", 10)]):
        s += f'<path d="M0 {y0+30}C200 {y0-24} 380 {y0+6} 600 {y0-10}S1000 {y0-26} 1200 {y0+10}V230H0Z" fill="{["#9d82d6","#8a6cc8","#6f4fb4"][k]}"/>'
        for r in range(rang):
            for j in range(24 if k < 2 else 30):
                x = (j + h(0, .8)) * (1200 / (24 if k < 2 else 30)); y = y0 + 20 + r * 11 + k * 6
                if k == 2: y += 14
                s += f'<path class="lv" style="--d:{h(0,4):.1f}s" d="M{x:.0f} {y:.0f}l{h(-2,2):.1f}-{9+k*4}" stroke="{col}" stroke-width="{3+k}" stroke-linecap="round"/>' if (j + r) % 2 == 0 else ""
    # manche à air
    s += ('<g transform="translate(120 100)"><rect x="-2" y="0" width="4" height="120" fill="#3a2a22"/><g class="manche"><path d="M2 6h70l-8 22h-62Z" fill="#ff8a3c"/>'
          '<path d="M24 6l-4 22M44 6l-4 22M62 8l-4 20" stroke="#fff" stroke-width="7" opacity=".9"/><ellipse cx="2" cy="17" rx="3" ry="11" fill="#3a2a22"/></g></g>')
    return s

CHIPS = "".join(
    f'<li><button type="button" class="chip" data-p="{i}" aria-pressed="{"true" if i in DEFAUT else "false"}"><i style="--c:{c};--d:{d}"></i>{n}</button></li>'
    for i, n, c, d in PARFUMS)

def scoops_defaut():
    return "".join(f'<g class="b" data-p="{p}" transform="translate(0 {-24 - i*56})"><g class="bi"><use href="#s-{p}"/></g></g>' for i, p in enumerate(DEFAUT))

HERO = f'''
<section class="haut" id="haut" aria-labelledby="t">
 <svg class="ciel" viewBox="0 0 1200 560" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <g class="soleil" transform="translate(1030 110)"><g class="rayons">{"".join(f'<path d="M0-78v-26" stroke="#ffd45a" stroke-width="7" stroke-linecap="round" transform="rotate({a*30})"/>' for a in range(12))}</g><circle r="58" fill="#ffd45a"/><circle r="46" fill="#ffe58a"/></g>
  <g class="nuages"><path class="nu" d="M120 120h130a24 24 0 0 0 0-48a34 34 0 0 0-64-8a28 28 0 0 0-66 56Z" fill="#fff" opacity=".85"/><path class="nu n2" d="M640 70h96a18 18 0 0 0 0-36a26 26 0 0 0-48-6a22 22 0 0 0-48 42Z" fill="#fff" opacity=".7"/></g>
  {vent()}{feuilles()}
 </svg>
 <svg class="coll" viewBox="0 0 1200 230" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{colline()}</svg>
 <div class="haut-in">
  <div class="tete">
   <h1 id="t" class="titre"><span>Glaces</span> <span>Mistral</span></h1>
   <p class="metier">Glacier artisanal à <b>Carpentras</b></p>
  </div>
  <figure class="cornet-scene" aria-label="Un cornet qui se garnit de boules quand on touche un parfum">
   <svg viewBox="0 40 320 400" role="img" aria-labelledby="cn"><title id="cn">Cornet de glace, avec les boules choisies</title>
    <ellipse cx="160" cy="424" rx="64" ry="9" fill="#1b2540" opacity=".18"/>
    <g class="balance"><g transform="translate(160 250)"><use href="#cornet" x="-60" y="-10" width="120" height="170"/><g id="pile">{scoops_defaut()}</g></g></g>
   </svg>
  </figure>
  <div class="choix">
   <p class="invite" id="invite">Touchez un parfum. Le mistral n’en porte que trois.</p>
   <ul class="chips" aria-labelledby="invite">{CHIPS}</ul>
   <a class="btn" href="#passer">Réserver mon cornet</a>
   <p class="resume" id="resume" aria-live="polite">Mon cornet : 2 boules, Pistache et Fraise</p>
  </div>
 </div>
</section>'''

# ---------- 2. la vitrine : six bacs, chacun avec sa petite garniture ----------
def bac(i, fid):
    _, nom, c, d = P[fid]
    garn = {
        "citron": '<g transform="translate(34 40)"><circle r="12" fill="#ffe15a" stroke="#e0a800" stroke-width="3"/>' + "".join(f'<path d="M0 0L0-9" stroke="#e0a800" stroke-width="1.6" transform="rotate({a*45})"/>' for a in range(8)) + '</g>',
        "fraise": '<g transform="translate(36 40)"><path d="M0 12C-14 2-12-12 0-9C12-12 14 2 0 12Z" fill="#e0334f"/><path d="M-5-10l5-6l5 6" fill="#4c9a2a"/></g>',
        "pistache": '<g transform="translate(36 42)"><ellipse rx="8" ry="5.4" fill="#e9dca8" transform="rotate(-25)"/><ellipse cx="11" cy="3" rx="7" ry="4.6" fill="#8fb94e" transform="rotate(20 11 3)"/></g>',
        "chocolat": '<g transform="translate(36 40)"><rect x="-10" y="-9" width="20" height="18" rx="2" fill="#3a1c0e" transform="rotate(-12)"/><path d="M-10-3h20M0-9v18" stroke="#6b3a24" stroke-width="1.2" transform="rotate(-12)"/></g>',
        "melon": '<g transform="translate(36 42)"><path d="M-13 0a13 13 0 0 0 26 0Z" fill="#ffb066"/><path d="M-13 0a13 13 0 0 0 26 0" fill="none" stroke="#6b9c3a" stroke-width="3"/></g>',
        "lavande": '<g transform="translate(36 42)"><path d="M0 14V-8M-5 14L-6-6M5 14L6-6" stroke="#4c7a2a" stroke-width="1.6"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="3.6" fill="#6f4bb3"/>' for x, y in [(0,-10),(0,-3),(0,4),(-6,-8),(-6,-1),(6,-8),(6,-1)]) + '</g>',
    }[fid]
    return (f'<li><button type="button" class="bac arrive" style="--n:{i}" data-p="{fid}" aria-label="Ajouter une boule {nom} au cornet">'
            f'<svg viewBox="0 0 120 150" aria-hidden="true">'
            f'<path d="M14 82h92l-8 52a8 8 0 0 1-8 7H30a8 8 0 0 1-8-7Z" fill="#8fa6c0" stroke="#1b2540" stroke-width="3"/><path d="M19 100h82" stroke="{c}" stroke-width="12"/>'
            f'<path d="M14 82h92" stroke="#1b2540" stroke-width="6" stroke-linecap="round"/>'
            f'<g transform="translate(60 74) scale(.98)"><g class="bosse"><use href="#s-{fid}"/></g></g>'
            f'<path d="M96 80V30" stroke="#8a6a3a" stroke-width="3"/><path d="M96 30h18l-5 8l5 8H96Z" fill="{c}" stroke="{d}" stroke-width="2"/>'
            f'<g transform="translate(26 34) scale(.9)">{garn}</g></svg>'
            f'<span class="nom">{nom}</span></button></li>')

FANIONS = "".join(f'<path d="M{20+i*38} 8l15 0l-7.5 22Z" fill="{["#ff7b95","#ffe15a","#a6d36b","#fff","#b79be0","#ffb066"][i%6]}"/>' for i in range(30))
VITRINE = f'''
<section class="sec vitrine scene" id="parfums" aria-labelledby="t2">
 <svg class="guirlande" viewBox="0 0 1160 44" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><path d="M0 6Q290 30 580 6T1160 6" stroke="#1b2540" stroke-width="2" fill="none"/><g class="fan">{FANIONS}</g></svg>
 <div class="in">
  <h2 id="t2" class="arrive">La vitrine</h2>
  <p class="lead arrive" style="--n:1">Six bacs. Touchez-en un : la boule saute dans votre cornet, là-haut.</p>
  <div class="comptoir"><ul class="bacs">{"".join(bac(i, p[0]) for i, p in enumerate(PARFUMS))}</ul>
   <div class="verre" aria-hidden="true"></div></div>
  <p class="note arrive">Parfums du moment, de la maquette : <b class="ac">à confirmer avec le glacier</b>.</p>
 </div>
</section>'''

# ---------- 3. les cornets : 1, 2 ou 3 boules ----------
def mini(boules):
    s = '<g transform="translate(60 112) scale(.62)"><use href="#cornet" x="-60" y="-10" width="120" height="170"/>'
    for i, f in enumerate(boules):
        s += f'<g transform="translate(0 {-24 - i*56})"><use href="#s-{f}"/></g>'
    return s + '</g>'

TAILLES = [("Une boule", ["fraise"]), ("Deux boules", ["pistache", "citron"]), ("Trois boules", ["chocolat", "melon", "lavande"])]
CORNETS = f'''
<section class="sec cornets scene" id="cornets" aria-labelledby="t3">
 <div class="in">
  <h2 id="t3" class="arrive">Un, deux ou trois</h2>
  <p class="lead arrive" style="--n:1">Le prix suit le nombre de boules.</p>
  <ul class="trois">{"".join(f'<li class="carte arrive" style="--n:{i+2}"><svg viewBox="0 0 120 214" aria-hidden="true"><g class="penche" style="animation-delay:-{i*1.3}s">{mini(b)}</g></svg><div class="bois" aria-hidden="true"><i></i></div><div class="etiq" style="animation-delay:-{i*.9}s"><h3>{t}</h3><p class="prix"><b class="ac">prix à compléter</b></p></div></li>' for i, (t, b) in enumerate(TAILLES))}</ul>
  <p class="note arrive">Pot à emporter, coupe, allergènes : <b class="ac">à compléter</b> avec le glacier.</p>
 </div>
</section>'''

# ---------- 4. ça fond : le soleil, la cigale, les tomettes ----------
def tomettes():
    s = ""
    for r in range(4):
        for c in range(14):
            x = c * 34 + (17 if r % 2 else 0) - 17; y = 262 + r * 14
            s += f'<path d="M{x} {y}l17-7l17 7l-17 7Z" fill="{["#c8512f","#d9683f","#bf4a2a"][(r*5+c)%3]}" stroke="#8d3419" stroke-width="1"/>'
    return s

FOND = f'''
<section class="sec fond scene" id="fond" aria-labelledby="t4">
 <div class="in duo">
  <div class="txt"><h2 id="t4" class="arrive">Ça fond</h2><p class="lead arrive" style="--n:1">Dehors, le soleil de Carpentras ne vous attendra pas.</p><p class="gros arrive" style="--n:2">Mangez-la avant la cigale.</p></div>
  <svg class="soleil-fond arrive" style="--n:3" viewBox="0 0 400 330" role="img" aria-label="Un soleil à lunettes noires, une boule qui fond sur les tomettes et une cigale qui chante">
   <g transform="translate(86 78)"><g class="rayons lent">{"".join(f'<path d="M0-64v-24" stroke="#fff3b0" stroke-width="8" stroke-linecap="round" transform="rotate({a*22.5})"/>' for a in range(16))}</g><circle r="52" fill="#ffd45a"/><rect x="-36" y="-14" width="30" height="20" rx="8" fill="#1b2540"/><rect x="6" y="-14" width="30" height="20" rx="8" fill="#1b2540"/><path d="M-6-6h12" stroke="#1b2540" stroke-width="4"/><path d="M-22 22q22 18 44 0" stroke="#1b2540" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="-30" cy="-8" rx="8" ry="3" fill="#fff" opacity=".35"/></g>
   <path d="M0 262h400v70H0Z" fill="#a8401f"/>{tomettes()}
   <ellipse class="flaque" cx="268" cy="298" rx="46" ry="9" fill="#ff7b95" opacity=".85"/>
   <g transform="translate(268 168) scale(.8)"><use href="#cornet" x="-60" y="-10" width="120" height="170"/></g>
   <g transform="translate(268 142)"><g class="fondre"><use href="#s-fraise"/></g></g>
   <path class="g g1" d="M236 156v26" stroke="#ff7b95" stroke-width="9" stroke-linecap="round"/><path class="g g2" d="M270 160v36" stroke="#ff7b95" stroke-width="9" stroke-linecap="round"/><path class="g g3" d="M300 156v20" stroke="#ff7b95" stroke-width="9" stroke-linecap="round"/>
   <g transform="translate(26 218)"><path d="M0 40q50-8 110-30" stroke="#6a4a2a" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M30 28l-14-12M70 20l6-18M92 14l18-6" stroke="#4c7a2a" stroke-width="3" stroke-linecap="round"/>
    <g transform="translate(62 12)"><g class="cigale"><ellipse rx="22" ry="9" fill="#5b6b2a"/><circle cx="-22" cy="-1" r="7" fill="#4a5822"/><circle cx="-25" cy="-3" r="2" fill="#fff"/><g class="ailes"><path d="M-8-4q18-20 36-4q-6 14-34 8Z" fill="#fff" opacity=".7" stroke="#9aa86a"/></g></g>
     <g class="son" fill="none" stroke="#1b2540" stroke-width="2.4" stroke-linecap="round"><path d="M-40-14q-8 8 0 16"/><path d="M-50-20q-14 14 0 28"/></g></g></g>
  </svg>
 </div>
</section>'''

# ---------- 5. la devanture : horaires et adresse, à compléter ----------
RAYURES = "".join(f'<path d="M{40+i*40} 128h40l-6 46h-34Z" fill="{["#2b6cc4","#fff6e4"][i%2]}"/>' for i in range(8))
FESTON = "".join(f'<path d="M{40+i*40} 174a20 12 0 0 0 40 0Z" fill="{["#2b6cc4","#fff6e4"][i%2]}"/>' for i in range(8))
VITRES = f'<g transform="translate(86 212)"><rect width="120" height="80" rx="4" fill="#cfe9f7" stroke="#1b2540" stroke-width="4"/><rect x="8" y="58" width="104" height="6" fill="#8a6a3a"/>' + "".join(f'<g transform="translate({22+i*38} 50) scale(.3)"><use href="#s-{f}"/></g>' for i, f in enumerate(["fraise","citron","pistache"])) + '<path d="M14 14l26 26M30 10l30 30" stroke="#fff" stroke-width="5" opacity=".6"/></g>'
DEVANTURE = f'''
<section class="sec devant scene" id="devanture" aria-labelledby="t5">
 <div class="in duo inv">
  <svg class="facade arrive" viewBox="0 0 400 360" role="img" aria-label="La devanture de Glaces Mistral : store rayé bleu et crème, vitrine, vélo, chat sur le toit">
   <rect x="0" y="330" width="400" height="30" fill="#6b5a82"/><path d="M0 330h400" stroke="#4a3b60" stroke-width="3"/>
   <g class="arbre"><rect x="346" y="150" width="14" height="184" fill="#7a5a3a"/><circle cx="352" cy="110" r="54" fill="#6a9a3a"/><circle cx="318" cy="140" r="34" fill="#7aae44"/><circle cx="384" cy="140" r="30" fill="#5c8a30"/></g>
   <rect x="30" y="40" width="280" height="292" fill="#fff0cf"/><path d="M30 40h280" stroke="#d9573a" stroke-width="10"/>
   <path d="M30 40l10-24h260l10 24Z" fill="#d9573a"/><g class="chat" transform="translate(236 8)"><path d="M0 12q-4-16 10-14q14-2 10 14Z" fill="#3a3a52"/><path d="M2 0l-2-9l7 5M18 0l2-9l-7 5" fill="#3a3a52"/><circle cx="6" cy="6" r="1.6" fill="#ffd45a"/><circle cx="14" cy="6" r="1.6" fill="#ffd45a"/><path class="queue" d="M20 14q16 0 14-12" stroke="#3a3a52" stroke-width="4" fill="none" stroke-linecap="round"/></g>
   <rect x="52" y="60" width="236" height="46" rx="8" fill="#1b2540"/><text x="170" y="94" text-anchor="middle" font-family="Shrikhand,serif" font-size="27" fill="#ffd45a">Glaces Mistral</text>
   {RAYURES}{FESTON}{VITRES}
   <g transform="translate(228 216)"><rect width="62" height="114" rx="4" fill="#2b6cc4" stroke="#1b2540" stroke-width="4"/><circle cx="50" cy="60" r="4" fill="#ffd45a"/><rect x="10" y="12" width="42" height="48" rx="3" fill="#cfe9f7" opacity=".85"/></g>
   <g class="pancarte" transform="translate(259 244)"><path d="M0 0v10" stroke="#1b2540" stroke-width="2"/><rect x="-27" y="10" width="54" height="30" rx="5" fill="#fff6e4" stroke="#1b2540" stroke-width="2.4"/><text y="22" text-anchor="middle" font-family="Familjen Grotesk,sans-serif" font-weight="700" font-size="9" fill="#1b2540">HORAIRES</text><text y="34" text-anchor="middle" font-family="Familjen Grotesk,sans-serif" font-weight="700" font-size="8" fill="#b23a1a">À COMPLÉTER</text></g>
   <g transform="translate(14 238)"><rect x="0" y="0" width="64" height="92" rx="3" fill="#2f3b56" stroke="#8a6a3a" stroke-width="5"/><text x="32" y="28" text-anchor="middle" font-family="Familjen Grotesk,sans-serif" font-weight="700" font-size="7" fill="#fff">Aujourd’hui</text><path d="M10 40h44M10 52h38M10 64h44" stroke="#fff" stroke-width="2" stroke-dasharray="3 4" opacity=".7"/><path d="M12-0l-8 100M52 0l8 100" stroke="#8a6a3a" stroke-width="4"/></g>
   <g transform="translate(112 298) scale(.78)"><circle cx="0" cy="22" r="16" fill="none" stroke="#1b2540" stroke-width="3"/><circle cx="70" cy="22" r="16" fill="none" stroke="#1b2540" stroke-width="3"/><path d="M0 22l24-30h28l18 30M24-8l10 30h-34M14-14h14" stroke="#d9573a" stroke-width="3.4" fill="none" stroke-linejoin="round"/><rect x="56" y="-26" width="26" height="16" rx="3" fill="#b79be0"/><path d="M60-26l4-12M70-26l0-14M78-26l-4-10" stroke="#6f4bb3" stroke-width="2.6"/></g>
  </svg>
  <div class="txt"><h2 id="t5" class="arrive">Poussez la porte</h2>
   <dl class="infos arrive" style="--n:1"><div><dt>Adresse</dt><dd><b class="ac">à compléter</b>, Carpentras</dd></div><div><dt>Horaires</dt><dd><b class="ac">à compléter</b></dd></div><div><dt>Téléphone</dt><dd><b class="ac">à compléter</b></dd></div></dl>
   <p class="note arrive" style="--n:2" id="etat">Ouvert ou fermé ? Dès que les horaires sont donnés, cette ligne le dit, à l’heure de Paris.</p></div>
 </div>
</section>'''

# ---------- 6. pied de page : la rue la nuit, le cornet à dire au comptoir ----------
def nuit():
    h = hasard(31); s = ""
    for i in range(46):
        s += f'<circle class="et" style="animation-delay:-{h(0,5):.1f}s" cx="{h(0,1200):.0f}" cy="{h(6,190):.0f}" r="{h(1,2.4):.1f}" fill="#fff"/>'
    # maisons
    x = -20
    while x < 1200:
        w = h(70, 130); ht = h(80, 170); y = 300 - ht
        s += f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{ht+120:.0f}" fill="#222c52"/><path d="M{x-4:.0f} {y:.0f}l{w/2+4:.0f}-22l{w/2+4:.0f} 22Z" fill="#2c3868"/>'
        for r in range(int(ht // 40)):
            for c in range(int(w // 36)):
                if h() > .55: s += f'<rect x="{x+10+c*30:.0f}" y="{y+16+r*34:.0f}" width="14" height="20" rx="2" fill="#ffd45a" opacity=".9"/>'
                else: s += f'<rect x="{x+10+c*30:.0f}" y="{y+16+r*34:.0f}" width="14" height="20" rx="2" fill="#151c3a"/>'
        x += w + h(2, 10)
    return s

PIED = f'''
<footer class="nuit scene" id="passer" aria-labelledby="t6">
 <svg class="rue" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
  <defs><linearGradient id="gn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1330"/><stop offset="1" stop-color="#2a2f6a"/></linearGradient><radialGradient id="gl"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".85"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient></defs>
  <rect width="1200" height="420" fill="url(#gn)"/>{nuit()}
  <g transform="translate(760 76)"><circle r="42" fill="#fff6d6"/><circle cx="-12" cy="-8" r="8" fill="#eadfb4"/><circle cx="14" cy="12" r="6" fill="#eadfb4"/><circle cx="8" cy="-18" r="4" fill="#eadfb4"/></g>
  <path class="filante" d="M140 40l-70-26" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
  
  <g transform="translate(560 130)"><rect x="-120" y="40" width="240" height="190" fill="#1b2540" stroke="#3a4a8a" stroke-width="4"/><rect x="-100" y="0" width="200" height="50" rx="6" fill="#0b1026" stroke="#3a4a8a" stroke-width="3"/>
   <text class="neon" x="0" y="38" text-anchor="middle" font-family="Shrikhand,serif" font-size="32" fill="#ffd45a">Glaces Mistral</text>
   <g transform="translate(-90 70)"><rect width="76" height="110" rx="3" fill="#ffe9a0" opacity=".9"/><circle cx="38" cy="54" r="64" fill="url(#gl)"/></g>
   <rect x="22" y="120" width="76" height="110" rx="3" fill="#2b6cc4"/><circle cx="86" cy="178" r="4" fill="#ffd45a"/>
  </g>
  <g transform="translate(400 90)"><rect x="-4" y="0" width="8" height="240" fill="#0b1026"/><path d="M-4 0q0-22 24-22" stroke="#0b1026" stroke-width="6" fill="none"/><circle cx="20" cy="-14" r="120" fill="url(#gl)" opacity=".7"/><rect x="10" y="-24" width="22" height="14" rx="4" fill="#ffe9a0"/></g>
  <rect y="360" width="1200" height="60" fill="#161d40"/><path d="M0 360h1200" stroke="#3a4a8a" stroke-width="3"/>
  <g class="yeux" transform="translate(112 372)"><circle r="4" fill="#ffd45a"/><circle cx="14" r="4" fill="#ffd45a"/></g>
  <g fill="#3a4a8a" opacity=".5">{"".join(f'<rect x="{i*60+((j%2)*30)-10}" y="{368+j*22}" width="52" height="14" rx="6"/>' for j in range(3) for i in range(21))}</g>
 </svg>
 <div class="pied-in">
  <h2 id="t6">Dites-le au comptoir</h2>
  <div class="ticket">
   <p class="t-tit">Mon cornet</p>
   <p class="t-corps" id="ticket">2 boules : Pistache et Fraise</p>
   <p class="t-bas">Montrez cet écran, ou lisez-le à voix haute.</p>
  </div>
  <a class="btn" href="#passer" id="btn-pied">Réserver mon cornet</a>
  <p class="appelle">Téléphone : <b class="ac">à compléter</b> · le bouton appellera ce numéro.</p>
  <ul class="liens"><li>Adresse : <b class="ac">à compléter</b>, Carpentras</li><li>Instagram : <b class="ac">à compléter</b></li><li>Allergènes : <b class="ac">à compléter</b></li></ul>
  <p class="mention"><strong>Commerce imaginaire.</strong> Page d’essai dessinée par <a href="https://il4nstudio.netlify.app">IL4N STUDIO</a> : aucun glacier, aucune vente, aucun avis. Prix, horaires, adresse et téléphone sont à compléter avec le vrai commerçant.</p>
 </div>
</footer>'''

CSS = r"""
@font-face{font-family:Shrikhand;src:url(fonts/shrikhand-latin-400-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Familjen Grotesk";font-weight:400;src:url(fonts/familjen-grotesk-latin-400-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Familjen Grotesk";font-weight:700;src:url(fonts/familjen-grotesk-latin-700-normal.woff2) format("woff2");font-display:swap}
@font-face{font-family:ReserveT;src:local("Georgia"),local("Liberation Serif");size-adjust:104%}
:root{--nuit:#1b2540;--creme:#fff6e4;--bleu:#2b6cc4;--jaune:#ffd45a;--tom:#d9573a;--lav:#cdb8f0}
body{margin:0;font-family:"Familjen Grotesk",system-ui,sans-serif;color:var(--nuit);background:var(--creme);padding-bottom:84px;overflow-x:hidden}
@media(min-width:760px){body{padding-bottom:0}}
h1,h2,h3{font-family:Shrikhand,ReserveT,serif;font-weight:400;margin:0}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.5em;background:#c0431f;color:#fff;font-weight:700;font-size:1.15rem;text-decoration:none;padding:.7em 1.5em;border-radius:99px;box-shadow:0 5px 0 #7c2410;border:0;cursor:pointer;transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(-2px);box-shadow:0 7px 0 #7c2410}.btn:active{transform:translateY(3px);box-shadow:0 2px 0 #7c2410}
.ac{background:#ffe97a;color:var(--nuit);padding:.05em .45em;border-radius:6px;font-weight:700;white-space:nowrap}
.bandeau{background:var(--nuit);color:#fff;font-size:.85rem;display:flex;gap:8px;align-items:center;justify-content:center;padding:3px 10px;text-align:left}
.bandeau button{font-size:.9rem;min-height:40px;background:#fff;color:var(--nuit);border:0;border-radius:99px;font-weight:700;padding:2px 14px;cursor:pointer}
.bas{background:rgba(27,37,64,.96)}.bas .btn{width:100%}
/* 1 haut */
.haut{position:relative;background:linear-gradient(#1e5aa8,#4aa6e4 70%,#9fd4f2);color:#fff;overflow:hidden;min-height:calc(100svh - 36px)}
.ciel,.coll{position:absolute;left:0;width:100%}.ciel{top:0;height:100%}.coll{bottom:0;height:34%;max-height:230px}
.haut-in{position:relative;z-index:2;max-width:1100px;margin:auto;padding:14px 18px 120px;display:grid;gap:4px}
.titre{font-size:clamp(3.1rem,15vw,6.6rem);line-height:.92;color:var(--creme);text-shadow:0 4px 0 #14407f,0 8px 0 rgba(20,64,127,.35);letter-spacing:.01em}.titre span{display:inline-block}
.metier{margin:10px 0 0;font-size:1.15rem;font-weight:700;color:#fff;text-shadow:0 2px 0 #14407f}
.cornet-scene{margin:0;justify-self:center;width:min(64vw,270px)}
.balance{transform-origin:160px 410px;transform-box:view-box;animation:vent 4.6s ease-in-out infinite}
.b{transition:none}.bi{transform-box:view-box}
.choix{display:grid;gap:12px;justify-items:center;text-align:center;position:relative;z-index:3;margin-top:-6px}
.invite{margin:0;font-weight:700;font-size:1.05rem;text-shadow:0 2px 0 #14407f}
.chips{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:100%;max-width:440px}
.chip{width:100%;display:flex;align-items:center;gap:6px;justify-content:center;background:#fff;color:var(--nuit);border:3px solid transparent;border-radius:99px;font-weight:700;padding:6px 8px;cursor:pointer;font-size:1rem;transition:transform .15s,border-color .15s}
.chip i{width:20px;height:20px;border-radius:50%;background:var(--c);box-shadow:inset -3px -3px 0 var(--d);flex:none}
.chip[aria-pressed=true]{border-color:var(--nuit);background:var(--jaune);transform:translateY(-2px)}
.resume{margin:0;font-size:1rem;font-weight:700;background:rgba(20,64,127,.78);padding:4px 14px;border-radius:99px}
@media(min-width:900px){.haut{min-height:0}.haut-in{grid-template-columns:1.1fr 1fr;grid-template-areas:"tete scene" "choix scene";align-items:center;column-gap:30px;padding:30px 28px 220px}.tete{grid-area:tete}.cornet-scene{grid-area:scene;width:min(38vw,470px)}.choix{grid-area:choix;justify-items:start;text-align:left}.chips{max-width:520px}}
.v{stroke-dasharray:.28 .9;animation:souffle 6s linear infinite}
@keyframes souffle{from{stroke-dashoffset:1.1}to{stroke-dashoffset:-.4}}
.f{animation:traverse linear infinite;transform:translate(-80px,var(--y))}
.ft{animation:vire ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}
@keyframes traverse{from{transform:translate(-80px,var(--y))}to{transform:translate(1300px,calc(var(--y) + 120px))}}
@keyframes vire{from{transform:rotate(-40deg)}to{transform:rotate(70deg)}}
@keyframes vent{0%,100%{transform:rotate(-2.6deg)}50%{transform:rotate(3.4deg)}}
.lv{transform-box:fill-box;transform-origin:bottom;animation:vent 3.4s ease-in-out infinite;animation-delay:var(--d)}
.manche{transform-origin:2px 17px;transform-box:view-box;animation:manche 2.2s ease-in-out infinite alternate}
@keyframes manche{from{transform:skewY(-5deg) scaleX(.94)}to{transform:skewY(6deg) scaleX(1.04)}}
.rayons{animation:tourne 40s linear infinite}.lent{animation-duration:70s}
@keyframes tourne{to{transform:rotate(360deg)}}
.nu{animation:glisse 30s ease-in-out infinite alternate}.n2{animation-duration:42s}
@keyframes glisse{to{transform:translateX(160px)}}
/* sections */
.sec{position:relative;padding:64px 18px}.in{max-width:1000px;margin:auto}
.sec h2{font-size:clamp(2.2rem,9vw,3.8rem);line-height:1}
.lead{font-size:1.2rem;max-width:30em;margin:.6em 0 1.2em}.note{margin:1.4em 0 0;font-size:1rem}
/* 2 vitrine */
.vitrine{background:var(--creme);padding-top:70px}
.guirlande{position:absolute;top:0;left:0;width:100%;height:44px}.fan{animation:balance 3.6s ease-in-out infinite alternate;transform-origin:50% 0;transform-box:view-box}
@keyframes balance{from{transform:rotate(-.6deg)}to{transform:rotate(.6deg)}}
.comptoir{position:relative;background:linear-gradient(#e8f4fb,#cfe6f4);border:5px solid var(--nuit);border-radius:22px 22px 12px 12px;padding:18px 10px 6px;box-shadow:0 10px 0 var(--bleu)}
.bacs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:4px 6px}
@media(min-width:760px){.bacs{grid-template-columns:repeat(6,1fr)}}
.bac{width:100%;background:none;border:0;cursor:pointer;color:var(--nuit);display:grid;justify-items:center;padding:0 0 8px;min-height:48px;border-radius:14px}
.bac svg{width:100%;max-width:130px;transition:transform .18s}.bac:hover svg,.bac:focus-visible svg{transform:translateY(-6px) rotate(-2deg)}
.bac:active svg{transform:translateY(2px)}
.bac .nom{font-weight:700;font-size:1.05rem}
.bosse{transform-box:fill-box;transform-origin:bottom}
.verre{position:absolute;inset:0;border-radius:inherit;background:linear-gradient(115deg,rgba(255,255,255,.55) 0 12%,transparent 12% 20%,rgba(255,255,255,.3) 20% 24%,transparent 24%);pointer-events:none}
/* 3 cornets */
.cornets{background:var(--jaune)}
.trois{list-style:none;margin:0;padding:0;display:grid;gap:30px}
@media(min-width:700px){.trois{grid-template-columns:repeat(3,1fr)}}
.carte{text-align:center;display:grid;justify-items:center}
.carte svg{width:min(50vw,180px);position:relative;z-index:1}.carte h3{font-size:1.6rem}.prix{margin:.3em 0 0}
.bois{width:100%;max-width:300px;height:34px;margin-top:-12px;background:linear-gradient(#b9783a,#8f5524);border:3px solid var(--nuit);border-radius:10px;position:relative;box-shadow:0 6px 0 rgba(27,37,64,.25)}
.bois i{position:absolute;left:50%;top:-1px;width:44px;height:12px;margin-left:-22px;background:#4a2a10;border-radius:50%}
.etiq{margin-top:4px;position:relative;padding-top:20px;transform-origin:50% 0;animation:baln 3.4s ease-in-out infinite alternate}
@keyframes baln{from{transform:rotate(-2.5deg)}to{transform:rotate(2.5deg)}}
.etiq:before{content:"";position:absolute;left:50%;top:0;width:2px;height:20px;background:var(--nuit)}
.etiq>*{background:var(--creme);border-left:3px solid var(--nuit);border-right:3px solid var(--nuit)}.etiq h3{border-top:3px solid var(--nuit);border-radius:14px 14px 0 0;padding:6px 18px 0}.etiq .prix{border-bottom:3px solid var(--nuit);border-radius:0 0 14px 14px;padding:2px 18px 8px;margin:0}
.penche{transform-origin:60px 205px;transform-box:view-box;animation:vent 4s ease-in-out infinite}
/* 4 fond */
.fond{background:#ff9466;overflow:hidden}
.duo{display:grid;gap:22px;align-items:center}@media(min-width:760px){.duo{grid-template-columns:1fr 1fr}.duo.inv .facade{order:0}}
.gros{font-family:Shrikhand,ReserveT,serif;font-size:clamp(1.7rem,7vw,2.6rem);line-height:1.1;margin:.2em 0 0;color:var(--nuit)}
.soleil-fond,.facade{width:100%;max-width:460px;justify-self:center}
.fondre{transform-box:fill-box;transform-origin:bottom;animation:fond 5s ease-in-out infinite alternate}
@keyframes fond{from{transform:scale(1,1)}to{transform:scale(1.04,.86)}}
.g{transform-box:fill-box;transform-origin:top;animation:coule 5s ease-in infinite alternate}.g2{animation-delay:-1.6s}.g3{animation-delay:-3s}
@keyframes coule{from{transform:scaleY(.25)}to{transform:scaleY(1.2)}}
.flaque{transform-box:fill-box;transform-origin:center;animation:flaque 5s ease-in infinite alternate}
@keyframes flaque{from{transform:scaleX(.5)}to{transform:scaleX(1.2)}}
.ailes{transform-box:fill-box;transform-origin:left;animation:vibre .14s linear infinite alternate}
@keyframes vibre{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}
.son{animation:chante 1.4s ease-out infinite}
@keyframes chante{0%{opacity:0;transform:translateX(8px)}50%{opacity:1}100%{opacity:0;transform:translateX(-8px)}}
/* 5 devanture */
.devant{background:var(--lav)}
.infos{margin:0;display:grid;gap:10px}.infos div{background:var(--creme);border:3px solid var(--nuit);border-radius:14px;padding:8px 14px}
.infos dt{font-weight:700;font-size:.9rem;text-transform:uppercase;letter-spacing:.06em}.infos dd{margin:0;font-size:1.15rem}
.chat .queue{transform-box:fill-box;transform-origin:left bottom;animation:queue 1.8s ease-in-out infinite alternate}
@keyframes queue{from{transform:rotate(-14deg)}to{transform:rotate(18deg)}}
.pancarte{transform-origin:259px 244px;transform-box:view-box;animation:bal 3s ease-in-out infinite alternate}
@keyframes bal{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
.arbre{transform-origin:352px 330px;transform-box:view-box;animation:vent 5s ease-in-out infinite}
/* 6 pied */
.nuit{position:relative;background:#2a2f6a;color:#fff}
.rue{display:block;width:100%;height:340px}
@media(min-width:760px){.rue{height:420px}}
.pied-in{max-width:620px;margin:-28px auto 0;padding:0 18px 110px;position:relative;text-align:center;display:grid;gap:14px;justify-items:center}
@media(min-width:760px){.pied-in{padding-bottom:50px;margin-top:-40px}}
.pied-in h2{font-size:clamp(2rem,8vw,3.2rem);text-shadow:0 3px 0 #0d1330}
.ticket{background:var(--creme);color:var(--nuit);width:min(100%,380px);padding:16px 18px 20px;border-radius:6px;transform:rotate(-1.6deg);box-shadow:0 8px 0 rgba(0,0,0,.35);-webkit-mask:radial-gradient(circle 9px at 9px 100%,#0000 98%,#000) bottom/18px 51% repeat-x,linear-gradient(#000 0 0) top/100% 52% no-repeat;mask:radial-gradient(circle 9px at 9px 100%,#0000 98%,#000) bottom/18px 51% repeat-x,linear-gradient(#000 0 0) top/100% 52% no-repeat}
.t-tit{margin:0;font-weight:700;text-transform:uppercase;letter-spacing:.14em;font-size:.95rem}.t-corps{font-family:Shrikhand,ReserveT,serif;font-size:1.8rem;line-height:1.1;margin:.3em 0}.t-bas{margin:0 0 8px;font-size:.95rem}
.appelle,.mention,.liens{margin:0;font-size:1rem}.liens{list-style:none;padding:0;display:grid;gap:6px}
.mention{font-size:.95rem;max-width:34em;border-top:2px dashed rgba(255,255,255,.35);padding-top:14px}.mention a{color:#ffe97a}
.neon{filter:drop-shadow(0 0 6px #ffd45a);animation:neon 5s steps(1) infinite}
@keyframes neon{0%,90%,100%{opacity:1}92%{opacity:.55}94%{opacity:1}96%{opacity:.7}}
.et{animation:scint 3s ease-in-out infinite alternate}@keyframes scint{from{opacity:.25}to{opacity:1}}
.filante{stroke-dasharray:90;animation:filer 9s linear infinite;opacity:0}
@keyframes filer{0%{opacity:0;transform:translate(0,0)}94%{opacity:0;transform:translate(0,0)}96%{opacity:1}100%{opacity:0;transform:translate(620px,240px)}}
.yeux{animation:clin 6s steps(1) infinite}@keyframes clin{0%,92%,100%{opacity:1}94%{opacity:0}}
a:focus-visible,button:focus-visible{outline:3px solid #fff;outline-offset:3px;box-shadow:0 0 0 6px var(--nuit)}
@media(prefers-reduced-motion:reduce){.f,.v{display:none}}
"""

JS = r"""
const B=Briques,$=i=>document.getElementById(i);
const PARF={%PARF%};const pile=$('pile'),NS='http://www.w3.org/2000/svg';
let choix=[...pile.querySelectorAll('.b')].map(g=>g.dataset.p);
const nom=p=>PARF[p],liste=a=>a.length?a.map(nom).reduce((s,x,i,t)=>s+(i?(i==t.length-1?' et ':', '):'')+x,''):'';
const pos=i=>-24-i*56;
function texte(){const n=choix.length;return n?`${n} boule${n>1?'s':''} : ${liste(choix)}`:'cornet vide : touchez un parfum'}
function maj(){$('resume').textContent='Mon cornet : '+(choix.length?`${choix.length} boule${choix.length>1?'s':''}, ${liste(choix)}`:'vide, touchez un parfum');
 $('ticket').textContent=texte();document.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',choix.includes(c.dataset.p)))}
function pousse(p){const g=document.createElementNS(NS,'g');g.setAttribute('class','b');g.dataset.p=p;g.setAttribute('transform',`translate(0 ${pos(choix.length-1)})`);
 const i=document.createElementNS(NS,'g');i.setAttribute('class','bi');const u=document.createElementNS(NS,'use');u.setAttribute('href','#s-'+p);i.append(u);g.append(i);pile.append(g);
 if(!B.calme&&i.animate)i.animate([{transform:'translateY(-170px)',opacity:0},{transform:'translateY(6px)',opacity:1,offset:.6},{transform:'translateY(-4px)',offset:.8},{transform:'none'}],{duration:480,easing:'ease-out'})}
function emporte(g){if(B.calme||!g.animate){g.remove();return}const i=g.firstChild;const a=i.animate([{transform:'none',opacity:1},{transform:'translate(260px,-70px) rotate(240deg)',opacity:0}],{duration:620,easing:'ease-in'});a.onfinish=()=>g.remove()}
function ajoute(p){if(choix.includes(p)){const k=choix.indexOf(p);choix.splice(k,1);const sort=[...pile.querySelectorAll('.b:not([data-parti])')][k];sort.dataset.parti=1;emporte(sort);
  setTimeout(()=>{[...pile.querySelectorAll('.b:not([data-parti])')].forEach((g,j)=>g.setAttribute('transform',`translate(0 ${pos(j)})`))},B.calme?0:80);maj();return}
 if(choix.length>=3){const top=choix.pop();const dernier=[...pile.querySelectorAll('.b:not([data-parti])')].at(-1);dernier.dataset.parti=1;emporte(dernier);$('invite').textContent='Le mistral a emporté la boule '+nom(top)+' !'}
 else $('invite').textContent='Touchez un parfum. Le mistral n’en porte que trois.';
 choix.push(p);const garde=[...pile.querySelectorAll('.b:not([data-parti])')];garde.forEach((g,j)=>g.setAttribute('transform',`translate(0 ${pos(j)})`));
 const reste=pile.querySelector('.b[data-parti]');
 const poser=()=>{pousse(p);maj()};reste&&!B.calme?setTimeout(poser,260):poser()}
document.querySelectorAll('.chip,.bac').forEach(b=>b.addEventListener('click',()=>{ajoute(b.dataset.p);if(b.classList.contains('bac')){$('haut').scrollIntoView({behavior:B.calme?'auto':'smooth',block:'start'})}}));
pile.addEventListener('click',e=>{const g=e.target.closest('.b');if(g)ajoute(g.dataset.p)});
maj();
B.pause($('pause'));B.reveiller('section,footer','.scene');
{const h=document.querySelector('#etat');/* horaires : à compléter, donc pas de statut affiché */ }
"""

def build():
    parf = ",".join(f'"{p[0]}":"{p[1]}"' for p in PARFUMS)
    js = JS.replace("%PARF%", parf)
    head = f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Glaces Mistral, glacier à Carpentras (commerce imaginaire)</title>
<meta name="description" content="Maquette d’un glacier artisanal imaginaire à Carpentras : on garnit son cornet en touchant les parfums. Commerce imaginaire, démo IL4N STUDIO.">
<meta name="robots" content="noindex"><meta name="theme-color" content="#1e5aa8">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cpath d='M18 28h28L32 60Z' fill='%23e8b062'/%3E%3Ccircle cx='32' cy='22' r='15' fill='%23ff7b95'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/shrikhand-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="briques.css"><style>{CSS}</style></head><body>
<a class="evite" href="#haut">Aller au contenu</a>
{DEFS}
<div class="bandeau"><span><strong>Commerce imaginaire</strong> · maquette IL4N STUDIO</span><button type="button" id="pause" aria-label="Mettre les animations en pause">Pause</button></div>
<main>{HERO}{VITRINE}{CORNETS}{FOND}{DEVANTURE}</main>
{PIED}
<div class="bas"><a class="btn" href="#passer">Réserver mon cornet</a></div>
<script src="briques.js"></script><script>{js}</script></body></html>'''
    open(OUT, "w", encoding="utf-8").write(head)
    print(OUT, len(head.encode()) // 1024, "Ko")

build()
