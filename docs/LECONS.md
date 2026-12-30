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
- 2026-12-23 · TikTok « Toi contre toi » (bonshommes animés, `tiktok/METHODE.md`) : Ilan veut « ce qui marche le mieux et la meilleure qualité possible », en s'inspirant d'un concurrent qui perce. Relevé : 15-17 s muet avec émotion = millions de vues ; les mêmes comptes en 62 s ou à 6 vidéos/jour s'effondrent.
- 2026-12-23 · Outils : « Utilise pas vidIQ, c'est payant ». Ne plus se servir de vidIQ (veille, stats, publication). Budget 0 € = aucun outil à crédits ou à abonnement, même s'il reste des crédits gratuits.
- 2026-12-24 · TikTok : Ilan trouve L'ascenseur V1 trop simple : « plus de détails, unique, meilleure accroche ». Réponse : ouvrir sur le moment le plus injuste puis rembobiner, un décor vivant à chaque étage, une fin qui surprend. À appliquer aux prochaines (METHODE.md, règles 9 et 10).
- 2026-12-24 · TikTok : l'épisode « L'immeuble » (petits personnages, plusieurs étages, flashback) est jugé « nul ». Revenir à la base : deux grands bonshommes, une idée comprise en 2 secondes. Plus unique ne veut pas dire plus compliqué.
- 2026-12-24 · TikTok : Ilan demande « nouveau script, 2 par jours ». Rythme 2 vidéos/jour (12 h 30 et 18 h 30) avec des scripts neufs (`tiktok/SCRIPTS.md`), les anciennes vidéos ne servent que de secours.
- 2026-12-24 · TikTok : chaque jour, livrer les 2 vidéos avec une description pour TikTok, Instagram et YouTube (`tiktok/DESCRIPTIONS.md`). Attention au mot « fils » (liens ou garçons) : relire chaque titre comme quelqu'un qui découvre.
- 2026-12-24 · TikTok : Ilan valide la niche « Les petites phrases qui cachent tout » et demande une voix très réaliste → narration avec le clone de sa propre voix (`tiktok/moteur/voix.py`), en local, 0 €.
- 2026-12-24 · TikTok : voix A choisie (Chatterbox, clone d'Ilan). Scripts jugés pas assez percutants → phrases de 8 mots maximum, détails concrets, silence avant le retournement, dernière phrase qui change le sens du début (7 règles en tête de `tiktok/SCRIPTS.md`).
- 2026-12-24 · Voix TikTok : choisir la meilleure prise **phrase par phrase** (chaque phrase réécoutée seule) et chercher les bouts de mots en trop avant envoi ; une phrase qui commence par « Rappelle » ou « Jeudi, il dit » est mal prononcée par le clone, préférer d'autres mots.
- 2026-12-24 · Voix TikTok : bégaiements et bouts de mots = défaut de Chatterbox **v2**. Passer à la **v3** (gratuite, MIT) ; VoxCPM2 (gratuit, Apache-2.0) pour un ton dynamique piloté.
- 2026-12-24 · Voix TikTok : clones de la voix d'Ilan jugés « bof » → narrateurs inventés (`tiktok/narrateurs/`), attendre son choix. Toujours vérifier la licence du **modèle**, pas seulement du code.
- 2026-12-24 · TikTok : voix officielle choisie = la narratrice « Femme intime » (inventée). La garder dans toutes les vidéos.
- 2026-12-26 · TikTok : Ilan demande « plus de détails, meilleure accroche et de la 3D » sur « Demain. » → passer en vraie 3D (`tiktok/moteur/3d/`), décor complet, caméra qui bouge, accroche en mouvement vers la caméra. Attendre son avis avant de refaire les anciennes.
- 2026-12-26 · TikTok 3D : Ilan demande « plus de détail sur les personnages, la maison, le ciel, meilleur rendu » → niveau attendu désormais : visages avec bouche et regard, habits et baskets, maison détaillée, ciel à vrais nuages, ombres de contact. Tout est dans `tiktok/moteur/3d/engine3d.js`, à réutiliser.
- 2026-12-26 · TikTok : Ilan demande « refait que ça soit plus un thème dans l'espace » → version lunaire de « Ça va. » (cosmonautes, base, étoiles filantes). À confirmer avec lui avant d'y passer toute la série.
- 2026-12-26 · TikTok : Ilan change de cap : « repart sur l'ancien style et une niche pour réveiller les jeunes qui se lancent dans le business », « motivation à lancer des projets et pas les lâcher, être le premier millionnaire de leur famille ». → Bonshommes 2D, niche « Le premier » (voir `tiktok/METHODE.md`). Garder l'émotion de la famille, jamais de promesse d'argent.
- 2026-12-27 · TikTok : Ilan veut des vidéos de **20 secondes** jusqu'aux 10 000 abonnés. Il lance la série 3D cubique « La ville » (`tiktok/ville3d/`), règle 1 : « un projet abandonné devient un monstre ».
- 2026-12-30 · TikTok 3D : Ilan demande « copie vraiment la référence de base » (« In this town »). « Le monstre » n'en gardait que les cubes. Recette à suivre à chaque épisode : règle étrange en 1re phrase, héros nul et moqué, pouvoir cassé, NIVEAUX visibles sur les têtes, un plan toutes les 2 s, UN mot énorme au centre, fin coupée au pire moment. Histoire, personnages et textes toujours à nous. Modèle : `tiktok/videos/31-niveau-zero`.
- 2026-12-30 · TikTok : Ilan veut de meilleures accroches. Méthode et contrôle dans `tiktok/ACCROCHES.md`, à suivre avant chaque vidéo : le titre pose une question ouverte, il ne répète pas la voix et ne donne pas la réponse.
