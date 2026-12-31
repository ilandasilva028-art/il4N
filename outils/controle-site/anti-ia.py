#!/usr/bin/env python3
"""Repère les tics « fait par IA » dans un site, un SVG ou un script. Ne juge pas la beauté.
usage : python3 anti-ia.py <fichier ou dossier>"""
import re, sys, pathlib, colorsys, html

PHRASES = ["découvrez", "bienvenue chez", "bienvenue sur", "n'hésitez pas", "votre partenaire", "sublimez",
           "au cœur de", "plus qu'un", "alliant", "pourquoi nous choisir", "expérience unique",
           "savoir-faire unique", "une équipe passionnée", "à votre écoute", "solutions sur mesure"]
POLICES = ["Inter", "Poppins", "Roboto", "Space Grotesk", "Montserrat"]

def texte_visible(s):
    s = re.sub(r"(?is)<(script|style)\b.*?</\1>|<!--.*?-->", " ", s)
    return html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("’", "'")

def violet(h):
    t, l, s = colorsys.rgb_to_hls(*(int(h[i:i+2], 16) / 255 for i in (1, 3, 5)))
    return .66 <= t <= .82 and s > .45 and .3 < l < .75

def alertes(chemin):
    s = chemin.read_text(errors="ignore")
    t, bas = texte_visible(s), texte_visible(s).lower()
    out = [f"phrase toute faite : « {p} »" for p in PHRASES if p in bas]
    if chemin.suffix in (".html", ".css", ".svg", ".js"):
        out += [f"police passe-partout : {p}" for p in POLICES
                if re.search(rf"font(-family)?\s*:[^;}}]*\b{p}\b", s)]
        if any(sum(violet(c) for c in re.findall(r"#[0-9a-fA-F]{6}", g)) for g in re.findall(r"gradient\([^;{}]*", s)):
            out.append("dégradé violet-bleu")
        if "backdrop-filter" in s: out.append("effet verre (backdrop-filter)")
    n = len(re.findall("[\U0001F300-\U0001FAFF\u2728]", t))
    if n: out.append(f"{n} emoji dans le texte visible")
    n = t.count("—")
    if n: out.append(f"{n} tiret(s) long(s)")
    return out

cible = pathlib.Path(sys.argv[1])
fichiers = [cible] if cible.is_file() else [f for f in cible.rglob("*") if f.suffix in (".html", ".css", ".svg", ".txt", ".md")]
if not fichiers: sys.exit("rien à contrôler")
total = 0
for f in sorted(fichiers):
    a = alertes(f)
    total += len(a)
    for x in a: print(f"{f} : {x}")
print(f"{total} alerte(s) sur {len(fichiers)} fichier(s)")
sys.exit(1 if total else 0)
