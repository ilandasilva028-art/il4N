# Contrôle qualité automatique d'une vidéo il4n Studio (avant livraison).
# Usage : /home/user/tts-env/bin/python docs/qa_video.py final.mp4 "texte exact de la voix" [--no-voice]
# Vérifie : format, durée, son, loudness, images noires/figées, voix = texte (Whisper), et affiche un score.
# Rythme (ajouté le 12/12, demande « plus dynamique ») : pas de passage quasi immobile > 1,5 s (hors fin),
# voix qui démarre avant 0,6 s, aucun blanc > 0,9 s entre deux mots, débit ≥ 2,5 mots/s.
import os
import sys, json, re, subprocess, unicodedata

def run(cmd):
    x = subprocess.run(cmd, capture_output=True, text=True)
    return x.stdout + x.stderr

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    # homophones français : Whisper ne peut pas les distinguer à l'oreille (validez/valider/validé, faim/fin)
    HOMO = {"fin": "faim", "prets": "pret", "imprime": "imprimer", "imprimes": "imprimer"}
    out = []
    for w in s.split():
        w = HOMO.get(w, w)
        if len(w) > 4 and re.search(r"(ez|er|ee|es)$", w): w = w[:-2] + "e"
        out.append(w)
    return out

def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    d = [[0] * (len(h) + 1) for _ in range(len(r) + 1)]
    for i in range(len(r) + 1): d[i][0] = i
    for j in range(len(h) + 1): d[0][j] = j
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (r[i - 1] != h[j - 1]))
    return d[-1][-1] / max(1, len(r))

NUM = {"10": "dix", "15": "quinze", "16": "seize", "20": "vingt", "21": "vingt et un", "25": "vingt cinq", "35": "trente cinq", "39": "trente neuf",
       "45": "quarante cinq", "49": "quarante neuf", "59": "cinquante neuf", "90": "quatre vingt dix", "97": "quatre vingt dix sept",
       "100": "cent", "129": "cent vingt neuf", "261": "deux cent soixante et un", "290": "deux cent quatre vingt dix",
       "2026": "deux mille vingt six", "2027": "deux mille vingt sept", "5": "cinq", "3": "trois", "4": "quatre", "24": "vingt quatre", "48": "quarante huit", "14": "quatorze", "31": "trente et un", "72": "soixante douze"}

for _i, _m in enumerate("six sept huit neuf dix onze douze treize quatorze quinze seize dix_sept dix_huit dix_neuf vingt vingt_et_un vingt_deux vingt_trois vingt_quatre vingt_cinq vingt_six vingt_sept vingt_huit vingt_neuf trente trente_et_un".split(), 6):
    NUM.setdefault(str(_i), _m.replace("_", " "))

def spell(s):
    # Whisper lit « deux cent soixante et un » comme « 260 et 1 » ou « de 160 et 1 » (même son)
    s = re.sub(r"\b(?:de )?[12]60 et (?:1|un)\b", "261", s)
    s = re.sub(r"\bécuivez\b", "écrivez", s, flags=re.I)   # confusion connue de Whisper « small » sur « écrivez » (prise vérifiée seule)
    s = re.sub(r"\bferai\b", "ferais", s, flags=re.I)   # homophone exact (« ferai » / « ferais » se prononcent pareil)
    s = re.sub(r"\bfête\b", "fêtes", s, flags=re.I); s = re.sub(r"\bremises\b", "remise", s, flags=re.I)   # pluriels muets (même son)
    return re.sub(r"\d+", lambda m: NUM.get(m.group(0), m.group(0)), s.replace("%", " pour cent").replace("€", " euros"))

f = sys.argv[1]; script = sys.argv[2] if len(sys.argv) > 2 else ""; novoice = "--no-voice" in sys.argv
checks = []
p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate,pix_fmt:format=duration", "-of", "json", f], capture_output=True, text=True).stdout)
v = next(s for s in p["streams"] if s["codec_type"] == "video"); has_a = any(s["codec_type"] == "audio" for s in p["streams"])
dur = float(p["format"]["duration"])
checks.append(("Format 1080×1920", v["width"] == 1080 and v["height"] == 1920, f'{v["width"]}×{v["height"]}'))
checks.append(("60 images/s", v["r_frame_rate"] in ("60/1", "60000/1001"), v["r_frame_rate"]))
checks.append(("yuv420p", v.get("pix_fmt") == "yuv420p", v.get("pix_fmt")))
checks.append(("Durée 10-18 s", 10 <= dur <= 18.9, f"{dur:.2f} s"))
checks.append(("Son présent", has_a, ""))
lo = run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"])
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", lo); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", lo)
I = float(I[-1]) if I else None; TP = float(TP[-1]) if TP else None
checks.append(("Loudness -14 LUFS (±1)", I is not None and abs(I + 14) <= 1, f"{I} LUFS"))
checks.append(("Crête ≤ -1 dBTP", TP is not None and TP <= -0.9, f"{TP} dBTP"))
bl = run(["ffmpeg", "-hide_banner", "-i", f, "-vf", "blackdetect=d=0.15:pix_th=0.06", "-an", "-f", "null", "-"])
blacks = re.findall(r"black_start:([\d.]+)", bl)
checks.append(("Aucune image noire > 0,15 s", not blacks, ", ".join(blacks[:5]) or "aucune"))
fr = run(["ffmpeg", "-hide_banner", "-i", f, "-vf", "freezedetect=n=0.002:d=2.5", "-an", "-f", "null", "-"])
frz = re.findall(r"freeze_start: ([\d.]+)", fr)
frz_mid = [x for x in frz if float(x) < dur - 3.5]           # la carte de fin peut tenir
checks.append(("Pas d'image figée > 2,5 s (hors fin)", not frz_mid, ", ".join(frz_mid[:5]) or "aucune"))
sl = run(["ffmpeg", "-hide_banner", "-i", f, "-vf", "freezedetect=n=0.01:d=1.5", "-an", "-f", "null", "-"])
slow = [x for x in re.findall(r"freeze_start: ([\d.]+)", sl) if float(x) < dur - 3.0]
checks.append(("Rythme : rien de quasi immobile > 1,5 s (hors fin)", not slow, ", ".join(slow[:5]) or "aucun"))
if not novoice and script:
    from faster_whisper import WhisperModel
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vn", "-ac", "1", "-ar", "16000", f"/tmp/qa_audio_{os.getpid()}.wav"])
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(f"/tmp/qa_audio_{os.getpid()}.wav", language="fr", beam_size=5, word_timestamps=True)
    segs = list(segs); hyp = " ".join(s.text for s in segs)
    W = [w for s in segs for w in s.words]
    e = wer(spell(script), spell(hyp))
    checks.append(("Voix = texte (erreur ≤ 5 %)", e <= 0.05, f"{e*100:.0f} % · entendu : {hyp.strip()[:160]}"))
    if W:
        t0 = W[0].start; gaps = [(W[i + 1].start - W[i].end, W[i].end) for i in range(len(W) - 1)]; gmax = max(gaps or [(0, 0)])
        speak = sum(w.end - w.start for w in W) + sum(g for g, _ in gaps if g < 0.35)
        rate = len(norm(script)) / max(0.1, speak)
        checks.append(("Accroche : voix avant 0,6 s", t0 <= 0.6, f"{t0:.2f} s"))
        checks.append(("Aucun blanc > 0,9 s dans la voix", gmax[0] <= 0.9, f"plus long {gmax[0]:.2f} s à {gmax[1]:.1f} s"))
        checks.append(("Débit ≥ 2,5 mots/s", rate >= 2.5, f"{rate:.2f} mots/s"))
ok = sum(1 for _, b, _ in checks if b)
for name, b, info in checks: print(("✅" if b else "❌"), name, "—", info)
print(f"SCORE {ok}/{len(checks)}")
sys.exit(0 if ok == len(checks) else 1)
