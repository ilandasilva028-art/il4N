# Méthode : trouver de meilleurs prospects, mieux leur parler (11/12/2026)

## Ce qui n'allait pas (constat honnête)
1. Trop de prospects sans vrai besoin : sur 71 fiches, 38 ont un site qui fonctionne (note 2).
2. Des défauts repérés dans des résultats de recherche, jamais vus sur le site : risque de parler d'un problème qui n'existe plus.
3. Des numéros pris sur des annuaires, parfois anciens.
4. Des scripts qui vendent tout de suite au lieu de poser une question.

## Règle d'or : un prospect n'entre dans la liste d'appel que s'il a **au moins 7 points sur 10**

| Critère | Points |
|---|---|
| **Preuve vue de ses yeux** (Ilan a ouvert le site ou la fiche Google et constaté l'absence ou le défaut) | 0 ou 3 |
| **Entreprise récente** (créée depuis moins de 2 ans) ou en pleine saison (Noël, fêtes) | 0, 1 ou 2 |
| **Métier qui vit de la recherche locale** (bâtiment, dépannage, coiffure, restauration, ateliers) | 0, 1 ou 2 |
| **Contact direct vérifié** (numéro de mobile du dirigeant, pas un standard) | 0 ou 2 |
| **Pas d'agence ni de site récent** | 0 ou 1 |

Sans preuve vue (0 sur le premier critère), le maximum est 7 : **la preuve est le critère décisif**.

## Les 60 secondes avant chaque appel (obligatoire)
1. Tape le nom + la ville sur Google. Note ce que tu vois : site oui/non, fiche Google, avis.
2. Ouvre Google Maps : la fiche a-t-elle un bouton « Site Web » ?
3. Ouvre leur page Facebook ou Instagram : dernier post, activité récente.
4. Note **deux faits vrais** à citer. Pas deux faits, pas d'appel.

## Sources pour trouver de vrais nouveaux prospects (ordre de qualité)

| # | Source | Comment | Ce que ça donne |
|---|---|---|---|
| 1 | **annuaire-entreprises.data.gouv.fr** | Recherche avancée : département 84, **en activité**, date de création après 01/06/2025, activité 43 (bâtiment), 96.02A (coiffure), 56 (restauration), 47 (commerce) | Les vraies créations récentes, avec dirigeant et adresse |
| 2 | **Google Maps** | « plombier Carpentras » : cherche les fiches **sans bouton Site Web**, avec peu d'avis et récentes | Preuve visible de l'absence de site |
| 3 | **Facebook** : groupes locaux et pages récentes | « Nouveau à Carpentras », « ouverture », « inauguration » | Entrepreneurs qui viennent de se lancer et en parlent |
| 4 | **Chambre de métiers (CMA 84) et CCI** | Annuaire des artisans et nouvelles immatriculations | Artisans du bâtiment et métiers d'art |
| 5 | **Écho du Mardi, mairies, marchés de Noël** | Annonces d'ouverture, exposants | Commerçants en pleine saison |

**Pour que Claude fasse la source n°1 automatiquement :** l'API `recherche-entreprises.api.gouv.fr` est dans les hôtes autorisés de l'environnement, mais elle a refusé la connexion dans cette session (« connection reset »). À retester dans une nouvelle session.

## À écarter tout de suite
Franchises et chaînes, entreprises radiées, sites récents bien faits, entreprises déjà contactées, prospects qui ont dit « stop », commerces fermés l'hiver.

## Scripts améliorés

### Structure commune (4 étapes, 2 minutes)
1. **Raison de l'appel + permission courte** : « Bonjour [prénom], c'est Ilan, graphiste à Sarrians. Je vous appelle à cause de [fait vrai]. Je peux avoir 30 secondes ? »
2. **Une question sur leur situation** (pas une vente) : elle les fait parler et révèle le vrai besoin.
3. **Reformuler + un seul bénéfice**, lié à ce qu'ils ont répondu.
4. **Un petit oui** : pas « un site », mais **« 3 constats gratuits sur votre présence en ligne »** ou **« une maquette gratuite »**. Fixer la suite : « Je vous l'envoie ce soir par mail ou par SMS ? »

**Pourquoi « 3 constats gratuits » en premier choix :** c'est plus facile de dire oui à « je vous envoie ce que j'ai vu » qu'à « je vous fais une maquette ». La maquette vient ensuite.

### A. Nouveau créateur (artisan, auto, service)
> « Bonjour [prénom], c'est Ilan, graphiste à Sarrians, tout près de chez vous. Je vous appelle à cause de votre ouverture à [ville]. Je peux avoir 30 secondes ?
> Félicitations ! Question : aujourd'hui, vos premiers clients vous trouvent comment ?
> *(écoute)* Je comprends. Un client qui entend parler d'une nouvelle entreprise la cherche sur Google avant d'appeler, et je n'ai pas trouvé de site pour [nom].
> Je peux vous envoyer ce soir 3 constats gratuits sur votre présence en ligne, et une maquette si ça vous plaît. Par mail ou par SMS ? »

### B. Artisan du bâtiment ou dépannage (plombier, électricien, maçon)
> « Bonjour, c'est Ilan, graphiste à Sarrians. Je vous appelle à cause de votre activité de [métier] à [ville]. Je peux avoir 30 secondes ?
> Question : vos nouveaux clients, ils viennent surtout du bouche-à-oreille ou de Google ?
> *(écoute)* Quand quelqu'un a [une fuite / une panne], il tape « [métier] [ville] » sur Google. Je n'ai pas trouvé de site pour [nom].
> Je vous envoie ce soir 3 constats gratuits, et une maquette de page avec votre numéro et vos zones d'intervention. Par mail ou par SMS ? »

### C. Restaurant, pizzeria, boulangerie
> « Bonjour, c'est Ilan, graphiste. Je vous appelle à cause de [fait vrai : site en construction / adresse gratuite / carte]. Je peux avoir 30 secondes ?
> Question : vos clients vous appellent beaucoup pour commander ou réserver ?
> *(écoute)* Un site avec votre carte et un bouton pour appeler ou réserver, ça vous enlève ces appels pendant le service.
> Je vous envoie une maquette gratuite avec votre carte. Par mail ou par SMS ? »

### D. Artisan d'art, boutique, atelier
> « Bonjour, c'est Ilan, graphiste à Sarrians. Je vous appelle à cause de votre [atelier / boutique]. Je peux avoir 30 secondes ?
> Question : vos clients viennent surtout du tourisme et du bouche-à-oreille ?
> *(écoute)* Un site avec vos créations en photos et vos horaires, c'est ce que regardent les gens avant de se déplacer, surtout en saison.
> Je vous envoie ce soir 3 constats gratuits et une maquette. Par mail ou par SMS ? »

### E. Site cassé ou piraté (urgent)
> « Bonjour, c'est Ilan, graphiste. Je vous appelle à cause de votre site [adresse]. Je peux avoir 30 secondes ?
> Quand je l'ouvre, je vois [fait exact]. Vous étiez au courant ?
> *(écoute)* Je ne vous demande rien : je regarde gratuitement ce qui s'est passé, et je vous envoie ce soir ce qu'il faut faire pour le remettre en état. Je vous écris à quelle adresse ? »

## Après l'appel
- **Pas de réponse :** message vocal de 15 secondes, puis un SMS : « Bonjour, Ilan (graphiste à Sarrians). Je vous ai appelé au sujet de [fait vrai]. Je vous envoie 3 constats gratuits par mail si vous me donnez votre adresse. »
- **Un oui :** envoie ce que tu as promis **dans l'heure**. C'est ce qui fait la confiance.
- **Non :** « Merci, bonne continuation ! », tu notes « Opposé », jamais de relance.

## Boucle d'amélioration
Après chaque série de 10 appels, note : combien ont décroché, combien ont dit oui à l'envoi, combien ont répondu après. Change **une seule chose** à la fois (la question de l'étape 2, ou la phrase d'accroche) et compare.
