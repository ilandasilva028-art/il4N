# Prospection B2B · scripts prêts (brouillons, rien n'est envoyé)

## Avant d'envoyer quoi que ce soit
- [ ] Professionnels uniquement (commerces, artisans, entreprises). **Jamais de particuliers** (démarchage téléphonique B2C interdit sans accord préalable depuis le 11/08/2026).
- [ ] Adresse et téléphone **professionnels**, trouvés sur une source publique que je note dans `04-SUIVI-PROSPECTS.csv` (colonne `source_adresse`).
- [ ] Offre **en rapport direct avec leur activité** : point à confirmer sur la fiche CNIL « prospection commerciale par courrier électronique » avant le 1er envoi (non vérifié ici).
- [ ] Constat vérifié à la main (« pas de site », « dernier post en 2025 »...). **Jamais de constat deviné.**
- [ ] SIRET et adresse d'Ilan renseignés dans le pied de page.
- [ ] Liste STOP à jour : toute réponse « STOP » = adresse supprimée tout de suite, colonne `stop` = oui.
- [ ] Prix cités = prix **affichés sur le site en ligne** (site v2 à mettre en ligne d'abord).
- [ ] **Email 2 : ne pas joindre `exemple-mois/_planche.jpg` tant que le directeur artistique n'a pas donné 8/10** (7,8/10 le 21/12/2026). En attendant, remplacer la pièce jointe par un lien vers une vraie réalisation du site.

## Script réseau (WhatsApp / SMS, contacts qui ont un commerce)
> Salut [PRÉNOM], c'est Ilan (IL4N STUDIO). Je lance un « Pack Présence » pour les commerçants : un site + 4 visuels réseaux par mois, à partir de 39 €/mois pour les visuels. Maquette gratuite d'abord, tu paies seulement après l'avoir validée. Ça t'intéresse, ou tu connais quelqu'un à qui ça servirait ? Je peux t'appeler 5 minutes cette semaine.

## 3 emails à froid

**Pied de page obligatoire (sous chaque email)**
> Ilan Da Silva, IL4N STUDIO (entreprise individuelle), [ADRESSE], SIRET [À COMPLÉTER]. Je vous écris à votre adresse professionnelle trouvée sur [SOURCE : votre site / annuaire public], car votre activité de [MÉTIER] peut concerner mon service. Pour ne plus recevoir de message de ma part, répondez « STOP » : votre adresse sera supprimée aussitôt.

**Email 1 (jour 1) · objet : « [COMMERCE] : une maquette de site gratuite »**
> Bonjour [PRÉNOM],
> Je suis Ilan, graphiste à Sarrians. J'ai regardé la présence en ligne de [COMMERCE] : [CONSTAT VÉRIFIÉ].
> Je propose un site vitrine (290 €) et, si vous le souhaitez, 4 visuels pour vos réseaux chaque mois (39 €/mois). Je prépare d'abord une maquette gratuite : vous ne payez qu'après l'avoir validée.
> Voulez-vous la voir ? Un « oui » suffit.
> Ilan

**Email 2 (jour 5) · objet : « Un exemple pour [COMMERCE] »**
> Bonjour [PRÉNOM],
> Voici à quoi ressemble un mois d'abonnement (exemple pour un commerce imaginaire) : 4 visuels, un par semaine. [PIÈCE JOINTE : `exemple-mois/_planche.jpg`]
> Tarifs affichés sur il4nstudio.netlify.app. Je peux préparer la maquette de [COMMERCE] sans engagement.
> Ilan

**Email 3 (jour 10) · objet : « Dernier message »**
> Bonjour [PRÉNOM],
> Je ne vous écrirai plus après celui-ci. Si le sujet vous intéresse un jour, répondez « maquette » et je m'en occupe. Bonne saison à vous.
> Ilan

## Trame d'appel de 20 minutes
| Min | Étape | Contenu |
|---|---|---|
| 0-2 | Ouverture | « Ilan, graphiste à Sarrians, vous avez 2 minutes ? » Dire **pourquoi cette entreprise**. Si mauvais moment : proposer un rappel et noter l'heure. |
| 2-7 | Diagnostic | Comment vos clients vous trouvent ? Vous avez un site ? Qui fait vos réseaux, et combien de temps par semaine ? **Noter leurs mots exacts.** |
| 7-12 | Démo | Montrer une vraie réalisation ou `exemple-mois/_planche.jpg` ; proposer la maquette gratuite pour leur commerce. |
| 12-16 | Offre | Site 290 € · abonnement réseaux 39 €/mois (4 visuels, légendes) · Tranquillité 100 €/an. Dire les exclusions. Sans engagement après 3 mois. |
| 16-20 | Closing | Date de la maquette ; infos à fournir (nom, horaires, photos : **c'est eux qui les donnent**) ; fixer le rendez-vous de validation ; noter dans le suivi. |

## Objections
- **« Trop cher »** : la maquette est gratuite, les prix sont affichés, 39 €/mois = 9,75 € le visuel.
- **« J'ai déjà Facebook »** : un site se trouve sur Google ; les réseaux ne le remplacent pas. Ne pas citer de chiffre.
- **« Pas le temps »** : c'est justement le service ; 5 minutes par mois de leur côté.
- **« Je vais réfléchir »** : proposer la maquette sans engagement ; relance à J+3.
- **« Pas intéressé / STOP »** : remercier, noter `stop`, ne plus contacter.
