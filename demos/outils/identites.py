"""Identités de marque des maquettes de démo (commerces imaginaires) : logos vectorisés + planche identité.
Usage : python3 demos/outils/identites.py   → demos/<demo>/marque/*.svg + planche-identite.html
Tout est fictif et marqué « exemple » : aucune vraie entreprise n'est imitée.
"""
import math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "modeles"))
from marque import text_path

F = dict(fr7="fraunces-latin-700-normal", fr5="fraunces-latin-500-normal", fri="fraunces-latin-600-italic",
         ws6="work-sans-latin-600-normal", ws4="work-sans-latin-400-normal",
         co5="cormorant-garamond-latin-500-normal", coi="cormorant-garamond-latin-500-italic", co6="cormorant-garamond-latin-600-normal",
         jo5="jost-latin-500-normal", bc8="barlow-condensed-latin-800-normal", bc7="barlow-condensed-latin-700-normal", ba6="barlow-latin-600-normal")

def tp(txt, f, size, x=0, y=0, track=0.0, anchor="start"):
    d, w = text_path(txt, F[f], size, 0, 0, track)
    if anchor == "middle": x -= w / 2
    elif anchor == "end": x -= w
    d, w = text_path(txt, F[f], size, x, y, track)
    return d, w

def arc(txt, f, size, cx, cy, r, bas=False, track=0.12):
    """Texte posé sur un cercle (haut : lu dans le sens horaire ; bas : lu de gauche à droite)."""
    parts, ws = [], []
    for ch in txt:
        d, w = text_path(ch, F[f], size, 0, 0); parts.append(d); ws.append(w + track * size)
    total = sum(ws) - track * size; rr = r + (size * 0.7 if bas else 0)
    span = total / rr; ang = (span / 2) if bas else (-span / 2); out = []
    for d, w in zip(parts, ws):
        mid = ang + (-(w - track * size) / 2 / rr if bas else (w - track * size) / 2 / rr)
        deg = math.degrees(mid); gw = w - track * size
        if d:
            if bas: out.append(f'<path transform="translate({cx} {cy}) rotate({deg:.2f}) translate({-gw/2:.2f} {rr:.2f})" d="{d}"/>')
            else: out.append(f'<path transform="translate({cx} {cy}) rotate({deg:.2f}) translate({-gw/2:.2f} {-r:.2f})" d="{d}"/>')
        ang += (-w / rr) if bas else (w / rr)
    return "".join(out)

def svg(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'

# ---------------- Le Petit Bistrot ----------------
def bistrot():
    C = {"Brique": "#b4452c", "Crème": "#f6eedf", "Olive": "#56683a", "Encre": "#2b2119"}
    def badge(fond, trait, ink):
        cocotte = (f'<g fill="{ink}"><path d="M70 104h60c0 18-13 30-30 30s-30-12-30-30z"/><rect x="62" y="98" width="76" height="8" rx="4"/>'
                   f'<rect x="92" y="88" width="16" height="9" rx="3"/><rect x="58" y="108" width="10" height="6" rx="3"/><rect x="132" y="108" width="10" height="6" rx="3"/></g>'
                   f'<g fill="none" stroke="{ink}" stroke-width="3.2" stroke-linecap="round"><path d="M86 80c0-7 5-7 5-14"/><path d="M100 78c0-7 5-7 5-14"/><path d="M114 80c0-7 5-7 5-14"/></g>')
        etoiles = f'<g fill="{ink}"><path d="M34 100l4-4 4 4-4 4z"/><path d="M158 100l4-4 4 4-4 4z"/></g>'
        return (f'<circle cx="100" cy="100" r="98" fill="{fond}"/><circle cx="100" cy="100" r="88" fill="none" stroke="{trait}" stroke-width="2"/>'
                f'<circle cx="100" cy="100" r="58" fill="none" stroke="{trait}" stroke-width="1.5"/>'
                f'<g fill="{ink}">{arc("LE PETIT BISTROT", "ws6", 15, 100, 100, 66)}{arc("CUISINE DU MARCHÉ", "ws6", 11.5, 100, 100, 66, bas=True, track=.2)}</g>{etoiles}{cocotte}')
    emb = svg(200, 200, badge(C["Brique"], C["Crème"], C["Crème"]))
    emb_neg = svg(200, 200, badge(C["Crème"], C["Brique"], C["Brique"]))
    d1, w1 = tp("Le Petit", "fri", 40, 222, 86); d2, w2 = tp("Bistrot", "fr7", 66, 220, 146); d3, w3 = tp("CUISINE DU MARCHÉ", "ws6", 15, 224, 178, .22)
    W = max(w1, w2, w3) + 236
    def h(ink, acc, b):
        return svg(W, 200, f'<g>{b}</g><path d="{d1}" fill="{acc}"/><path d="{d2}" fill="{ink}"/><path d="{d3}" fill="{acc}"/>')
    return C, dict(emb=emb, emb_neg=emb_neg, logo=h(C["Encre"], C["Brique"], badge(C["Brique"], C["Crème"], C["Crème"])),
                   neg=h(C["Crème"], "#e9b8a6", badge(C["Crème"], C["Brique"], C["Brique"]))), ("Fraunces", "Work Sans"), \
        "Bistrot de quartier : badge rond façon plaque émaillée, cocotte fumante, italique gourmand."

# ---------------- Atelier Ondine ----------------
def ondine():
    C = {"Noir": "#121015", "Or": "#c9a46a", "Or clair": "#e3c891", "Poudre": "#ead7cc"}
    vague = lambda x, y, w, c, sw=2.4: f'<path d="M{x} {y}' + "".join(f" q{w/8:.1f} -9 {w/4:.1f} 0 t{w/4:.1f} 0" for _ in range(4)) + f'" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
    def emb_(fond, c1, c2):
        dO, wO = tp("O", "coi", 150, 0, 0); dO, _ = tp("O", "coi", 150, 100 - wO / 2 + 4, 150)
        return (f'<circle cx="100" cy="100" r="98" fill="{fond}"/><circle cx="100" cy="100" r="90" fill="none" stroke="{c1}" stroke-width="1.2"/>'
                f'<path d="{dO}" fill="{c1}"/>{vague(40, 112, 120, c2, 3)}')
    emb = svg(200, 200, emb_(C["Noir"], C["Or"], C["Or clair"])); emb_neg = svg(200, 200, emb_(C["Poudre"], "#8a6a3a", "#6b4f2a"))
    da, wa = tp("ATELIER", "jo5", 18, 0, 0, .5); dn, wn = tp("Ondine", "coi", 112, 0, 0); dc, wc = tp("COIFFURE", "jo5", 16, 0, 0, .55)
    W = max(wa, wn, wc) + 40; cx = W / 2
    da, _ = tp("ATELIER", "jo5", 18, cx, 40, .5, "middle"); dn, _ = tp("Ondine", "coi", 112, cx, 140, 0, "middle"); dc, _ = tp("COIFFURE", "jo5", 16, cx, 214, .55, "middle")
    def h(ink, acc):
        return svg(W, 230, f'<path d="{da}" fill="{acc}"/><path d="{dn}" fill="{ink}"/>{vague(cx-70, 172, 140, acc)}<path d="{dc}" fill="{acc}"/>')
    return C, dict(emb=emb, emb_neg=emb_neg, logo=h(C["Noir"], "#9a7740"), neg=h(C["Poudre"], C["Or"])), ("Cormorant Garamond", "Jost"), \
        "Salon élégant : italique fine, filet d'or, l'onde comme signature (Ondine)."

# ---------------- Maçonnerie Marin ----------------
def marin():
    C = {"Orange chantier": "#e8731c", "Anthracite": "#1f2a33", "Béton": "#e9ebed", "Gris": "#56636e"}
    def emb_(fond, brique, toit):
        b = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="2" fill="{brique}"/>' for x, y, w in
                    [(30, 150, 40), (74, 150, 52), (130, 150, 40), (30, 128, 26), (60, 128, 40), (104, 128, 36), (144, 128, 26), (30, 106, 40), (130, 106, 40), (30, 84, 26), (144, 84, 26)])
        m = f'<path d="M56 106 L100 70 L144 106" fill="none" stroke="{toit}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>'
        return f'<rect width="200" height="200" rx="26" fill="{fond}"/>{b}{m}<rect x="30" y="176" width="140" height="8" fill="{toit}"/>'
    emb = svg(200, 200, emb_(C["Anthracite"], C["Béton"], C["Orange chantier"])); emb_neg = svg(200, 200, emb_(C["Orange chantier"], C["Anthracite"], C["Béton"]))
    dm, wm = tp("MARIN", "bc8", 120, 230, 128); dl, wl = tp("MAÇONNERIE", "ba6", 22, 234, 166, .32)
    W = max(wm, wl) + 246
    haz = "".join(f'<path d="M{234+i*22} 200 l12 -14 h11 l-12 14z" fill="{C["Orange chantier"]}"/>' for i in range(int(wl // 22)))
    def h(ink, acc, e):
        return svg(W, 210, f'<g>{e}</g><path d="{dm}" fill="{ink}"/><path d="{dl}" fill="{acc}"/>{haz}')
    return C, dict(emb=emb, emb_neg=emb_neg, logo=h(C["Anthracite"], C["Orange chantier"], emb_(C["Anthracite"], C["Béton"], C["Orange chantier"])),
                   neg=h("#ffffff", C["Orange chantier"], emb_(C["Orange chantier"], C["Anthracite"], C["Béton"]))), ("Barlow Condensed", "Barlow"), \
        "Artisan solide : lettres condensées très grasses, mur de briques et toit dans le monogramme, bande de chantier."

# ---------------- Maison Braise ----------------
def braise():
    C = {"Nuit": "#120c0a", "Braise": "#ff8a3d", "Ambre": "#ffc27a", "Crème": "#f7ecdd"}
    flamme = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -60 C 26 -30 34 -10 30 10 C 26 34 8 44 0 44 C -8 44 -26 34 -30 10 C -34 -14 -14 -26 -6 -46 C -4 -30 6 -24 10 -22 C 8 -36 4 -48 0 -60z" fill="{C["Braise"]}"/>'
                              f'<path d="M0 -14 C 14 2 16 14 14 24 C 12 36 4 40 0 40 C -4 40 -12 36 -14 24 C -16 12 -6 4 0 -14z" fill="{C["Ambre"]}"/></g>')
    def emb_(fond, cer):
        return f'<circle cx="100" cy="100" r="98" fill="{fond}"/><circle cx="100" cy="100" r="86" fill="none" stroke="{cer}" stroke-width="1.5"/>{flamme(100, 104, 1.25)}'
    emb = svg(200, 200, emb_(C["Nuit"], C["Braise"])); emb_neg = svg(200, 200, emb_(C["Crème"], C["Braise"]))
    dm, wm = tp("MAISON", "ws6", 20, 160, 58, .55); db, wb = tp("Braise", "fri", 104, 154, 150)
    W = max(wm, wb) + 176
    def h(ink, acc):
        return svg(W, 190, f'{flamme(66, 112, 1.25)}<path d="{dm}" fill="{acc}"/><path d="{db}" fill="{ink}"/><rect x="160" y="168" width="{wb*0.42:.0f}" height="4" rx="2" fill="{acc}"/>')
    return C, dict(emb=emb, emb_neg=emb_neg, logo=h(C["Nuit"], "#c4561f"), neg=h(C["Crème"], C["Braise"])), ("Fraunces", "Work Sans"), \
        "Cuisine au feu de bois : flamme à deux tons, italique chaude, trait de braise."

SOMBRE = {"Le Petit Bistrot": "#2b2119", "Atelier Ondine": "#121015", "Maçonnerie Marin": "#1f2a33", "Maison Braise": "#120c0a"}
DEMOS = {"bistrot": ("Le Petit Bistrot", bistrot), "coiffeur": ("Atelier Ondine", ondine), "macon": ("Maçonnerie Marin", marin), "cinematique": ("Maison Braise", braise)}

def planche(nom, C, L, polices, idee):
    chips = "".join(f'<div class="ch"><i style="background:{v}"></i><b>{k}</b><code>{v.upper()}</code></div>' for k, v in C.items())
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Identité · {nom} (exemple)</title><style>
body{{margin:0;width:1080px;height:1350px;font:500 22px system-ui,sans-serif;background:#f4f1ec;color:#1b1b1b;display:grid;grid-template-rows:auto 1fr auto auto;overflow:hidden}}
.top{{padding:60px 70px 0;display:flex;justify-content:space-between;font-size:18px;letter-spacing:.2em;text-transform:uppercase;color:#777}}
.hero{{display:grid;place-items:center;padding:30px 70px}}.hero img{{max-width:860px;max-height:330px}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:28px;padding:0 70px}}
.card{{border-radius:22px;height:300px;display:grid;place-items:center;overflow:hidden}}.card img{{max-width:78%;max-height:70%}}
.dark{{background:{C[list(C)[0]] if nom!="Le Petit Bistrot" else C["Encre"]}}}.lite{{background:#fff}}
.em{{display:flex;gap:28px;align-items:center;justify-content:center}}.em img{{width:150px}}
.pal{{display:grid;grid-template-columns:repeat({len(C)},1fr);gap:18px;padding:36px 70px 0}}.ch i{{display:block;height:90px;border-radius:14px;border:1px solid rgba(0,0,0,.08)}}
.ch b{{display:block;margin-top:10px;font-size:18px}}.ch code{{font-size:16px;color:#555}}
.foot{{padding:26px 70px 50px;display:flex;justify-content:space-between;align-items:end;font-size:18px;color:#555}}.foot p{{margin:0;max-width:640px}}
</style></head><body><div class="top"><span>Identité de marque</span><span>Exemple · commerce imaginaire</span></div>
<div class="hero"><img src="logo.svg" alt=""></div>
<div class="row"><div class="card dark"><img src="logo-negatif.svg" alt=""></div><div class="card lite em"><img src="embleme.svg" alt=""><img src="embleme-negatif.svg" alt=""></div></div>
<div class="pal">{chips}</div>
<div class="foot"><p><b>{nom}</b> · {polices[0]} + {polices[1]}<br>{idee}</p><span>il4n Studio</span></div></body></html>'''

if __name__ == "__main__":
    for d, (nom, fn) in DEMOS.items():
        C, L, polices, idee = fn()
        out = os.path.join(ROOT, "demos", d, "marque"); os.makedirs(out, exist_ok=True)
        for n, k in (("logo", "logo"), ("logo-negatif", "neg"), ("embleme", "emb"), ("embleme-negatif", "emb_neg")):
            open(os.path.join(out, n + ".svg"), "w").write(L[k])
        open(os.path.join(out, "planche-identite.html"), "w").write(planche(nom, C, L, polices, idee))
        print("ok", d)
