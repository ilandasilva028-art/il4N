---
name: post-reseaux
description: Créer des visuels réseaux sociaux percutants (post Instagram/Facebook, story, carré) pour un client d'IL4N STUDIO à partir des modèles réutilisables. À utiliser quand Ilan demande un post, une story, une promo, une annonce ou une série de visuels réseaux.
---
# Post réseaux IL4N

1. Lire `docs/LECONS.md`, la fiche client `studio/CLIENTS/<CLIENT>/CLAUDE.md` et `studio/MODELES-RESEAUX/GUIDE.md`.
2. Rassembler les infos **exactes** du client (message, capture, site). Ce qui manque : le demander, ne jamais l'inventer.
3. Choisir le modèle selon le besoin (tableau du GUIDE) et le thème proche de l'identité du client ; mettre ses vraies couleurs dans `couleurs` et son logo dans `logo` (sans le modifier).
4. Écrire le brief : copier `studio/MODELES-RESEAUX/exemples/_MODELE-brief.json` vers `studio/CLIENTS/<CLIENT>/RESEAUX/brief-<projet>.json`. `source` obligatoire. Titre 2 à 6 mots.
5. Générer : `NODE_PATH=$(npm root -g) node studio/MODELES-RESEAUX/moteur/generer.cjs <brief> studio/CLIENTS/<CLIENT>/RESEAUX/<projet>`
5b. Carrousel (`modele: carrousel`), série de la semaine (`jour` sur chaque post) et légendes (`LEGENDES.txt`) : voir le GUIDE §5.
6. Lire `_rapport.txt` et **regarder `_planche.jpg`**. Corriger le brief (titre plus court, autre modèle) tant que ce n'est pas parfait.
7. Livrer selon la structure standard (`2-RESEAUX/` + `LEGENDE.txt`), aperçu filigrané dans `A-ENVOYER/` avant paiement.
7b. Contrôle : `verif_visuel.cjs <post.html> post` si le visuel est refait à la main, puis grille `docs/GRILLE-CRITIQUE.md` (rien sous 8/10).
8. Envoyer la planche à Ilan (SendUserFile). Rien n'est publié sans son accord.
