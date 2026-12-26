# Leçons apprises · à relire au début de chaque session

Format : date · contexte · leçon. Ajouter une ligne après chaque retour client ou erreur (commande `/retour-client`).

## Préférences d'Ilan
- 2026-12 · Ilan veut un rendu « vraiment pro », détaillé et soigné : liseré, décors, mise en scène produit, ombres/reflets. Une maquette « propre mais simple » ne suffit pas.
- 2026-12 · Toujours livrer un **dossier final complet** (imprimeur + réseaux + aperçus + zip), pas des fichiers isolés.
- 2026-12 · Aperçus à envoyer avant validation : **un seul** filigrane « IL4N STUDIO », **rouge, transparent**, basse définition. Pas de filigrane répété partout.
- 2026-12 · Quand il dit « finalise », enlever filigrane ET mention « Maquette · à valider ».
- 2026-12 · Il travaille aussi avec Claude Code sur son PC et avec Grok : garder les fichiers de contexte (`CLAUDE.md`) à jour.

## Préférences clients
- 2026-12 · Régine Roux (LR) : aime **les couleurs vives, flashy**, dans l'esprit des visuels parfums LR (dégradés rose/orange/bleu/vert, reflets de lumière). Le sobre ne lui plaît pas.
- 2026-12 · Régine : quand elle dit « ajoute X », c'est **dans le flyer existant**, pas un nouveau support à part. Demander si doute.

## Erreurs à ne pas refaire
- 2026-12 · Noms produits : vérifier sur la boutique officielle (« IN FOCUS » et non « Focus in » lu sur une photo).
- 2026-12 · Ne pas réordonner les infos client (familles olfactives : garder l'ordre « Floral – Fleurs blanches – Ambré »).
- 2026-12 · Ne pas inventer de promesse de service (« disponible à tout moment » retiré).
- 2026-12 · `pdfunite` perd la TrimBox → utiliser `studio/OUTILS/assembler.py`. Toujours passer `verif_print.py` avant de livrer.
- 2026-12 · Décors (houx, flocons, étincelles) : vérifier qu'ils ne cachent ni texte, ni logo, ni produit, ni le bas d'un mot.
- 2026-12 · Texte blanc sur un encadré blanc = invisible : vérifier les superpositions après chaque déplacement.
- 2026-12 · Photos produits LR : 440×600 max → OK en A5 (~170 ppp), pas pour une affiche.
- 2026-12 · Répondre en français, même pour un message court.
- 2026-12 · Site mobile : un bouton « Appeler » fixe ne doit pas recouvrir les boutons du premier écran (le faire apparaître après défilement).
- 2026-12 · Maquette de site pour un prospect : pas d'horaires, avis, « devis gratuit » ou zone d'intervention inventés → emplacements marqués « à valider ».

## Techniques qui marchent
- Détourage photo sur fond blanc : remplissage depuis les bords + dilatation sur les pixels ≥ 236 + plus grand composant (`detourage.py`). Sur fond sombre, rogner 2 px le contour (sinon liseré blanc).
- Reflet produit : copie retournée, alpha 30 % → 0 (voir `REGINE-ROUX-LR/SOURCES/parfums_assets.py`).
- Story à partir d'un post 4:5 : post centré + titre factuel dans la bande du haut (« Vous êtes invités ! » + dates).
- PDF Chromium : polices TTF statiques, pas de dégradé CSS/opacité/ombre si on veut du vectoriel (sinon rasterisé).
- Calendrier : vérifier le jour de la semaine des dates annoncées.
- Site vitrine : HTML une page, polices woff2 locales, JSON-LD LocalBusiness, `noindex` tant que non validé, test Playwright ordi 1440 + iPhone 13 (débordement horizontal = 0). + micro-interactions du kit `studio/SITES-KIT/` (bouton qui s'enfonce, onglets qui glissent, compteurs, accordéons, burger qui pivote) : c'est le mouvement qui fait premium.
- Rendu Playwright de plusieurs modes d'une même page : un `goto` qui ne change que le `#` ne recharge pas la page → appliquer le mode avec `page.evaluate` (sinon tous les calques sont identiques).
- Fausses maquettes en vidéo : calques séparés (fond / objets transparents / titre) → parallaxe ; mention « Exemples · commerces imaginaires » à côté du titre (pas en bas : elle recouvre les objets).
- Réseaux : partir des modèles `studio/MODELES-RESEAUX/` (un message, titre 2–6 mots, un élément énorme). En story, tout doit être plus gros (×1,25) et hors des 250 px du haut / 340 px du bas. Un mot en script sur une bande de la même couleur devient invisible : garder le titre sur le fond.
- Site vitrine : lancer `studio/OUTILS/verif_site.cjs` avant chaque livraison (vise 0 erreur). Orange de marque en texte/bouton : vérifier le contraste (≥ 4,5:1) ; garder la couleur vive pour les grands aplats, une teinte plus foncée pour le petit texte.
- Site vitrine : chaque site a une **animation signature** liée au métier (Terrassier : profil de terrain qui se dessine) + avant/après pour les métiers de transformation. Formulaire : Netlify Forms + champ piège + `data-maquette` tant que non publié ; WhatsApp seulement si le client confirme l'utiliser.
- Visuels : lancer `studio/OUTILS/verif_visuel.cjs` + regarder `test-plissement.jpg` + noter la grille `docs/GRILLE-CRITIQUE.md` avant tout envoi. Faux positifs connus : lettres empilées en relief (effet 3D) et cadres transparents sont ignorés ; les SVG n'ont pas de résolution.
- 2026-12 · Carte « Maxi maquette » (IL4N) : le numéro de téléphone, jaune clair sur violet, n'a que 2,8:1 de contraste (action principale de la carte) → l'éclaircir ou l'encadrer si la carte est réimprimée.
- 2026-12-21 · Dossier d'un « agent artistique » collé par Ilan (Bil's Hair) : plusieurs faits (téléphone, Instagram, forfait 50 €, 273 avis Google) introuvables sur Planity. Ilan : « Te fie pas à ça » → toujours revérifier les faits d'un dossier collé sur la source (Planity, site officiel) et retirer ce qui n'est pas confirmé.

## 25/12/2026 · Entraînement multi-métiers + Pellegrino v2
- Ilan veut des supports **uniques à l'image du client** : appliquer `docs/RENDRE-UNIQUE.md` avant toute maquette (exemples : `studio/ENTRAINEMENT/`).
- Pellegrino : Ilan a demandé l'aperçu **sans filigrane** « IL4N STUDIO ».
- Une police large (Syne, Chango) déborde vite : rendre le titre seul d'abord, puis fixer son corps.
- `print-base.css` impose `max-width` aux images : ajouter `max-width:none` pour une photo plus large que la page.
- Photo trop petite pour un A3 : la passer en trame de points, elle devient nette et a du caractère.
- **25/12 · Ilan : « Les flyers sont trop simples, démarque-toi ».** Aplat + formes dessinées + titre = trop simple. Niveau attendu : `studio/ENTRAINEMENT/v2/` (vraies photos montées, titre intégré à la scène, matière, profondeur avant/arrière, un effet spectaculaire lié au métier).
- Recoloriser une zone (gants rouges) : limiter le masque, ne jamais déborder sur un visage (on aurait dit une blessure).
- Photos v2 : feu Elisabeth Arnold, braises Patrick Hendry, boxe amir rostami (Unsplash). Marque du pantalon cachée par le papier déchiré.
- Vernis rouge qui coule = on dirait du sang : lettres laquées oui, coulures non.
- Une promo IL4N avec des commerces imaginaires : mention visible sur chaque image, jamais présentée comme des clients.
- Deux objets ronds côte à côte au-dessus d'une pointe = un visage (hibou, Maison Prana) : regarder l'image de loin avant d'envoyer.
- Pseudo Instagram d'Ilan : il4n.studio (point), pas de tiret bas. Vérifier un pseudo sur le compte relié avant de l'écrire.
- 26/12 · Relief calculé (`PELLEGRINO/CARTE-FIDELITE/ENTRAINEMENT-V3/matiere.py`) : crème, chocolat, papier cuivre sans photo. Teinter les ombres en chaud, sinon la crème devient du métal gris. Numéros de cases dans un coin : le tampon reste net.
- **26/12 · Ilan sur Pellegrino v3 (crème pochée + tablette en relief) : « C'est très beau et original ».** Niveau à garder : une idée propre au métier + matière en relief + la case à tamponner qui raconte le geste.
- 26/12 · Menu snack : Ilan n'aime pas le fond béton gris foncé (« j'aime pas le fond »). Pour la nourriture : fond chaud et brillant, menu sur zones claires, texte foncé.
- 26/12 · Menu snack : le carrelage rouge en relief est refusé aussi. Après un premier « j'aime pas », montrer 3 pistes très différentes côte à côte au lieu d'en deviner une seule.
- 26/12 · Menu snack : Ilan choisit le fond feu + plus d'effet. Ingrédients qui volent : seulement ceux de la carte, avec une tranche (épaisseur), ombre portée uniquement sur le titre et le produit (pas sur les flammes : effet autocollant), angles irréguliers, flammes recoloriées (sinon verdâtres).
