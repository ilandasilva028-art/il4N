# Contexte Claude Code · Client Régine ROUX (conseillère LR)

> Lis aussi `/CLAUDE.md` (racine) et `docs/LECONS.md`. Outils communs : `studio/OUTILS/`.

Tu travailles pour **Ilan Da Silva, IL4N STUDIO** (studio de graphisme, Sarrians 84). Ilan écrit en français, souvent depuis son téléphone : **réponds toujours en français**, simplement.

## Règles absolues
- Ne jamais inventer : prix, promos, dates, horaires, adresses, téléphones, sites, témoignages, statistiques, résultats.
- Reproduire les infos client **exactement** (noms de produits compris).
- Ne jamais modifier le logo LR (`SOURCES/ORIGINAUX/logo-lr.svg`, officiel).
- Aucune allégation santé sur les produits LR.
- Rien publier, rien envoyer, aucune dépense sans l'accord d'Ilan.

## La cliente
- **Régine Roux**, conseillère LR Health & Beauty.
- Téléphone : **06 67 28 43 24** · e-mail : **rouxregine@hotmail.fr**
- Boutique : https://shop.lrworld.com/?PHP=t7jwfxHufXYlwAFsE7MIpQ%3D%3D&casrnc=f6905
  (le QR code `SOURCES/qr_boutique.svg` encode ce lien ; le vérifier après chaque export).
- Premier travail fait pour elle : flyer « Save the date » (`SOURCES/ORIGINAUX/reference_flyer_save-the-date_nov.jpg`).

## Ce qui a été livré (voir `LIVRAISON/LISEZMOI.md` pour le détail)
- v1, v2 : flyer A5 + post, identité vert d'eau / aloe.
- v3, v4 : versions Noël (fond neige, bandeau rouge à crête de neige, boules suspendues, houx, liseré doré).
- Flyer + 2 posts « parfums » à part (`FINAL-PARFUMS/`).
- **v5 = version actuelle** : flyer Noël v4 + parfums Elixir ajoutés (`LIVRAISON/FINAL-NOEL-AVEC-PARFUMS/`).
  Sources : `SOURCES/recto_v5_noel.html`, `verso_v5_noel.html`, `post_v5_noel.html`.

## Invitation découverte de Noël (faite par Ilan, finalisée le 05/12/2026)
- Dossier : `LIVRAISON/FINAL-INVITATION-NOEL/` (+ zip) : PDF CMJN imprimeur, post, story, carrousel, légende.
- Infos de l'événement (fournies par Ilan) : vendredi 11, samedi 12 & dimanche 13 décembre, à partir de 14h00,
  970 Rue du Carrosse, 34980 Saint-Gély-du-Fesc.

## Ce qu'elle aime
- Couleurs vives, flashy, esprit visuels parfums LR. « Ajoute X » = dans le support existant.

## DEMANDE EN COURS (peut-être déjà traitée par Ilan avec l'invitation : lui demander)
La cliente veut **beaucoup plus de couleur, un style flashy**, dans l'esprit des photos de parfums LR qu'elle aime :
dégradés vifs rose fuchsia / orange / jaune / bleu / violet / vert, avec effets de lumière (light leaks, reflets).
Voir les visuels « BE CHEERFUL, THINK BIG, IN FOCUS, THINK WILD, BE MAGICAL, FEEL SHINY ».

À faire : une **v6 flashy** du flyer A5 recto-verso + post, en partant de la v5 :
- garder tout le contenu (textes, coordonnées, QR, produits, Elixir) ;
- remplacer les fonds neige/rouge par des fonds dégradés vifs (SVG), garder l'esprit Noël (boules, flocons, étincelles) mais en couleurs vives (rose, turquoise, jaune) ;
- le logo LR sur une pastille blanche pour rester lisible ;
- ajouter si possible les parfums colorés (`ORIGINAUX/parfums/detoure_*`) ;
- exporter, vérifier, faire les aperçus filigranés ET les fichiers propres, montrer à Ilan.

## Produits et noms exacts
- Recto : Set Cheveux Aloe Vera, Aloe Vera Drinking Gel pêche, Crème Propolis, Set pour homme Aloe Vera (`ORIGINAUX/detoure_*.png`).
- Elixir (noms boutique) : GLORIOUS ELIXIR EdP pour elle / pour lui, FAMOUS ELIXIR EdP pour elle / pour lui.
  - Glorious elle : Floral – Fruité – Gourmand · jasmin d'Égypte, vanille, bois de santal
  - Glorious lui : Boisé – Épicé – Ambré · cèdre de Virginie, prune, cuir, ambre balsamique
  - Famous elle : Floral – Fleurs blanches – Ambré · amande, poivre rose, fève tonka du Brésil
  - Famous lui : Boisé – Aromatique – Épicé · vétiver d'Haïti
- Colorés : BE CHEERFUL, BE MAGICAL, THINK BIG, FEEL SHINY (pour elle) ; IN FOCUS, THINK WILD (pour lui). Attention : « IN FOCUS », pas « Focus in ».
- Photos officielles LR : `https://cdn.lrworld.com/images_cms/images/product/440x600/<ref>/<nom>.jpg` (440×600 max).

## Outils et méthode
Tout est en HTML/CSS rendu par Chromium (Playwright).

Dossier de travail : `SOURCES/`
- `print-base.css` : format avec fond perdu (`--w/--h/--bleed/--safe`, classes `.bleed` et `.safe`). A5 = 148×210 mm + 3 mm de fond perdu → rendu 154×216 mm.
- `commun.css` : polices (Cormorant, Jost, Barlow Condensed, Great Vibes, dans `fonts/`) et couleurs.
- `rendu.cjs` :
  - flyer : `node rendu.cjs recto_v5_noel.html 154 216 ../EXPORTS/nom pdf` (PNG 300 dpi + PDF)
  - post 1080×1350 : `node rendu.cjs post_v5_noel.html post ../EXPORTS/nom`
- Assembler recto + verso : `pdfunite recto.pdf verso.pdf flyer_impression.pdf`
- Vérifier : `pdffonts` (polices incorporées), `pdfinfo` (437×613 pt), QR avec `cv2.QRCodeDetector`.
- Filigrane « IL4N STUDIO » rouge transparent : `python3 filigrane.py entree.png ../LIVRAISON/A-ENVOYER/nom_MAQUETTE.jpg [largeur, 900 pour un post]`
- Détourage produit : `python3 detourage.py photo.jpg detoure.png --seul`
- Décors SVG générés en Python : `noel_deco.py`, `noel_details.py`, `parfums_assets.py`.

Toujours regarder le rendu (image) avant d'exporter : pas de texte coupé, pas de décor sur un texte ou un produit.

Livraison : `EXPORTS/` (travail), `LIVRAISON/A-ENVOYER/` (aperçus filigranés), `LIVRAISON/FINAL-…/` (fichiers propres), et mettre à jour `LIVRAISON/LISEZMOI.md`.

## Installation sur le PC (une fois)
```
npm i -g playwright && npx playwright install chromium
pip install pillow numpy scipy opencv-python-headless segno
```
+ poppler (pour `pdfunite`, `pdffonts`, `pdfinfo`) : sous Windows, installer « poppler for Windows » et l'ajouter au PATH ; sous Mac `brew install poppler`.
Sous Windows, lancer node avec la variable `NODE_PATH` pointant vers `npm root -g` si `playwright` n'est pas trouvé.
