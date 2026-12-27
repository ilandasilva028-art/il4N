# Bibliothèque de personnalités

Cinq coachs pour Claude, chacun nourri des **idées publiques** d'un créateur qui enseigne le business et le contenu :

| Dossier | D'après | Ses sujets |
|---|---|---|
| `hormozi/` | Alex Hormozi | l'offre, la preuve, les clients, vendre et garder, le volume |
| `clouet/` | Matis Clouet | du contenu à l'appel, la prise de contact, l'équipe et les procédures |
| `mickawu/` | Mickaël Wu (@mickawu) | ce qui fait regarder, la preuve montrée, Instagram comme lieu de vente |
| `ralston/` | Caleb Ralston | la marque personnelle qui dure, la confiance, le rythme, l'équipe |
| [`kallaway/`](./kallaway/) | Kane Kallaway | stratégie de contenu, accroches, storytelling et rétention |

## Ce que c'est, et ce que ce n'est pas

- **Leurs idées, dans nos mots.** Chaque fichier résume ce qu'ils disent dans leurs vidéos, podcasts, reels et livres,
  reformulé en français. Les citations ne dépassent jamais 15 mots, et chaque idée renvoie à sa source publique
  (identifiant de vidéo YouTube et minute, code de reel, ou livre et page).
- **Aucun lien avec ces personnes.** Ce dépôt n'est ni fait, ni relu, ni approuvé par elles. Leurs chiffres sont ceux
  qu'elles annoncent, non vérifiés. Pour leurs vrais contenus, allez à la source.
- **Un coach n'imite personne.** Il dit « d'après ses vidéos, il pense que... », jamais « je ».

## Ce qu'il y a dans chaque dossier

- `IDENTITE.md` : qui il est, son offre et son public, d'après ce qu'il publie.
- `AME.md` : ce qu'il croit, sa façon de penser, ce qu'il refuse.
- `VOIX.md` : sa façon de parler et d'écrire.
- `CONSEILS.md` et `CONSEILS-*.md` : ses conseils par sujet, chacun avec sa source.
- `SOURCES.md` : ce qui a été lu.
- `ARBITRAGES.md` (lorsqu'il existe) : décisions publiques et évolution des positions.

## S'en servir comme agent Claude

1. Copiez les cinq dossiers (`hormozi/`, `clouet/`, `mickawu/`, `ralston/`, `kallaway/`) à la racine de votre projet : les fiches
   les lisent à cet endroit.
2. Copiez les fiches de `agents/` dans le dossier `.claude/agents/` de votre projet. Si vous rangez les dossiers
   ailleurs, corrigez le chemin dans chaque fiche.
3. Dans Claude Code, demandez par exemple : « Demande à perso-hormozi ce qu'il pense de mon offre », en donnant votre
   offre, votre cible et vos chiffres.
4. Pour confronter plusieurs avis, posez la même question à deux ou trois coachs : chaque fiche liste ses désaccords
   avec les autres.

Les agents lisent seulement : ils ne publient rien et ne décident rien à votre place.

## Licence

[Licence MIT](./LICENSE) pour les fiches, résumés, instructions et autres contributions originales de la bibliothèque dans la mesure où leurs auteurs détiennent les droits nécessaires. Les noms, marques, citations, œuvres et contenus des créateurs de référence ne sont pas relicenciés par ce dépôt : leurs droits et les conditions propres aux sources restent applicables. La licence ne constitue ni une affiliation, ni une approbation par les personnes étudiées.
