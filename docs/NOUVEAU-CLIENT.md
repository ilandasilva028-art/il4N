# Nouveau client site : ce que tu m'envoies, ce que je fais

## 1. Copie-colle et remplis (seulement le vrai, sinon laisse vide)
```
Nom :
Métier :                (maçon, restaurant, coiffeur, boutique, boulangerie, barbier…)
Ville + communes servies :
Téléphone :            E-mail :
WhatsApp pro ? (oui/non) :
Lien de réservation (Planity, TheFork…) s'il en a un :
Adresse :
Horaires :
Ce qui le rend différent (ses mots) :
Phrase d'accroche (s'il en a une) :
Services / carte + prix (s'il les donne) :
Avis réels (copiés de Google, avec prénom) :
Logo ? couleurs ? (photo de l'enseigne/devanture si pas de logo)
Photos : accueil + 3 à 10 réalisations
Photos avant/après d'un même chantier (si artisan) :
Menu du jour (si restaurant) :
Ambiance voulue (si dite) : chic, chaleureux, brut, moderne…
Statut + SIRET + nom légal (mentions légales) :
Nom de domaine voulu :
```

## 2. Je choisis le style de maquette
| Style | Démo d'origine | Pour qui |
|---|---|---|
| `marin` | Maçonnerie Marin | artisans du bâtiment, garages, dépannage : solide, sombre + orange |
| `bistrot` | Le Petit Bistrot | restaurant de quartier, bistrot, traiteur : crème, chaleureux |
| `braise` | Maison Braise | restaurant soirée, grill, bar à vins, haut de gamme : sombre, cinématique |
| `ondine` | Atelier Ondine | barbier, salon chic, tatoueur : noir et or, élégant |
| `poudre` | — | coiffure / esthétique douce : rose poudré |
| `boutique` | — | commerce, épicerie, fleuriste : crème et vert |
| `fournil` | — | boulangerie, pâtisserie : crème et brun |
| `ocre` | — | association, club, vie locale : indigo, ocre et crème (type `association`) |
Par défaut : le style du métier. Je change si l'ambiance du client le demande (ex. restaurant chic → `braise`, artisan haut de gamme → `ondine`).

## Champs de fiche ajoutés le 12/12 (facultatifs)
- `chiffres` : `[{"valeur":"15","suffixe":" ans","libelle":"d'expérience"}, ...]`. Bande de chiffres qui comptent, **seulement avec de vrais chiffres donnés par le client**, 2 minimum (sinon rien). Jamais déduits ni inventés.
- `accroche` : entoure le ou les mots à mettre en valeur avec `*` (ex. `"Un toit solide, *notre métier*"`) ; sans `*`, le dernier mot.
- `decoupe` : `"oblique"` = bas de l'accueil en biais + cadre de photo oblique (style chantier/braise). Vide = accueil classique.
- Restaurant : `services` avec `categorie` (Entrées / Plats / Desserts, 2 catégories nommées minimum) = carte feuilletable ; sinon liste simple.

## 3. Je livre
Site complet + identité de marque (logo 6 versions, palette, charte PDF) + liste « à compléter ».
Commande : `python3 modeles/generer.py fiche.json sortie/` (champ `style` dans la fiche). Contrôle : `node modeles/qa.js sortie/`.
Rien n'est mis en ligne sans ton accord. Prix : ceux du site uniquement.
