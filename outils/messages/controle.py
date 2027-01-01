#!/usr/bin/env python3
"""Contrôle un ou plusieurs messages avant envoi (tics d'IA, longueur, question, prix, lien).
usage : python3 controle.py <mail|relance|dm|linkedin|appel|reponse> <fichier texte>
« reponse » : la personne a écrit d'abord, donc prix et lien permis.
Plusieurs messages dans un fichier : les séparer par une ligne « --- ».
Ne juge pas si le message est bon : il repère seulement ce qui se compte."""
import re, sys

TICS = ["j'espère que vous allez bien", "je me permets", "je suis tombé sur", "j'adore votre", "n'hésitez pas",
        "au plaisir d'échanger", "découvrez", "visibilité", "présence en ligne", "image de marque", "sur mesure",
        "booster", "optimiser", "solution", "accompagner", "valoriser", "sublimer", "au cœur de", "imaginez",
        "je reviens vers vous", "je vous dérange", "comment allez-vous", "en quelques clics", "clé en main",
        "votre seule page", "vous n'avez pas de site", "je crée des sites", "je fais des sites"]
MOTS = {"mail": (35, 75), "relance": (10, 55), "dm": (12, 50), "linkedin": (10, 55), "appel": (20, 70), "reponse": (5, 90)}

def corps(t):
    """Le message seul : sans objet, signature, ni mention légale."""
    t = re.sub(r"(?im)^objet\s*:.*$", "", t)
    return re.split(r"(?im)^(?:bonne journée|ilan da silva|j'ai trouvé votre adresse)", t)[0].strip()

def alertes(genre, brut):
    t = brut.replace("’", "'"); c = corps(t); bas = c.lower(); out = []
    out += [f"tic : « {x} »" for x in TICS if x in bas]
    if re.search(r"\b(?:ce n'est|c'est) pas (?:un|une|du|de la|juste|seulement)\b[^.?!]{1,60}[,.:;] ?(?:c'est|mais)", bas):
        out.append("tournure « pas X, c'est Y »")
    if "—" in t or "–" in t: out.append("tiret long")
    if re.search("[\U0001F300-\U0001FAFF\u2728\u2705]", t): out.append("emoji")
    if "{" in t or "}" in t: out.append("crochet { } pas rempli")
    n, (mini, maxi) = len(re.findall(r"[\wÀ-ÿ'@-]+", c)), MOTS[genre]
    if not mini <= n <= maxi: out.append(f"{n} mots (viser {mini} à {maxi})")
    if genre == "linkedin" and len(c) > 200: out.append(f"{len(c)} signes (200 au plus, pour tenir dans une invitation)")
    if c.count("?") == 0 and genre not in ("dm", "linkedin", "reponse"): out.append("aucune question")
    if c.count("?") > (3 if genre == "reponse" else 2): out.append(f"{c.count('?')} questions")
    if genre != "reponse" and re.search(r"\d\s?(?:€|euros?)\b|\d\s?€", bas): out.append("prix au premier message")
    if genre != "reponse" and re.search(r"https?://|www\.", bas): out.append("lien au premier message")
    if genre == "mail":
        if re.search(r"^(?:bonjour[^\n]*\s+)?(?:je m'appelle|je suis|ilan|nous sommes)", bas): out.append("le mail commence par toi : commencer par lui")
        if re.search(r"(?:votre|le) (?:site|lien|page|menu|carte)[^.?!]{0,30}(?:est (?:cassé|mort|vieux|illisible|mauvais)|affiche une (?:page d')?erreur)", t.lower()): out.append("pointe une faute (surtout des « stop » chez nous) : dire ce que le client cherchait")
        if "stop" not in t.lower(): out.append("manque « stop »")
        if not re.search(r"trouvé votre adresse sur \S", t): out.append("manque la source de l'adresse")
        o = re.search(r"(?im)^objet\s*:\s*(.+)$", t)
        if not o: out.append("manque l'objet")
        elif len(o[1].split()) > 7: out.append("objet trop long (7 mots au plus)")
    return out

def reprises(msgs, taille=5):
    """Suites de 5 mots reprises d'un message à l'autre, signature mise à part."""
    vus = {}
    for i, m in enumerate(msgs):
        c = re.sub(r"(?:je m'appelle )?(?:ilan)?,? ?(?:je suis )?(?:graphiste )?à sarrians", " ", corps(m.replace("’", "'")).lower())
        for ph in re.split(r"[.?!:;\n]", c):
            w = re.findall(r"[\wÀ-ÿ'@-]+", ph)
            for k in range(len(w) - taille + 1): vus.setdefault(tuple(w[k:k + taille]), set()).add(i)
    out, pris = [], set()
    for s, q in sorted(vus.items(), key=lambda x: -len(x[1])):
        if len(q) > 1 and not (set(s) & pris): pris |= {x for x in s if len(x) > 3}; out.append((len(q), " ".join(s)))
    return out

if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in MOTS: sys.exit(__doc__)
    msgs = [m.strip() for m in re.split(r"(?m)^---\s*$", open(sys.argv[2], encoding="utf-8").read()) if m.strip()]
    if not msgs: sys.exit("rien à contrôler")
    total = 0
    for i, m in enumerate(msgs, 1):
        for a in alertes(sys.argv[1], m): total += 1; print(f"message {i} : {a}")
    debuts = [" ".join(corps(m.replace('’', "'")).split()[:6]).lower() for m in msgs]
    for d in {d for d in debuts if debuts.count(d) > 1}:
        total += 1; print(f"{debuts.count(d)} messages commencent pareil : « {d} »")
    for n, s in reprises(msgs): total += 1; print(f"{n} messages contiennent la même phrase : « {s} »")
    print(f"{total} alerte(s) sur {len(msgs)} message(s)"); sys.exit(1 if total else 0)
