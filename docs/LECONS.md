# Leçons apprises · à relire au début de chaque session

Format : date · contexte · leçon. Ajouter une ligne après chaque retour client ou erreur (commande `/retour-client`).

## Préférences d'Ilan
- 2026-12 · Ilan veut un rendu « vraiment pro », détaillé et soigné : liseré, décors, mise en scène produit, ombres/reflets. Une maquette « propre mais simple » ne suffit pas.
- 2026-12 · Toujours livrer un **dossier final complet** (imprimeur + réseaux + aperçus + zip), pas des fichiers isolés.
- 2026-12 · Aperçus à envoyer avant validation : **un seul** filigrane « IL4N STUDIO », **rouge, transparent**, basse définition. Pas de filigrane répété partout.
- 2026-12 · Quand il dit « finalise », enlever filigrane ET mention « Maquette · à valider ».
- 2026-12 · Il travaille aussi avec Claude Code sur son PC et avec Grok : garder les fichiers de contexte (`CLAUDE.md`) à jour.

- 2026-12-21 · Objectif d'Ilan : **500 € nets/mois**, **25 h/semaine**, entreprise individuelle créée vers octobre 2026 (ACRE à vérifier : délai de 60 jours). Il veut un **prix modéré qui donne envie** : offre « Pack Présence » (site 290 € + Tranquillité 100 €/an + abonnement réseaux 39 €/mois). Dossier : `studio/OFFRE-PACK-PRESENCE/`, plan : `docs/PLAN-CASHFLOW-30J.md`.
- 2026-12-21 · Quand Ilan colle un long texte sans question, c'est une demande d'exécution : l'adapter à sa situation réelle (dépôt), vérifier les chiffres officiels sur le web, ne rien inventer, puis livrer fichiers + résumé court.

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
- 2026-12-25 · Ilan demande de « promouvoir les kits » : packs du site (Lancement 360° 97 €, Artisan 129 €, Social Media Kit sur devis). Dossier `studio/CLIENTS/IL4N-STUDIO/LIVRAISON/FINAL-PROMO-KITS/`, sources `PROMO-KITS/SOURCES/` (`sh controle.sh`). Instagram déconnecté dans Buffer ce jour-là.
- 2026-12-25 · Maquettes composées de plusieurs objets : `verif_visuel` donne 100/100 même avec des mots coupés par un autre objet. Vérifier à l’œil (ou `directeur-artistique`), piles sans chevauchement de préférence.
- 2026-12-25 · **Avant toute promo IL4N, lire le site EN LIGNE** (`curl https://il4nstudio.netlify.app/`) : les copies du dépôt (`SITE/EN-LIGNE-16-12`) étaient périmées (Social Media Kit retiré, kits Payhip ajoutés).
- 2026-12-25 · « Mes kits » chez Ilan = aussi les produits Payhip : Pack Canva Coiffure (39 €), Kit Visibilité Locale (24 €), guide gratuit « 5 erreurs Google ». Aperçus réels : branche `claude/il4n-studio-direction-yjilkc`, `site/kits/`.
