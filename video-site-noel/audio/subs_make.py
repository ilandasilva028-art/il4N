# Sous-titres : mots horodatés Whisper sur audio/vo.wav -> groupes de 2-4 mots -> subs.js
# Orthographe corrigée selon le script (Whisper peut écrire « visible » pour « lisible »).
import json, os, re, sys
FILM = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
words = json.load(open(f"{FILM}/audio/vo.wav.words.json"))
FIX = {"visible": "lisible", "10%": "10 %", "261€": "261 €", "90€": "90 €", "-moi": "‑moi"}
KEYS = {"site", "gère", "lisible", "noël", "10", "%", "10 %", "261", "261 €", "290", "gestion", "90", "90 €", "gratuite", "privé", "première"}
def clean(w):
    w = w.strip(); base = w.strip(",.!?…:;")
    return FIX.get(base.lower(), FIX.get(base, w)) if base.lower() in FIX or base in FIX else w
toks = []
for w, a, b in words:
    w = clean(w)
    if w.startswith("‑") and toks: toks[-1][0] += w; toks[-1][2] = b; continue   # « écrivez » + « -moi »
    toks.append([w, a, b])
SIZES = [4, 4, 2, 3, 3, 2, 2, 1, 4, 3, 1, 3, 4, 3]   # découpage choisi à la main (sens des phrases)
groups, cur = [], []
if sum(SIZES) == len(toks):
    k = 0
    for n in SIZES: groups.append(toks[k:k + n]); k += n
    toks = []
for i, t in enumerate(toks):
    cur.append(t)
    end_punct = bool(re.search(r"[,.!?…:]$", t[0]))
    gap = (toks[i + 1][1] - t[2]) if i + 1 < len(toks) else 1
    if len(cur) >= 4 or (len(cur) >= 2 and (end_punct or gap > 0.25)) or i == len(toks) - 1:
        groups.append(cur); cur = []
subs = []
for g in groups:
    t0 = g[0][1] - 0.05; t1 = g[-1][2] + 0.18
    ws = [{"w": re.sub(r"[,.:;]$", "", x[0]).replace("‑", "-").replace("pour", "Pour") if x[0].lower().startswith("pour") and g[-1][0].lower().startswith("noël") else re.sub(r"[,.:;]$", "", x[0]).replace("‑", "-"), "key": re.sub(r"[^\wéèêàç%€ ]", "", x[0].lower()) in KEYS} for x in g]
    subs.append({"t0": round(t0, 3), "t1": round(t1, 3), "words": ws})
for a, b in zip(subs, subs[1:]):
    a["t1"] = min(a["t1"], b["t0"])
open(f"{FILM}/subs.js", "w").write("export const SUBS = " + json.dumps(subs, ensure_ascii=False, indent=0) + ";\n")
for s in subs: print(f"{s['t0']:6.2f}-{s['t1']:6.2f}", " ".join(("*" if w["key"] else "") + w["w"] for w in s["words"]))
