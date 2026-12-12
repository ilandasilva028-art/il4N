# Techniques apprises des 9 sites fictifs d'Ilan (analyse du 12/12/2026)
Source : `tous-les-sites-il4n.zip` (9 fichiers HTML autonomes, 15 Mo). Captures : `docs/sites-ilan/`. Méthode : ouverture réelle ordi 1360 px + mobile 390 px, défilement complet, lecture du code (sans les images). Les 9 sites chargent sans erreur, sans débordement horizontal, sans image sans `alt`.

## Les 9 sites
| # | Site | Style | Techniques propres |
|---|---|---|---|
| 01 | il4n.studio (portfolio) | noir/or, éditorial | grille de fond, tilt au pointeur, boutons magnétiques, FAQ `details`, JSON-LD + og:image, `preload` |
| 02 | Flagship multi-métiers | noir/or | 5 enseignes changeables en direct, panier fonctionnel (`aria-live`), avant/après, livre qui se feuillette en 3D, `mix-blend-mode` |
| 03 | Atelier Pierre & Ligne (BTP) | orange/béton | fond canvas (grille de plan + poussière), titre qui s'écrit, avant/après, compteurs, décalage `--i` |
| 04 | Ligne Cuivre (coiffeur) | cuivre/sombre | burger qui se transforme, avant/après, carrousel glissé au doigt, bandeau défilant, ciseau animé |
| 05 | Maison Fournil (boulangerie) | four de pierre | étincelles, jauge 280 °C qui compte, commande à retirer, tampon qui tourne |
| 06 | Maison Pivoine (fleuriste) | pastel | pétales qui tombent, composeur de bouquet, click & collect |
| 07 | Verveine & Braise (restaurant) | crème/vert | menu qu'on feuillette, `animation-timeline` (CSS piloté par le scroll), avis défilants |
| 08 | Bâti Clair (artisan) | bleu plan/orange | grille de plan, chiffres animés, masques et découpes `clip-path` obliques, filet de sécurité 5 s sur les révélations |
| 09 | Atelier Ligne (graphiste) | nuit/or/violet | projets cliquables avec détail, avant/après, texte géant en fond, formes flottantes |

## Ce que les sites d'Ilan font mieux que le générateur
1. **Accueil sur mesure par métier** : l'objet du métier est mis en scène (four, pétales, plan, ciseau), au lieu d'une illustration générique.
2. **Fonctions réelles en démo** : panier, composeur, menu feuilletable, curseur avant/après, compteurs. Un client voit son futur outil fonctionner.
3. **Photos de qualité** et titres avec mot en italique doré/orange (rythme de lecture).
4. **Menu mobile** et finitions de pointeur (boutons magnétiques, lumière).

## Faiblesses à corriger (mesurées)
- **Poids** : images en base64 dans le HTML : 0,8 à 2,8 Mo par site (05 : 2,8 Mo d'images, 03 : 2,2 Mo). Pas de `srcset`, `lazy` sur 3 sites seulement, ni `font-display`. Pour un vrai client : fichiers séparés compressés (le générateur le fait déjà).
- **SEO** : sauf 01, aucun `canonical`, `og:image` ni JSON-LD ; normal pour des démos, obligatoire pour un client.
- **Mobile** : sur 02, 03 et 05 le texte du haut passe sur la photo ou sur des éléments décoratifs (lisibilité à vérifier avec le contraste réel).
- **Accessibilité** : pas de `prefers-contrast`, `aria-live` seulement sur 3 sites, jamais de `<dialog>`.
- **Sécurité des promesses** : des chiffres d'exemple (4,9/5 sur 127 avis, 92 % produits locaux) sont marqués « démo » ; ne jamais les reprendre pour un vrai client.

## Déjà intégré au générateur (1 par 1)
| Date | Technique | Source | Résultat |
|---|---|---|---|
| 12/12 | Menu mobile (burger qui se transforme, `aria-expanded`, Échap, fermeture au clic) | 04 | testé : ouvre/ferme, absent sur ordinateur, QA des 6 types OK |
| 12/12 | Bouton principal magnétique (pointeur fin seulement, désactivé sans mouvement) | 01, 08 | actif sur le bouton plein de l'accueil |
| 12/12 | Carte feuilletable du restaurant (1 page par catégorie de `services`, onglets + flèches + glisser au doigt, flèches du clavier, repli : toutes les pages l'une sous l'autre sans JS ; restaurant seulement, ≥ 2 catégories nommées) | 07 | QA OK sur les 7 types ; testé clic, clavier, sans JS, 390 et 1280 px ; Lighthouse restaurant 98 / 100 / 100 / 100 (avant : identique) ; +1,9 Ko |
| 12/12 | Chiffres qui comptent : champ `chiffres` (vrais chiffres du client, 2 minimum ; décompte au défilement ; repli = chiffre final sans JS / reduced-motion ; texte lisible par lecteur d'écran) | 03, 08 | QA 7 types OK ; décompte mesuré (8 → 15 en cours, 15 à la fin) ; Lighthouse artisan 99 / 100 / 100 / 100 ; +0,6 Ko |
| 12/12 | Filet de sécurité des révélations (08) : la classe `js` n'est posée qu'après l'installation de l'observateur ; si l'observateur ne répond pas en 1,5 s tout est révélé ; tout visible à l'impression ; éléments déjà passés révélés d'emblée | 08 | mesuré : observateur muet = 27/27 blocs invisibles avant, 0 après ; impression 22 → 0 invisibles ; Lighthouse beauté 99 / 100 / 100 / 100. Comparaison : 08 garde l'opacité à 1 en permanence (jamais caché) ; on garde notre fondu car le filet couvre les cas de panne. Saut de scroll : pas de bug réel (les blocs se révèlent à l'arrivée) |
| 12/12 | Mise en scène par métier, 2 types : boulangerie (four de pierre, flamme qui respire, étincelles, vapeur sur les pains) et barbier (enseigne à rayures qui tourne, ciseaux qui coupent, mèches qui tombent). SVG inline, `transform`/`opacity` seulement, animé uniquement avec pointeur fin et sans `prefers-reduced-motion` (statique sinon, donc mobile statique) | 05, 04 | scènes 1,9 Ko et 1,6 Ko (< 8 Ko) ; 0 élément animé en tactile et en mouvement réduit (mesuré) ; QA 7 types OK ; Lighthouse boulangerie 99 / 100 / 100 / 100, barbier 100 / 100 / 100 / 100. Reste : artisan, commerce, restaurant, beauté, association |
| 12/12 | Titre à mot(s) en valeur : `accroche` accepte `*mots*` (sinon dernier mot) ; option `decoupe: "oblique"` (bas de l'accueil en biais, cadre de photo oblique en mise en page `split`, adouci sous 860 px) | 08, 03 | rendu vérifié ordi + mobile (artisan split + photo, beauté plein, restaurant centre) ; QA 7 types OK ; Lighthouse artisan avec photo 96 / 100 / 100 / 100 (le 96 vient de la photo d'essai, pas du biseau) ; option, désactivée par défaut |
| 12/12 | Lisibilité de l'accueil sur photo : voile uni jusqu'à 66 % de la largeur puis dégradé ; mise en page `plein` empilée (photo sous le texte) jusqu'à 1100 px au lieu de 860 ; lueur décorative réduite (38 → 18 %). Nouvel outil `modeles/qa-contraste-hero.js` (contraste réel mesuré sur les pixels, 7 largeurs) | constat sur 02, 03, 05 | photo d'essai très claire, artisan `plein` : pire contraste 1,47 (900 px) / 2,0 (1024) / 2,4 (1280) avant → 4,19 / 4,20 / 4,68 après ; beauté 2,69 → 7,94. Reste 4,2 à 900-1024 px pour l'orange d'accent de l'artisan sur fond sombre (thème, pas la photo : à surveiller). Lighthouse artisan 99 / 100 / 100 / 100, QA 7 types OK |

## À apprendre ensuite (ordre de valeur pour un client)
1. Menu feuilletable (07) pour restaurants : prérequis, la carte fournie par le restaurant.
2. Chiffres qui comptent (03, 08) : seulement pour de vrais chiffres du client (années, chantiers).
3. Révélations avec filet de sécurité (08) : rend tout visible même sans défilement ; à comparer avec notre `.rv`.
4. Mise en scène par métier (05, 06, 03) : un objet SVG animé propre à chaque métier à la place de l'illustration générique.
5. Titre à mot en italique + découpes obliques `clip-path` (08, 03) : style « braise »/« chantier » du générateur.
6. `animation-timeline` (07) : effet piloté par le scroll, avec repli quand le navigateur ne le gère pas.
7. Composeur / panier / click & collect (02, 06) : seulement avec un vrai besoin client (nécessite un back-end ou un formulaire).
