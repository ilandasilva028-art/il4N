# Scanner de site

Analyse un site et produit un **rapport en français** :

- **Accessibilité** (idée 2) : problèmes détectés automatiquement (images sans texte, contrastes, formulaires…).
- **Contenus non français** (idée 3) : textes qui semblent en anglais ou dans une autre langue.

## Installation

Il faut Node.js 20 ou plus.

```bash
cd outils/scanner
npm install
npx playwright install chromium   # une seule fois, si Chromium n'est pas déjà installé
```

## Utilisation

```bash
node scan.mjs https://exemple.com
```

Options :

| Option | Valeurs | Par défaut |
|---|---|---|
| `--mode` | `tout`, `accessibilite`, `langue` | `tout` |
| `--pages` | nombre de pages à analyser | `10` |
| `--sortie` | dossier du rapport | `rapports/<site>-<date>` |

Exemples :

```bash
node scan.mjs https://boutique.fr --mode accessibilite --pages 5
node scan.mjs https://entreprise.ca --mode langue --pages 30
```

Le dossier de sortie contient `rapport.html` (à ouvrir dans un navigateur) et `donnees.json`.

## Limites à connaître

- **Le rapport ne prouve jamais qu'un site est « conforme ».** Un outil automatique ne voit qu'une partie des problèmes d'accessibilité, et la détection de langue se trompe parfois sur les mots courts et les noms de marque.
- Seules les pages publiques du même site sont analysées. Les pages interdites par `robots.txt` sont ignorées.
- Pas de connexion, pas de remplissage de formulaires, pas de paiement.

## Tests

```bash
npm test
```

## Prospection : qualifier des sites et récupérer les coordonnées publiées

```
node prospect.mjs sites.txt prospects.csv [--min-score 5] [--avec-contact] [--simultane 3]
```

`sites.txt` : une adresse par ligne (trouvées par toi sur Google ou Google Maps), `#` pour un commentaire. Les doublons sont retirés.

Pour chaque site, l'outil :
- classe le type : domaine propre, adresse gratuite (Wix, Jimdo, e-monsite…), simple page de réseau social, ou annuaire (ignoré) ;
- relève des constats vérifiables (pas de mobile, pas de HTTPS, pied de page daté, WordPress ancien, chargement lent, pas de bouton d'appel ni de devis, titre générique, images sans texte alternatif…) et en tire un score ;
- recommande une offre : `creation`, `refonte` (score ≥ 6), `tranquillite` (3 à 5) ou `tranquillite_legere` ;
- relève l'e-mail et le téléphone publiés par l'entreprise sur sa page d'accueil, de contact ou de mentions légales ;
- respecte `robots.txt` et espace ses requêtes.

Sorties : `prospects.csv` trié par score décroissant, et `prospects.md` avec un message suggéré par entreprise qui ne cite que des constats relevés. Vérifie-les à la main avant d'écrire. Utilise les coordonnées uniquement pour une proposition liée à l'activité de l'entreprise, relance au maximum une fois, et arrête-toi au premier refus.
