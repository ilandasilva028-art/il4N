#!/usr/bin/env python3
"""Créations récentes d'entreprises locales, depuis le registre officiel.
Usage : python3 outils/nouveaux_pros.py [--mois 12] [--cp 84260,84200] [--sortie reports/nouveaux-pros.csv]
Exclut : entreprises fermées, non diffusibles, ou opposées à la prospection."""
import argparse, concurrent.futures as cf, csv, datetime as d, json, os, time, urllib.parse, urllib.request, urllib.error
API = "https://recherche-entreprises.api.gouv.fr/search?"
NAF = {"43.21A":"Électricien","43.22A":"Plombier","43.22B":"Chauffagiste/clim","43.31Z":"Plâtrier",
 "43.32A":"Menuisier","43.33Z":"Carreleur","43.34Z":"Peintre","43.91B":"Couvreur","43.99C":"Maçon",
 "81.30Z":"Paysagiste","45.20A":"Garage","56.10A":"Restaurant","56.10C":"Restauration rapide",
 "96.02A":"Coiffure","96.02B":"Institut de beauté"}
def appel(p):
    for i in range(6):
        try:
            with urllib.request.urlopen(API+urllib.parse.urlencode(p), timeout=30) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: raise
        except (urllib.error.URLError, OSError): pass
        time.sleep(2*(i+1))
    raise SystemExit(f"Registre injoignable : {p}")
a = argparse.ArgumentParser()
a.add_argument("--mois", type=int, default=12)
a.add_argument("--cp", default="84260,84200,84100,84170,84000,84140,84130,84700,84320,84330,84810,84380,84190,84150,84210")
a.add_argument("--sortie", default="reports/nouveaux-pros.csv")
o = a.parse_args()
limite = (d.date.today()-d.timedelta(days=int(o.mois*30.4))).isoformat()
def commune(cp):
    fiches, page = [], 1
    while True:
        r = appel(dict(code_postal=cp, activite_principale=",".join(NAF), etat_administratif="A", per_page=25, page=page))
        fiches += r["results"]
        if page >= r["total_pages"]: return cp, fiches
        page += 1
vus, lignes, lus, exclus = set(), [], 0, 0
with cf.ThreadPoolExecutor(6) as pool:  # 6 en parallèle : sous la limite de débit de l'API
    for cp, fiches in pool.map(commune, o.cp.split(",")):
        lus += len(fiches)
        for e in fiches:
            s = e["siege"]
            if e["siren"] in vus or (e["date_creation"] or "") < limite or s.get("code_postal") != cp or s.get("etat_administratif") != "A": continue
            vus.add(e["siren"])
            if e.get("opposition_diffusion_commerciale") or e.get("statut_diffusion") != "O": exclus += 1; continue
            # Pas d'adresse exacte : c'est souvent le domicile du dirigeant. Le SIREN permet de la retrouver.
            lignes.append([e["date_creation"], NAF.get(e["activite_principale"], e["activite_principale"]), e["nom_complet"],
              ", ".join(s.get("liste_enseignes") or []) or s.get("nom_commercial") or "", s.get("libelle_commune") or "", e["siren"], "", "", ""])
lignes.sort(reverse=True)
# Relancer le script garde ce qu'Ilan a déjà rempli (site, téléphone, note).
if os.path.exists(o.sortie):
    with open(o.sortie, encoding="utf-8-sig") as f:
        deja = {l["SIREN"]: l for l in csv.DictReader(f, delimiter=";")}
    for l in lignes:
        if l[5] in deja: l[6:] = list(deja[l[5]].values())[6:9]
    presents = {l[5] for l in lignes}
    lignes += [list(v.values()) for k, v in deja.items() if k not in presents and any(list(v.values())[6:9])]
with open(o.sortie, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Création","Métier","Nom","Enseigne","Ville","SIREN","Site trouvé (oui/non)","Téléphone","Note /10"]); w.writerows(lignes)
print(f"{lus} fiches lues, {len(lignes)} retenues depuis {limite}, {exclus} exclues (opposition/non diffusible)")
