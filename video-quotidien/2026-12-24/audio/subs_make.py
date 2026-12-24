# Sous-titres automatiques : mots horodatés Whisper (audio/vo.wav.words.json) -> subs.js
# Plus aucun réglage manuel par vidéo (l'ancien SIZES à refaire chaque jour était une source de bugs).
# Découpage inspiré de purffle-shorts / claude-shorts-skills (MIT) : 2-3 mots, jamais finir sur « le / de / et… »,
# coupure aux virgules et aux pauses, jamais un mot seul sauf fin de phrase. Chaque mot a son horaire (`a`)
# pour que le mot s'allume au moment où il est dit.
# Usage : python3 subs_make.py   (depuis n'importe où ; écrit ../subs.js et affiche les groupes)
import json, os, re

FILM = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
words = json.load(open(f"{FILM}/audio/vo.wav.words.json"))
# Corrections d'orthographe selon le script (Whisper écrit « fin » pour « faim », « carte » pour « cartes »…)
FIX = {"ligne": "ligne ?", "horaire": "horaires", "25€": "25 €", "bank": "banque", "instagram": "Instagram", "flous": "floues", "59€": "59 €", "fin": "faim", "ferai": "ferais", "fête": "fêtes", "remises": "remise", "39€": "39 €", "129€": "129 €", "euros.": "euros.", "écuivez": "Écrivez", "écrivais": "Écrivez", "261€": "261 €", "16€": "16 €", "écuvez": "Écrivez", "écuivez": "Écrivez", "16": "16"}
KEYS = {"fermé", "horaires", "bleu", "orange", "logo", "banque", "chantier", "couleur", "tout", "25", "instagram", "envie", "floues", "couleurs", "change", "visuels", "59", "fêtes", "jours", "infos", "pro", "remise", "décembre", "flou", "pro", "net", "grand", "faim", "effet", "plaquette", "privé", "prix", "euros", "gratuit", "validez", "payer", "client", "simple", "message", "jour"}
KEY_NUMBERS = re.compile(r"^\d+")                     # les prix sont toujours en doré
GLUE = {"le", "la", "les", "l'", "un", "une", "de", "du", "des", "d'", "et", "ou", "à", "au", "aux", "en", "sur", "vos", "votre",
        "mon", "ma", "mes", "ton", "ta", "tes", "ce", "cet", "cette", "ces", "que", "qui", "pour", "avec", "dans", "par", "ne", "se", "je", "il", "elle", "on",
        "est", "sont", "fait", "a", "ont", "pas", "plus", "très", "même", "si", "comme", "alors", "mais"}   # + mots qui appellent leur suite
MAX_CHARS, SAFE_GAP = 24, 0.30

def clean(w):
    base = w.strip().strip(",.!?…:;")
    punct = w.strip()[len(base):] if w.strip().startswith(base) else ""
    fixed = FIX.get(base.lower(), FIX.get(base, base))
    return fixed + punct

# Whisper écrit « Fermez » pour « Fermé » (même son) : 2e phrase corrigée d'après le script
words = [[("Fermé" if w.strip().startswith("Fermez") else w), a, b] for w, a, b in words]
toks = []
for w, a, b in words:
    w = clean(w)
    if not w.strip(" ?!.,…:;"): continue   # « ? » isolé de Whisper : jamais affiché (les phrases sont coupées par le script)
    if w.startswith("-") and toks: toks[-1][0] += "‑" + w[1:]; toks[-1][2] = b; continue   # « écrivez » + « -moi »
    if w[:1] == "%" and toks: toks[-1][0] += " " + w; toks[-1][2] = b; continue   # « 20 » + « % »
    if w[:1] in "'’" and toks: toks[-1][0] += "’" + w[1:]; toks[-1][2] = b; continue   # « m » + « 'envoyez » -> « m’envoyez »
    toks.append([w, a, b])

# « deux cent soixante et un » : Whisper écrit « 260 et 1€ » -> « 261 € » (un seul mot, une seule fenêtre)
i = 0
while i + 2 < len(toks):
    if toks[i][0] in ("260", "160") and toks[i + 1][0].lower() == "et" and toks[i + 2][0].lower().startswith("1"):
        toks[i:i + 3] = [["261 €", toks[i][1], toks[i + 2][2]]]
        if i > 0 and toks[i - 1][0].lower() == "de": toks[i - 1][2] = toks[i][2]; toks[i - 1:i + 1] = [["261 €", toks[i - 1][1], toks[i][2]]]   # « de 160 » -> « 261 € »
    i += 1

def end_punct(t): return bool(re.search(r"[.!?…:;]$", t[0]))
def soft_punct(t): return t[0].endswith(",")

# 1) phrases : fin de phrase ponctuée, longue pause, ou début d'une ligne du script (SCRIPT=chemin, une phrase par ligne)
NW = {"vingt": "20", "quatorze": "14", "trente": "30", "seize": "16", "cinq": "5", "trois": "3", "un": "1"}
def nrm(x): x = x.lower().strip(" ,.!?…:;'’-%€"); return NW.get(x, x)
heads = []
if os.environ.get("SCRIPT"):
    heads = [nrm(l.split()[0]) for l in open(os.environ["SCRIPT"]).read().splitlines() if l.strip()][1:]
starts, h = set(), 0
for i, t in enumerate(toks):
    if h < len(heads) and i > 0 and nrm(t[0].split("’")[0].split()[0]) == heads[h]: starts.add(i); h += 1
sentences, cur = [], []
for i, t in enumerate(toks):
    cur.append(t)
    gap = (toks[i + 1][1] - t[2]) if i + 1 < len(toks) else 9
    if end_punct(t) or gap > 0.6 or (i + 1) in starts: sentences.append(cur); cur = []
if cur: sentences.append(cur)

# 2) chaque phrase est découpée au meilleur endroit (programmation dynamique, coût le plus bas)
def chunk_cost(seg, gap_after, is_last):
    n = len(seg); chars = sum(len(x[0]) + 1 for x in seg) - 1
    if chars > MAX_CHARS: return None
    c = {1: 2.5, 2: 0.5, 3: 0.0, 4: 1.0}.get(n)
    if c is None: return None
    if n == 1 and (is_last or end_punct(seg[0])): c = 0.8                  # un mot seul n'est correct qu'en fin de phrase
    if not is_last and seg[-1][0].strip(",.!?…:;").lower() in GLUE: c += 3  # ne jamais finir sur un mot-outil
    if not is_last and (soft_punct(seg[-1]) or gap_after > SAFE_GAP): c -= 1 # coupure naturelle
    return c

def split(sent):
    n = len(sent); best = [None] * (n + 1); best[0] = (0.0, [])
    for j in range(1, n + 1):
        for k in range(max(0, j - 4), j):
            if best[k] is None: continue
            seg = sent[k:j]; last = j == n
            gap = (sent[j][1] - sent[j - 1][2]) if not last else 0
            c = chunk_cost(seg, gap, last)
            if c is None: continue
            tot = best[k][0] + c
            if best[j] is None or tot < best[j][0]: best[j] = (tot, best[k][1] + [seg])
    return best[n][1] if best[n] else [[t] for t in sent]

groups = [g for s in sentences for g in split(s)]

# 3) horaires : chaque groupe reste jusqu'au suivant (pas de clignotement), mot par mot
subs = []
for g in groups:
    t0 = g[0][1] - 0.05; t1 = g[-1][2] + 0.18
    ws = []
    for x in g:
        raw = x[0]; text = re.sub(r"[,.:;]$", "", raw).replace("‑", "-")
        key = bool(KEY_NUMBERS.match(text)) or re.sub(r"[^\wéèêàç%€ ]", "", raw.lower()) in KEYS
        ws.append({"w": text, "key": key, "a": round(max(t0, x[1] - 0.04), 3)})
    subs.append({"t0": round(t0, 3), "t1": round(t1, 3), "words": ws})
for a, b in zip(subs, subs[1:]): a["t1"] = min(a["t1"], b["t0"])

open(f"{FILM}/subs.js", "w").write("export const SUBS = " + json.dumps(subs, ensure_ascii=False, indent=0) + ";\n")
for s in subs: print(f"{s['t0']:6.2f}-{s['t1']:6.2f}  " + " ".join(("*" if w["key"] else "") + w["w"] for w in s["words"]))
