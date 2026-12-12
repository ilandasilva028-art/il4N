#!/usr/bin/env python3
"""IL4N STUDIO : génère un site client complet à partir d'un fichier identité.
Usage : python3 modeles/generer.py identite.json sortie/ [--livraison]
- Tout champ manquant devient un repère visible « à compléter » (jamais une valeur inventée).
- --livraison : refuse de produire si des « à compléter » restent (porte de qualité).
Le dossier produit est autonome : à déposer ENTIER sur Netlify (le glisser-déposer remplace tout le site).
Identité facultative pour le design : photo_accueil, logo, badge, bandeau, couleurs{principale,accent,fond,texte}."""
import hashlib, json, sys, os, shutil, html, re
from datetime import date
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marque

HERE = os.path.dirname(os.path.abspath(__file__))
TBD_LIST = []
WARNED = set()

def e(x): return html.escape(str(x), quote=True)
def tbd(label):
    TBD_LIST.append(label)
    return f'<span class="tbd" title="À compléter avec le client">à compléter : {e(label)}</span>'
def val(d, k, label=None):
    v = d.get(k)
    return e(v) if v not in (None, "", []) else tbd(label or k)
def digits(p): return re.sub(r"[^\d+]", "", p or "")

# ---------- icônes (traits 24x24) ----------
ICONS = {
 "house": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 "tool": '<path d="M14 6a4 4 0 0 0 4 4l-9 9a2.1 2.1 0 0 1-3-3l9-9a4 4 0 0 0-1-1z"/><path d="M15 3l2 2"/>',
 "truck": '<path d="M2 7h11v9H2z"/><path d="M13 10h5l3 3v3h-8z"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17.5" cy="17.5" r="1.8"/>',
 "ruler": '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
 "bag": '<path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.3"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "basket": '<path d="M3 10h18l-2 10H5z"/><path d="M8 10l4-6 4 6"/>',
 "scissors": '<circle cx="6" cy="6.5" r="2.5"/><circle cx="6" cy="17.5" r="2.5"/><path d="M8 8l12 10M8 16L20 6"/>',
 "razor": '<path d="M4 14l10-8 6 4-10 8z"/><path d="M14 6l-1-2M18 8l1-2"/>',
 "comb": '<path d="M3 9h18v4H3z"/><path d="M5 13v5M8 13v5M11 13v5M14 13v5M17 13v5M20 13v5"/>',
 "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.500 6-11 6-11z"/>',
 "pin": '<path d="M12 21s7-6.500 7-12a7 7 0 0 0-14 0c0 5.500 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M9 12h7M9 16h7"/>',
 "fork": '<path d="M7 3v8a2 2 0 0 0 2 2v8M5 3v5M9 3v5"/><path d="M17 21V3c-2 1-3 4-3 8h3"/>',
 "cup": '<path d="M4 8h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 10h1.5a2.500 2.500 0 0 1 0 5H17M7 3v2M11 3v2"/>',
 "leaf": '<path d="M5 19C5 10 11 5 20 4c0 9-5 15-14 15z"/><path d="M5 19l8-8"/>',
 "bread": '<path d="M4 15c0-5 4-9 8-9s8 4 8 9v2H4z"/><path d="M9 9l1 4M13 8l1 5M17 10l-1 3"/>',
 "mirror": '<ellipse cx="12" cy="9" rx="6" ry="7"/><path d="M12 16v5M9 21h6"/>',
 "chat": '<path d="M4 20l1.400-4A8 8 0 1 1 8.500 19z"/><path d="M9.500 9.500c0 2.500 2.500 5 5 5l1-1.500-2-1-1 .800c-.900-.400-1.600-1.100-2-2l.800-1-1-2z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "phone": '<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
}
def icon(n, size=26):
    return f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'

# ---------- illustrations d'accueil (si pas de photo) ----------
def illus(typ, c1, c2):
    if typ == "artisan":
        return f'''<svg viewBox="0 0 520 380" role="img" aria-label="Illustration de chantier"><rect x="20" y="300" width="480" height="60" fill="#2b3a48"/><rect x="20" y="294" width="480" height="8" fill="#3a4b5b"/>
<path d="M90 300V170l110-70 110 70v130z" fill="#eef0f2"/><path d="M70 176L200 90l130 86" fill="none" stroke="{c2}" stroke-width="14" stroke-linejoin="round"/>
<rect x="120" y="190" width="46" height="46" fill="#8db3d4"/><rect x="236" y="190" width="46" height="46" fill="#8db3d4"/><rect x="176" y="236" width="48" height="64" fill="#1f2a35"/>
<rect x="330" y="190" width="100" height="110" fill="#b6bcc2"/><path d="M330 220h100M330 250h100M330 280h100" stroke="#8d949b" stroke-width="3"/>
<path d="M440 300V70h60M440 90h-80" stroke="{c1}" stroke-width="9" fill="none"/><path d="M380 90v50" stroke="{c1}" stroke-width="4"/><rect x="362" y="140" width="36" height="24" fill="{c1}"/></svg>'''
    if typ == "commerce":
        stripes = "".join(f'<rect x="{60+i*50}" y="70" width="50" height="46" fill="{c1 if i%2==0 else "#f4ead8"}"/>' for i in range(8))
        return f'''<svg viewBox="0 0 520 380" role="img" aria-label="Illustration de boutique"><rect x="40" y="110" width="440" height="230" rx="6" fill="#f4ead8"/>{stripes}<path d="M60 116q25 26 50 0t50 0 50 0 50 0 50 0 50 0 50 0 50 0" fill="{c1}"/>
<rect x="80" y="170" width="190" height="130" rx="6" fill="#cfe0d4"/><rect x="300" y="170" width="140" height="170" rx="6" fill="{c2}"/><circle cx="420" cy="260" r="7" fill="#f4ead8"/>
<path d="M100 210h150M100 250h150" stroke="#9fb9a8" stroke-width="5"/><rect x="110" y="190" width="26" height="20" fill="{c2}"/><rect x="170" y="230" width="26" height="20" fill="{c1}"/><rect x="40" y="340" width="440" height="10" fill="#b9a98c"/></svg>'''
    if typ == "association":
        rows = "".join(f'<path d="M{20+i*30} 372 L{120+i*14} 300" stroke="{c1}" stroke-width="5" stroke-opacity=".{4+i%4}" fill="none" stroke-linecap="round"/>' for i in range(16))
        return f'''<svg viewBox="0 0 520 380" role="img" aria-label="Illustration d'un village et de son clocher"><circle cx="400" cy="92" r="46" fill="{c2}" opacity=".9"/><path d="M0 300q130-70 260-30t260-40v150H0z" fill="#e6dccb"/>{rows}
<rect x="96" y="178" width="92" height="124" fill="#f5ede0"/><path d="M84 182l58-46 58 46z" fill="{c1}"/><rect x="122" y="236" width="40" height="66" rx="20" fill="{c1}"/>
<rect x="228" y="120" width="56" height="182" fill="#efe4d2"/><path d="M220 124l36-62 36 62z" fill="{c2}"/><circle cx="256" cy="162" r="14" fill="#fff" stroke="{c1}" stroke-width="4"/><path d="M256 154v8l6 4" stroke="{c1}" stroke-width="3" fill="none"/><rect x="244" y="206" width="24" height="34" rx="12" fill="{c1}" opacity=".85"/>
<rect x="320" y="206" width="104" height="96" fill="#f5ede0"/><path d="M310 210l62-44 62 44z" fill="{c1}" opacity=".9"/><rect x="346" y="244" width="30" height="58" rx="15" fill="{c2}"/><rect x="0" y="302" width="520" height="12" fill="{c1}" opacity=".25"/></svg>'''
    if typ == "restaurant":
        return f'''<svg viewBox="0 0 520 380" role="img" aria-label="Illustration de table"><rect x="40" y="250" width="440" height="22" rx="4" fill="{c2}"/><path d="M80 272v90M440 272v90" stroke="{c2}" stroke-width="10"/>
<ellipse cx="260" cy="236" rx="110" ry="22" fill="#fff"/><ellipse cx="260" cy="230" rx="78" ry="14" fill="#f3e6d3"/><path d="M215 222q45 -40 90 0" fill="{c1}" opacity=".85"/>
<path d="M120 170v66M112 170v24M128 170v24M112 194h16" stroke="#6d5a4b" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M400 236v-66c-12 6-16 20-16 40h16" stroke="#6d5a4b" stroke-width="5" fill="none"/>
<path d="M350 150h36l-6 40a12 12 0 0 1-24 0z" fill="none" stroke="{c1}" stroke-width="4"/><path d="M368 202v34M356 236h24" stroke="{c1}" stroke-width="4"/><circle cx="430" cy="90" r="26" fill="{c1}" opacity=".18"/></svg>'''
    if typ == "boulangerie":
        sp = "".join(f'<circle class="sp" cx="{150+i*38}" cy="296" r="3.5" fill="#ffd27a" style="animation-delay:{i*.7}s"/>' for i in range(4))
        va = "".join(f'<path class="st" d="M{385+i*34} 196q-12-16 0-30t0-26" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round" style="animation-delay:{i*1.0}s"/>' for i in range(3))
        return f'''<svg viewBox="0 0 520 380" role="img" aria-label="Illustration d'un four à pain et de pains frais"><defs><radialGradient id="bf" cx="50%" cy="90%" r="75%"><stop offset="0" stop-color="#ffd27a"/><stop offset=".5" stop-color="{c1}"/><stop offset="1" stop-color="#4a210c"/></radialGradient></defs>
<rect x="20" y="310" width="480" height="40" rx="8" fill="{c2}" opacity=".35"/><path d="M60 310V212a130 130 0 0 1 260 0v98z" fill="#cdb89a"/><path d="M90 196q100-64 200 0M76 238h32M272 238h32M88 216h26M266 216h26M190 100v26" stroke="#a8916f" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M105 310v-66a85 85 0 0 1 170 0v66z" fill="url(#bf)"/><path class="fl" d="M150 310c0-34 16-50 40-70 24 20 40 36 40 70z" fill="#ffd27a" opacity=".9"/>{sp}
<rect x="340" y="266" width="150" height="44" rx="22" fill="#d39a55"/><path d="M372 276l20 20M410 276l20 20M448 276l20 20" stroke="#a86b2d" stroke-width="6" stroke-linecap="round"/><path d="M356 266q8-58 62-58t66 58z" fill="#e0ac62"/><path d="M386 240q30-20 60 0" stroke="#b27a35" stroke-width="5" fill="none" stroke-linecap="round"/>{va}</svg>'''
    if typ == "beaute":
        return f'''<svg viewBox="0 0 520 380" role="img" aria-label="Illustration de salon de beauté"><path d="M110 360V170a150 150 0 0 1 300 0v190z" fill="#f1dfe3" stroke="{c1}" stroke-opacity=".4"/>
<ellipse cx="260" cy="190" rx="70" ry="86" fill="#fff" stroke="{c1}" stroke-width="5"/><path d="M260 276v40M230 316h60" stroke="{c1}" stroke-width="5" stroke-linecap="round"/>
<rect x="340" y="250" width="34" height="66" rx="8" fill="{c1}" opacity=".8"/><rect x="348" y="234" width="18" height="18" rx="3" fill="{c1}"/><path d="M150 300h70M155 300v16M167 300v16M179 300v16M191 300v16M203 300v16M215 300v16" stroke="{c2}" stroke-width="4"/></svg>'''
    bandes = "".join(f'<path d="M0 {y}l60-28v14l-60 28z"/>' for y in range(-56, 300, 56))
    cheveux = "".join(f'<path class="hr" d="M{306+i*24} 196l-5 13" fill="none" stroke="{c1}" stroke-width="4" stroke-linecap="round" style="animation-delay:{i*.9}s"/>' for i in range(3))
    return f'''<svg viewBox="0 0 520 380" role="img" aria-label="Illustration d'une enseigne de barbier et de ciseaux"><defs><clipPath id="bc"><rect x="100" y="110" width="60" height="220" rx="30"/></clipPath></defs><path d="M60 360V170a200 200 0 0 1 400 0v190z" fill="#1d1d1f" stroke="{c1}" stroke-opacity=".5"/>
<rect x="100" y="110" width="60" height="220" rx="30" fill="#f4f1ea"/><g clip-path="url(#bc)"><g class="pole" transform="translate(100 140)" fill="{c1}">{bandes}</g></g><rect x="100" y="110" width="60" height="220" rx="30" fill="none" stroke="{c1}" stroke-width="4"/><rect x="92" y="94" width="76" height="18" rx="9" fill="{c1}"/><rect x="92" y="328" width="76" height="18" rx="9" fill="{c1}"/>
<g transform="translate(330 262)" stroke="{c1}" stroke-width="8" fill="none" stroke-linecap="round"><g class="sa"><circle cx="-28" cy="52" r="16"/><path d="M-20 38L22 -64"/></g><g class="sb"><circle cx="28" cy="52" r="16"/><path d="M20 38L-22 -64"/></g></g>{cheveux}</svg>'''

# ---------- thèmes ----------
THEMES = {
 "artisan": dict(
    fonts=[("BarlowC",700,"barlow-condensed-latin-700-normal"),("BarlowC",800,"barlow-condensed-latin-800-normal"),("Barlow",400,"barlow-latin-400-normal"),("Barlow",600,"barlow-latin-600-normal"),("Barlow",700,"barlow-latin-700-normal")],
    body="Barlow", head="BarlowC", upper=True,
    bg="#e9ebee", ink="#1f2a35", card="#ffffff", line="#d5d9de", main="#1f2a35", accent="#e8761b", acct="#a84a0a", oncta="#111111",
    dark_bg="#1f2a35", dark_card="#27343f", dark_line="#34424e", dacc="#e8761b", doncta="#111111", hero_dark=True,
    icons=["house","tool","truck","ruler"], divider="hazard", style="bold", logo="square", price_mode="cards", proof_dark=True, garanties=True, ld="HomeAndConstructionBusiness", illus="artisan", illus_c2="#c85f0f", proof_label="Preuves",
    champs=["prestation","commune"], cta="Demander mon devis", cta_link="#contact", besoin="Votre projet (travaux, adresse, délai souhaité)", photos=True,
    etapes=[("Vous nous contactez","Par téléphone ou avec le formulaire, en décrivant votre projet. Des photos aident."),("Nous établissons un devis","Nous regardons votre demande et vous envoyons un devis écrit."),("Les travaux","Une fois le devis accepté, nous convenons ensemble d'une date et du déroulé.")],
    faq=["Quelle est votre zone d'intervention ?","Le devis est-il gratuit ?","Quel est le délai pour obtenir un devis ?","Êtes-vous assuré pour vos travaux ?","Comment se passe le paiement ?"],
    services_titre="Nos prestations", realisations_titre="Nos réalisations", real_icon="house"),
 "commerce": dict(
    fonts=[("Fraunces",500,"fraunces-latin-500-normal"),("Fraunces",700,"fraunces-latin-700-normal"),("Fraunces",600,"fraunces-latin-600-italic","italic"),("WorkSans",400,"work-sans-latin-400-normal"),("WorkSans",600,"work-sans-latin-600-normal"),("WorkSans",700,"work-sans-latin-700-normal")],
    body="WorkSans", head="Fraunces", upper=False,
    bg="#fbf6ec", ink="#2a2420", card="#ffffff", line="#e6dcc8", main="#2f5d46", accent="#2f5d46", acct="#2f5d46", oncta="#ffffff",
    dark_bg="#24402f", dark_card="#2d4d3a", dark_line="#3b5c48", dacc="#e8c98a", doncta="#24402f", hero_dark=False,
    icons=["bag","tag","star","basket"], divider="scallop", style="soft", logo="round", price_mode="list", proof_dark=True, dacc_fixed=True, ld="Store", illus="commerce",
    champs=["prestation"], cta="Nous appeler", cta_link="#contact", besoin="Votre message (produit recherché, question…)", photos=False,
    etapes=[("Vous nous contactez","Par téléphone, par message ou en passant à la boutique."),("Nous vous conseillons","Nous répondons à vos questions et vous orientons vers le bon produit."),("Vous récupérez votre achat","En boutique, aux horaires d'ouverture. Autres modalités : à confirmer avec le commerçant.")],
    faq=["Où se trouve la boutique et comment s'y rendre ?","Quels sont vos horaires ?","Comment passer commande ou réserver un produit ?","Quels moyens de paiement acceptez-vous ?","Faites-vous des retours ou des échanges ?"],
    services_titre="Nos produits", realisations_titre="En boutique", real_icon="bag"),
 "barbier": dict(
    fonts=[("Cormorant",500,"cormorant-garamond-latin-500-normal"),("Cormorant",600,"cormorant-garamond-latin-600-normal"),("Cormorant",500,"cormorant-garamond-latin-500-italic","italic"),("Jost",400,"jost-latin-400-normal"),("Jost",500,"jost-latin-500-normal"),("Jost",600,"jost-latin-600-normal")],
    body="Jost", head="Cormorant", upper=False,
    bg="#131214", ink="#f3efe6", card="#1d1b1f", line="#2e2b31", main="#c9a24a", accent="#c9a24a", acct="#c9a24a", oncta="#111111",
    dark_bg="#0e0d0f", dark_card="#1d1b1f", dark_line="#2e2b31", dacc="#c9a24a", doncta="#111111", hero_dark=True,
    icons=["scissors","razor","comb","drop"], divider="line", style="soft", logo="ring", price_mode="list", proof_dark=False, arch=True, ld="HairSalon", illus="barbier",
    champs=["prestation","date"], cta="Prendre rendez-vous", cta_link="#contact", besoin="Votre demande (prestation, jour et heure souhaités)", photos=False,
    etapes=[("Vous réservez","Par téléphone, par le lien de réservation ou avec le formulaire."),("Vous venez au salon","À l'heure du rendez-vous, nous prenons le temps de comprendre ce que vous voulez."),("Vous repartez net","Coupe, barbe ou soin : résultat validé avec vous avant de partir.")],
    faq=["Faut-il prendre rendez-vous ?","Quels sont vos tarifs ?","Combien de temps dure une prestation ?","Comment annuler ou déplacer un rendez-vous ?","Prenez-vous les cartes bancaires ?"],
    services_titre="Prestations et tarifs", realisations_titre="Le salon", real_icon="scissors"),

 "restaurant": dict(
    fonts=[("Fraunces",500,"fraunces-latin-500-normal"),("Fraunces",700,"fraunces-latin-700-normal"),("Fraunces",600,"fraunces-latin-600-italic","italic"),("WorkSans",400,"work-sans-latin-400-normal"),("WorkSans",600,"work-sans-latin-600-normal"),("WorkSans",700,"work-sans-latin-700-normal")],
    body="WorkSans", head="Fraunces", upper=False,
    bg="#f7f1e8", ink="#2b1d17", card="#ffffff", line="#e7dccd", main="#6b1f2a", accent="#6b1f2a", acct="#6b1f2a", oncta="#ffffff",
    dark_bg="#2b1d17", dark_card="#372720", dark_line="#4a362c", dacc="#e2b979", doncta="#2b1d17", hero_dark=False,
    icons=["fork","cup","leaf","star"], divider="line", style="soft", logo="round", price_mode="list", proof_dark=True, dacc_fixed=True, ld="Restaurant", illus="restaurant",
    champs=["date","heure","couverts"], cta="Réserver une table", cta_link="#contact", besoin="Votre demande (date, heure, nombre de personnes)", photos=False,
    etapes=[("Vous réservez","Par téléphone, par le lien de réservation ou avec le formulaire."),("Nous confirmons","Nous vous confirmons la table, ou vous proposons un autre créneau."),("Vous passez à table","Il ne reste qu'à profiter du repas.")],
    faq=["Quels sont vos horaires de service ?","Faut-il réserver ?","Accueillez-vous les groupes ?","Pouvez-vous m'indiquer les allergènes des plats ?","Quels moyens de paiement acceptez-vous ?"],
    services_titre="La carte", realisations_titre="La salle et l'assiette", real_icon="fork"),
 "boulangerie": dict(
    fonts=[("Cormorant",500,"cormorant-garamond-latin-500-normal"),("Cormorant",600,"cormorant-garamond-latin-600-normal"),("Cormorant",500,"cormorant-garamond-latin-500-italic","italic"),("Jost",400,"jost-latin-400-normal"),("Jost",500,"jost-latin-500-normal"),("Jost",600,"jost-latin-600-normal")],
    body="Jost", head="Cormorant", upper=False,
    bg="#fbf4e9", ink="#3a2414", card="#ffffff", line="#ecdcc4", main="#8a4b1c", accent="#8a4b1c", acct="#7a3f14", oncta="#ffffff",
    dark_bg="#3a2414", dark_card="#47301f", dark_line="#5a3f2b", dacc="#e9c48a", doncta="#3a2414", hero_dark=False,
    icons=["bread","cup","star","leaf"], divider="scallop", style="soft", logo="round", price_mode="list", proof_dark=True, dacc_fixed=True, ld="Bakery", illus="boulangerie",
    champs=["retrait"], cta="Commander", cta_link="#contact", besoin="Votre commande (produits, quantités, jour de retrait)", photos=False,
    etapes=[("Vous commandez","Par téléphone, avec le formulaire ou directement en boutique."),("Nous préparons","Nous préparons votre commande pour le jour convenu."),("Vous retirez en boutique","Aux horaires d'ouverture. Autres modalités : à confirmer avec la boutique.")],
    faq=["Quels sont vos horaires ?","Peut-on commander à l'avance (fêtes, événements) ?","Pouvez-vous m'indiquer les allergènes ?","Proposez-vous des produits adaptés (sans gluten, etc.) ?","Quels moyens de paiement acceptez-vous ?"],
    services_titre="Nos produits", realisations_titre="La boutique", real_icon="bread"),
 "beaute": dict(
    fonts=[("Cormorant",500,"cormorant-garamond-latin-500-normal"),("Cormorant",600,"cormorant-garamond-latin-600-normal"),("Cormorant",500,"cormorant-garamond-latin-500-italic","italic"),("Jost",400,"jost-latin-400-normal"),("Jost",500,"jost-latin-500-normal"),("Jost",600,"jost-latin-600-normal")],
    body="Jost", head="Cormorant", upper=False,
    bg="#f8f1f0", ink="#2f2027", card="#ffffff", line="#ecdde0", main="#7b3f5a", accent="#7b3f5a", acct="#7b3f5a", oncta="#ffffff",
    dark_bg="#2f2027", dark_card="#3b2a32", dark_line="#4d3842", dacc="#e7b8c8", doncta="#2f2027", hero_dark=False,
    icons=["scissors","drop","star","mirror"], divider="line", style="soft", logo="ring", price_mode="list", proof_dark=True, dacc_fixed=True, arch=True, ld="BeautySalon", illus="beaute",
    champs=["prestation","date"], cta="Prendre rendez-vous", cta_link="#contact", besoin="Votre demande (prestation, jour et heure souhaités)", photos=False,
    etapes=[("Vous réservez","Par téléphone, par le lien de réservation ou avec le formulaire."),("Nous échangeons","Au salon, nous prenons le temps de comprendre ce que vous souhaitez."),("Vous repartez ravie ou ravi","Le résultat est validé avec vous avant de partir.")],
    faq=["Faut-il prendre rendez-vous ?","Quels sont vos tarifs ?","Combien de temps dure une prestation ?","Comment annuler ou déplacer un rendez-vous ?","Quels moyens de paiement acceptez-vous ?"],
    services_titre="Prestations et tarifs", realisations_titre="Le salon", real_icon="mirror"),
 "association": dict(
    fonts=[("Fraunces",500,"fraunces-latin-500-normal"),("Fraunces",700,"fraunces-latin-700-normal"),("Fraunces",600,"fraunces-latin-600-italic","italic"),("Jost",400,"jost-latin-400-normal"),("Jost",500,"jost-latin-500-normal"),("Jost",600,"jost-latin-600-normal")],
    body="Jost", head="Fraunces", upper=False,
    bg="#f6efe3", ink="#25223f", card="#fffaf2", line="#e3d6bf", main="#3d3a78", accent="#b9501f", acct="#a4461a", oncta="#ffffff",
    dark_bg="#2a2857", dark_card="#34316a", dark_line="#46438a", dacc="#f0b27a", doncta="#25223f", hero_dark=False,
    icons=["star","chat","leaf","pin"], divider="line", style="soft", logo="round", price_mode="list", proof_dark=True, dacc_fixed=True, ld="Organization", illus="association", illus_c2="#e9a23b", proof_label="Ils en parlent",
    champs=["activite","motif"], cta="Nous rejoindre", cta_link="#contact", besoin="Votre message (activité qui vous intéresse, questions…)", photos=False,
    etapes=[("Vous nous écrivez","Par téléphone, par message ou avec le formulaire : dites-nous ce qui vous intéresse."),("Vous venez essayer","Une séance ou une rencontre pour découvrir l'association, sans engagement. Modalités : à confirmer avec le bureau."),("Vous adhérez","Si cela vous plaît : cotisation annuelle et bulletin d'adhésion. Montants et pièces : à confirmer avec le bureau.")],
    faq=["Comment adhérer et à quel prix ?","Peut-on essayer avant de s'inscrire ?","Où et quand ont lieu les activités ?","Comment devenir bénévole ?","L'association est-elle assurée ?"],
    services_titre="Nos activités", realisations_titre="La vie de l'association", real_icon="star"),
}
TYPES = {"artisan": "artisan", "commerce": "commerce", "vendeur": "commerce", "boutique": "commerce", "barbier": "barbier",
         "restaurant": "restaurant", "bistrot": "restaurant", "pizzeria": "restaurant", "snack": "restaurant",
         "boulangerie": "boulangerie", "patisserie": "boulangerie", "pâtisserie": "boulangerie",
         "association": "association", "club": "association", "asso": "association", "beaute": "beaute", "beauté": "beaute", "coiffeur": "beaute", "coiffure": "beaute", "esthetique": "beaute", "esthétique": "beaute", "salon": "beaute"}

# ---------- styles de maquette (repris des démos demos/) ----------
VISUEL = ["fonts", "body", "head", "upper", "bg", "ink", "card", "line", "main", "accent", "acct", "oncta", "dark_bg", "dark_card", "dark_line",
          "dacc", "doncta", "hero_dark", "style", "logo", "divider", "dacc_fixed", "arch", "illus_c2"]
BRAISE = dict(fonts=THEMES["restaurant"]["fonts"], body="WorkSans", head="Fraunces", upper=False,
    bg="#1d1411", ink="#f7ecdd", card="#271b17", line="#3a2a23", main="#ff8a3d", accent="#ff9a52", acct="#ffc27a", oncta="#1a0d05",
    dark_bg="#120c0a", dark_card="#1d1411", dark_line="#33241e", dacc="#ffc27a", doncta="#1a0d05", hero_dark=True, style="soft", logo="round",
    divider="line", dacc_fixed=True, arch=False, illus_c2="#c4561f")
STYLES = {"marin": THEMES["artisan"], "bistrot": THEMES["restaurant"], "boutique": THEMES["commerce"], "ondine": THEMES["barbier"],
          "ocre": THEMES["association"], "poudre": THEMES["beaute"], "fournil": THEMES["boulangerie"], "braise": BRAISE}
STYLE_DEFAUT = {"artisan": "marin", "commerce": "boutique", "barbier": "ondine", "restaurant": "bistrot", "boulangerie": "fournil", "beaute": "poudre", "association": "ocre"}

# ---------- contraste ----------
def _lum(h):
    h = h.lstrip("#"); r, g, b = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)
def contrast(a, b):
    x, y = _lum(a), _lum(b); return (max(x, y) + .05) / (min(x, y) + .05)

CSS = """
%(fontfaces)s
:root{--ease-out:cubic-bezier(.23,1,.32,1);--bg:%(bg)s;--ink:%(ink)s;--card:%(card)s;--line:%(line)s;--main:%(main)s;--accent:%(accent)s;--acct:%(acct)s;--oncta:%(oncta)s;--head:%(head)s,Georgia,serif;--body:%(body)s,system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 var(--body)}
img,svg{max-width:100%%;height:auto}a{color:inherit}
h1,h2,h3{font-family:var(--head);line-height:1.08;margin:0 0 .45em;%(upper)s}
h1{font-size:clamp(2.3rem,7vw,4.2rem);font-weight:%(hw)s}h2{font-size:clamp(1.8rem,5vw,2.8rem);font-weight:%(hw)s}h3{font-size:1.25rem;font-weight:%(hw3)s}
h1 em,h2 em{font-style:%(em)s;color:var(--acct)}
.dark{--bg:%(dbg)s;--card:%(dcard)s;--line:%(dline)s;--ink:%(dink)s;--accent:%(dacc)s;--acct:%(dacc)s;--oncta:%(doncta)s;background:var(--bg);color:var(--ink)}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}section{padding:72px 0}
.top{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
@supports(backdrop-filter:blur(4px)){.top{background:color-mix(in srgb,var(--bg) 80%%,transparent);backdrop-filter:blur(14px) saturate(140%%);-webkit-backdrop-filter:blur(14px) saturate(140%%)}}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;min-height:44px}.brand .mark{flex:none}
.brand b{display:block;font-family:var(--head);font-size:1.2rem;line-height:1.1;%(upper)s}.brand small{display:block;font-size:.78rem;opacity:.75;letter-spacing:.04em;text-transform:uppercase}
.burger{display:none;margin-left:auto;width:46px;height:46px;border:1px solid var(--line);border-radius:50%%;background:transparent;position:relative;flex:none;cursor:pointer;align-items:center;justify-content:center}.burger i{position:absolute;left:14px;width:18px;height:2px;background:var(--ink);border-radius:2px;transition:transform 300ms var(--ease-out),opacity 200ms}.burger i:nth-child(1){top:16px}.burger i:nth-child(2){top:22px}.burger i:nth-child(3){top:28px}.burger[aria-expanded=true] i:nth-child(1){transform:translateY(6px) rotate(45deg)}.burger[aria-expanded=true] i:nth-child(2){opacity:0}.burger[aria-expanded=true] i:nth-child(3){transform:translateY(-6px) rotate(-45deg)}.menu-mobile{border-top:1px solid var(--line);padding:6px max(16px,env(safe-area-inset-left,0px)) 14px}.menu-mobile a{display:flex;align-items:center;min-height:52px;font-family:var(--head);font-size:1.3rem;text-decoration:none;border-bottom:1px solid var(--line)}@media(min-width:861px){.menu-mobile{display:none!important}}.magn{will-change:transform}
nav.main{display:flex;gap:26px}nav.main a{text-decoration:none;font-weight:600;font-size:.95rem;display:inline-flex;align-items:center;min-height:44px}nav.main a:hover{color:var(--acct)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 26px;border-radius:%(rad)s;background:var(--accent);color:var(--oncta);font-weight:700;text-decoration:none;border:2px solid var(--accent);cursor:pointer;font-size:1rem;font-family:var(--body);transition:transform 160ms var(--ease-out),box-shadow 160ms var(--ease-out)}
.btn:active{transform:scale(.97)}
.btn:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(0,0,0,.18)}
.btn.sec{background:transparent;color:var(--ink);border-color:var(--ink)}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid var(--acct);outline-offset:3px}
.eyebrow{display:flex;align-items:center;gap:12px;font-size:.8rem;letter-spacing:.18em;text-transform:uppercase;font-weight:600;color:var(--acct);margin-bottom:14px}.eyebrow::after{content:"";height:1px;width:56px;background:currentColor;opacity:.6}
.hero{padding:70px 0 80px;position:relative;overflow:hidden}.hero .wrap{display:grid;gap:40px;grid-template-columns:1.1fr .9fr;align-items:center}
.hero>.wrap{position:relative;z-index:1}
.lum{position:absolute;inset:-20%%;z-index:0;pointer-events:none;background:radial-gradient(38%% 34%% at var(--lx,72%%) var(--ly,40%%),color-mix(in srgb,var(--accent) 18%%,transparent),transparent 70%%)}
.grain{position:absolute;inset:0;z-index:0;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%%3E%%3Cfilter id='n'%%3E%%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%%3E%%3C/filter%%3E%%3Crect width='100%%25' height='100%%25' filter='url(%%23n)'/%%3E%%3C/svg%%3E")}
h1 .m{display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.06em}h1 .m>span{display:inline-block}
.v-plein{min-height:min(88svh,820px);display:grid;align-items:center}.v-plein .wrap{grid-template-columns:1fr}.v-plein .txt{max-width:680px}
.v-plein>.wrap{position:static;width:100%%}.v-plein .txt{position:relative;z-index:2;max-width:640px}.v-plein .visual{position:absolute;inset:0;z-index:0;margin:0}.v-plein .visual img{width:100%%;height:100%%;aspect-ratio:auto;border-radius:0;object-fit:cover}
.v-plein .visual::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--bg) 66%%,color-mix(in srgb,var(--bg) 30%%,transparent))}
.v-plein .visual svg{position:absolute;right:-6%%;bottom:-4%%;width:min(44%%,560px);opacity:.22}
.v-plein .badge{display:none}
.v-centre .wrap{grid-template-columns:1fr;text-align:center;justify-items:center}.v-centre .eyebrow::before{content:"";height:1px;width:56px;background:currentColor;opacity:.6}
.v-centre .cta-row,.v-centre .reass{justify-content:center}.v-centre p.lead{margin-inline:auto}.v-centre .visual{width:min(100%%,420px)}
.marquee{overflow:hidden;border-block:1px solid var(--line);padding:16px 0;background:var(--card)}
.piste{display:flex;gap:44px;width:max-content;font:italic 500 1.45rem var(--head);opacity:.85}
.piste span::before{content:"✦";font-style:normal;color:var(--acct);margin-right:44px;font-size:.8rem;vertical-align:middle}
.card{position:relative;overflow:hidden}.card::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .3s;background:radial-gradient(260px circle at var(--mx,50%%) var(--my,0),color-mix(in srgb,var(--accent) 16%%,transparent),transparent 60%%)}.card:hover::before{opacity:1}
.hero p.lead{font-size:1.2rem;max-width:560px;opacity:.92}.cta-row{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.reass{display:flex;gap:10px 24px;flex-wrap:wrap;margin-top:24px;font-size:.95rem}.reass span{display:inline-flex;align-items:center;gap:6px}.reass .ic{color:var(--acct)}
.visual{position:relative}.visual svg,.visual img{width:100%%;display:block}
.visual img{border-radius:%(frame)s;aspect-ratio:4/3;object-fit:cover}
.badge{position:absolute;left:-10px;bottom:-14px;background:#f4e9dc;color:#2a2420;border-radius:10px;padding:10px 16px;font-size:.9rem;box-shadow:0 8px 24px rgba(0,0,0,.25);max-width:240px}
.band{background:var(--accent);color:var(--oncta);text-align:center;font-size:.82rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;padding:8px 12px}
.sep{height:14px}.sep.hazard{background:repeating-linear-gradient(135deg,#e8761b 0 14px,#1f2a35 14px 28px)}
.sep.line{height:1px;background:linear-gradient(90deg,transparent,var(--accent),transparent);margin:0 auto;max-width:1120px}
.sep.scallop{height:16px;background:radial-gradient(circle at 12px 0,var(--bg) 11px,transparent 12px) 0 0/24px 16px repeat-x,var(--main)}
.sec-head{margin-bottom:34px;max-width:720px}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:%(rad2)s;padding:22px}
.card .ic{color:var(--acct)}.card h3{margin-top:10px}
.list{list-style:none;margin:12px 0 0;padding:0}.list li{display:flex;align-items:baseline;gap:8px;padding:7px 0}
.list .dots{flex:1;border-bottom:1px dotted var(--line);transform:translateY(-4px);min-width:16px}.list b{color:var(--acct);white-space:nowrap}
.list small{display:block;opacity:.75;font-size:.85rem;line-height:1.3}
@media(max-width:600px){.list li{flex-wrap:wrap}.list li>span{flex:1 1 100%%}.list .dots{display:none}.list b{white-space:normal}}
.prix{font-weight:700;color:var(--acct)}
.tile{border-radius:%(rad2)s;overflow:hidden;background:var(--card);border:1px solid var(--line);margin:0}.tile img{width:100%%;aspect-ratio:3/2;object-fit:cover}.tile figcaption{padding:14px 18px}
.ph{aspect-ratio:3/2;display:grid;place-items:center;background:repeating-linear-gradient(135deg,var(--card),var(--card) 12px,var(--line) 12px,var(--line) 13px);color:var(--acct)}
ol.steps{list-style:none;margin:0;padding:0;display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));counter-reset:s}
ol.steps li{position:relative;text-align:center;padding-top:8px}
ol.steps li::before{counter-increment:s;content:"0" counter(s);display:grid;place-items:center;width:72px;height:72px;margin:0 auto 14px;border-radius:50%%;border:2px solid var(--accent);color:var(--acct);font-family:var(--head);font-size:1.5rem;font-weight:700;background:var(--bg);position:relative;z-index:1}
ol.steps li::after{content:"";position:absolute;top:44px;left:calc(50%% + 44px);width:calc(100%% - 88px + 26px);border-top:2px dashed var(--accent);opacity:.55}
ol.steps li:last-child::after{display:none}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:6px 20px;margin-bottom:10px}summary{cursor:pointer;font-weight:600;min-height:44px;padding:10px 0;display:flex;align-items:center}
form{display:grid;gap:14px;max-width:560px}label{font-weight:600;font-size:.95rem}
input,textarea,select{width:100%%;min-height:48px;padding:12px;border-radius:10px;border:1px solid var(--line);font:inherit;background:#fff;color:#111}
.tbd{background:#fff3a8;color:#5a4a00;border-radius:6px;padding:1px 8px;font-size:.85em;font-weight:600}
.honey{position:absolute;left:-9999px}
.skip{position:absolute;left:12px;top:-60px;z-index:50;background:var(--accent);color:var(--oncta);padding:12px 16px;border-radius:8px;font-weight:700}.skip:focus{top:12px}
footer{padding:30px 0 96px;font-size:.9rem;border-top:1px solid var(--line)}footer a{margin-right:18px;display:inline-block;min-height:32px}
.callbar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:none;gap:8px;padding:10px;background:var(--bg);border-top:1px solid var(--line)}.callbar a{flex:1;padding:0 12px}
.ouvert{display:inline-flex;align-items:center;gap:8px;font-weight:600;margin:18px 0 0;font-size:.95rem}.ouvert[hidden]{display:none}.ouvert::before{content:"";width:9px;height:9px;border-radius:50%%;background:#9aa0a6}.ouvert.on::before{background:#2fb35a;box-shadow:0 0 0 4px color-mix(in srgb,#2fb35a 25%%,transparent)}
.ba{position:relative}.ba .duo{position:relative;aspect-ratio:3/2;overflow:hidden}.ba .duo img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;aspect-ratio:auto}.ba .apres{clip-path:inset(0 0 0 var(--p,50%%))}.ba .duo::after{content:"";position:absolute;top:0;bottom:0;left:var(--p,50%%);width:3px;margin-left:-1px;background:#fff;box-shadow:0 0 8px rgba(0,0,0,.4);pointer-events:none}.ba .lbl{position:absolute;top:10px;z-index:2;background:rgba(0,0,0,.6);color:#fff;font-size:.8rem;font-weight:700;padding:3px 10px;border-radius:99px}.ba .lbl.a{left:10px}.ba .lbl.b{right:10px}.ba input{position:absolute;inset:0;z-index:3;width:100%%;height:100%%;margin:0;opacity:0;cursor:ew-resize}.ba input:focus-visible+.lbl{outline:3px solid var(--accent)}
.menu-jour{border:2px solid var(--accent)}.menu-jour ul{list-style:none;padding:0;margin:10px 0}.menu-jour li{padding:6px 0;border-bottom:1px dashed var(--line)}.menu-jour .prix{font-size:1.4rem;font-weight:800;color:var(--acct)}
.carte{grid-column:1/-1;max-width:760px;margin:0 auto;width:100%%}.cpages{display:grid;gap:18px}
.cp-tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}.cp-tabs[hidden],.cp-pager[hidden]{display:none}
.cp-tabs button{min-height:48px;padding:0 20px;border-radius:999px;border:1.5px solid var(--line);background:transparent;color:var(--ink);font:600 .95rem var(--body);cursor:pointer;transition:background-color 160ms var(--ease-out),transform 160ms var(--ease-out)}
.cp-tabs button[aria-current=true]{background:var(--accent);border-color:var(--accent);color:var(--oncta)}.cp-tabs button:active,.cp-pager button:active{transform:scale(.97)}
.cp-pager{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:16px}.cp-pager button{width:52px;height:52px;border-radius:50%%;border:1.5px solid var(--line);background:transparent;color:var(--ink);font-size:1.25rem;cursor:pointer;transition:transform 160ms var(--ease-out)}.cp-count{font-family:var(--head);font-size:1.2rem;min-width:56px;text-align:center}
.js-carte .cpage{grid-area:1/1;transform-origin:left center;touch-action:pan-y}.js-carte .cpage:not(.on){visibility:hidden}
@media(prefers-reduced-motion:no-preference){.carte.fl .cpage.on{animation:tourne .45s var(--ease-out)}}
@keyframes tourne{from{opacity:0;transform:perspective(900px) rotateY(-12deg) translateX(-8px)}to{opacity:1;transform:none}}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.chiffres{padding:44px 0}.ch-liste{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;justify-content:center;gap:26px 40px;text-align:center}.ch-liste li{flex:1 1 140px;max-width:260px}
.ch-n{display:block;font:700 clamp(2.4rem,7vw,3.6rem)/1 var(--head);color:var(--acct);font-variant-numeric:tabular-nums}.ch-l{display:block;margin-top:8px;font-size:.95rem;opacity:.9}
@media(prefers-reduced-motion:no-preference) and (pointer:fine){.sp{animation:etin 2.8s ease-out infinite;opacity:0}.fl{animation:flam 2.2s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50%% 100%%}.st{animation:vap 3.4s ease-out infinite;opacity:0}.pole{animation:pole 2.4s linear infinite}.sa{animation:cisa 1.8s ease-in-out infinite alternate}.sb{animation:cisb 1.8s ease-in-out infinite alternate}.hr{animation:chute 3s ease-in infinite;opacity:0}}
@keyframes etin{0%%{opacity:0;transform:translateY(0)}20%%{opacity:1}100%%{opacity:0;transform:translateY(-70px)}}@keyframes flam{to{transform:scale(1.06,1.14)}}@keyframes vap{0%%{opacity:0;transform:translateY(10px)}30%%{opacity:.7}100%%{opacity:0;transform:translateY(-26px)}}@keyframes pole{to{transform:translate(100px,196px)}}@keyframes cisa{to{transform:rotate(14deg)}}@keyframes cisb{to{transform:rotate(-14deg)}}@keyframes chute{0%%{opacity:0;transform:translateY(0)}15%%{opacity:.9}100%%{opacity:0;transform:translateY(110px)}}
.dec-ob{clip-path:polygon(0 0,100%% 0,100%% 100%%,0 calc(100%% - 44px));padding-bottom:110px}.dec-ob.v-split .visual img{clip-path:polygon(9%% 0,100%% 0,91%% 100%%,0 100%%);border-radius:0}.dec-ob .badge{display:none}
@media(max-width:860px){.dec-ob{clip-path:polygon(0 0,100%% 0,100%% 100%%,0 calc(100%% - 24px));padding-bottom:76px}.dec-ob.v-split .visual img{clip-path:polygon(5%% 0,100%% 0,95%% 100%%,0 100%%)}}
table{border-collapse:collapse}td{padding:4px 18px 4px 0;vertical-align:top}
.js .rv{opacity:0;transform:translateY(16px);transition:opacity .6s var(--ease-out),transform .6s var(--ease-out)}.js .rv.in{opacity:1;transform:none}
@media(prefers-reduced-motion:no-preference){.hero .wrap>*{animation:rise .7s var(--ease-out) both}.hero .wrap>*:nth-child(2){animation-delay:.12s}h1 .m>span{transform:translateY(105%%);animation:monte .9s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--i)*80ms + 120ms)}.lum{animation:respire 9s ease-in-out infinite alternate}.piste{animation:file 32s linear infinite}}
@keyframes monte{to{transform:none}}@keyframes respire{to{transform:scale(1.08) translate(-2%%,1%%)}}@keyframes file{to{transform:translateX(-50%%)}}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@media print{.js .rv{opacity:1;transform:none;transition:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.js .rv{opacity:1;transform:none;transition:none}.btn{transition:none}}
@media(max-width:1100px){.v-plein{min-height:auto}.v-plein .visual:has(img){position:relative;inset:auto;margin-top:28px}.v-plein .visual:has(img)::after{display:none}.v-plein .visual img{height:auto;aspect-ratio:4/3;border-radius:14px}}
@media(max-width:860px){.burger{display:inline-flex}.grain{display:none}.v-plein{min-height:auto}.v-plein .visual:has(img){position:relative;inset:auto;margin-top:28px}.v-plein .visual:has(img)::after{display:none}.v-plein .visual img{height:auto;aspect-ratio:4/3;border-radius:14px}.v-plein .visual svg{opacity:.1;width:80%%;right:-25%%}nav.main{display:none}.hero .wrap{grid-template-columns:1fr}.hero{padding:44px 0 56px}ol.steps li::after{display:none}section{padding:52px 0}}
@media(max-width:720px){.callbar{display:flex}.top .btn{display:none}.badge{left:8px}}
"""
JS = """<script>(function(){var bu=document.querySelector('.burger'),mn=document.getElementById('menu-mobile');if(bu&&mn){function fm(){bu.setAttribute('aria-expanded','false');bu.setAttribute('aria-label','Ouvrir le menu');mn.hidden=true}bu.addEventListener('click',function(){var o=bu.getAttribute('aria-expanded')!=='true';bu.setAttribute('aria-expanded',o);bu.setAttribute('aria-label',o?'Fermer le menu':'Ouvrir le menu');mn.hidden=!o});mn.addEventListener('click',function(ev){if(ev.target.closest('a'))fm()});document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&!mn.hidden){fm();bu.focus()}})}})();
(function(){var J=["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];function f(m){var h=Math.floor(m/60),n=m%60;return h+"h"+(n?("0"+n).slice(-2):"")}document.querySelectorAll(".ouvert").forEach(function(el){var H=JSON.parse(el.getAttribute("data-h")),t;try{t=new Date(new Date().toLocaleString("en-US",{timeZone:"Europe/Paris"}))}catch(x){t=new Date()}var j=(t.getDay()+6)%7,m=t.getHours()*60+t.getMinutes(),a=H[j];if(a===undefined)return;var txt="",on=false;if(a==="rdv")txt="Aujourd’hui : sur rendez-vous";else{for(var i=0;i<a.length;i++)if(m>=a[i][0]&&m<a[i][1]){on=true;txt="Ouvert maintenant · jusqu’à "+f(a[i][1])}if(!on){for(var k=0;k<8&&!txt;k++){var dd=(j+k)%7,b=H[dd];if(b===undefined)break;if(b==="rdv"||!b.length)continue;for(var i2=0;i2<b.length;i2++)if(k>0||b[i2][0]>m){txt="Fermé · ouvre "+(k==0?"à ":k==1?"demain à ":J[(dd+1)%7]+" à ")+f(b[i2][0]);break}}if(!txt)txt="Fermé actuellement"}}el.textContent=txt;el.classList.toggle("on",on);el.hidden=false});document.querySelectorAll(".ba input").forEach(function(r){r.addEventListener("input",function(){r.parentNode.style.setProperty("--p",r.value+"%")})})})();
(function(){var d=document.documentElement;if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;var R=[].slice.call(document.querySelectorAll('.rv')),ok=0,io=new IntersectionObserver(function(es){ok=1;es.forEach(function(x){if(x.isIntersecting||x.boundingClientRect.top<0){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.12});R.forEach(function(n){io.observe(n)});d.className+=' js';setTimeout(function(){if(!ok)R.forEach(function(n){n.classList.add('in')})},1500);if(!matchMedia('(pointer:fine)').matches)return;var h=document.querySelector('.hero'),l=document.querySelector('.lum');if(h&&l)h.addEventListener('pointermove',function(ev){var r=h.getBoundingClientRect();l.style.setProperty('--lx',(35+(ev.clientX-r.left)/r.width*55)+'%');l.style.setProperty('--ly',(20+(ev.clientY-r.top)/r.height*55)+'%')});document.querySelectorAll('.hero .cta-row .btn:not(.sec)').forEach(function(b){b.classList.add('magn');b.addEventListener('pointermove',function(ev){var r=b.getBoundingClientRect(),x=(ev.clientX-r.left-r.width/2)*.18,y=(ev.clientY-r.top-r.height/2)*.28;b.style.transform='translate('+x+'px,'+y+'px)'});b.addEventListener('pointerleave',function(){b.style.transform=''})});document.querySelectorAll('.card').forEach(function(c){c.addEventListener('pointermove',function(ev){var r=c.getBoundingClientRect();c.style.setProperty('--mx',(ev.clientX-r.left)+'px');c.style.setProperty('--my',(ev.clientY-r.top)+'px')})})})();</script>"""

JS_CARTE = """<script>(function(){document.querySelectorAll('[data-carte]').forEach(function(c){var P=[].slice.call(c.querySelectorAll('.cpage')),T=[].slice.call(c.querySelectorAll('.cp-tabs button')),n=P.length,i=0,ct=c.querySelector('.cp-count'),x0,y0;if(n<2)return;c.classList.add('js-carte');c.querySelector('.cp-tabs').hidden=c.querySelector('.cp-pager').hidden=false;function go(k,fl){i=(k+n)%n;if(fl)c.classList.add('fl');P.forEach(function(p,j){p.classList.toggle('on',j==i)});T.forEach(function(b,j){if(j==i)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')});ct.textContent=(i+1)+' / '+n}T.forEach(function(b,j){b.addEventListener('click',function(){go(j,1)})});c.querySelector('.cp-prev').addEventListener('click',function(){go(i-1,1)});c.querySelector('.cp-next').addEventListener('click',function(){go(i+1,1)});c.addEventListener('keydown',function(ev){if(ev.target.tagName!=='BUTTON')return;if(ev.key==='ArrowRight')go(i+1,1);else if(ev.key==='ArrowLeft')go(i-1,1)});var z=c.querySelector('.cpages');z.addEventListener('pointerdown',function(ev){x0=ev.clientX;y0=ev.clientY});z.addEventListener('pointerup',function(ev){if(x0==null)return;var dx=ev.clientX-x0,dy=ev.clientY-y0;x0=null;if(Math.abs(dx)>50&&Math.abs(dy)<40)go(i+(dx<0?1:-1),1)})})})();</script>"""

JS_CHIFFRES = """<script>(function(){if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;var io=new IntersectionObserver(function(es){es.forEach(function(x){if(!x.isIntersecting)return;io.unobserve(x.target);var el=x.target,to=+el.getAttribute('data-to'),t0=null;function s(t){if(t0===null)t0=t;var k=Math.min((t-t0)/1100,1),v=Math.round(to*(1-Math.pow(1-k,3)));el.textContent=v.toLocaleString('fr-FR');if(k<1)requestAnimationFrame(s)}requestAnimationFrame(s)})},{threshold:.6});document.querySelectorAll('[data-to]').forEach(function(n){io.observe(n)})})();</script>"""

def build_css(t, ident):
    c = ident.get("couleurs", {})
    ff = ""
    for fam, w, fn, *st in t["fonts"]:
        ff += f'@font-face{{font-family:{fam};font-weight:{w};font-style:{st[0] if st else "normal"};font-display:swap;src:url(assets/fonts/{fn}.woff2) format("woff2")}}\n'
    bold = t["style"] == "bold"
    d = dict(fontfaces=ff, bg=c.get("fond", t["bg"]), ink=c.get("texte", t["ink"]), card=t["card"], line=t["line"],
             main=c.get("principale", t["main"]), accent=c.get("accent", t["accent"]), acct=c.get("accent_texte", c.get("accent", t["acct"])), oncta=t["oncta"],
             head=t["head"], body=t["body"], upper="text-transform:uppercase;letter-spacing:.01em;" if t["upper"] else "",
             hw=800 if bold else 500, hw3=700 if bold else 600, em="normal" if bold else "italic",
             dbg=t["dark_bg"], dacc=t["dacc"], doncta=t["doncta"], dcard=t["dark_card"], dline=t["dark_line"], dink="#ffffff" if bold else "#f3efe6",
             rad="10px" if bold else "999px", rad2="14px", frame="200px 200px 14px 14px" if t.get("arch") else "14px")
    checks = [(d["acct"], d["bg"], "accent texte sur fond clair"), (d["oncta"], d["accent"], "texte de bouton sur accent"), (d["ink"], d["bg"], "texte sur fond"),
              (d["dacc"], t["dark_bg"], "accent sur fond sombre"), (d["doncta"], d["dacc"], "bouton sur fond sombre")]
    for fg, bgc, nom in checks:
        try:
            r = contrast(fg, bgc)
            if r < 4.5 and nom not in WARNED:
                WARNED.add(nom); print(f"ATTENTION contraste {nom} = {r:.2f} (< 4,5) : changer la couleur dans l'identité")
        except ValueError:
            print(f"ATTENTION couleur invalide ({nom}) : utiliser #rrggbb")
    return CSS % d

# ---------- logo ----------
def logo(ident, t, size=44):
    if ident.get("logo"):
        return f'<img class="mark" src="{e(ident["logo"])}" alt="" height="{size}" style="height:{size}px;width:auto;max-width:{size*2}px">'
    try:
        return marque.monogramme(ident, t, size=size).replace("<svg ", '<svg class="mark" aria-hidden="true" ', 1)
    except Exception as x:
        print("ATTENTION monogramme non vectorisé :", x)
        return f'<svg class="mark" width="{size}" height="{size}" viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="10" fill="{t["accent"]}"/></svg>'

# ---------- blocs ----------
def sec_head(n, label, titre):
    return f'<div class="sec-head rv"><div class="eyebrow">{n:02d} · {e(label)}</div><h2>{titre}</h2></div>'

def services_html(ident, t):
    items = [x for x in (ident.get("services") or []) if x.get("nom")]
    if not items:
        return f'<div class="card">{tbd("services / produits avec vrais prix ou « sur devis »")}</div>'
    typ = ident["_type"]
    if t["price_mode"] == "cards":
        out = ""
        for i, s in enumerate(items):
            prix = s.get("prix")
            out += f'<div class="card rv">{icon(t["icons"][i % 4], 34)}<h3>{e(s["nom"])}</h3><p>{e(s.get("desc",""))}</p><p class="prix">{e(prix) if prix else "Sur devis"}</p></div>'
        return out
    groupes = {}
    for s in items: groupes.setdefault(s.get("categorie") or "", []).append(s)
    if typ == "restaurant" and len(groupes) >= 2 and all(groupes): return carte_html(groupes, t)
    out = ""
    for i, (g, lst) in enumerate(groupes.items()):
        rows = "".join(f'<li><span>{e(s["nom"])}{"<small>" + e(s["desc"]) + "</small>" if s.get("desc") else ""}</span><i class="dots"></i><b>{e(s["prix"]) if s.get("prix") else "Nous consulter"}</b></li>' for s in lst)
        out += f'<div class="card rv">{icon(t["icons"][i % 4], 30)}{"<h3>" + e(g) + "</h3>" if g else ""}<ul class="list">{rows}</ul></div>'
    return out

def carte_html(groupes, t):
    """Carte à pages (une par catégorie). Sans JavaScript : toutes les pages se lisent l'une sous l'autre."""
    def lignes(lst):
        return "".join(f'<li><span>{e(s["nom"])}{"<small>" + e(s["desc"]) + "</small>" if s.get("desc") else ""}</span><i class="dots"></i><b>{e(s["prix"]) if s.get("prix") else "Nous consulter"}</b></li>' for s in lst)
    n = len(groupes); pages = ""; onglets = ""
    for i, (g, lst) in enumerate(groupes.items()):
        pages += f'<article class="card cpage{" on" if i == 0 else ""}" aria-labelledby="cp-t{i}">{icon(t["icons"][i % 4], 30)}<h3 id="cp-t{i}">{e(g)}</h3><ul class="list">{lignes(lst)}</ul></article>'
        cur = ' aria-current="true"' if i == 0 else ""
        onglets += f'<button type="button"{cur}>{e(g)}</button>'
    return (f'<div class="carte rv" data-carte role="group" aria-label="La carte, {n} pages"><div class="cp-tabs" hidden>{onglets}</div><div class="cpages">{pages}</div>'
            f'<div class="cp-pager" hidden><button type="button" class="cp-prev" aria-label="Page précédente">←</button><span class="cp-count" aria-live="polite">1 / {n}</span><button type="button" class="cp-next" aria-label="Page suivante">→</button></div></div>')

def chiffres_html(ident):
    """Chiffres clés : uniquement ceux fournis par le client (`chiffres`), jamais déduits ni inventés. Moins de 2 = rien."""
    out = ""
    for c in (ident.get("chiffres") or []):
        v = str(c.get("valeur", "")).strip(); lib = c.get("libelle")
        if not v or not lib: continue
        suf = c.get("suffixe") or ""
        final = (f"{int(v):,}".replace(",", "\u202f") if v.isdigit() else v)
        nb = (f'<span aria-hidden="true" data-to="{int(v)}">{e(final)}</span>' if v.isdigit() else f'<span aria-hidden="true">{e(final)}</span>')
        out += f'<li><b class="ch-n">{nb}<span class="ch-s" aria-hidden="true">{e(suf)}</span><span class="sr">{e(final + suf)}</span></b><span class="ch-l">{e(lib)}</span></li>'
    return f'<section class="chiffres dark" aria-label="En chiffres"><div class="wrap"><ul class="ch-liste rv">{out}</ul></div></section>' if out.count("<li>") >= 2 else ""

def proof_html(ident, t):
    typ = ident["_type"]; c1 = ident.get("couleurs", {}).get("accent", t["accent"])
    real = ident.get("realisations") or []
    if real:
        def tuile(r):
            if r.get("avant") and r.get("photo"):
                alt = e(r.get("alt", r.get("legende", "")))
                return (f'<figure class="tile ba rv"><div class="duo"><img src="{e(r["avant"])}" alt="Avant : {alt}" loading="lazy" width="600" height="400">'
                        f'<img class="apres" src="{e(r["photo"])}" alt="Après : {alt}" loading="lazy" width="600" height="400">'
                        f'<input type="range" min="0" max="100" value="50" aria-label="Comparer avant et après"><span class="lbl a">Avant</span><span class="lbl b">Après</span></div>'
                        f'<figcaption>{e(r.get("legende",""))}</figcaption></figure>')
            return None
        cards = "".join(tuile(r) or f'<figure class="tile rv">{"<img src=\"" + e(r["photo"]) + "\" alt=\"" + e(r.get("alt", r.get("legende",""))) + "\" loading=\"lazy\" width=\"600\" height=\"400\">" if r.get("photo") else ""}<figcaption>{e(r.get("legende",""))}</figcaption></figure>' for r in real)
    else:
        cards = "".join(f'<figure class="tile rv"><div class="ph">{icon(t["real_icon"], 44)}</div><figcaption>{tbd("photo réelle " + str(k) + " (accord du client avant publication)")}</figcaption></figure>' for k in (1, 2, 3))
    out = sec_head(2, t.get("proof_label", t["realisations_titre"]), e(t["realisations_titre"])) + f'<div class="grid">{cards}</div>'
    avis = ident.get("avis") or []
    out += '<h3 style="margin-top:36px">Avis clients</h3>'
    if avis:
        out += '<div class="grid">' + "".join(f'<blockquote class="card rv" style="margin:0">« {e(a["texte"])} »<br><small>{e(a.get("auteur",""))}</small></blockquote>' for a in avis) + '</div>'
    else:
        out += f'<p>{tbd("3 à 5 vrais avis reçus (avec accord), sans incitation")}</p>'
    pid = ident.get("place_id")
    out += (f'<p><a class="btn sec" href="https://search.google.com/local/writereview?placeid={e(pid)}" rel="noopener">Laisser un avis Google</a></p>' if pid
            else f'<p>{tbd("Place ID Google (bouton « Laisser un avis »)")}</p>')
    if t.get("garanties"):
        g = ident.get("garanties") or []
        out += '<h3 style="margin-top:28px">Garanties et assurances</h3>' + ("<ul>" + "".join(f"<li>{e(x)}</li>" for x in g) + "</ul>" if g else f'<p>{tbd("assurance décennale / RC pro (document fourni par le client)")}</p>')
    return out

JOURS = ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"]
def horaires_data(ident):
    """Horaires -> {jour 0-6: [[début, fin] en minutes] | "rdv"}. Un jour non renseigné ou illisible reste inconnu (pas de badge ce jour-là)."""
    out = {}
    for k, v in (ident.get("horaires") or {}).items():
        if not v: continue
        ks = [JOURS.index(x[:3]) for x in re.findall(r"[a-zé]+", k.lower()) if x[:3] in JOURS]
        if not ks: continue
        if len(ks) == 2 and re.search(r"[-–—]|\bau\b|\bà\b", k.lower()): ks = list(range(ks[0], ks[1] + 1))
        t = v.lower().replace(" ", "").replace(":", "h")
        if "ferm" in t: val = []
        elif "rendez" in t or "rdv" in t: val = "rdv"
        else:
            val = [[int(a) * 60 + int(b or 0), int(c) * 60 + int(d or 0)] for a, b, c, d in re.findall(r"(\d{1,2})h(\d{2})?(?:-|–|—|à|a)(\d{1,2})h?(\d{2})?", t)]
            if not val: continue
        for j in ks: out[j] = val
    return out

def ouvert_html(ident):
    h = horaires_data(ident)
    return f"<p class=\"ouvert\" data-h='{json.dumps(h)}' hidden></p>" if h else ""

def wa_link(ident):
    w = digits(ident.get("whatsapp"))
    if not w: return ""
    if w.startswith("0"): w = "33" + w[1:]
    return "https://wa.me/" + w.lstrip("+")

def champs_html(ident, t):
    out = ""
    srv = [s_["nom"] for s_ in (ident.get("services") or []) if s_.get("nom")]
    for c in t.get("champs", []):
        if c == "prestation" and srv:
            out += '<div><label for="prestation">Prestation</label><select id="prestation" name="prestation"><option value="">Choisir…</option>' + "".join(f"<option>{e(x)}</option>" for x in srv) + "<option>Autre</option></select></div>"
        elif c == "commune" and ident.get("zone"):
            out += '<div><label for="commune">Commune du chantier</label><select id="commune" name="commune"><option value="">Choisir…</option>' + "".join(f"<option>{e(x)}</option>" for x in ident["zone"]) + "<option>Autre</option></select></div>"
        elif c in ("date", "retrait"):
            out += f'<div><label for="date">{"Jour de retrait" if c == "retrait" else "Date souhaitée"}</label><input id="date" name="date" type="date"></div>'
        elif c == "activite" and srv:
            out += '<div><label for="activite">Activité qui vous intéresse</label><select id="activite" name="activite"><option value="">Choisir…</option>' + "".join(f"<option>{e(x)}</option>" for x in srv) + "<option>Je ne sais pas encore</option></select></div>"
        elif c == "motif":
            out += '<div><label for="motif">Vous souhaitez</label><select id="motif" name="motif"><option>Avoir des informations</option><option>Essayer une séance</option><option>Adhérer</option><option>Devenir bénévole</option></select></div>'
        elif c == "heure":
            out += '<div><label for="heure">Heure souhaitée</label><input id="heure" name="heure" type="time"></div>'
        elif c == "couverts":
            out += '<div><label for="couverts">Nombre de personnes</label><input id="couverts" name="couverts" type="number" min="1" max="99" inputmode="numeric"></div>'
    return out

def menu_html(ident):
    m = ident.get("menu_du_jour") or {}
    plats = [p for p in (m.get("plats") or []) if p]
    if not plats: return ""
    return (f'<div class="card menu-jour rv" style="margin-bottom:22px">{icon("fork", 30)}<h3>{e(m.get("titre") or "Menu du jour")}</h3>'
            + (f'<small>{e(m["date"])}</small>' if m.get("date") else "") + "<ul>" + "".join(f"<li>{e(p)}</li>" for p in plats) + "</ul>"
            + (f'<div class="prix">{e(m["prix"])}</div>' if m.get("prix") else "") + "</div>")

def hours_html(ident):
    h = {j: v for j, v in (ident.get("horaires") or {}).items() if v}
    if not h: return f'<p>{tbd("horaires")}</p>'
    return "<table>" + "".join(f"<tr><td><b>{e(j)}</b></td><td>{e(v)}</td></tr>" for j, v in h.items()) + "</table>"

def faq_html(ident, t):
    rep = ident.get("faq") or {}
    out = ""
    for q in t["faq"]:
        a = rep.get(q)
        out += f'<details class="rv"><summary>{e(q)}</summary><p>{e(a) if a else tbd("réponse à « " + q + " »")}</p></details>'
    for q, a in rep.items():
        if q not in t["faq"]: out += f'<details class="rv"><summary>{e(q)}</summary><p>{e(a)}</p></details>'
    return out

def analytics_tag(ident):
    """Mesure d'audience SANS cookie (pas de bannière). Fiche : analytics {fournisseur: cloudflare|plausible|umami, ...}. Vide = aucun traceur."""
    a = ident.get("analytics") or {}
    f = (a.get("fournisseur") or "").lower()
    if not f: return ""
    if f == "cloudflare" and a.get("token"): return f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{e(a["token"])}"}}\'></script>'
    if f == "plausible" and a.get("domaine"): return f'<script defer data-domain="{e(a["domaine"])}" src="https://plausible.io/js/script.js"></script>'
    if f == "umami" and a.get("script") and a.get("id"): return f'<script defer src="{e(a["script"])}" data-website-id="{e(a["id"])}"></script>'
    TBD_LIST.append("analytics : identifiant du compte de mesure d'audience (cloudflare: token · plausible: domaine · umami: script + id)")
    return ""

def page(ident, t, title, desc, body, extra_head="", canonical=""):
    url = ident.get("url_site", "")
    og = ""
    if url:
        og = f'<meta property="og:url" content="{e(url + "/" + canonical)}">'
        if ident.get("_og"): og += f'<meta property="og:image" content="{e(url)}/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{f'<link rel="canonical" href="{e(url + "/" + canonical)}">' if url else ''}
<link rel="icon" href="favicon.svg" type="image/svg+xml"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_FR">{og}<meta name="theme-color" content="{t["dark_bg"]}">
<style>{build_css(t, ident)}</style>{extra_head}{analytics_tag(ident)}</head><body>{body}{JS}{JS_CARTE if 'data-carte' in body else ''}{JS_CHIFFRES if 'data-to=' in body else ''}</body></html>'''

def header(ident, t, tel, nav=True):
    n = ""
    if nav:
        n = f'<nav class="main" aria-label="Navigation"><a href="index.html#services">{e(t["services_titre"])}</a><a href="index.html#preuve">{e(t["realisations_titre"])}</a><a href="index.html#contact">Contact</a></nav>'
    sous = f'<small>{e(ident["activite"])}</small>' if ident.get("activite") else ""
    bur = mm = ""
    if nav:
        bur = '<button class="burger" type="button" aria-expanded="false" aria-controls="menu-mobile" aria-label="Ouvrir le menu"><i></i><i></i><i></i></button>'
        mm = f'<div class="menu-mobile" id="menu-mobile" hidden><a href="index.html#services">{e(t["services_titre"])}</a><a href="index.html#preuve">{e(t["realisations_titre"])}</a><a href="index.html#contact">Contact</a></div>'
    return f'<a class="skip" href="#main">Aller au contenu</a><header class="top"><div class="wrap"><a class="brand" href="index.html">{logo(ident, t)}<span><b>{e(ident.get("nom","[Nom]"))}</b>{sous}</span></a>{n}<a class="btn" href="tel:{tel}">Appeler</a>{bur}</div>{mm}</header>'

def footer(ident):
    return f'<footer><div class="wrap"><p><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a></p><p>© {date.today().year} {e(ident.get("nom_legal") or ident.get("nom",""))}</p></div></footer>'

def build_index(ident, t):
    typ = ident["_type"]; nom = ident.get("nom"); tel = digits(ident.get("telephone"))
    activite = ident.get("activite"); ville = ident.get("ville")
    def mots(txt, em_last=True):
        # *mot* ou *plusieurs mots* = mis en valeur (italique/couleur) ; sans astérisque : le dernier mot
        w = txt.split(); out = []; marque = "*" in txt; on = False
        for i, x in enumerate(w):
            if x.startswith("*"): on = True
            fin = x.endswith("*") and len(x) > 1 or (x == "*" and on)
            mot = x.strip("*")
            em = on if marque else (em_last and i == len(w) - 1)
            if fin: on = False
            if not mot: continue
            inner = f"<em>{e(mot)}</em>" if em else e(mot)
            out.append(f'<span class="m"><span style="--i:{i}">{inner}</span></span>')
        return " ".join(out)
    if ident.get("accroche"):
        h1 = mots(ident["accroche"])
    elif activite and ville:
        h1 = mots(f"{activite} à {ville}")
    else:
        h1 = tbd("activité + ville")
    graine = int(hashlib.md5((nom or "").encode()).hexdigest(), 16)
    variante = ident.get("variante_accueil") or ["split", "plein", "centre"][graine % 3]
    if variante not in ("split", "plein", "centre"): sys.exit("variante_accueil doit être split, plein ou centre")
    ident["_variante"] = variante
    items = [s_["nom"] for s_ in (ident.get("services") or []) if s_.get("nom")] + list(ident.get("zone") or [])
    items = list(dict.fromkeys(items))[:8]
    marquee = (f'<div class="marquee" aria-hidden="true"><div class="piste">' + "".join(f"<span>{e(x)}</span>" for x in items * 2) + "</div></div>") if len(items) >= 3 else ""

    tel_aff = e(ident["telephone"]) if ident.get("telephone") else tbd("téléphone")
    telhref = f"tel:{tel}" if tel else "#contact"
    reass = []
    if ident.get("annees"): reass.append(e(ident["annees"]))
    if ident.get("zone"): reass.append("Zone : " + e(", ".join(ident["zone"])))
    if ident.get("delai_reponse"): reass.append(e(ident["delai_reponse"]))
    if ident.get("devis_gratuit") is True: reass.append("Devis gratuit")
    reass_html = "".join(f'<span>{icon("check", 18)}{r}</span>' for r in reass) or f'<span>{tbd("une ligne de réassurance vraie (zone, ancienneté, garantie, délai)")}</span>'
    cta_label = ident.get("cta_libelle") or t["cta"]; cta_link = ident.get("reservation_url") or t["cta_link"]
    wa = wa_link(ident); ouv = ouvert_html(ident)
    wa_btn = f'<a class="btn sec" href="{e(wa)}" rel="noopener">{icon("chat", 18)} WhatsApp</a>' if wa else ""
    bar2 = (f'<a class="btn sec" href="{e(wa)}" rel="noopener">WhatsApp</a>' if wa else
            f'<a class="btn sec" href="{e(ident["reservation_url"])}" rel="noopener">{e(cta_label)}</a>' if ident.get("reservation_url") else "")
    sous = e(ident["distinction"]) if ident.get("distinction") else tbd("une phrase vraie qui distingue le client")
    adresse = e(ident["adresse"]) if ident.get("adresse") else tbd("adresse")
    itin = f'<a href="https://www.openstreetmap.org/search?query={e((ident.get("adresse") or "").replace(" ","+"))}" rel="noopener">Itinéraire / voir sur la carte</a>' if ident.get("adresse") else ""
    mail = f'<a href="mailto:{e(ident["email"])}">{e(ident["email"])}</a>' if ident.get("email") else tbd("e-mail")
    photos_field = '<div><label for="photos">Photos (facultatif)</label><input id="photos" name="photos" type="file" accept="image/*" multiple></div>' if t["photos"] else ""
    reseaux = "".join(f'<a href="{e(u)}" rel="noopener">{e(k.capitalize())}</a> ' for k, u in (ident.get("reseaux") or {}).items())
    etapes = "".join(f'<li class="rv"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t["etapes"])
    c = ident.get("couleurs", {})
    visual = (f'<img src="{e(ident["photo_accueil"])}" alt="{e(ident.get("photo_accueil_alt", "Photo de " + (nom or "l\'entreprise")))}" width="800" height="600" fetchpriority="high">'
              if ident.get("photo_accueil") else illus(t["illus"], c.get("accent", t["accent"]), t.get("illus_c2") or c.get("principale", t["main"])))
    badge = f'<div class="badge">{e(ident["badge"])}</div>' if ident.get("badge") else ""
    bandeau = f'<div class="band">{e(ident["bandeau"])}</div>' if ident.get("bandeau") else ""
    decoupe = str(ident.get("decoupe") or "").lower()
    if decoupe not in ("", "oblique"): sys.exit("decoupe doit être vide ou « oblique »")
    hero_cls = ("hero dark" if (t["hero_dark"] or variante == "plein") else "hero") + " v-" + variante + (" dec-ob" if decoupe else "")
    ld = {"@context": "https://schema.org", "@type": ident.get("ld_type") or t["ld"], "name": nom or "", "telephone": ident.get("telephone", ""),
          "areaServed": ident.get("zone", []), "url": ident.get("url_site", "")}
    if ident.get("adresse"): ld["address"] = {"@type": "PostalAddress", "streetAddress": ident["adresse"], "addressLocality": ville or ""}
    if ident.get("reseaux"): ld["sameAs"] = list(ident["reseaux"].values())
    if ident.get("url_site") and ident.get("_og"): ld["image"] = ident["url_site"] + "/og-image.png"
    hz = {j: v for j, v in (ident.get("horaires") or {}).items() if v}
    if hz: ld["openingHours"] = [f"{j} {v}" for j, v in hz.items()]
    ld = {k: v for k, v in ld.items() if v not in ("", [], None)}
    title = f"{activite} à {ville} | {nom}" if (activite and ville and nom) else "TITRE à compléter"
    desc = f"{activite} à {ville} : {ident.get('distinction','')}".strip()[:155] if (activite and ville) else "Description à compléter"
    sep = f'<div class="sep {t["divider"]}" aria-hidden="true"></div>'
    body = f'''{bandeau}{header(ident, t, tel)}
<main id="main">
<section class="{hero_cls}"><div class="lum" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div><div class="wrap"><div class="txt"><div class="eyebrow">{e(activite) if activite else "Métier"}{" · " + e(ville) if ville else ""}</div><h1>{h1}</h1><p class="lead">{sous}</p>
<div class="cta-row"><a class="btn" href="{e(cta_link)}">{e(cta_label)}</a><a class="btn sec" href="{telhref}">{icon("phone", 18)} {tel_aff}</a>{wa_btn}</div>
<div class="reass">{reass_html}</div>{ouv}</div><div class="visual">{visual}{badge}</div></div></section>{marquee or sep}{chiffres_html(ident)}
<section id="services"><div class="wrap">{sec_head(1, t["services_titre"], e(t["services_titre"]))}{menu_html(ident)}<div class="grid">{services_html(ident, t)}</div></div></section>
<section id="preuve" class="{'dark' if t['proof_dark'] else ''}"><div class="wrap">{proof_html(ident, t)}</div></section>
<section id="etapes"><div class="wrap">{sec_head(3, "Déroulé", "Comment ça se <em>passe</em>")}<ol class="steps">{etapes}</ol></div></section>
<section id="contact" class="dark"><div class="wrap">{sec_head(4, "Contact", "Nous <em>contacter</em>")}<div class="grid"><div class="rv">
<p>{icon("pin", 20)} <b>Adresse</b><br>{adresse}<br>{itin}</p><p>{icon("phone", 20)} <b>Téléphone</b><br><a href="{telhref}">{tel_aff}</a>{f'<br><a href="{e(wa)}" rel="noopener">Écrire sur WhatsApp</a>' if wa else ""}</p><p><b>E-mail</b><br>{mail}</p><p>{reseaux}</p><h3>Horaires</h3>{ouv.replace('class="ouvert"', 'class="ouvert" style="margin:0 0 12px"')}{hours_html(ident)}</div>
<div class="rv"><h3>Écrivez-nous</h3>
<form name="demande" method="POST" action="merci.html" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data"><input type="hidden" name="form-name" value="demande">
<p class="honey"><label>Ne pas remplir <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div><label for="nom">Votre nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div><label for="tel">Votre téléphone</label><input id="tel" name="telephone" type="tel" autocomplete="tel" required></div>
<div><label for="besoin">{e(t["besoin"])}</label><textarea id="besoin" name="message" rows="4" required></textarea></div>{champs_html(ident, t)}{photos_field}
<button class="btn" type="submit">{e(cta_label)}</button>
<small>Vos données servent uniquement à répondre à votre demande. <a href="confidentialite.html">En savoir plus</a></small></form></div></div></div></section>
<section id="faq"><div class="wrap">{sec_head(5, "FAQ", "Questions <em>fréquentes</em>")}{faq_html(ident, t)}</div></section>
</main>{footer(ident)}
<div class="callbar"><a class="btn" href="{telhref}">{"Appeler" if bar2 else "Appeler " + tel_aff}</a>{bar2}</div>'''
    return page(ident, t, title, desc, body, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>')

def build_legal(ident, t):
    nl = val(ident, "nom_legal", "nom légal"); siret = val(ident, "siret", "SIRET"); st = val(ident, "statut", "statut juridique")
    adr = val(ident, "adresse", "adresse"); mail = val(ident, "email", "e-mail"); tel = val(ident, "telephone", "téléphone")
    heb = e(ident.get("hebergeur") or "Netlify, Inc.")
    mediateur = f'<h2>Médiateur de la consommation</h2><p>{val(ident, "mediateur", "médiateur de la consommation (à vérifier : obligatoire pour les ventes aux particuliers)")}</p>'
    body = f'''{header(ident, t, digits(ident.get("telephone")), nav=False)}<main id="main"><section><div class="wrap"><h1>Mentions légales</h1>
<h2>Éditeur</h2><p>{nl}<br>{st}<br>SIRET : {siret}<br>{adr}<br>{tel} · {mail}</p>
<h2>Directeur de la publication</h2><p>{val(ident, "directeur_publication", "directeur de la publication")}</p>
<h2>Hébergeur</h2><p>{heb}</p>
<h2>Conception</h2><p>Site conçu par IL4N STUDIO, Sarrians.</p>{mediateur}</div></section></main>{footer(ident)}'''
    return page(ident, t, "Mentions légales", "Mentions légales", body, canonical="mentions-legales.html")

def build_privacy(ident, t):
    body = f'''{header(ident, t, digits(ident.get("telephone")), nav=False)}<main id="main"><section><div class="wrap"><h1>Politique de confidentialité</h1>
<p>Les informations saisies dans le formulaire (nom, téléphone, message, photos éventuelles) servent uniquement à répondre à votre demande. Elles ne sont ni vendues ni cédées.</p>
<p>Durée de conservation : {val(ident, "duree_conservation", "durée de conservation des demandes")}.</p>
<p>Vous pouvez demander l'accès, la rectification ou la suppression de vos données en écrivant à {val(ident, "email", "e-mail")}.</p>
<p>Ce site n'utilise pas de cookie de suivi.{" Une mesure d'audience anonyme, sans cookie et sans donnée personnelle, est utilisée pour connaître la fréquentation du site." if (ident.get("analytics") or {}).get("fournisseur") else ""}</p></div></section></main>{footer(ident)}'''
    return page(ident, t, "Confidentialité", "Politique de confidentialité", body, canonical="confidentialite.html")

def build_404(ident, t):
    body = f'''{header(ident, t, digits(ident.get("telephone")), nav=False)}<main id="main"><section><div class="wrap"><h1>Page introuvable</h1><p>Cette page n'existe pas ou a été déplacée.</p><p><a class="btn" href="/">Retour à l'accueil</a></p></div></section></main>{footer(ident)}'''
    return page(ident, t, "Page introuvable", "Page introuvable", body)

def build_merci(ident, t):
    body = f'''{header(ident, t, digits(ident.get("telephone")), nav=False)}<main id="main"><section><div class="wrap"><h1>Merci, votre demande est bien partie.</h1><p>{e(ident.get("delai_reponse") or "Nous vous répondons dès que possible.")}</p><p><a class="btn" href="index.html">Retour au site</a></p></div></section></main>{footer(ident)}'''
    return page(ident, t, "Demande envoyée", "Demande envoyée", body)

def make_og(ident, t, out):
    """Image de partage 1200x630 (Facebook, WhatsApp…). Nécessite Pillow + fontTools ; sinon reste « à compléter »."""
    if ident.get("og_image"):
        shutil.copy(ident["og_image"], os.path.join(out, "og-image.png")); return True
    try:
        from PIL import Image, ImageDraw, ImageFont
        from fontTools.ttLib import TTFont
        import tempfile
    except ImportError:
        return False
    def font(fn, size):
        tt = TTFont(os.path.join(HERE, "assets", "fonts", fn + ".woff2")); tt.flavor = None
        p = os.path.join(tempfile.gettempdir(), fn + ".ttf"); tt.save(p)
        return ImageFont.truetype(p, size)
    head = [x for x in t["fonts"] if x[0] == t["head"] and not x[3:]][-1][2]
    body = [x for x in t["fonts"] if x[0] == t["body"]][0][2]
    cc = ident.get("couleurs", {}); acc = t["dacc"] if t.get("dacc_fixed") else cc.get("accent", t["dacc"])
    img = Image.new("RGB", (1200, 630), t["dark_bg"]); d = ImageDraw.Draw(img)
    d.rectangle([0, 600, 1200, 630], fill=acc); d.rectangle([80, 150, 200, 156], fill=acc)
    nom = ident.get("nom") or ""; sub = " · ".join(x for x in (ident.get("activite"), ident.get("ville")) if x)
    size = 96
    while size > 40 and d.textlength(nom.upper() if t["upper"] else nom, font=font(head, size)) > 1040: size -= 6
    d.text((80, 190), nom.upper() if t["upper"] else nom, font=font(head, size), fill="#ffffff")
    d.text((80, 190 + size + 30), sub, font=font(body, 40), fill=acc)
    if ident.get("telephone"): d.text((80, 500), ident["telephone"], font=font(body, 36), fill="#ffffff")
    img.save(os.path.join(out, "og-image.png"), optimize=True)
    return True

def _compress(src, ident_path, out, dest_name, maxpx):
    """Copie une photo locale dans assets/ en la compressant (JPEG ~78). Renvoie le nouveau chemin ou None."""
    if not src or src.startswith(("http://", "https://")): return src
    for c in (os.path.join(os.path.dirname(os.path.abspath(ident_path)), src), os.path.join(out, src), src):
        if os.path.isfile(c): break
    else:
        TBD_LIST.append(f"photo introuvable : {src}"); return None
    try:
        from PIL import Image, ImageOps
    except ImportError:
        print("ATTENTION Pillow absent : photo copiée sans compression"); shutil.copy(c, os.path.join(out, "assets", os.path.basename(c)))
        return "assets/" + os.path.basename(c)
    im = ImageOps.exif_transpose(Image.open(c)).convert("RGB"); im.thumbnail((maxpx, maxpx))
    dest = os.path.join(out, "assets", dest_name); before = os.path.getsize(c)
    im.save(dest, "JPEG", quality=78, optimize=True, progressive=True)
    print(f"Photo {dest_name} : {before//1024} Ko → {os.path.getsize(dest)//1024} Ko")
    return "assets/" + dest_name

def prepare_photo(ident, ident_path, out):
    """Photos d'accueil et de réalisations : compressées automatiquement (une photo lourde fait chuter la vitesse mobile)."""
    lg = ident.get("logo")
    if lg and not lg.startswith(("http://", "https://")):
        for c in (os.path.join(os.path.dirname(os.path.abspath(ident_path)), lg), lg):
            if os.path.isfile(c):
                dest = "assets/logo" + os.path.splitext(c)[1]; shutil.copy(c, os.path.join(out, dest))
                ident["logo"] = dest; ident["_logo_file"] = c; break
        else:
            TBD_LIST.append(f"logo introuvable : {lg}"); ident.pop("logo")
    if ident.get("photo_accueil"):
        ident["photo_accueil"] = _compress(ident["photo_accueil"], ident_path, out, "accueil.jpg", 1600)
    for i, r in enumerate(ident.get("realisations") or []):
        if r.get("photo"): r["photo"] = _compress(r["photo"], ident_path, out, f"realisation-{i+1}.jpg", 1200)
        if r.get("avant"): r["avant"] = _compress(r["avant"], ident_path, out, f"realisation-{i+1}-avant.jpg", 1200)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    livraison = "--livraison" in sys.argv
    if len(args) != 2: sys.exit(__doc__)
    ident = json.load(open(args[0], encoding="utf-8"))
    typ = TYPES.get(str(ident.get("type", "")).lower())
    if not typ: sys.exit("type doit être l'un de : " + ", ".join(sorted(set(TYPES))))
    ident["_type"] = typ; t = THEMES[typ]
    graine = int(hashlib.md5((ident.get("nom") or "").encode()).hexdigest(), 16)
    style = str(ident.get("style") or STYLE_DEFAUT[typ]).lower()
    if style not in STYLES: sys.exit("style doit être l'un de : " + ", ".join(STYLES))
    t = dict(t, **{k: STYLES[style][k] for k in VISUEL if k in STYLES[style]}); ident["_style"] = style
    print(f"Style de maquette : {style}")
    t = marque.palette(ident, t, graine)
    out = args[1]; os.makedirs(out + "/assets/fonts", exist_ok=True)
    for fam, w, fn, *st in t["fonts"]:
        shutil.copy(os.path.join(HERE, "assets", "fonts", fn + ".woff2"), os.path.join(out, "assets", "fonts", fn + ".woff2"))
    shutil.copy(os.path.join(HERE, "assets", "fonts", "LICENCES.txt"), os.path.join(out, "assets", "fonts", "LICENCES.txt"))
    prepare_photo(ident, args[0], out)
    ident["_og"] = bool(ident.get("nom")) and make_og(ident, t, out)
    if not ident["_og"]: TBD_LIST.append("image de partage og-image 1200×630 (nom manquant ou Pillow absent)")
    files = {"index.html": build_index(ident, t), "mentions-legales.html": build_legal(ident, t),
             "confidentialite.html": build_privacy(ident, t), "merci.html": build_merci(ident, t), "404.html": build_404(ident, t)}
    for n, c in files.items(): open(os.path.join(out, n), "w", encoding="utf-8").write(c)
    cc = ident.get("couleurs", {})
    nom = (ident.get("nom") or "?").strip(); words = [w for w in re.split(r"[\s'’\-&]+", nom) if w and w[0].isalnum()]
    letters = e("".join(w[0] for w in words[:2]).upper() or "?")
    open(os.path.join(out, "favicon.svg"), "w").write(marque.monogramme(ident, t, size=64) if not ident.get("logo") else f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{cc.get("accent", t["accent"])}"/><text x="32" y="43" font-size="30" text-anchor="middle" fill="{t["oncta"]}" font-family="Arial" font-weight="700">{letters}</text></svg>')
    if str(ident.get("_logo_file", "")).endswith(".svg"): shutil.copy(ident["_logo_file"], os.path.join(out, "favicon.svg"))
    open(os.path.join(out, "_headers"), "w").write("/*\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n  X-Content-Type-Options: nosniff\n  Content-Security-Policy: frame-ancestors 'self'\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n")
    url = ident.get("url_site", "")
    open(os.path.join(out, "robots.txt"), "w").write("User-agent: *\nAllow: /\n" + (f"Sitemap: {url}/sitemap.xml\n" if url else ""))
    if url:
        open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{url}/{p}</loc></url>" for p in ["", "mentions-legales.html", "confidentialite.html"]) + "</urlset>")
    else: TBD_LIST.append("url_site (sitemap.xml + canonical)")
    # identité de marque : dossier à côté du site (ne pas déployer)
    mdir = out.rstrip("/\\") + "-marque"; os.makedirs(os.path.join(mdir, "fonts"), exist_ok=True)
    for fam, w, fn, *st in t["fonts"]:
        shutil.copy(os.path.join(HERE, "assets", "fonts", fn + ".woff2"), os.path.join(mdir, "fonts", fn + ".woff2"))
    shutil.copy(os.path.join(HERE, "assets", "fonts", "LICENCES.txt"), os.path.join(mdir, "fonts", "LICENCES.txt"))
    marque.charte(ident, t, [icon(n, 64) for n in t["icons"]], mdir)
    exp = os.path.join(HERE, "marque-export.js")
    if shutil.which("node") and os.path.exists(exp):
        import subprocess
        r = subprocess.run(["node", exp, os.path.abspath(mdir)], capture_output=True, text=True)
        print(r.stdout.strip() or ("ATTENTION export PNG/PDF : " + r.stderr.strip()[-300:]))
    print(f"Identité de marque dans {mdir} ({ident.get('_palette_source')})")
    uniq = list(dict.fromkeys(TBD_LIST))
    open(os.path.join(out, "A_COMPLETER.md"), "w", encoding="utf-8").write("# À compléter avant livraison\n(Ce fichier ne doit PAS être déployé : le supprimer du dossier avant le glisser-déposer.)\n\n" + "".join(f"- [ ] {x}\n" for x in uniq) + "\n- [ ] Photo d'accueil réelle (`photo_accueil`) et logo du client (`logo`) si il en a\n- [ ] Identité de marque (dossier `<sortie>-marque/`) : faire valider logo et couleurs par le client avant livraison ; ce dossier ne se déploie pas, il se remet au client\n- [ ] Tests : formulaire reçu en vrai, téléphone, Lighthouse mobile ≥ 90, captures 390 px et 1280 px, grille de docs/CONVERSION-SITES.md §8\n")
    print(f"Site généré dans {out} : {len(uniq)} point(s) à compléter (voir A_COMPLETER.md).")
    if livraison and uniq:
        sys.exit("--livraison refusé : des « à compléter » restent. Corrige l'identité puis régénère.")

if __name__ == "__main__": main()
