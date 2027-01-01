---
name: il4n-reseaux
description: Préparer et programmer les posts quotidiens Instagram, Facebook, LinkedIn, TikTok d'IL4N via Buffer, et lire les chiffres.
---
# Réseaux
**Lire `il4n-preuves` : nos vrais chiffres passent avant les conseils du web.**
Charger aussi `il4n-maison`, `il4n-accroches`, `il4n-video`. Détail : `docs/ROUTINE-RESEAUX.md`.

**Du 4 au 8/01** : pas de préparation chaque jour. Un lot par semaine, validé le vendredi, une seule grosse vidéo (`memoire/decisions.md`).

## Chaque jour : 2 posts, 2 formats différents (Ilan, 01/01/2027)
**Quatre formats, rien d'autre : vidéo unique, carrousel de ce qu'il sait faire, conseil, texte simple.** Plus d'image seule. Instagram n'accepte pas le texte seul : là, le conseil devient un carrousel. Réserve prête : `docs/SCRIPTS-TENDANCE.md`.
| Réseau | Heure | Texte |
|---|---|---|
| Facebook | 18h30 | 2 à 4 lignes, une seule demande (règle 3 plus bas), 3 à 5 mots-dièse locaux |
| Instagram | 19h | même idée, autre phrase, une seule demande, 5 mots-dièse |
| LinkedIn | 12h30, lundi au vendredi | angle pro : ce que ça change pour le commerce, 0 à 3 mots-dièse |
| TikTok | à la main | 1 phrase + 3 mots-dièse ; TikTok n'est pas relié à Buffer : donner le fichier et le texte |
2 posts par jour et par réseau au maximum, 4 h d'écart. Jamais le même texte sur les quatre.

## Semaine (à tester)
**Une seule grosse vidéo**, 2 ou 3 carrousels simples les autres jours, des conseils et des textes entre les deux. Un jour sans bonne idée : rien. Chaque vendredi, garder ce qui amène des messages.

**Un gagnant se décline, il ne se republie pas** (Ilan, 01/01) : gagnant = 3 fois le milieu de nos vidéos, ou une demande de commerçant. Alors 4 versions en 14 jours : autre première seconde, autre premier écran, autre métier, autre angle. Jamais le même fichier recoupé. Pas de gagnant : changer d'accroche. Test en cours : `docs/SCRIPTS-TENDANCE.md`.

## Buffer
`list_posts` d'abord (éviter les doublons) : chercher par dates (`dueAt`), un seul `status` à la fois, car plusieurs ensemble ont répondu « vide » à tort le 31/12 → `upload_asset` (envoi direct du fichier) → `create_post` → `get_post` pour vérifier. **Aucune publication seule** : montrer à Ilan le lot exact (vidéo, texte, réseau, heure), attendre son oui, puis tout programmer. En attendant : brouillon. QA 14/14. Ne rien supprimer. Buffer ne répond pas aux commentaires : les signaler.

## Trace
Chaque post dans la collection `posts` de la page « Le bureau il4n » {jour, heure, reseau, titre, accroche, legende, etat : « Brouillon » / « Programmé » / « Publié » / « À poster à la main » / « Pas prêt », chiffres}. L'état vient de Buffer, jamais supposé.

## Ce qui est mis en avant (relevé du 30/12/2026, à revoir chaque mois par la veille)
| Fait | Confiance | Ce qu'on en fait |
|---|---|---|
| Instagram regarde surtout le temps passé, les « j'aime » et les envois à un ami (Mosseri, janvier 2025) | parole du patron, rapportée | finir sur une chose qu'on a envie d'envoyer à un collègue commerçant |
| Facebook pousse le contenu fait soi-même et réduit les reprises (Meta, mars 2026) https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/ | officiel | nos rendus, nos chantiers, jamais une vidéo reprise ; pas de logo d'une autre appli dans l'image |
| Chez nous : l'objet qui se transforme et le problème dit cash (283 et 281 personnes) | mesuré, petit nombre | au moins 3 vidéos sur 7 |
| « Un envoi vaut 3 à 5 j'aime », « 10 reprises = banni » | avis de blog | ne pas citer |

## Quatre rendez-vous que les gens reconnaissent (une série vaut mieux que des posts isolés)
- **Avant / après** : un support ordinaire devient le leur, sous nos yeux.
- **Le défaut** : une erreur de commerçant montrée en 3 secondes, la correction ensuite.
- **L'atelier** : comment un détail est fait (vrai écran, vraie main).
- **Chez vous** : un métier du Vaucluse, un commerce imaginaire, dit comme tel.

## Avant de programmer, quatre oui
On comprend sans le son en 1 seconde · un commerçant l'enverrait à un autre · « il4n » écrit et dit dans les 5 premières secondes (en test) · une seule demande à la fin. Un non = on refait l'accroche, pas la vidéo entière.

## Quatre réseaux, quatre personnes
Le réflexe : une légende, raccourcie trois fois. À la place, dire à qui on parle avant d'écrire :
- **Facebook** : une voisine de Sarrians qui connaît le boulanger. On raconte.
- **Instagram** : une coiffeuse entre deux clientes. Une phrase, un détail à regarder.
- **LinkedIn** : l'imprimeur qui sait si on dit des bêtises. Ce qu'on a raté ou appris en le faisant.
- **TikTok** : quelqu'un qui ne connaît ni Ilan ni la région. Une phrase.
Commencer par un moment vrai de la fabrication (la couleur refusée, la version jetée). Pas de moment vrai : décrire ce qu'on voit, rien de plus. **Jamais de récit inventé** (« ce matin un client m'a dit… »). Pas de question à la fin deux jours de suite.

## Commenter et écrire, sans robot (31/12/2026)
LinkedIn et Instagram peuvent bloquer un compte qui commente ou écrit par un robot ou une extension : jamais, même gratuit. Règle LinkedIn : https://www.linkedin.com/help/linkedin/answer/a1341387
- **Messages** : bureau, onglet Messages, « Copier et ouvrir ». Ilan colle et envoie.
- **Commenter chez les autres** : Ilan envoie la capture ou le texte du post, on rend un commentaire de 1 ou 2 phrases, un détail du post, rien à vendre.
- **Répondre sous nos posts** : Buffer, onglet Community (à essayer, annoncé dans l'offre gratuite).

## Trois règles pour chaque texte (Ilan, 31/12)
1. **Accroche concrète** : la première ligne montre un détail qu'on voit dans l'image, un mot écrit dessus ou un vrai prix du site. Jamais une promesse, jamais un délai qu'Ilan n'a pas fixé.
2. **Une forme différente à chaque post** : relire les 5 derniers textes. Même début, même ordre ou même fin : réécrire. Facebook et LinkedIn ne partagent aucune phrase.
3. **Une seule demande**, à la fin, avant les mots-dièse : écrire en privé OU répondre à une question. Jamais les deux. Elle ne contredit pas celle de la vidéo.
- Une vidéo avec une voix de synthèse : le dire dans la légende (« Voix générée par IA »). Ne remercier que pour ce qui a été vraiment vendu (7 posts bloqués le 31/12).

## Score : 8,3 sur 10
Jugé par le Gardien le 31/12/2026 sur : les textes de la vidéo du 31/12, notés avec elle, pas à part. Passages : 8,3.
Texte changé le 31/12/2026 après cette note : à renoter sur un vrai travail.
