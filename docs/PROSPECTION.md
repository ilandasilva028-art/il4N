# Prospection IL4N STUDIO : contexte à relire avant toute recherche

Mis à jour le 25/12/2026. Détails dans `reports/cible-client.md` et `reports/playbook-vente.md`.

## Qui et quoi
- **Ilan**, graphiste et créateur de sites à Sarrians (84). Site : il4nstudio.netlify.app · Instagram @il4n_studio.
- Services : sites (création, gestion, hébergement, nom de domaine), logos, flyers, menus, visuels réseaux, **vidéos publicitaires en motion design** (90 € / 140 €).
- Zone prioritaire : Sarrians, Carpentras, Orange, Avignon et alentours. France entière possible.
- **Prix : ceux du site il4nstudio.netlify.app** (relevés le 25/12/2026). Site 290 € (261 € jusqu'au 31/12), option hébergement + .fr + mises à jour 100 € **par an**, vidéo motion 90 €, vidéo 3D + voix off 140 €, menu 39 €, flyer dès 21 €, 5 visuels 59 €, Pack Canva Coiffure 39 €, Kit Visibilité Locale 24 €. Relire le site avant de citer un prix. Pas de prix dans le premier mail, on répond si on demande.
- **Méthodes par offre, scripts et head spa vérifiés :** `reports/methodes-us-offres.md`. Toujours vérifier l'opposition au registre avant de proposer un nom.
- Le prix de marché d'un site freelance est de 800 à 3 500 € : le prix de Noël est une accroche, pas un tarif durable.

## Cible type (à utiliser pour toutes les recherches)
1. **Nouveaux créateurs** (moins de 2 ans), métiers de proximité, sans site.
2. **Artisans du bâtiment et services à domicile** (plombier, électricien, maçon, plaquiste, paysagiste) : environ un sur deux n'a pas de site.
3. **Artisans d'art, boutiques, ateliers** avec Facebook seulement ou un vieux site gratuit.
4. **Restaurants et pizzerias** sur adresse gratuite (eatbu, webself, wixsite, workers.dev).

**À écarter :** franchises et chaînes, entreprises radiées ou en liquidation, sites récents et bien faits, commerces saisonniers fermés l'hiver, prospects qui ont dit « stop ».

## Priorité depuis le 25/12/2026
1. **Ouvertures récentes avec local d'abord** (moins de 4 mois, 25 km au plus) : `python3 -I outils/prospects/nouveaux.py 120 <fichier hors dépôt>`. Pour chauffagistes et maçons, garder aussi `outils/nouveaux_pros.py` (codes absents du nouvel outil).
2. **Passage sur place avec UN visuel** au nom du commerce, puis appel. **Le mail vient en dernier.** Ceci remplace la séquence « J0 mail » pour les commerces locaux.
3. « local » dans l'outil veut dire « métier de boutique », pas « boutique vue » : l'adresse peut être un domicile. Vérifier sur Google Maps avant tout passage.
4. Vérifier aussi que le nom n'est pas un commerce déjà installé qui change de société.
5. **Chaque vendredi, 4 nombres :** commerces vus, conversations, « oui, montrez-moi », ventes.
6. Avant un visuel : lire `docs/GOUT-ILAN.md`.
7. **Dépôt public :** jamais d'adresse postale, ni de fichier de noms issu du registre.

## Règles de travail
- **Jamais d'information inventée** sur un prospect : un défaut cité doit avoir été vu. Dire « je n'ai pas trouvé de site » plutôt que « vous n'avez pas de site ».
- **Rien n'est envoyé sans validation explicite d'Ilan.** Préparer des brouillons, pas des envois.
- Vérifier les doublons avant d'ajouter un prospect (`reports/prospection.md`, `reports/campagne-mails-v4.md`, Gmail).
- Chaque message contient un détail réel, une seule demande, une phrase d'opposition (« stop »).
- 2 ou 3 contacts par jour. **Séquence unique, valable pour tous les fichiers :** J0 mail, J+3 appel (ou exemple par mail si pas de numéro), J+7 une question, J+12 dernier message.
- Un « stop » ou « non » : plus jamais de contact.

- **Règles ajoutées (20/12/2026) :** ne jamais inventer de prétexte (« je cherchais… ») ni de proximité (Ilan est basé à Sarrians) ; chaque mail porte identité, source de l'adresse et « stop » ; un groupe Facebook par jour, un texte par groupe, message à l'administrateur avant ; suivi dans `reports/suivi.csv`.

## Outils et limites
- Les sites ne s'ouvrent que si leur adresse est autorisée dans l'environnement, et certains bloquent les robots (Le Bercail). Facebook et Google Maps : non. Toujours demander à Ilan de vérifier.
- Gmail : connecteur `Gmail` (pas `plugin:small-business:gmail`, qui refuse l'authentification). Il se déconnecte souvent : `/mcp`, choisir Gmail, reconnecter.
- Facebook, Instagram, groupes : Ilan publie lui-même, je rédige.

## Méthode à suivre (priorité)
- Lire `reports/methode-prospects.md` : un prospect n'entre en liste d'appel qu'avec **7 points sur 10**, dont la **preuve vue par Ilan** (site ou fiche ouverts).
- Scripts : raison + 30 secondes, **une question**, un bénéfice, un petit oui (« 3 constats gratuits » avant la maquette).
- Meilleure source de nouveaux prospects : le registre officiel (date de création + code d'activité). **Elle marche depuis le 24/12/2026** : `python3 outils/nouveaux_pros.py --mois 12` crée `reports/nouveaux-pros.csv` (Sarrians et alentours, sans les entreprises opposées à la prospection). Commencer toute recherche locale par là.

- Valeur : offrir un **mini-constat** (3 constats vrais + 1 gain rapide) avant de vendre. Voir `reports/valeur-et-accroches.md`.

- Techniques retenues (16/12/2026) : spécialisation par secteur/semaine, séquence multicanal (ci-dessus), mini-constat, passage sur place avec maquette A4, apporteurs d'affaires locaux, recommandation après livraison. Voir `reports/techniques-prospection.md`.

## Cadre légal B2B (pages de la CNIL du 10/06/2026, lues en entier le 24/12/2026)
- Mail, SMS, téléphone vers un pro : pas de consentement préalable, mais **informer** et permettre de **refuser simplement et gratuitement**. Chaque message dit qui écrit. Le message doit concerner son métier. [Mail et SMS](https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel), [téléphone](https://www.cnil.fr/fr/prospection-commerciale-par-telephone-hors-automate-dappel-quelles-sont-les-regles).
- Adresses contact@ / info@ d'une société : hors de ces règles. On garde le « stop » quand même.
- Contact pris dans un annuaire ou un registre : la personne doit être informée de l'usage de ses coordonnées. Donc dire **dès le premier message ou appel** d'où il vient et qu'elle peut refuser.
- Ne pas deviner une adresse mail (prenom.nom@…) : la CNIL a publié une fiche sur ce sujet le 16/10/2026.
- La règle du 11/08/2026 vise le démarchage téléphonique des **consommateurs**.
- Au téléphone, si on demande d'où vient le contact : dire la vérité (registre officiel, fiche Google…).

## Leçons apprises (ne pas refaire)
- Restaurants connus et fiches d'office de tourisme : mauvais prospects, ils sont déjà équipés. Partir des **créations récentes**.
- Une entreprise introuvable dans la recherche web n'est pas forcément sans site : vérifier sur Google Maps avant de le dire.
- Jeune entreprise sans numéro public : Google Maps, puis Facebook/Instagram, puis **passage sur place** si elle a un local. Ne pas aller au domicile d'un artisan.
- Un seul mail de base, une seule séquence, un seul suivi (`reports/suivi.csv`). Pas de nouveau fichier par campagne.
- Ne jamais promettre une place sur Google : « pensé pour être mieux trouvé ».

## Fichiers
- `outils/nouveaux_pros.py` et `reports/nouveaux-pros.csv` : créations récentes du registre.
- `reports/messages-ceyrat.md` : mails, DM, posts de groupes et script (version finale). `reports/suivi.csv` : suivi des contacts.
- `reports/techniques-prospection.md` : meilleures techniques et plan de reproduction.
- `reports/cible-client.md` : cible et 10 prospects.
- `reports/playbook-vente.md` : techniques de vente, séquence, objections.
- `reports/campagne-mails-v4.md` : mail de base et lignes personnalisées.
- `reports/methode-prospects.md` : méthode de qualification, sources et scripts par profil.
- `reports/speechs-percutants.md` : accroches de 10 secondes, speech de 30 secondes, objections.
- `reports/valeur-et-accroches.md` : mini-constat et formules d'accroche.
- `reports/appels-*.md` : listes d'appel et scripts.
