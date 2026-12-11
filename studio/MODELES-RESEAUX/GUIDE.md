# Modèles réseaux IL4N : guide

Les visuels réseaux de tous les clients sortent d'ici : un brief JSON donne d'un coup le post, la story et le carré, contrôlés.
Aperçu de tout : `CATALOGUE.jpg`.

## 1. Ce qui marche (règles d'un post percutant)
1. **Un seul message par visuel.** Une offre, une date, une nouveauté. Le reste va dans la légende.
2. **Titre de 2 à 6 mots**, lisible en 3 secondes, au pouce, sur un petit écran. Un seul mot en *script* pour l'émotion.
3. **Un élément énorme** qui arrête le défilement : le chiffre de la promo, la date, le produit, la photo.
4. **Contraste fort** (vérifié automatiquement : texte ≥ 4,5:1) et **une seule couleur d'accent**.
5. **Un appel à l'action court** : « Réservez », « Dès 7 h », « En boutique ».
6. **Le bon format** : post 4:5 (1080×1350, prend le plus de place dans le fil), story 9:16 (1080×1920 : rien dans les 250 px du haut ni les 340 px du bas, cachés par l'interface).
7. **La marque toujours visible** (logo ou nom), mais discrète : c'est le message qui compte.
8. **Rien d'inventé** : chaque prix, date, horaire, avis vient du client (champ `source`).

## 2. Quel modèle pour quel besoin
| Modèle | Pour | Champs obligatoires |
|---|---|---|
| `choc` | slogan, rappel, service, « ouvert ce dimanche » | titre |
| `photo` | belle photo du client (plat, chantier, vitrine) | photo, titre |
| `evenement` | soirée, atelier, marché, ouverture | date.jour, date.mois, titre |
| `offre` | promo, 3+1, -15 % | offre, conditions, titre |
| `nouveau` | nouveau produit (photo détourée) | produit, titre |
| `liste` | menu du jour, tarifs, services, horaires | titre, items |
| `avis` | vrai avis client, mot pour mot | citation, auteur, source_avis |
| `info` | annonce pratique, fermeture, horaires | titre (icône : horloge, calendrier, cadeau, info, megaphone, soleil, coeur, travaux) |

Thèmes : `peps` (jaune/rouge, commerce), `nuit` (sombre/or, premium), `nature` (vert, jardin/bio), `chic` (crème/or, beauté),
`bistrot` (rouge/jaune, resto/bar), `frais` (bleu/corail, glacier/sport), `pastel` (rose, fleuriste/bébé), `chantier` (noir/jaune, BTP).
`couleurs` dans le brief remplace n'importe quelle couleur du thème par celles du client (fond, fond2, encre, accent, surAccent).

## 3. Le brief
Copier `exemples/_MODELE-brief.json` dans le dossier du client, remplir, supprimer les posts inutiles.
- `source` **obligatoire** (sinon le générateur refuse). Démo : `"fictif": true` → mention « Exemple · commerce imaginaire ».
- Un champ vide n'apparaît pas. Ne jamais remplir « pour faire joli ».
- `*mot*` dans un titre = mot en script couleur accent. `\n` = retour à la ligne forcé.
- Chaque post peut surcharger un champ global (ex. `"theme"`).
- `qr` : une URL → QR code généré (à vérifier avec `verif_print.py --qr` si imprimé).

## 4. Commandes
```
NODE_PATH=$(npm root -g) node studio/MODELES-RESEAUX/moteur/generer.cjs brief.json [dossier_sortie] [--formats post,story,carre]
```
Sortie : un JPG par post et par format, `_planche.jpg` (tout d'un coup d'œil), `_rapport.txt`.
Le contrôle automatique arrête ou signale : champ obligatoire manquant, titre trop long, texte débordant, titre réduit au minimum,
texte < 21 px, texte dans les zones cachées de la story, contraste insuffisant, image manquante.
**Toujours regarder `_planche.jpg` soi-même avant de livrer.**

## 5. Carrousels, légendes, semaine, aperçu
- **Carrousel** : un seul post `"modele":"carrousel"` avec `sur_titre`, `titre`, `etapes:[{titre,texte}]`, `fin:{titre,cta}` → couverture + une page par étape (numérotée, points de progression) + page finale. Exemple : `exemples/zinc-semaine-carrousel.json`.
- **Légendes** : `LEGENDES.txt` est écrit à chaque génération, avec seulement les infos du brief (titre, détails, date, CTA, contact). Hashtags = `hashtags`, `ville`, `activite` du brief. Relire avant d'envoyer.
- **Semaine** : mettre `"jour":"Lundi"` (et `heure_pub`) sur chaque post → `PLANNING.txt`. C'est une proposition : rien n'est publié sans l'accord d'Ilan.
- **Aperçu fil Instagram** : `python3 moteur/apercu_feed.py post.jpg "compte" sortie.jpg` pour présenter au client.

## 6. Livraison
Copier les JPG dans `CLIENTS/<CLIENT>/LIVRAISON/FINAL-<PROJET>/2-RESEAUX/` + `LEGENDE.txt` (les détails, hashtags locaux).
Aperçu filigrané avant paiement : `OUTILS/filigrane.py`.
