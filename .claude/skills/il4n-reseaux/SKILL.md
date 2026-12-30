---
name: il4n-reseaux
description: Préparer et programmer les posts quotidiens Instagram, Facebook, LinkedIn, TikTok d'IL4N via Buffer, et lire les chiffres.
---
# Réseaux
Charger aussi `il4n-maison`, `il4n-accroches`, `il4n-video`. Détail : `docs/ROUTINE-RESEAUX.md`.

## Chaque jour : une vidéo, quatre textes
| Réseau | Heure | Texte |
|---|---|---|
| Facebook | 18h30 | 2 à 4 lignes, question, « Écrivez-moi en privé », 3 à 5 mots-dièse locaux |
| Instagram | 19h | même idée, 5 mots-dièse, question en dernière ligne |
| LinkedIn | 12h30, lundi au vendredi | angle pro : ce que ça change pour le commerce, 0 à 3 mots-dièse |
| TikTok | à la main | 1 phrase + 3 mots-dièse ; TikTok n'est pas relié à Buffer : donner le fichier et le texte |
2 posts par jour et par réseau au maximum, 4 h d'écart. Jamais le même texte sur les quatre.

## Semaine
3 avant/après · 1 à 2 preuves vraies (avec accord) · 1 à 2 conseils ou humour · 1 offre claire.

## Buffer
`list_posts` d'abord (éviter les doublons) → `upload_asset` (adresse raw du fichier) → `create_post` → `get_post` pour vérifier. Publication seule autorisée dans les limites de CLAUDE.md règle 1, QA 14/14. Ne rien supprimer. Buffer ne répond pas aux commentaires : les signaler.

## Trace
Chaque post dans la collection `posts` de la page « Le bureau il4n » {jour, heure, reseau, titre, accroche, legende, etat : « Brouillon » / « Programmé » / « Publié » / « À poster à la main » / « Pas prêt », chiffres}. L'état vient de Buffer, jamais supposé.
