#!/usr/bin/env python3
"""Commerces et artisans du Vaucluse ouverts récemment (registre public INSEE, gratuit, sans clé).
Usage : python3 -I outils/prospects/nouveaux.py [jours=120] [sortie.csv]
Écarte les entreprises opposées à la prospection ou non diffusibles (obligatoire).
« local » = métier reçu dans une boutique, hors lotissement ou résidence : visite possible. « tri » = ordre de lecture, pas une note sur 10. « domicile ? » = adresse souvent privée : ne jamais s'y présenter.
Le fichier produit contient des noms : NE PAS le mettre dans le dépôt (public)."""
import csv, datetime, json, math, re, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
API = "https://recherche-entreprises.api.gouv.fr/search?"
SARRIANS = (44.083, 4.975)
METIERS = {  # code NAF : (métier, intérêt 1-3 : a besoin d'être vu tout de suite)
 "56.10A": ("restaurant", 3), "56.10C": ("restauration rapide", 3), "56.21Z": ("traiteur", 3), "56.30Z": ("bar, café", 2),
 "10.71C": ("boulangerie", 3), "10.71D": ("pâtisserie", 3), "47.22Z": ("boucherie", 2), "47.76Z": ("fleuriste", 3),
 "96.02A": ("coiffeur", 3), "96.02B": ("institut de beauté", 3), "96.04Z": ("bien-être", 3), "47.71Z": ("boutique de vêtements", 2),
 "47.59B": ("décoration, maison", 2), "47.78C": ("boutique spécialisée", 2), "45.20A": ("garage", 2), "81.30Z": ("paysagiste", 2),
 "43.32A": ("menuisier", 2), "43.34Z": ("peintre", 2), "43.22A": ("plombier", 2), "43.21A": ("électricien", 2), "43.31Z": ("plâtrier", 1),
 "43.22B": ("chauffagiste, clim", 2), "43.99C": ("maçon", 2), "43.33Z": ("carreleur", 2), "43.91B": ("couvreur", 2), "55.20Z": ("gîte, location", 2), "93.13Z": ("salle de sport", 3),
 "96.09Z": ("services à la personne", 1), "74.20Z": ("photographe", 1)}

LOCAL = {"56.10A", "56.10C", "56.30Z", "10.71C", "10.71D", "47.22Z", "47.76Z", "96.02A", "96.02B", "47.71Z", "47.59B", "47.78C", "45.20A", "93.13Z"}

HABITATION = re.compile(r"\b(LOTISSEMENT|LOT|RESIDENCE|RÉSIDENCE|VILLA|APPARTEMENT|APPT|APT|HLM)\b", re.I)  # adresse souvent privée, quel que soit le métier

def lire(naf, page):
    q = urllib.parse.urlencode({"departement": "84", "activite_principale": naf, "etat_administratif": "A", "per_page": 25, "page": page, "limite_matching_etablissements": 100})
    for essai in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(API + q, headers={"User-Agent": "outil-prospects"}), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(1.5 * (essai + 1))
    raise RuntimeError(f"registre saturé : {naf} page {page}")

def km(lat, lon):
    try: a, b = float(lat), float(lon)
    except (TypeError, ValueError): return None
    return round(math.hypot((a - SARRIANS[0]) * 111, (b - SARRIANS[1]) * 111 * math.cos(math.radians(44))), 1)

def main():
    jours = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    limite = (datetime.date.today() - datetime.timedelta(days=jours)).isoformat()
    lignes, vus, total, exclus = [], set(), 0, 0
    with ThreadPoolExecutor(6) as ex:  # le registre accepte 7 demandes par seconde
        prem = dict(zip(METIERS, ex.map(lambda n: lire(n, 1), METIERS)))
        pages = [(n, p) for n in METIERS for p in range(2, min(prem[n]["total_pages"], 400) + 1)]
        res = [(n, prem[n]) for n in METIERS] + list(zip([n for n, _ in pages], ex.map(lambda q: lire(*q), pages)))
    for naf, r in res:
        for e in r["results"]:
            total += 1
            refuse = e.get("opposition_diffusion_commerciale") or e.get("statut_diffusion") != "O"
            for t in e.get("matching_etablissements") or []:
                if not str(t.get("code_postal") or "").startswith("84") or t.get("etat_administratif") != "A": continue
                d = t.get("date_debut_activite") or t.get("date_creation") or ""
                if d < limite or t["siret"] in vus: continue
                vus.add(t["siret"])
                if refuse: exclus += 1; continue
                ens = ", ".join(t.get("liste_enseignes") or []) or t.get("nom_commercial") or ""
                dist = km(t.get("latitude"), t.get("longitude"))
                m, i = METIERS[naf]
                neuve, loc = (e.get("date_creation") or "") >= limite, naf in LOCAL and not HABITATION.search(t.get("adresse") or "")
                chaine = e.get("nombre_etablissements_ouverts", 1) > 3
                score = i * 2 + 3 * bool(ens) + 2 * neuve + 2 * loc + (3 if dist is not None and dist <= 12 else 1 if dist is not None and dist <= 25 else 0) - 6 * chaine
                lignes.append([score, d, m, ens or e.get("nom_complet") or "", t.get("adresse") or "", dist, "local" if loc else "domicile ?", "entreprise neuve" if neuve else "nouvelle adresse", t["siret"]])
    lignes.sort(key=lambda l: (-l[0], l[5] if l[5] is not None else 999))
    sortie = sys.argv[2] if len(sys.argv) > 2 else "/tmp/nouveaux-vaucluse.csv"
    with open(sortie, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";"); w.writerow("tri ouverture metier nom adresse km_sarrians lieu type siret".split()); w.writerows(lignes)
    print(f"{total} entreprises lues, {len(lignes)} ouvertes depuis le {limite}, {exclus} écartées (refus de prospection) -> {sortie}")
main()
