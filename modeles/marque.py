"""Identité de marque générée pour chaque client : palette unique, logo vectorisé (5 versions), charte graphique.

Appelé par generer.py. Rien n'est inventé sur le client : seuls le nom, le métier, la ville et les coordonnées
de la fiche d'identité sont utilisés. Ce qui manque reste « à compléter ».
"""
import colorsys, html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
def e(x): return html.escape(str(x), quote=True)

# ---------- couleurs ----------
def _rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
def _hex(r, g, b): return "#%02x%02x%02x" % tuple(max(0, min(255, round(v * 255))) for v in (r, g, b))
def _lum(h):
    def c(v): return v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = _rgb(h); return .2126 * c(r) + .7152 * c(g) + .0722 * c(b)
def contrast(a, b):
    la, lb = _lum(a), _lum(b); return (max(la, lb) + .05) / (min(la, lb) + .05)
def shift(h, dh=0.0, dl=0.0):
    hh, ll, ss = colorsys.rgb_to_hls(*_rgb(h))
    return _hex(*colorsys.hls_to_rgb((hh + dh / 360) % 1, max(0, min(1, ll + dl)), ss))
def _until(c, other, step, ratio=4.5):
    for _ in range(40):
        if contrast(c, other) >= ratio: return c
        c = shift(c, 0, step)
    return c
def cmyk(h):
    r, g, b = _rgb(h); k = 1 - max(r, g, b)
    if k >= 1: return (0, 0, 0, 100)
    return tuple(round(100 * x) for x in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))

DECALAGES = [0, -10, 10, -20, 20]   # degrés de teinte autour de la couleur du métier

def palette(ident, t, graine):
    """Renvoie un thème modifié avec une palette propre au client (si la fiche n'a pas de couleurs à lui)."""
    c = ident.get("couleurs") or {}
    if c:
        n = dict(t)
        for k, src in (("accent", "accent"), ("main", "principale"), ("bg", "fond"), ("ink", "texte")):
            if c.get(src): n[k] = c[src]
        if c.get("principale") and not c.get("accent"): n["accent"] = c["principale"]
        for cand in (t["oncta"], "#111111", "#ffffff"):
            if contrast(cand, n["accent"]) >= 4.5: n["oncta"] = cand; break
        hh, _, ss = colorsys.rgb_to_hls(*_rgb(c.get("principale") or n["accent"]))
        for k, l in (("dark_bg", .15), ("dark_card", .2), ("dark_line", .27)):
            n[k] = _hex(*colorsys.hls_to_rgb(hh, l, min(ss, .45)))
        n["acct"] = c.get("accent_texte") or _until(n["accent"], n["bg"], -0.03)
        n["dacc"] = _until(n["dacc"], n["dark_bg"], 0.03)
        if not t.get("dacc_fixed"): n["dacc"] = _until(n["accent"], n["dark_bg"], 0.03)
        n["doncta"] = n["dark_bg"] if contrast(n["dark_bg"], n["dacc"]) >= 4.5 else ("#111111" if contrast("#111111", n["dacc"]) >= 4.5 else "#ffffff")
        ident["_palette_source"] = "couleurs du client (fiche d'identité)"
        return n
    dh = DECALAGES[(graine >> 8) % len(DECALAGES)]
    n = dict(t)
    for k in ("bg", "card", "line", "ink", "main", "accent", "dark_bg", "dark_card", "dark_line", "dacc", "illus_c2"):
        if n.get(k) and n[k] not in ("#ffffff", "#111111"): n[k] = shift(n[k], dh)
    n["acct"] = _until(shift(t["acct"], dh), n["bg"], -0.03)
    for cand in (t["oncta"], "#111111", "#ffffff"):
        if contrast(cand, n["accent"]) >= 4.5: n["oncta"] = cand; break
    else:
        n["accent"] = _until(n["accent"], "#ffffff", -0.03); n["oncta"] = "#ffffff"
    n["dacc"] = _until(n["dacc"], n["dark_bg"], 0.03)
    n["doncta"] = n["dark_bg"] if contrast(n["dark_bg"], n["dacc"]) >= 4.5 else ("#111111" if contrast("#111111", n["dacc"]) >= 4.5 else "#ffffff")
    ident["_palette_source"] = f"palette du métier, teinte décalée de {dh:+d}° pour ce client"
    return n

# ---------- texte → tracés vectoriels (le logo s'ouvre partout, sans la police) ----------
_FONTS = {}
def _font(fn):
    if fn not in _FONTS:
        from fontTools.ttLib import TTFont
        _FONTS[fn] = TTFont(os.path.join(HERE, "assets", "fonts", fn + ".woff2"))
    return _FONTS[fn]

def text_path(text, fn, size, x=0.0, y=0.0, track=0.0):
    """Renvoie (d, largeur) : le texte converti en tracé SVG, ligne de base en y."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = _font(fn); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = size / upm; cx = x; parts = []
    for ch in text:
        g = cmap.get(ord(ch)) or cmap.get(ord("?"))
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        parts.append(pen.getCommands())
        cx += gs[g].width * s + track * size
    return " ".join(p for p in parts if p), cx - x - (track * size if text else 0)

def _faces(t):
    head = [x for x in t["fonts"] if x[0] == t["head"] and not x[3:]][-1][2]
    body = [x for x in t["fonts"] if x[0] == t["body"] and not x[3:]]
    body = (body[1] if len(body) > 1 else body[0])[2]
    return head, body

def initiales(nom):
    w = [x for x in re.split(r"[\s'’\-&<>]+", nom or "") if x and x[0].isalnum()]
    return ("".join(x[0] for x in w[:2]).upper() or "?")

def monogramme(ident, t, fill=None, ink=None, size=200):
    """Monogramme vectorisé (forme du métier + initiales)."""
    head, _ = _faces(t)
    acc = fill or t["accent"]; on = ink or t["oncta"]; ini = initiales(ident.get("nom"))
    fs = 92 if len(ini) > 1 else 110
    d, w = text_path(ini, head, fs)
    cap = fs * 0.70
    tx, ty = (200 - w) / 2, 100 + cap / 2
    d, _ = text_path(ini, head, fs, tx, ty)
    forme = t["logo"]
    if forme == "square":
        shape = f'<rect x="8" y="8" width="184" height="184" rx="34" fill="{acc}"/>'; col = on
    elif forme == "ring":
        shape = f'<circle cx="100" cy="100" r="90" fill="none" stroke="{acc}" stroke-width="6"/><circle cx="100" cy="100" r="78" fill="none" stroke="{acc}" stroke-width="1.5"/>'; col = acc
    else:
        shape = f'<circle cx="100" cy="100" r="92" fill="{acc}"/>'; col = on
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="{size}" height="{size}">{shape}<path d="{d}" fill="{col}"/></svg>'

def _inner(svg):
    return re.sub(r"^<svg[^>]*>|</svg>$", "", svg)

def logo_horizontal(ident, t, fond="clair", mono=None):
    head, body = _faces(t)
    nom = (ident.get("nom") or "Nom à compléter").strip(); nom = nom.upper() if t["upper"] else nom
    sous = (ident.get("activite") or "").upper()
    ink = mono or ("#ffffff" if fond == "sombre" else t["ink"])
    acc = mono or (t["dacc"] if fond == "sombre" else t["accent"])
    if mono: on = "#000000" if mono == "#ffffff" else "#ffffff"
    else: on = t["doncta"] if fond == "sombre" else t["oncta"]
    if t["logo"] == "ring": on = acc
    m = _inner(monogramme(ident, t, fill=acc, ink=on))
    d1, w1 = text_path(nom, head, 78, 236, 112)
    d2, w2 = text_path(sous, body, 26, 238, 160, track=0.18) if sous else ("", 0)
    W = int(max(w1 + 236, w2 + 238) + 16)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 200" width="{W}" height="200"><g>{m}</g><path d="{d1}" fill="{ink}"/>{f"<path d=\"{d2}\" fill=\"{acc}\"/>" if d2 else ""}</svg>'

def logo_empile(ident, t):
    head, body = _faces(t)
    nom = (ident.get("nom") or "Nom à compléter").strip(); nom = nom.upper() if t["upper"] else nom
    sous = (ident.get("activite") or "").upper()
    _, w1 = text_path(nom, head, 70); _, w2 = text_path(sous, body, 24, track=0.18) if sous else ("", 0)
    W = int(max(w1, w2, 200) + 40)
    d1, _ = text_path(nom, head, 70, (W - w1) / 2, 300)
    d2, _ = text_path(sous, body, 24, (W - w2) / 2, 346, track=0.18) if sous else ("", 0)
    m = _inner(monogramme(ident, t))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 370" width="{W}" height="370"><g transform="translate({(W-200)/2} 0)">{m}</g><path d="{d1}" fill="{t["ink"]}"/>{f"<path d=\"{d2}\" fill=\"{t["acct"]}\"/>" if d2 else ""}</svg>'

# ---------- charte graphique ----------
def charte(ident, t, icons_svg, out_dir):
    head, body = _faces(t)
    nom = ident.get("nom") or "Nom à compléter"
    tbd = lambda x: f'<span class="tbd">{e(x)} à compléter</span>'
    tel = e(ident["telephone"]) if ident.get("telephone") else tbd("téléphone")
    mail = e(ident["email"]) if ident.get("email") else tbd("e-mail")
    adr = e(ident["adresse"]) if ident.get("adresse") else tbd("adresse")
    act = e(ident.get("activite") or ""); ville = e(ident.get("ville") or "")
    accroche = e(ident.get("accroche") or ident.get("distinction") or "")
    files = {
        "logo-principal.svg": logo_horizontal(ident, t),
        "logo-negatif.svg": logo_horizontal(ident, t, "sombre"),
        "logo-noir.svg": logo_horizontal(ident, t, mono="#111111"),
        "logo-empile.svg": logo_empile(ident, t),
        "monogramme.svg": monogramme(ident, t, size=512),
        "monogramme-negatif.svg": monogramme(ident, t, fill=t["dacc"], ink=t["doncta"], size=512),
    }
    client = ident.get("_logo_file")   # logo fourni par le client : on le garde tel quel
    if client:
        import shutil
        lf = "logo-client" + os.path.splitext(client)[1]; shutil.copy(client, os.path.join(out_dir, lf)); files = {}
    for n, svg in files.items():
        open(os.path.join(out_dir, n), "w", encoding="utf-8").write(svg)
    cols = [("Principale", t["accent"], "Boutons, liens, éléments forts. Jamais en grand fond derrière du texte long."),
            ("Accent texte", t["acct"], "Mots mis en valeur, petits titres sur fond clair."),
            ("Encre", t["ink"], "Texte courant, logo sur fond clair."),
            ("Fond", t["bg"], "Fond des pages, papier."),
            ("Nuit", t["dark_bg"], "Sections sombres, logo négatif, enseigne."),
            ("Accent nuit", t["dacc"], "Mise en valeur sur fond sombre.")]
    sw = "".join(f'''<div class="sw"><div class="chip" style="background:{c}"></div><b>{n}</b><code>{c.upper()}</code>
<small>RVB {", ".join(str(round(v*255)) for v in _rgb(c))} · CMJN {" ".join(map(str, cmyk(c)))} (approx., à valider sur épreuve)</small>
<small>Contraste : {contrast(c, "#ffffff"):.1f} sur blanc · {contrast(c, t["dark_bg"]):.1f} sur nuit</small><p>{u}</p></div>''' for n, c, u in cols)
    ff = "".join(f'@font-face{{font-family:{fam};font-weight:{w};font-style:{st[0] if st else "normal"};src:url(fonts/{fn}.woff2)}}' for fam, w, fn, *st in t["fonts"])
    ic = "".join(f'<div class="ico" style="color:{t["acct"]}">{s}</div>' for s in icons_svg)
    up = "text-transform:uppercase;" if t["upper"] else ""
    page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Charte graphique · {e(nom)}</title><style>{ff}
:root{{--a:{t["accent"]};--at:{t["acct"]};--ink:{t["ink"]};--bg:{t["bg"]};--n:{t["dark_bg"]};--na:{t["dacc"]};--on:{t["oncta"]}}}
*{{box-sizing:border-box}}body{{margin:0;background:#f2f2f0;color:#1b1b1b;font:400 15px/1.55 {t["body"]},system-ui,sans-serif}}
.pg{{width:210mm;height:297mm;margin:20px auto;background:#fff;padding:18mm 16mm;box-shadow:0 2px 20px rgba(0,0,0,.08);overflow:hidden;position:relative}}
h1,h2,h3{{font-family:{t["head"]},Georgia,serif;margin:0 0 .4em;{up}}}h1{{font-size:44px;line-height:1.05}}h2{{font-size:28px;border-bottom:2px solid var(--a);padding-bottom:6px;margin-top:8px}}
.num{{font:600 12px {t["body"]};letter-spacing:.2em;text-transform:uppercase;color:var(--at)}}
.cover{{background:var(--n);color:#fff;display:flex;flex-direction:column;justify-content:space-between}}.cover h1{{color:#fff}}.cover .na{{color:var(--na)}}
.cover img{{width:70%;margin:40mm 0 0}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:10mm;margin:8mm 0}}.box{{border:1px solid #e3e3e3;border-radius:8px;padding:8mm;display:grid;place-items:center;min-height:52mm}}
.box.n{{background:var(--n);border:0}}.box img{{max-width:100%;max-height:40mm}}.box small{{margin-top:4mm;color:#666}}.box.n small{{color:#ccc}}
.zone{{position:relative;display:inline-block;padding:14px;outline:1px dashed var(--a)}}.zone img{{height:26mm;display:block}}
.sws{{display:grid;grid-template-columns:repeat(3,1fr);gap:6mm}}.chip{{height:16mm;border-radius:6px;border:1px solid rgba(0,0,0,.08);margin-bottom:3mm}}
.sw code{{display:block;font-size:14px}}.sw small{{display:block;color:#555;font-size:11px;line-height:1.4}}.sw p{{font-size:12px;margin:2mm 0 0}}
.spec{{border-top:1px solid #e3e3e3;padding:5mm 0}}.spec .h{{font-family:{t["head"]};font-size:38px;line-height:1.05;{up}}}
.icos{{display:flex;gap:8mm;flex-wrap:wrap}}.ico svg{{width:16mm;height:16mm}}
.cdv{{width:85mm;height:55mm;border-radius:3mm;box-shadow:0 6px 18px rgba(0,0,0,.18);padding:6mm;position:relative;overflow:hidden}}
.cdv.r{{background:var(--n);color:#fff;display:grid;place-items:center}}.cdv.r img{{width:62mm}}
.cdv.v{{background:#fff;font-size:10.5px;line-height:1.5}}.cdv.v b{{font:700 15px {t["head"]};display:block;{up}}}.cdv.v .bar{{position:absolute;left:0;top:0;bottom:0;width:3mm;background:var(--a)}}
.post{{width:70mm;height:70mm;background:var(--n);color:#fff;padding:7mm;display:flex;flex-direction:column;justify-content:space-between;border-radius:3mm}}
.post .t{{font:600 20px/1.1 {t["head"]};{up}}}.post .t em{{color:var(--na);font-style:normal}}
.av{{width:34mm;height:34mm;border-radius:50%;overflow:hidden;display:grid;place-items:center;background:var(--bg)}}.av img{{width:100%}}
ul.no li::marker{{content:"✕  ";color:#c0392b}}ul.yes li::marker{{content:"✓  ";color:#2e7d32}}
.tbd{{background:#fff3a8;color:#5a4a00;border-radius:4px;padding:0 5px;font-size:.9em}}
@page{{size:A4;margin:0}}@media print{{body{{background:#fff}}.pg{{margin:0;box-shadow:none;page-break-after:always}}}}
</style></head><body>
<section class="pg cover"><div><div class="num" style="color:var(--na)">Charte graphique · version 1</div><img src="logo-negatif.svg" alt="Logo {e(nom)}"></div>
<div><h1>{e(nom)}</h1><p class="na">{act}{" · " + ville if ville else ""}</p><p style="opacity:.7;font-size:12px">Identité créée par IL4N STUDIO. Logo, couleurs et règles d'usage. Les informations du client restent à valider avec lui.</p></div></section>

<section class="pg"><div class="num">01</div><h2>Le logo</h2>
<p>Le logo associe un monogramme (les initiales dans la forme du métier) et le nom. Les fichiers sont vectorisés : ils s'ouvrent et s'impriment sans installer de police.</p>
<div class="row"><div class="box"><img src="logo-principal.svg" alt="Logo principal"><small>Principal · fond clair</small></div><div class="box n"><img src="logo-negatif.svg" alt="Logo négatif"><small>Négatif · fond sombre</small></div></div>
<div class="row"><div class="box"><img src="logo-empile.svg" alt="Logo empilé"><small>Empilé · formats carrés, enseigne</small></div><div class="box"><img src="monogramme.svg" alt="Monogramme" style="max-height:32mm"><small>Monogramme · avatar, tampon, favicon</small></div></div>
<div class="row"><div class="box"><img src="logo-noir.svg" alt="Logo une couleur"><small>Une couleur · tampon, gravure, fax</small></div>
<div class="box"><div class="zone"><img src="logo-principal.svg" alt=""></div><small>Zone de protection = hauteur d'une initiale. Taille mini : 30 mm (impression), 120 px (écran).</small></div></div></section>

<section class="pg"><div class="num">02</div><h2>Les couleurs</h2><p>{e(ident.get("_palette_source", ""))}. Contraste lisible (≥ 4,5) vérifié pour le texte et les boutons du site.</p>
<div class="sws">{sw}</div>
<div class="num" style="margin-top:6mm">03</div><h2>La typographie</h2>
<div class="spec"><small>Titres · {e(t["head"])}</small><div class="h">{e(nom)}</div></div>
<div class="spec"><small>Texte · {e(t["body"])}</small><p style="font-size:18px">{e(ident.get("distinction") or "Texte courant du site, des devis et des cartes.")}</p></div>
<p style="font-size:12px;color:#555">Polices libres (licence SIL OFL), utilisables sur le site, en impression et sur les réseaux.</p></section>

<section class="pg"><div class="num">04</div><h2>Les éléments</h2><div class="icos">{ic}</div>
<div class="num" style="margin-top:10mm">05</div><h2>Exemples d'utilisation</h2>
<div class="row" style="align-items:center"><div class="cdv r"><img src="logo-negatif.svg" alt=""></div>
<div class="cdv v"><div class="bar"></div><b>{e(nom)}</b>{act}<br><br>{tel}<br>{mail}<br>{adr}</div></div>
<div class="row" style="align-items:center"><div class="post"><img src="monogramme-negatif.svg" alt="" style="width:14mm">
<div class="t">{accroche or tbd("accroche")}</div><small style="opacity:.75">{act}{" · " + ville if ville else ""}</small></div>
<div style="display:flex;gap:8mm;align-items:center"><div class="av"><img src="monogramme.svg" alt=""></div><small>Photo de profil réseaux et Google (monogramme).</small></div></div>
<p style="font-size:11px;color:#666">Maquettes d'aperçu. Les fichiers d'impression (carte de visite, flyer) se font à part : fond perdu 3 mm, PDF contrôlé.</p></section>

<section class="pg"><div class="num">06</div><h2>À faire / à éviter</h2>
<ul class="yes"><li>Utiliser les fichiers fournis, sans les redessiner.</li><li>Garder la zone de protection autour du logo.</li><li>Logo négatif sur fond sombre ou photo foncée.</li><li>Les couleurs de la palette, avec leurs codes exacts.</li></ul>
<ul class="no"><li>Déformer, étirer ou incliner le logo.</li><li>Changer les couleurs ou ajouter des effets (ombre, contour).</li><li>Poser le logo couleur sur une photo chargée.</li><li>Écrire le nom dans une autre police que celle des titres.</li></ul>
<h3 style="margin-top:12mm">Fichiers livrés</h3><p>logo-principal.svg · logo-negatif.svg · logo-noir.svg · logo-empile.svg · monogramme.svg · monogramme-negatif.svg · versions PNG · charte.pdf</p></section>
</body></html>'''
    if client:
        for n in ("logo-principal.svg", "logo-negatif.svg", "logo-noir.svg", "logo-empile.svg", "monogramme-negatif.svg", "monogramme.svg"):
            page = page.replace(f'src="{n}"', f'src="{lf}"')
        page = page.replace("Le logo associe un monogramme (les initiales dans la forme du métier) et le nom. Les fichiers sont vectorisés : ils s'ouvrent et s'impriment sans installer de police.",
                            "Logo fourni par le client : il est utilisé tel quel, sans modification. Sur fond sombre, il est posé sur un cartouche clair.")
        page = page.replace("</style>", ".box.n img,.cover img,.cdv.r img,.post img,.av img{background:#fff;border-radius:10px;padding:6px}</style>", 1)
        page = page.replace("logo-principal.svg · logo-negatif.svg · logo-noir.svg · logo-empile.svg · monogramme.svg · monogramme-negatif.svg · versions PNG · charte.pdf", f"{lf} (logo du client) · charte.pdf")
    open(os.path.join(out_dir, "charte.html"), "w", encoding="utf-8").write(page)
    return list(files) + ["charte.html"]
