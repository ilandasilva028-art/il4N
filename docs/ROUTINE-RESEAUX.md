# Routine réseaux : 2 posts par jour (Ilan, 31/12 au soir)
> **2 posts différents par jour, vers 12h30 et 18h30.** Depuis le 01/01/2027, quatre formats seulement : **vidéo unique, carrousel de ce qu'il sait faire, conseil, texte simple**. Deux formats différents dans la journée, trois vidéos par semaine au plus. Prendre d'abord dans `docs/SCRIPTS-TENDANCE.md`. Cette ligne gagne sur les points 1 et 2 plus bas.
> **Règle du 31/12/2026, elle gagne sur tout ce qui suit : rien n'est publié ni programmé sans qu'Ilan valide le lot exact** (vidéo, texte, réseau, heure). La routine fabrique, contrôle, enregistre en brouillon et lui montre. Après son oui, tout le lot est programmé sans redemander.
> **Le Juge passe avant Ilan** (31/12) : agent `juge` sur les fichiers finis, les légendes et les 5 phrases de groupes, en un seul passage. BLOQUÉ : corrigé puis rejugé, ou pas montré. Verdict et texte exact dans la fiche (`agents/gardien.md`), légende complète dans `legende`.
> **Trois règles de texte** (Ilan, 31/12) : accroche concrète, forme différente à chaque post, une seule demande. Détail : skill `il4n-reseaux`. Sous 8 au Juge : réécrit une fois avant d'être montré.
> **D'abord lire `arret/bureau`** : si `actif` est vrai, ne rien faire.

Demande d'Ilan, 25/12/2026, mot pour mot : « mon but à la fin, c'est que je n'ai plus besoin de rien faire et que ça cherche deux vidéos par jour avec des scripts de tendance qui marchent, que les concurrents ont fait, qui vendent, qui ont de l'interaction » · « Que sa gère les réseau de a a z ».
Ne pas lui demander de voix ni de photo (s'il en envoie, les utiliser). Sa validation du lot, elle, est obligatoire.

Confirmé le 30/12/2026 : « tous les jours, des vidéos avec un potentiel de viralité élevé partent sur tous mes réseaux sociaux, avec une belle qualité d'image ». **Une vidéo excellente vaut mieux que deux moyennes** : la B ne part que si elle est du même niveau que la A.
**Filtre « partageable », avant de fabriquer** (nos vidéos partagées 10 ou 11 fois ont toutes ça, voir skill `il4n-preuves`) : un objet ordinaire se transforme sous nos yeux · compris sans le son en 1 seconde · un commerçant l'enverrait à un collègue · la surprise arrive avant la 4e seconde · on voit un de nos produits. Un seul non = autre idée. La viralité ne se promet jamais : on la mesure.

**Règles absolues** : aucune dépense (seule exception : l'abonnement ElevenLabs d'Ilan) · nom « il4n Studio » · prix relus sur https://il4n.fr le jour même (aucune offre −20 % ou −10 % après le 31/12/2026) · aucun faux avis, client, chiffre ou urgence · travail d'un client seulement avec son accord · « Exemple · commerce imaginaire » à l'écran · aucune musique protégée ni personne réelle recréée · on reprend le **format** d'un concurrent, jamais son texte, ses images ni sa musique.
**Vidéos en motion design Blender (Ilan, 30/12/2026)** : partir de `outils/video-blender/`. Regarder d'abord `reports/video-AAAA-MM-JJ.md` : si la vidéo du jour y est déjà notée « en rendu » ou « prête », la finir, ne pas en refaire une.

1. **Avant** : `git pull --rebase` sur la branche marketing, puis `git fetch origin claude/il4n-studio-direction-yjilkc`. Relire PLAN-VIDEO-QUOTIDIEN §3 et AMELIORATION-CONTINUE §10, §14, §15, §17. `list_posts` : un post déjà programmé compte. **2 posts par jour et par réseau au plus, 4 h d'écart ; LinkedIn, un seul.**
2. **Les jours avec vidéo : une seule** (A ou B, à tour de rôle)
   - **A, 12h30, tendance** : le prochain script non barré de `docs/SCRIPTS-TENDANCE.md` (branche direction). Moins de 4 restants dans un format : voir la fin de ce fichier.
   - **B, 18h30** : la ligne du jour de PLAN-VIDEO-QUOTIDIEN (après le 31/01/2027, écrire le mois suivant). Une vidéo finie jamais publiée passe d'abord.
   - Script ≥ 85/100 sans ❌. 9:16, 10 à 15 s, une scène, un geste, mise en scène différente des deux jours précédents, mouvement dès l'image 0, tout centré. Réutiliser `kit3d` et `serie-crayon`. 2 tours de planches regardées, puis **QA 14/14** (3 essais) ; sinon non publiée, et le dire.
3. **Après le oui d'Ilan**, sur les comptes déjà reliés à Buffer : commit + push, envoi direct du fichier à Buffer (`upload_asset` avec `file`, ou `upload_client_file` ; l'adresse raw.githubusercontent.com ne marche plus dès que le dépôt est privé), `create_post` programmé, puis `get_post` pour vérifier.
   - Facebook 18h30 · LinkedIn : une seule, la plus utile aux pros, du lundi au vendredi à 12h30 · Instagram 19h · TikTok, YouTube : dès qu'ils sont reliés.
   - Légende : 2 à 4 lignes, une question facile (oui/non, A ou B ; jamais « Commentez MOT »), 3 à 5 mots-dièse locaux.
   - Ne rien supprimer, ne pas toucher aux posts déjà programmés.
4. **Chiffres** : 7 derniers jours avec `includeMetrics`. Le lundi, garder les formats au-dessus de la moyenne, arrêter ceux deux fois en dessous. Signaler les commentaires (Buffer ne permet pas d'y répondre).
5. **Page « Le bureau il4n »** (artefact `8bf61006-8014-4d5b-84e7-697f4190ce5e`, `db_write`) : `videos/AAAA-MM-JJ-a` et `-b` avec jour, heure, titre, reseaux, etat (« Programmée », « Publiée », « Pas prête »), chiffres lus dans Buffer.
6. **Message, 4 lignes max** : la vidéo, le chiffre de la veille, un problème s'il y en a un. Tant que TikTok n'est pas relié : le fichier et sa légende TikTok.
