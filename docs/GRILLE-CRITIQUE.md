# Grille de critique · à remplir AVANT d'envoyer un visuel à Ilan

Note chaque critère de 1 à 10 en regardant l'image (pas le code). **Rien ne part tant qu'un critère est sous 8.**
Joindre les notes dans le message à Ilan (une ligne, ex. « Critique : 9 · 8 · 9 … »).

| # | Critère | Question à se poser | 8/10 = |
|---|---|---|---|
| 1 | Message en 3 s | Un inconnu comprend de quoi il s'agit et quoi faire en 3 secondes ? | titre + action visibles sans lire le reste |
| 2 | Hiérarchie | L'œil suit-il 1 → 2 → 3 sans hésiter ? Un seul élément domine ? | 3 niveaux de taille nets |
| 3 | Lisibilité | Tout se lit à la bonne distance (test du plissement, `test-plissement.jpg`) ? | titre lisible dans l'image floue |
| 4 | Contraste | Chaque texte ressort de son fond ? | `verif_visuel` sans « peu contrasté » |
| 5 | Alignements | Marges égales, bords alignés, rien de « presque » aligné ? | grille visible |
| 6 | Respiration | Du vide autour des blocs, pas de zone étouffée ni de trou ? | marges ≥ zone de sécurité |
| 7 | Couleurs | Palette du client respectée, 3 couleurs + neutres maximum ? | cohérente avec `STYLE.md` |
| 8 | Finition | Ombres, liserés, reflets, détails soignés (niveau `studio/REFERENCES/`) ? | comparable aux références |
| 9 | Exactitude | Chaque info (nom, prix, tél., date, adresse) recopiée de la source ? | 0 écart, vérifié ligne à ligne |
| 10 | Mentions & technique | Mentions légales du support, fond perdu, TrimBox, `verif_print.py` OK ? | checklist §9 de `TECHNIQUES-GRAPHISTE.md` |

## Procédure
1. `NODE_PATH=$(npm root -g) node studio/OUTILS/verif_visuel.cjs page.html print <L> <H>` (ou `post`) → 0 erreur.
2. Regarder `rendu.png`, `test-plissement.jpg`, puis noter les 10 critères.
3. Un critère < 8 : corriger, relancer, re-noter (2 à 3 tours maximum).
4. Après 3 tours sous 8 : l'écrire à Ilan franchement, avec le point faible, au lieu de le cacher.
5. Pour un livrable important, demander une relecture indépendante à l'agent `directeur-artistique`.

## Test du plissement d'yeux (à faire à chaque fois)
Le fichier `test-plissement.jpg` montre le visuel net · flou · miniature. Dans le flou, on doit encore deviner le titre,
le bloc image et l'action. Sinon la hiérarchie est ratée, même si le détail est joli.
