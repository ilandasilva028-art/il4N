# Contrôle du script AVANT de produire la vidéo (rétention). Idée reprise du « Script Doctor » de
# purffle-shorts (MIT) ; règles réécrites pour le français, la voix clonée et les vidéos il4n Studio.
# Usage : python3 outils/messages/script_lint.py <fichier>   (une phrase par ligne ; la relance commence par « > »)
# Sortie : score /100 + liste des problèmes. Code retour 1 si un problème BLOQUANT (❌) est trouvé.
import re, sys, unicodedata

def words(s):
    return re.findall(r"[\wÀ-ÿ'’-]+", s)

def plain(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

GREETING = re.compile(r"^(bonjour|salut|coucou|bienvenue|hello|aujourd.?hui|dans cette video|je suis|je m.?appelle|on va voir)\b")
FILLER = re.compile(r"\b(en fait|vraiment|tres|juste|simplement|tout simplement|globalement|clairement|du coup|genre|finalement)\b")
CTA = re.compile(r"\b(ecrivez|commentez|contactez|reservez|envoyez|demandez|dites|cliquez|appelez)\b")
NUMBER = re.compile(r"\d|\b(un|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|vingt|trente|quarante|cinquante|soixante|cent|mille)\b")
# mots que le clone de voix rate souvent
TRAPS = {"amateur": "dit « fermateur »", "redessine": "dit « redessinez-ne »", "cartisan": "« Pack Artisan » entendu « pas cartisan »",
         "artisan": "liaison « pack artisan » fragile : écrire « le pack » ou « pour artisans »", "quincaillerie": "long, souvent haché"}

def main(path):
    raw = [l.strip() for l in open(path, encoding="utf-8") if l.strip()]
    relances = [i for i, l in enumerate(raw) if l.startswith(">")]
    lines = [l.lstrip("> ").strip() for l in raw]
    text = " ".join(lines)
    n = len(words(text))
    out, penalty = [], 0
    def bad(msg, pts, block=False):
        nonlocal penalty
        penalty += pts; out.append(("❌ " if block else "⚠️  ") + msg); return block

    blocking = False
    hook = lines[0]; nh = len(words(hook))
    if nh > 8: blocking |= bad(f"Accroche de {nh} mots : au-dessus de 8, on décroche (idéal ≤ 6).", 25, True)
    elif nh > 6: bad(f"Accroche de {nh} mots : essayer ≤ 6.", 6)
    if GREETING.search(plain(hook)): blocking |= bad("L'accroche commence par une salutation : mettre la phrase la plus forte en premier.", 25, True)
    if re.search(r"\b(pas y croire|change tout|regardez bien|un secret|une astuce|decouvrez)\b", plain(hook)): bad("Accroche trop vague : montrer la chose précise, cacher ce qui lui arrive.", 15)
    if sum("?" in l for l in lines) > 2: bad("Plus de deux questions : on interroge au lieu de montrer.", 8)
    if not relances: blocking |= bad("Pas de relance : mettre « > » devant la phrase qui surprend une deuxième fois, vers 5 à 7 s.", 20, True)
    elif len(relances) > 1: bad("Plusieurs relances : en garder une.", 8)
    else:
        t = sum(len(words(l)) for l in lines[:relances[0]]) / 2.6
        if not 4 <= t <= 8: bad(f"La relance arrive vers {t:.0f} s : viser 5 à 7 s.", 10)
    if re.search(r"\b(attendez la fin|le meilleur arrive|restez jusqu)", plain(text)): bad("Fausse relance : elle ne montre rien.", 15)
    if not 24 <= n <= 40: bad(f"{n} mots : pour 12-15 s il en faut entre 24 et 40 (≈ 2,6 à 2,9 mots/s).", 12 if n > 40 or n < 20 else 5)
    for i, l in enumerate(lines, 1):
        if len(words(l)) > 9: bad(f"Phrase {i} de {len(words(l))} mots (« {l[:40]}… ») : couper, une idée par phrase, ≤ 8 mots.", 6)
    fill = FILLER.findall(plain(text))
    if len(fill) > 2: bad(f"{len(fill)} mots de remplissage ({', '.join(sorted(set(fill)))}) : les supprimer.", 5 * (len(fill) - 2))
    if not CTA.search(plain(lines[-1])) and not lines[-1].endswith("?"): blocking |= bad("La dernière phrase n'appelle à rien faire (« Écrivez-moi en privé ! »).", 20, True)
    if re.search(r"\bcommentez\b", plain(text)): blocking |= bad("« Commentez … » : appât à engagement pour Meta.", 20, True)
    reps = {}
    for w in words(plain(text)):
        if len(w) > 4 and w not in {"votre", "vous", "vos", "avant", "payer", "meme", "cartes", "logo", "parfait", "privee", "ecrivez"}: reps[w] = reps.get(w, 0) + 1
    rep = [w for w, c in reps.items() if c >= 3]
    if rep: bad(f"Mot répété 3 fois ou plus : {', '.join(rep)}.", 5)
    for w in set(words(plain(text))):
        for k, why in TRAPS.items():
            if w.startswith(k): bad(f"Mot piège pour le clone : « {w} » ({why}). Réécrire plus oral.", 4)
    if re.search(r"\d", text): bad("Chiffre écrit en chiffres : l'écrire en lettres pour la voix (« cent vingt-neuf euros »).", 4)
    score = max(0, 100 - penalty)
    print(f"Script : {n} mots, {len(lines)} phrases, accroche {nh} mots → score {score}/100")
    for o in out: print(" ", o)
    if not out: print("  ✅ Rien à signaler.")
    sys.exit(1 if blocking else 0)

if __name__ == "__main__":
    main(sys.argv[1])
