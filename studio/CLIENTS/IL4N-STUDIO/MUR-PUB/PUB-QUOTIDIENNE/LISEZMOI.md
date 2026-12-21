# Pub quotidienne · Page Blanche

30 jours de publications prêtes pour **Instagram, Facebook, X et Threads** : `CALENDRIER-30-JOURS.md` (textes à copier, longueurs vérifiées : X ≤ 280, Threads ≤ 500) et `calendrier.csv` (même contenu, pour un tableur ou un outil de programmation).

## Quel visuel où
| Réseau | Visuel du dossier `VISUELS/` | Texte |
|---|---|---|
| Instagram | `*_post.jpg` (4:5) + `*_story.jpg` (9:16) | colonne Instagram |
| Facebook | `*_carre.jpg` (carré) + story | colonne Facebook |
| X | `*_carre.jpg` | colonne X |
| Threads | `*_post.jpg` | colonne Threads |
Le visuel du jour N est le numéro `((N-1) mod 14) + 1`. Les jours 15 à 30 reprennent les 14 visuels avec une autre phrase d'accroche.

## Routine de 5 minutes par jour
1. Ouvrir le jour dans `CALENDRIER-30-JOURS.md`.
2. Copier le texte et le visuel pour chaque réseau, publier à la même heure chaque jour (à toi de choisir ; ajuste avec tes propres statistiques).
3. Répondre aux commentaires et messages dans la journée.
4. Noter dans `DEMARCHAGE.md` toute demande reçue.

## Avant le premier post
- Page en ligne, adresse dans la bio Instagram, puis : `python3 angles.py --lien https://adresse-de-la-page` pour mettre le vrai lien dans tous les textes, puis régénérer `CALENDRIER-30-JOURS.md`.
- Relire le jour 1. **Rien n'est publié sans ton accord.**

## Règles
- Aucun chiffre variable (cases libres, annonceurs, clics) dans ces textes. S'il est ajouté un jour, il vient du compteur de la page le jour même.
- Un annonceur n'est montré qu'avec son accord et son vrai logo (post « à la une » : à ajouter quand il y en a).
- Pas de promesse de visites, ni de résultats.

## Régénérer
`python3 angles.py [--lien URL]` puis `NODE_PATH=$(npm root -g) node studio/MODELES-RESEAUX/moteur/generer.cjs brief.json VISUELS`.
