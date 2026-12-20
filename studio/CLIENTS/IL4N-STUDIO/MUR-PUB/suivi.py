#!/usr/bin/env python3
"""Suivi des annonceurs de la Page Blanche (Ilan).

  python3 suivi.py rappels [--jours 30] [--aujourdhui AAAA-MM-JJ]   → qui doit renouveler bientôt + message prêt à envoyer
  python3 suivi.py rapport stats.json AAAA-MM                        → bilan de clics du mois, un message par annonceur

annonceurs.json : { "annonceurs": [ {"id","zone","nom","lien","debut":"AAAA-MM-JJ", "contact":"…", ...} ] }
stats.json      : ce que renvoie /stats?cle=…  ({ "id": { "AAAA-MM": nombre } }). Seuls les VRAIS clics comptent.
Rien n'est envoyé : le script écrit les messages, Ilan les envoie lui-même.
"""
import argparse, json, sys
from datetime import date, timedelta
from pathlib import Path

DEFAUT = Path(__file__).resolve().parent.parent / "SITE" / "v3-violet" / "annonceurs.json"

def charger(chemin):
    return json.loads(Path(chemin).read_text(encoding="utf-8")).get("annonceurs", [])

def fin_abonnement(debut: date) -> date:
    try:
        return debut.replace(year=debut.year + 1)
    except ValueError:                      # 29 février
        return debut.replace(year=debut.year + 1, day=28)

def rappels(a, jours, aujourdhui):
    sortie = []
    for x in a:
        if not x.get("debut"):
            continue
        fin = fin_abonnement(date.fromisoformat(x["debut"]))
        reste = (fin - aujourdhui).days
        if reste <= jours:
            sortie.append((reste, fin, x))
    return sorted(sortie, key=lambda t: t[0])

def msg_rappel(x, fin, reste):
    quand = f"se termine le {fin.strftime('%d/%m/%Y')}" if reste >= 0 else f"s'est terminé le {fin.strftime('%d/%m/%Y')}"
    return (f"Bonjour, c'est Ilan (il4n Studio). Votre emplacement sur la Page Blanche {quand}. "
            f"Souhaitez-vous le renouveler pour un an ? Je garde votre case en attendant votre réponse.")

def msg_rapport(x, mois, clics):
    if clics is None:
        return None
    pluriel = "clic" if clics == 1 else "clics"
    return (f"Bonjour, c'est Ilan (il4n Studio). Bilan de {mois} : votre logo « {x['nom']} » a reçu {clics} {pluriel} "
            f"sur la Page Blanche. Merci de votre confiance !")

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--annonceurs", default=str(DEFAUT))
    s = p.add_subparsers(dest="cmd", required=True)
    r = s.add_parser("rappels"); r.add_argument("--jours", type=int, default=30); r.add_argument("--aujourdhui")
    b = s.add_parser("rapport"); b.add_argument("stats"); b.add_argument("mois")
    a = p.parse_args()
    annonceurs = charger(a.annonceurs)
    if not annonceurs:
        print("Aucun annonceur dans annonceurs.json pour l'instant."); return
    if a.cmd == "rappels":
        auj = date.fromisoformat(a.aujourdhui) if a.aujourdhui else date.today()
        lst = rappels(annonceurs, a.jours, auj)
        if not lst:
            print(f"Aucun renouvellement dans les {a.jours} prochains jours."); return
        for reste, fin, x in lst:
            etat = f"dans {reste} jours" if reste >= 0 else f"en retard de {-reste} jours"
            print(f"\n● {x['nom']} (case {x['zone']}) · fin le {fin.strftime('%d/%m/%Y')} ({etat})"
                  + (f" · contact : {x['contact']}" if x.get("contact") else ""))
            print("  " + msg_rappel(x, fin, reste))
    else:
        stats = json.loads(Path(a.stats).read_text(encoding="utf-8"))
        for x in annonceurs:
            clics = stats.get(x["id"], {}).get(a.mois)
            m = msg_rapport(x, a.mois, clics)
            print(f"\n● {x['nom']}" + (f" · contact : {x['contact']}" if x.get("contact") else ""))
            print("  " + (m if m else f"Aucun clic enregistré en {a.mois} : ne pas envoyer de bilan inventé."))

if __name__ == "__main__":
    main()
