#!/usr/bin/env python3
"""Commerces du Vaucluse qui viennent de changer de patron (BODACC, journal officiel, gratuit, sans clé).
Usage : python3 -I outils/prospects/reprises.py [jours=60] [sortie.csv]
Chaque repreneur est vérifié au registre : opposition à la prospection = écarté. Fichier avec des noms : JAMAIS dans le dépôt (public).
Ne jamais parler au commerçant du prix de vente ni de l'ancien patron."""
import csv, datetime, json, math, re, sys, time, urllib.parse, urllib.request
B = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records?"
R = "https://recherche-entreprises.api.gouv.fr/search?"
SARRIANS = (44.083, 4.975)
METIER = re.compile(r"restau|pizz|snack|bar\b|café|brasserie|boulang|pâtiss|traiteur|coiff|beauté|esthé|onglerie|fleur|bouch|épicerie|boutique|vêtement|prêt.à.porter|garage|tabac|hôtel|salon|cave|glacier|crêp|primeur|institut|optic|librairie", re.I)
def lire(u, q):
    with urllib.request.urlopen(urllib.request.Request(u + urllib.parse.urlencode(q), headers={"User-Agent": "outil-prospects"}), timeout=40) as r: return json.load(r)
def objet(t):
    try: return json.loads(t) if isinstance(t, str) else (t or {})
    except ValueError: return {}
def liste(x): return x if isinstance(x, list) else [x] if x else []
def main():
    jours = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    auj = datetime.date.today(); debut = (auj - datetime.timedelta(days=jours)).isoformat()
    avis, p = [], 0
    while True:
        d = lire(B, {"where": f'numerodepartement="84" and familleavis="vente" and dateparution>=date\'{debut}\'', "order_by": "dateparution desc", "limit": 100, "offset": p})
        avis += d["results"]; p += 100
        if p >= d["total_count"]: break
    lignes, vus, c = [], set(), dict(metier=0, date=0, refus=0, loin=0, illisible=0)
    for a in avis:
        for e in liste(objet(a.get("listeetablissements")).get("etablissement")):
            act = e.get("activite") or ""; ad = e.get("adresse") or {}
            if not METIER.search(act) or not str(ad.get("codePostal", "")).startswith("84"): c["metier"] += 1; continue
            deb = objet(a.get("acte")).get("dateCommencementActivite") or ""
            if deb and deb < debut: c["date"] += 1; continue
            siren = re.sub(r"\D", "", (a.get("registre") or [""])[0])
            if siren in vus: continue
            vus.add(siren)
            if len(siren) != 9: c["illisible"] += 1; continue
            time.sleep(.2); r = [x for x in lire(R, {"q": siren})["results"] if x["siren"] == siren]
            if not r or r[0].get("opposition_diffusion_commerciale") or r[0].get("statut_diffusion") != "O": c["refus"] += 1; continue
            s = r[0].get("siege") or {}
            et = next((x for x in (r[0].get("matching_etablissements") or []) if x.get("code_postal") == ad.get("codePostal")), s)
            km = None
            try: km = round(math.hypot((float(et["latitude"]) - SARRIANS[0]) * 111, (float(et["longitude"]) - SARRIANS[1]) * 111 * math.cos(math.radians(44))), 1)
            except (KeyError, TypeError, ValueError): pass
            if km is not None and km > 25: c["loin"] += 1; continue
            ens = e.get("enseigne") or ", ".join(et.get("liste_enseignes") or []) or r[0].get("nom_complet")
            adr = " ".join(str(ad.get(k) or "") for k in ("numeroVoie", "typeVoie", "nomVoie", "codePostal", "ville"))
            lignes.append([deb, "ouvre bientôt" if deb > auj.isoformat() else "repris", ens, act[:80], re.sub(r"\s+", " ", adr).strip(), km, siren, a.get("url_complete")])
    lignes.sort(reverse=True)
    sortie = sys.argv[2] if len(sys.argv) > 2 else "/tmp/reprises-vaucluse.csv"
    with open(sortie, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";"); w.writerow("debut etat nom activite adresse km siren annonce".split()); w.writerows(lignes)
    print(f"{len(avis)} ventes lues, {len(lignes)} commerces gardés, écartés : {c} -> {sortie}")
main()
