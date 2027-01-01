#!/usr/bin/env python3
"""Crible les commerces autour de Sarrians : qui a un vrai besoin, visible, et un contact public ?
Usage : python3 -I outils/prospects/cribler.py <sortie.csv hors dépôt> [exclus.txt] [km=25]
Source : OpenStreetMap (licence ODbL), copie publique Opendatasoft, gratuite, sans clé. Rien ne vient du registre des entreprises.
exclus.txt : un nom, un téléphone ou un mail par ligne (collections stop, appels, mails du bureau).
La note s'arrête à 8 : les derniers points demandent un œil humain. Un « site mort » se rouvre TOUJOURS à la main, et on vérifie
d'abord que le commerce est encore ouvert : un site mort, c'est parfois un commerce fermé.
Le fichier produit contient des noms : JAMAIS dans le dépôt (public)."""
import collections, csv, datetime, json, math, re, sys, unicodedata, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
B = "https://public.opendatasoft.com/api/explore/v2.1/catalog/datasets/"
ICI = (44.083, 4.975)
METIERS = {  # type OpenStreetMap : (métier, 1 si le passage ou Google le fait vivre)
 "restaurant": ("restaurant", 1), "fast_food": ("restauration rapide", 1), "cafe": ("café", 1), "bar": ("bar", 1), "pub": ("bar", 1), "ice_cream": ("glacier", 1),
 "hairdresser": ("coiffeur", 1), "beauty": ("beauté", 1), "massage": ("bien-être", 1), "tattoo": ("tatoueur", 1), "florist": ("fleuriste", 1),
 "bakery": ("boulangerie", 1), "pastry": ("pâtisserie", 1), "butcher": ("boucherie", 1), "deli": ("épicerie fine", 1), "cheese": ("fromagerie", 1), "wine": ("cave", 1),
 "chocolate": ("chocolatier", 1), "farm": ("vente à la ferme", 1), "greengrocer": ("primeur", 1), "caterer": ("traiteur", 1), "clothes": ("vêtements", 1),
 "shoes": ("chaussures", 1), "jewelry": ("bijouterie", 1), "gift": ("cadeaux", 1), "interior_decoration": ("décoration", 1), "furniture": ("meubles", 1),
 "antiques": ("antiquités", 1), "art": ("galerie, atelier", 1), "pottery": ("potier", 1), "books": ("librairie", 1), "pet_grooming": ("toiletteur", 1), "pet": ("animalerie", 1),
 "garden_centre": ("jardinerie", 1), "car_repair": ("garage", 1), "bicycle": ("vélos", 1), "motorcycle": ("motos", 1), "tailor": ("couture", 1), "upholsterer": ("tapissier", 1),
 "carpenter": ("menuisier", 1), "joiner": ("menuisier", 1), "electrician": ("électricien", 1), "plumber": ("plombier", 1), "painter": ("peintre", 1), "gardener": ("paysagiste", 1),
 "metal_construction": ("ferronnier", 1), "blacksmith": ("ferronnier", 1), "roofer": ("couvreur", 1), "tiler": ("carreleur", 1), "hvac": ("chauffage, clim", 1), "stonemason": ("tailleur de pierre", 1),
 "photographer": ("photographe", 0), "winery": ("domaine viticole", 1), "brewery": ("brasserie", 1), "craft": ("artisan", 1)}
RESEAU = re.compile(r"facebook\.|instagram\.|linktr\.ee|business\.site|fresha\.|planity\.|ubereats|deliveroo|tripadvisor|pagesjaunes", re.I)
PANNE = re.compile(r"site (?:est )?(?:actuellement )?en (?:maintenance|construction)|under construction|coming soon|domain (?:name )?is for sale|domaine est à vendre|ce domaine est|account suspended|bientôt en ligne", re.I)
def net(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", (s or "").lower()).encode("ascii", "ignore").decode())
def tel(s):
    d = re.sub(r"\D", "", re.split(r"[;,/]", s or "")[0]); d = "0" + d[2:] if d.startswith("33") else d
    return d if len(d) == 10 else ""
def charge(jeu, km):
    q = urllib.parse.urlencode({"where": f"within_distance(meta_geo_point, geom'POINT({ICI[1]} {ICI[0]})', {km}km)"})
    with urllib.request.urlopen(urllib.request.Request(B + jeu + "/exports/json?" + q, headers={"User-Agent": "outil-prospects"}), timeout=60) as r: return json.load(r)
def existe(h):
    """True, False (le domaine n'existe plus) ou None (pas su)."""
    try:
        with urllib.request.urlopen("https://dns.google/resolve?" + urllib.parse.urlencode({"name": h, "type": "A"}), timeout=8) as r: d = json.load(r)
        return False if d["Status"] == 3 else True if d.get("Answer") else None
    except Exception: return None
def etat(url):
    """ouvert, mort (404, 410, domaine disparu), panne (en travaux), à voir (pas su : ouvrir à la main)."""
    u = url if re.match(r"https?://", url) else "http://" + url
    if u.count("http") > 1: return "à voir"  # adresse mal recopiée sur la carte
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=8) as r:
            t = re.sub(r"(?s)<(script|style).*?</\1>|<[^>]+>", " ", r.read(300000).decode("utf-8", "ignore"))
            return "panne" if PANNE.search(t) and len(t.split()) < 250 else "ouvert"
    except urllib.error.HTTPError as e: 
        if e.code in (404, 410):  # une page disparue n'est pas un site mort : essayer l'accueil
            racine = "/".join(u.split("/")[:3]) + "/"
            return "mort" if u.rstrip("/") + "/" == racine else etat(racine)
        return "ouvert" if e.code in (401, 403, 405, 406, 429) else "à voir"
    except Exception:
        h = urllib.parse.urlsplit(u).hostname or ""
        return "mort" if h and existe(h) is False else "à voir"
def ailleurs(nom, ville, connu):
    """Un site à son nom sous une autre adresse ? (nom.fr, nom.com, nom-ville.fr). C'est notre première cause de refus."""
    mots = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFD", nom.lower()).encode("ascii", "ignore").decode()).strip("-"); n, v = mots.replace("-", ""), net(ville)
    for h in dict.fromkeys([n + ".fr", mots + ".fr", n + ".com", mots + ".com", f"{mots}-{v}.fr"]):
        if len(n) < 5 or h in (connu or "") or existe(h) is not True: continue
        try:
            with urllib.request.urlopen(urllib.request.Request("https://" + h, headers={"User-Agent": "Mozilla/5.0"}), timeout=8) as r: t = net(r.read(300000).decode("utf-8", "ignore"))
            if v[:9] in t: return h
        except Exception: continue
    return ""
def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    exclus = [l.strip() for l in open(sys.argv[2], encoding="utf-8")] if len(sys.argv) > 2 else []
    km = int(sys.argv[3]) if len(sys.argv) > 3 else 25
    ex = {net(l) for l in exclus if len(net(l)) > 3} | {tel(l) for l in exclus if tel(l)}
    with ThreadPoolExecutor(2) as p: brut = [x for l in p.map(lambda j: charge(j, km), ["osm-france-shop-craft-office", "osm-france-food-service"]) for x in l]
    noms = collections.Counter(net(x.get("name")) for x in brut); auj = datetime.date.today(); c = collections.Counter(lus=len(brut)); garde, vus = [], set()
    for x in brut:
        n, m = x.get("name"), METIERS.get(x.get("type"))
        if not n or not m: c["autre métier ou sans nom"] += 1; continue
        if x.get("brand") or x.get("brand_wikidata") or noms[net(n)] > 3: c["chaîne"] += 1; continue
        t, mail = tel(x.get("phone")), (x.get("email") or "").strip()
        if net(n) in ex or (t and t in ex) or (mail and net(mail) in ex): c["déjà contacté ou stop"] += 1; continue
        cle = (net(n), x.get("meta_code_com"))
        if cle in vus: continue
        vus.add(cle); garde.append((x, m, t, mail))
    sites = {x["website"] for x, *_ in garde if x.get("website") and not RESEAU.search(x["website"])}
    with ThreadPoolExecutor(40) as p: et = dict(zip(sites, p.map(etat, sites)))
    lignes = []
    for x, (metier, passage), t, mail in garde:
        w = x.get("website") or ""; fb = x.get("facebook") or (w if RESEAU.search(w) else "")
        if w and not RESEAU.search(w):
            e = et[w]; c["site " + e] += 1
            if e == "ouvert": continue
            besoin, pourquoi = {"mort": (4, "site mort"), "panne": (4, "site en travaux"), "à voir": (2, "site à rouvrir à la main")}[e]
        else: besoin, pourquoi = (2, "réseaux seulement") if fb else (1, "aucun site connu, à prouver")
        if not (t or mail or fb): c["aucun contact public"] += 1; continue
        neuf = (auj - datetime.date.fromisoformat((x.get("meta_first_update") or "2000-01-01")[:10])).days <= 120
        g = x.get("meta_geo_point") or {}; d = round(math.hypot((g.get("lat", 0) - ICI[0]) * 111, (g.get("lon", 0) - ICI[1]) * 79.9), 1)
        vieux = (x.get("meta_last_update") or "2000")[:10] < (auj - datetime.timedelta(days=1095)).isoformat()
        note = besoin + 2 * neuf + bool(t) + bool(mail or fb) + passage + 1 - 2 * vieux
        lignes.append([min(note, 8), pourquoi, "apparu sur la carte il y a moins de 120 jours" if neuf else "", metier, x["name"], x.get("meta_name_com"), d, t, mail, w, fb, (x.get("meta_last_update") or "")[:10], "fiche ancienne : encore ouvert ?" if vieux else "", x.get("meta_osm_url")])
    hauts = [l for l in lignes if l[0] >= 6]
    with ThreadPoolExecutor(30) as p: trouves = list(p.map(lambda l: ailleurs(l[4], l[5] or "", l[9]), hauts))
    for l, h in zip(hauts, trouves):
        if h: l[0], l[1], l[12] = 2, "a sans doute déjà un site", h; c["site trouvé ailleurs"] += 1
    lignes.sort(key=lambda l: (-l[0], -bool(l[8]), l[6]))
    with open(sys.argv[1], "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";"); w.writerow("note besoin signe metier nom ville km tel mail site reseau fiche_a_jour attention source".split()); w.writerows(lignes)
    print(f"{len(lignes)} commerces gardés sur {len(brut)} -> {sys.argv[1]}"); print("  ".join(f"{k} : {v}" for k, v in c.items()))
    print("par note :", dict(sorted(collections.Counter(l[0] for l in lignes).items(), reverse=True)), "· par besoin :", dict(collections.Counter(l[1] for l in lignes)))
main()
