#!/usr/bin/env python3
"""IL4N STUDIO : génère un site client complet à partir d'un fichier identité.
Usage : python3 modeles/generer.py identite.json sortie/ [--livraison]
- Tout champ manquant devient un repère visible « à compléter » (jamais une valeur inventée).
- --livraison : refuse de produire si des « à compléter » restent (porte de qualité).
Le dossier produit est autonome : à déposer ENTIER sur Netlify (le glisser-déposer remplace tout le site)."""
import json, sys, os, shutil, html, re
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TBD_LIST = []
WARNED = set()

def e(x): return html.escape(str(x), quote=True)
def tbd(label):
    TBD_LIST.append(label)
    return f'<span class="tbd" title="À compléter par Ilan avec le client">à compléter : {e(label)}</span>'
def val(d, k, label=None):
    v = d.get(k)
    return e(v) if v not in (None, "", []) else tbd(label or k)
def digits(p): return re.sub(r"[^\d+]", "", p or "")

THEMES = {
 "artisan": dict(bg="#f6f3ee", ink="#1c1f23", main="#1f3a4d", accent="#b04512", head="sans",
    cta="Demander mon devis", cta_link="#contact", besoin="Votre projet (travaux, adresse, délai souhaité)", photos=True,
    etapes=[("Vous nous contactez","Par téléphone ou avec le formulaire, en décrivant votre projet. Des photos aident."),("Nous établissons un devis","Nous regardons votre demande et vous envoyons un devis écrit."),("Les travaux","Une fois le devis accepté, nous convenons ensemble d'une date et du déroulé.")],
    faq=["Quelle est votre zone d'intervention ?","Le devis est-il gratuit ?","Quel est le délai pour obtenir un devis ?","Êtes-vous assuré pour vos travaux ?","Comment se passe le paiement ?"],
    services_titre="Nos prestations", realisations_titre="Nos réalisations"),
 "commerce": dict(bg="#fbf7f0", ink="#2a2420", main="#2f5d46", accent="#8a5418", head="serif",
    cta="Nous appeler", cta_link="#contact", besoin="Votre message (produit recherché, question…)", photos=False,
    etapes=[("Vous nous contactez","Par téléphone, par message ou en passant à la boutique."),("Nous vous conseillons","Nous répondons à vos questions et vous orientons vers le bon produit."),("Vous récupérez votre achat","En boutique, aux horaires d'ouverture. Autres modalités : à confirmer avec le commerçant.")],
    faq=["Où se trouve la boutique et comment s'y rendre ?","Quels sont vos horaires ?","Comment passer commande ou réserver un produit ?","Quels moyens de paiement acceptez-vous ?","Faites-vous des retours ou des échanges ?"],
    services_titre="Nos produits", realisations_titre="En boutique"),
 "barbier": dict(bg="#121212", ink="#f3efe6", main="#c9a24a", accent="#c9a24a", head="sans",
    cta="Prendre rendez-vous", cta_link="#contact", besoin="Votre demande (prestation, jour et heure souhaités)", photos=False,
    etapes=[("Vous réservez","Par téléphone, par le lien de réservation ou avec le formulaire."),("Vous venez au salon","À l'heure du rendez-vous, nous prenons le temps de comprendre ce que vous voulez."),("Vous repartez net","Coupe, barbe ou soin : résultat validé avec vous avant de partir.")],
    faq=["Faut-il prendre rendez-vous ?","Quels sont vos tarifs ?","Combien de temps dure une prestation ?","Comment annuler ou déplacer un rendez-vous ?","Prenez-vous les cartes bancaires ?"],
    services_titre="Prestations et tarifs", realisations_titre="Le salon"),
}
TYPES = {"artisan": "artisan", "commerce": "commerce", "vendeur": "commerce", "barbier": "barbier"}

CSS = """
@font-face{font-family:Inter;src:url(assets/fonts/Inter-Regular.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Inter;src:url(assets/fonts/Inter-SemiBold.woff2) format("woff2");font-weight:600;font-display:swap}
@font-face{font-family:Inter;src:url(assets/fonts/Inter-ExtraBold.woff2) format("woff2");font-weight:800;font-display:swap}
@font-face{font-family:Playfair;src:url(assets/fonts/Playfair-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Playfair;src:url(assets/fonts/Playfair-600.woff2) format("woff2");font-weight:600;font-display:swap}
:root{--bg:%(bg)s;--ink:%(ink)s;--main:%(main)s;--accent:%(accent)s;--card:%(card)s;--line:%(line)s;--oncta:%(oncta)s;--head:%(headfont)s}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 Inter,system-ui,sans-serif}
img{max-width:100%%;height:auto;display:block}a{color:inherit}
h1,h2,h3{font-family:var(--head);line-height:1.15;margin:0 0 .5em}
h1{font-size:clamp(2rem,6vw,3.4rem);font-weight:800}h2{font-size:clamp(1.5rem,4vw,2.2rem);font-weight:800}h3{font-size:1.15rem;font-weight:600}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}section{padding:56px 0}
header.top{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:60px}
.logo{font-family:var(--head);font-weight:800;font-size:1.15rem;text-decoration:none}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border-radius:10px;background:var(--accent);color:var(--oncta);font-weight:800;text-decoration:none;border:0;cursor:pointer;font-size:1rem}
.btn.sec{background:transparent;color:var(--ink);border:2px solid var(--ink)}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.hero{padding:64px 0 48px}.hero p.lead{font-size:1.2rem;max-width:620px}.cta-row{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.reass{display:flex;gap:10px 22px;flex-wrap:wrap;margin-top:22px;font-size:.95rem;opacity:.9}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}
.prix{font-weight:800;color:var(--accent)}.steps{counter-reset:s}.steps .card::before{counter-increment:s;content:counter(s);display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%%;background:var(--accent);color:var(--oncta);font-weight:800;margin-bottom:10px}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:10px}summary{cursor:pointer;font-weight:600;min-height:44px;padding:10px 0}
form{display:grid;gap:14px;max-width:560px}label{font-weight:600;font-size:.95rem}
input,textarea{width:100%%;min-height:48px;padding:12px;border-radius:10px;border:1px solid var(--line);font:inherit;background:#fff;color:#111}
.tbd{background:#fff3a8;color:#5a4a00;border-radius:6px;padding:1px 8px;font-size:.85em;font-weight:600}
.honey{position:absolute;left:-9999px}
footer{border-top:1px solid var(--line);padding:28px 0 90px;font-size:.9rem}footer a{margin-right:16px}
.callbar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:none;padding:10px;background:var(--bg);border-top:1px solid var(--line)}
.callbar a{width:100%%}
@media(max-width:720px){.callbar{display:flex}header.top .btn{display:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
table{border-collapse:collapse}td{padding:4px 18px 4px 0;vertical-align:top}
"""

def _lum(h):
    h = h.lstrip("#"); r, g, b = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)
def contrast(a, b):
    x, y = _lum(a), _lum(b); return (max(x, y) + .05) / (min(x, y) + .05)

def build_css(t, ident):
    c = ident.get("couleurs", {})
    dark = t["bg"].startswith("#1")
    d = dict(bg=c.get("fond", t["bg"]), ink=c.get("texte", t["ink"]), main=c.get("principale", t["main"]),
             accent=c.get("accent", t["accent"]), card="#1d1d1d" if dark else "#ffffff", line="#2e2e2e" if dark else "#e3ddd2",
             oncta="#111111" if dark else "#ffffff",
             headfont="Playfair,Georgia,serif" if t["head"] == "serif" else "Inter,system-ui,sans-serif")
    for fg, bgc, nom in ((d["accent"], d["card"], "accent sur fond de carte"), (d["oncta"], d["accent"], "texte de bouton sur accent"), (d["ink"], d["bg"], "texte sur fond")):
        try:
            r = contrast(fg, bgc)
            if r < 4.5 and nom not in WARNED:
                WARNED.add(nom); print(f"ATTENTION contraste {nom} = {r:.2f} (< 4,5) : changer la couleur dans l'identité")
        except ValueError: print(f"ATTENTION couleur invalide ({nom}) : utiliser #rrggbb")
    return CSS % d

def services_html(ident, t):
    items = [x for x in (ident.get("services") or []) if x.get("nom")]
    if not items:
        return f'<div class="card">{tbd("services / produits avec vrais prix ou « sur devis »")}</div>'
    out = ""
    for s in items:
        prix = s.get("prix")
        out += f'<div class="card"><h3>{e(s.get("nom",""))}</h3><p>{e(s.get("desc",""))}</p><p class="prix">{e(prix) if prix else "Sur devis"}</p></div>'
    return out

def proof_html(ident, t):
    out = ""
    real = ident.get("realisations") or []
    if real:
        cards = "".join(f'<figure class="card" style="margin:0">{"<img src=\"" + e(r["photo"]) + "\" alt=\"" + e(r.get("alt", r.get("legende",""))) + "\" loading=\"lazy\" width=\"600\" height=\"400\">" if r.get("photo") else ""}<figcaption>{e(r.get("legende",""))}</figcaption></figure>' for r in real)
    else:
        cards = f'<div class="card">{tbd("6 à 10 photos réelles (accord du client avant publication)")}</div>'
    out += f'<h2>{e(t["realisations_titre"])}</h2><div class="grid">{cards}</div>'
    avis = ident.get("avis") or []
    out += '<h3 style="margin-top:28px">Avis clients</h3>'
    if avis:
        out += '<div class="grid">' + "".join(f'<blockquote class="card" style="margin:0">« {e(a["texte"])} »<br><small>{e(a.get("auteur",""))}</small></blockquote>' for a in avis) + '</div>'
    else:
        out += f'<p>{tbd("3 à 5 vrais avis reçus (avec accord), sans incitation")}</p>'
    pid = ident.get("place_id")
    if pid:
        out += f'<p><a class="btn sec" href="https://search.google.com/local/writereview?placeid={e(pid)}" rel="noopener">Laisser un avis Google</a></p>'
    else:
        out += f'<p>{tbd("Place ID Google (bouton « Laisser un avis »)")}</p>'
    if ident["_type"] == "artisan":
        g = ident.get("garanties") or []
        out += '<h3 style="margin-top:28px">Garanties et assurances</h3>' + ("<ul>" + "".join(f"<li>{e(x)}</li>" for x in g) + "</ul>" if g else f'<p>{tbd("assurance décennale / RC pro (document fourni par le client)")}</p>')
    return out

def hours_html(ident):
    h = {j: v for j, v in (ident.get("horaires") or {}).items() if v}
    if not h: return f'<p>{tbd("horaires")}</p>'
    return "<table>" + "".join(f"<tr><td><b>{e(j)}</b></td><td>{e(v)}</td></tr>" for j, v in h.items()) + "</table>"

def faq_html(ident, t):
    rep = ident.get("faq") or {}
    out = ""
    for q in t["faq"]:
        a = rep.get(q)
        out += f'<details><summary>{e(q)}</summary><p>{e(a) if a else tbd("réponse à « " + q + " »")}</p></details>'
    for q, a in rep.items():
        if q not in t["faq"]:
            out += f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>'
    return out

def page(ident, t, title, desc, body, extra_head="", canonical=""):
    url = ident.get("url_site", "")
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{f'<link rel="canonical" href="{e(url + canonical)}">' if url else ''}
<link rel="icon" href="favicon.svg" type="image/svg+xml"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<style>{build_css(t, ident)}</style>{extra_head}</head><body>{body}</body></html>'''

def header(ident, tel):
    return f'<header class="top"><div class="wrap"><a class="logo" href="index.html">{e(ident.get("nom","[Nom]"))}</a><a class="btn" href="tel:{tel}">Appeler</a></div></header>'

def footer(ident):
    return f'<footer><div class="wrap"><p><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a></p><p>© {date.today().year} {e(ident.get("nom_legal") or ident.get("nom",""))}</p></div></footer>'

def build_index(ident, t):
    nom = ident.get("nom"); tel = digits(ident.get("telephone"))
    activite = ident.get("activite"); ville = ident.get("ville")
    h1 = f'{e(activite)} à {e(ville)}' if activite and ville else tbd("activité + ville")
    tel_aff = e(ident["telephone"]) if ident.get("telephone") else tbd("téléphone")
    telhref = f"tel:{tel}" if tel else "#contact"
    reass = []
    if ident.get("annees"): reass.append(f'✔ {e(ident["annees"])}')
    if ident.get("zone"): reass.append("✔ Zone : " + e(", ".join(ident["zone"])))
    if ident.get("delai_reponse"): reass.append(f'✔ {e(ident["delai_reponse"])}')
    if ident.get("devis_gratuit") is True: reass.append("✔ Devis gratuit")
    reass_html = "".join(f"<span>{r}</span>" for r in reass) or f'<span>{tbd("une ligne de réassurance vraie (zone, ancienneté, garantie, délai)")}</span>'
    cta_label = ident.get("cta_libelle") or t["cta"]
    cta_link = ident.get("reservation_url") or t["cta_link"]
    sous = e(ident["distinction"]) if ident.get("distinction") else tbd("une phrase vraie qui distingue le client")
    adresse = e(ident["adresse"]) if ident.get("adresse") else tbd("adresse")
    itin = f'<a href="https://www.openstreetmap.org/search?query={e((ident.get("adresse") or "").replace(" ","+"))}" rel="noopener">Itinéraire / voir sur la carte</a>' if ident.get("adresse") else ""
    mail = f'<a href="mailto:{e(ident["email"])}">{e(ident["email"])}</a>' if ident.get("email") else tbd("e-mail")
    photos_field = '<div><label for="photos">Photos (facultatif)</label><input id="photos" name="photos" type="file" accept="image/*" multiple></div>' if t["photos"] else ""
    reseaux = "".join(f'<a href="{e(u)}" rel="noopener">{e(k.capitalize())}</a> ' for k, u in (ident.get("reseaux") or {}).items())
    etapes = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["etapes"])
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": nom or "", "telephone": ident.get("telephone", ""),
          "areaServed": ident.get("zone", []), "url": ident.get("url_site", "")}
    if ident.get("adresse"): ld["address"] = {"@type": "PostalAddress", "streetAddress": ident["adresse"], "addressLocality": ville or ""}
    if ident.get("reseaux"): ld["sameAs"] = list(ident["reseaux"].values())
    ld = {k: v for k, v in ld.items() if v not in ("", [], None)}
    title = f"{activite} à {ville} | {nom}" if (activite and ville and nom) else "TITRE à compléter"
    desc = f"{activite} à {ville} : {ident.get('distinction','')}".strip()[:155] if (activite and ville) else "Description à compléter"
    body = f'''{header(ident, tel)}
<main>
<section class="hero"><div class="wrap"><h1>{h1}</h1><p class="lead">{sous}</p>
<div class="cta-row"><a class="btn" href="{e(cta_link)}">{e(cta_label)}</a><a class="btn sec" href="{telhref}">{tel_aff}</a></div>
<div class="reass">{reass_html}</div></div></section>
<section id="services"><div class="wrap"><h2>{e(t["services_titre"])}</h2><div class="grid">{services_html(ident, t)}</div></div></section>
<section id="preuve"><div class="wrap">{proof_html(ident, t)}</div></section>
<section id="etapes"><div class="wrap"><h2>Comment ça se passe</h2><div class="grid steps">{etapes}</div></div></section>
<section id="contact"><div class="wrap"><h2>Nous contacter</h2><div class="grid"><div>
<p><b>Adresse</b><br>{adresse}<br>{itin}</p><p><b>Téléphone</b><br><a href="{telhref}">{tel_aff}</a></p><p><b>E-mail</b><br>{mail}</p><p>{reseaux}</p><h3>Horaires</h3>{hours_html(ident)}</div>
<div><h3>Écrivez-nous</h3>
<form name="demande" method="POST" action="merci.html" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data"><input type="hidden" name="form-name" value="demande">
<p class="honey"><label>Ne pas remplir <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div><label for="nom">Votre nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div><label for="tel">Votre téléphone</label><input id="tel" name="telephone" type="tel" autocomplete="tel" required></div>
<div><label for="besoin">{e(t["besoin"])}</label><textarea id="besoin" name="message" rows="4" required></textarea></div>{photos_field}
<button class="btn" type="submit">{e(cta_label)}</button>
<small>Vos données servent uniquement à répondre à votre demande. <a href="confidentialite.html">En savoir plus</a></small></form></div></div></div></section>
<section id="faq"><div class="wrap"><h2>Questions fréquentes</h2>{faq_html(ident, t)}</div></section>
</main>{footer(ident)}
<div class="callbar"><a class="btn" href="{telhref}">Appeler {tel_aff}</a></div>'''
    return page(ident, t, title, desc, body, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>')

def build_legal(ident, t):
    nl = val(ident, "nom_legal", "nom légal"); siret = val(ident, "siret", "SIRET"); st = val(ident, "statut", "statut juridique")
    adr = val(ident, "adresse", "adresse"); mail = val(ident, "email", "e-mail"); tel = val(ident, "telephone", "téléphone")
    heb = e(ident.get("hebergeur") or "Netlify, Inc.")
    mediateur = ""
    if ident["_type"] in ("commerce", "barbier", "artisan"):
        mediateur = f'<h2>Médiateur de la consommation</h2><p>{val(ident, "mediateur", "médiateur de la consommation (à vérifier : obligatoire pour les ventes aux particuliers)")}</p>'
    body = f'''{header(ident, digits(ident.get("telephone")))}<main><section><div class="wrap"><h1>Mentions légales</h1>
<h2>Éditeur</h2><p>{nl}<br>{st}<br>SIRET : {siret}<br>{adr}<br>{tel} · {mail}</p>
<h2>Directeur de la publication</h2><p>{val(ident, "directeur_publication", "directeur de la publication")}</p>
<h2>Hébergeur</h2><p>{heb}</p>
<h2>Conception</h2><p>Site conçu par IL4N STUDIO, Sarrians.</p>{mediateur}</div></section></main>{footer(ident)}'''
    return page(ident, t, "Mentions légales", "Mentions légales", body, canonical="mentions-legales.html")

def build_privacy(ident, t):
    body = f'''{header(ident, digits(ident.get("telephone")))}<main><section><div class="wrap"><h1>Politique de confidentialité</h1>
<p>Les informations saisies dans le formulaire (nom, téléphone, message, photos éventuelles) servent uniquement à répondre à votre demande. Elles ne sont ni vendues ni cédées.</p>
<p>Durée de conservation : {val(ident, "duree_conservation", "durée de conservation des demandes")}.</p>
<p>Vous pouvez demander l'accès, la rectification ou la suppression de vos données en écrivant à {val(ident, "email", "e-mail")}.</p>
<p>Ce site n'utilise pas de cookie de suivi.</p></div></section></main>{footer(ident)}'''
    return page(ident, t, "Confidentialité", "Politique de confidentialité", body, canonical="confidentialite.html")

def build_merci(ident, t):
    body = f'''{header(ident, digits(ident.get("telephone")))}<main><section><div class="wrap"><h1>Merci, votre demande est bien partie.</h1><p>{e(ident.get("delai_reponse") or "Nous vous répondons dès que possible.")}</p><p><a class="btn" href="index.html">Retour au site</a></p></div></section></main>{footer(ident)}'''
    return page(ident, t, "Demande envoyée", "Demande envoyée", body)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    livraison = "--livraison" in sys.argv
    if len(args) != 2: sys.exit(__doc__)
    ident = json.load(open(args[0], encoding="utf-8"))
    typ = TYPES.get(str(ident.get("type", "")).lower())
    if not typ: sys.exit("type doit être : artisan, commerce (vendeur) ou barbier")
    ident["_type"] = typ; t = THEMES[typ]
    out = args[1]; os.makedirs(out, exist_ok=True)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(out, "assets"), dirs_exist_ok=True)
    files = {"index.html": build_index(ident, t), "mentions-legales.html": build_legal(ident, t),
             "confidentialite.html": build_privacy(ident, t), "merci.html": build_merci(ident, t)}
    for n, c in files.items(): open(os.path.join(out, n), "w", encoding="utf-8").write(c)
    ini = e((ident.get("nom") or "?")[0].upper())
    open(os.path.join(out, "favicon.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="{ident.get("couleurs",{}).get("principale", t["main"])}"/><text x="32" y="45" font-size="38" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">{ini}</text></svg>')
    url = ident.get("url_site", "")
    open(os.path.join(out, "robots.txt"), "w").write("User-agent: *\nAllow: /\n" + (f"Sitemap: {url}/sitemap.xml\n" if url else ""))
    if url:
        open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{url}/{p}</loc></url>" for p in ["", "mentions-legales.html", "confidentialite.html"]) + "</urlset>")
    else: TBD_LIST.append("url_site (sitemap.xml + canonical)")
    uniq = list(dict.fromkeys(TBD_LIST))
    open(os.path.join(out, "A_COMPLETER.md"), "w", encoding="utf-8").write("# À compléter avant livraison\n(Ce fichier ne doit PAS être déployé : le supprimer du dossier avant le glisser-déposer.)\n\n" + "".join(f"- [ ] {x}\n" for x in uniq) + "\n- [ ] og-image 1200×630 (image de partage)\n- [ ] Tests : formulaire reçu en vrai, téléphone, Lighthouse mobile ≥ 90, captures 390 px et 1280 px, grille de docs/CONVERSION-SITES.md §8\n")
    print(f"Site généré dans {out} : {len(uniq)} point(s) à compléter (voir A_COMPLETER.md).")
    if livraison and uniq:
        sys.exit("--livraison refusé : des « à compléter » restent. Corrige l'identité puis régénère.")

if __name__ == "__main__": main()
