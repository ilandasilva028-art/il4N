# Plan cash flow 30 jours · IL4N STUDIO (V1, 20/12/2026)

Le « méga-prompt » collé par Ilan a été exécuté avec sa vraie situation (voir CLAUDE.md, docs/REPRISE.md, docs/IDEES-SITES-UNIQUES.md).
**Rien n'est publié ni envoyé.** Les prix de l'abonnement sont des **propositions** : ne les citer nulle part tant qu'ils ne sont pas validés par Ilan et affichés sur le site.

## 0. Résultat en 6 lignes
- **Offre gagnante : « Pack Présence »** = site vitrine (290 €, déjà au tarif) + **abonnement 99 €/mois** (6 visuels réseaux + gestion du site + 1 rapport mensuel). On vend avec ce qu'Ilan a déjà : site, générateur de visuels réseaux, maquette gratuite.
- **Pas d'agence d'automatisation IA** : aucune preuve de compétence ni de client dans le dépôt, et le vrai atout d'Ilan (graphisme + site) est ailleurs.
- **30 jours réalistes : 3 sites signés, 435 € d'acomptes encaissés, 870 € de chiffre d'affaires** (soldes inclus, vers J30-J40). Pas 1 500 € nets : c'est irréaliste en un mois.
- **1 500 € nets/mois : mois 7 à 8**, avec ~16 abonnés + 2 sites/mois, soit ~14 h/semaine.
- **3 000 € nets/mois ne tient pas en 15 h/semaine** à ce prix (il faut ~26 h/semaine). À décider plus tard.
- Prochaine action d'Ilan : valider l'offre et le prix, puis faire les 10 appels déjà prêts (`suivi.csv`).

## Hypothèses (à corriger par Ilan)
| Paramètre | Valeur retenue | Source |
|---|---|---|
| Compétences | graphisme, flyers/menus, sites vitrines, visuels réseaux | CLAUDE.md |
| Budget | 0 € | CLAUDE.md |
| Temps | **15 h/semaine** (hypothèse) | à confirmer |
| Objectif | **1 500 € nets/mois** en étape 1 (3 000 € en étape 2) | hypothèse |
| Délai 1er encaissement | 14 à 30 jours (acompte) | hypothèse |
| Cible | commerces et artisans de Sarrians, Carpentras, Avignon | docs/ROUTINE-QUOTIDIENNE.md (T4) |
| Statut | entreprise individuelle avec SIRET (mentions légales du site, 16/12) ; micro-entreprise **supposée** ; BNC **supposé** | A-LIRE.md du site v2 |

## Chiffres officiels vérifiés (recherche du 20/12/2026)
Sites tiers concordants ; **confirmer sur urssaf.fr / impots.gouv.fr avant de s'y fier pour une déclaration.**
- Cotisations micro 2026 : **25,6 % BNC** (autres prestations), 21,2 % BIC services, 12,3 % vente. [economie.gouv.fr](https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprises-quel-est-le-montant-de-vos-cotisations-sociales) (un site cite 26,1 % : à vérifier sur l'espace URSSAF d'Ilan).
- Plafond micro services **83 600 €** ; franchise TVA services **37 500 €** (majoré 41 250 €). [Legifiscal](https://www.legifiscal.fr/actualites-fiscales/4436-nouveaux-seuils-micro-entreprises-annee-2026.html)
- ACRE : exonération ramenée de 50 % à **25 %** pour les créations à partir du **1er juillet 2026** (décret 2026-69 du 6 février 2026). [service-public](https://entreprendre.service-public.gouv.fr/actualites/A18795?lang=fr). Durée exacte non confirmée.
- Stripe France : **SEPA 0,35 €** (page officielle) ; cartes EEE 1,5 % + 0,25 € (sources tierces concordantes). [Stripe](https://stripe.com/fr/payments/pricing)
- Facture électronique : **réception** possible obligatoire depuis le 1er septembre 2026 (même en franchise de TVA) ; **émission + e-reporting au 1er septembre 2027**. Gratuité d'une plateforme agréée : non confirmée.
- Démarchage téléphonique **B2C** : opt-in obligatoire depuis le 11 août 2026, Bloctel supprimé. [DGCCRF](https://economie.gouv.fr/dgccrf/les-fiches-pratiques/les-regles-du-demarchage-telephonique-simposant-aux-entreprises)

**Non vérifié dans le texte collé** (à ne pas utiliser tel quel) : taux légal de pénalités 12,40 %, supplément Stripe Invoicing 0,4 %, statistiques ChartMogul / Qoren / OracleSquare / Blend (sources américaines), détail des conditions B2B « lien direct avec la profession ».

---

## 1. Choix du modèle (notes /5, estimations d'après les actifs du dépôt)
| Critère | A. **Pack Présence** (site + abonnement visuels) | B. Agence automatisation IA | C. Print à l'unité (flyers, menus) |
|---|---|---|---|
| Délai au 1er euro | 4 (acompte 145 € dès la commande) | 2 (aucun client, aucune démo) | 5 (21 à 49 € rapides) |
| Marge / temps passé | 3 (~34 €/h net sur le site, ~24 €/h sur l'abonnement) | 3 (inconnu) | 2 (petits tickets) |
| Récurrence | 4 (99 €/mois) | 4 | 1 |
| Risque d'attrition | 3 (petits commerces) | 2 (dépend des outils) | 5 (rien à perdre) |
| Vente en 1 appel | 4 (maquette gratuite, prix affichés) | 2 (offre abstraite) | 4 |
| **Total** | **18** | 13 | 17 |

**Décision : A.** Le print (C) reste en vente à la carte, pas en offre principale. L'agence IA (B) est écartée.

## 2. Fiche d'offre : « Pack Présence » (nom provisoire)
- **Cible :** commerçants et artisans indépendants (restaurant, boulangerie, coiffeur, artisan du bâtiment...) sans site ou avec un site abandonné, qui postent peu ou mal sur les réseaux.
- **Douleur :** pas de site = invisible quand le client cherche le commerce ; réseaux irréguliers faute de temps. *Ne pas chiffrer la perte tant qu'aucune donnée réelle n'existe.*
- **Promesse mesurable (avant/après) :** avant = pas de site, 0 visuel régulier ; après = site en ligne + 6 visuels livrés chaque mois. Promesse de **livrables**, pas de résultats commerciaux.
- **Livrables (liste fermée) :**
  1. Site vitrine (offre existante, 290 €).
  2. Chaque mois : 6 visuels (post 1080×1350 + story 1080×1920 + carré, légende rédigée).
  3. Gestion du site : 1 mise à jour de contenu par mois.
  4. Rapport d'1 page à chaque fin de mois.
- **Exclusions :** publication et gestion des comptes, réponses aux messages/commentaires, photos et vidéos, publicité payante, impression (à la carte), plus de 2 retouches par visuel, développement sur mesure, textes/photos fournis par le client sous 5 jours (sinon le visuel passe au mois suivant).
- **Garantie réaliste :** maquette gratuite avant tout paiement ; acompte seulement après validation de la maquette ; abonnement sans engagement au-delà de 3 mois (préavis 30 jours). Aucune garantie de résultats.

## 3. Tarification et unit economics
**Prix proposés (à valider)** : site 290 € (déjà affiché) ; abonnement **99 €/mois**. Repère : ta grille actuelle, 5 visuels = 59 €, 1 visuel = 15 €, donc 6 visuels à la carte = 74 € ; l'abonnement ajoute la gestion du site et le rapport pour +25 €.

**Formule Prix = Coût ÷ (1 − marge)** : coût = 3 h × 20 €/h = 60 €. Avec 70 % de marge cela donnerait 200 €/mois, invendable à Sarrians. Les marges de 70 % des guides américains ne s'appliquent pas ici. On part donc du prix du marché local (99 €) et on réduit le temps avec `generer.cjs` (2 h au lieu de 3 h = 40 € de coût, marge 60 %).

**Prélèvements sur le chiffre d'affaires** (BNC 25,6 % + CFP 0,2 % + versement libératoire 2,2 %, si éligible) = **28 %**. L'impôt sur le revenu s'y ajoute si pas de versement libératoire.
| Poste | Site 290 € (CB) | Site 290 € (SEPA) | Abonnement 99 € (SEPA) | Abonnement 99 € (CB) |
|---|---|---|---|---|
| Frais de paiement | 4,60 € | 0,35 € | 0,35 € | 1,74 € |
| Cotisations + CFP + VFL (28 %) | 81,20 € | 81,20 € | 27,72 € | 27,72 € |
| **Net** | **204,20 €** | **208,45 €** | **70,93 €** | **69,54 €** |
| Temps | 6 h | 6 h | 3 h/mois | 3 h/mois |
| Net par heure | ≈ 34 €/h | ≈ 35 €/h | **≈ 24 €/h** | ≈ 23 €/h |
Temps estimés (6 h, 3 h) : **à mesurer sur les 3 premiers clients**, puis corriger. Outils : 0 €.

**Combien de clients ?** (net × 1/0,72 = chiffre d'affaires nécessaire)
| Objectif net | CA mensuel | Mix | Heures/semaine | Seuil TVA (37 500 €/an) |
|---|---|---|---|---|
| **1 500 €** | ≈ 2 083 € | 16 abonnés (1 584 €) + 2 sites (580 €) = 2 164 € | ≈ 14 h | non atteint (25 000 €/an) |
| 3 000 € | ≈ 4 167 € | 30 abonnés + 4 sites = 4 130 € | ≈ 26 h | atteint en ~9 mois (3 125 €/mois en moyenne) |
**Rampe réaliste** : 3 sites/mois, 70 % prennent l'abonnement (hypothèse). CA du mois n = 870 + 2,1 × (n−1) × 99 : 1 078 € au mois 2, ~1 700 € au mois 5, **≈ 2 117 € au mois 7**. L'attrition et les ventes à la carte décalent de ±1 mois : **objectif 1 500 € nets = mois 7 à 8**.
**TVA :** au-delà de 37 500 € l'an, la TVA s'applique l'année suivante (dès 41 250 €, immédiatement). Les commerces non assujettis la paient en plus : prévoir les prix HT/TTC avant.

## 4. Stack à 0 €
| Besoin | Outil | Coût | Note |
|---|---|---|---|
| Visuels | `generer.cjs` (8 modèles, 8 thèmes) + `verif_visuel.cjs` | 0 € | déjà en place |
| Sites | `SITES-KIT` + Netlify | 0 € | domaine perso au client |
| Paiement | Stripe (SEPA pour l'abonnement, carte pour l'acompte) | pas d'abonnement | **Ilan doit créer le compte** |
| Facturation | logiciel avec **plateforme agréée** pour la réception | à choisir | liste officielle sur impots.gouv.fr ; gratuité non confirmée |
| Suivi | `suivi.csv` + 1 tableur | 0 € | déjà prêt |
Ne rien acheter avant la première vente payée. Mention de franchise sur les factures : à revérifier (une source annonce un changement de référence légale au 1er janvier 2027).

## 5. Acquisition B2B (14 jours)
**Règles :** appels et emails B2B uniquement, vers des professionnels, sans lien avec le B2C (interdit sans opt-in). Pour les emails : identité claire, source de l'adresse, désinscription simple, liste STOP respectée tout de suite. Avant d'appeler ou d'écrire : vérifier le point précis « lien direct avec la profession » sur la fiche CNIL/DGCCRF (non vérifié ici). **Ne jamais écrire « vous n'avez pas de site » sans l'avoir vérifié.**

### Script réseau (WhatsApp / SMS, contacts qui ont un commerce)
> Salut [PRÉNOM], c'est Ilan (IL4N STUDIO). Je lance un abonnement pour les commerçants : un site + 6 visuels réseaux par mois, [PRIX À VALIDER]. Je commence avec quelques commerces de la région, maquette gratuite d'abord, tu ne paies qu'après l'avoir validée. Ça pourrait t'aider ou tu connais quelqu'un à qui ça servirait ? Je peux t'appeler 5 minutes cette semaine.

### Séquence de 3 emails à froid
**Pied de page obligatoire, sous chaque email :**
> Ilan Da Silva, IL4N STUDIO (entreprise individuelle), [adresse], SIRET [à compléter par Ilan]. Je vous écris à votre adresse professionnelle trouvée sur [SOURCE : votre site / annuaire public], car votre activité de [MÉTIER] peut concerner mon service. Pour ne plus recevoir de message de ma part, répondez simplement « STOP » : votre adresse sera supprimée aussitôt.

**Email 1 (J1) : objet « [COMMERCE] : une maquette de site gratuite »**
> Bonjour [PRÉNOM],
> Je suis Ilan, graphiste à Sarrians. En cherchant [MÉTIER] à [VILLE], j'ai regardé la présence en ligne de [COMMERCE] : [CONSTAT VÉRIFIÉ, ex. « je n'ai pas trouvé de site »].
> Je propose un site vitrine accompagné de 6 visuels réseaux par mois. Je prépare d'abord une maquette gratuite, vous ne payez qu'après l'avoir validée.
> Souhaitez-vous la voir ? Une réponse « oui » suffit.
> Ilan

**Email 2 (J5) : objet « Un exemple pour [COMMERCE] »**
> Bonjour [PRÉNOM], je me permets un second message avec un exemple concret : [LIEN vers une réalisation réelle, ou démo marquée « Exemple · commerce imaginaire »]. Tarifs affichés sur il4nstudio.netlify.app. Je peux vous préparer la maquette de [COMMERCE] sans engagement. Ilan

**Email 3 (J10) : objet « Dernier message »**
> Bonjour [PRÉNOM], je ne vous écrirai plus après celui-ci. Si le sujet vous intéresse un jour, répondez « maquette » et je m'en occupe. Dans le cas contraire, je vous souhaite une bonne saison. Ilan

### Trame d'appel de 20 minutes
| Minutes | Étape | Contenu |
|---|---|---|
| 0-2 | Ouverture | « Ilan, graphiste à Sarrians. Vous avez 2 minutes ? » ; dire pourquoi cette entreprise ; proposer de rappeler si mauvais moment. |
| 2-7 | Diagnostic | Comment vos clients vous trouvent ? Un site ? Qui s'occupe des réseaux ? Combien de temps par semaine ? **Noter leurs mots, ne rien inventer.** |
| 7-12 | Démonstration | Montrer la démo ou une vraie réalisation ; proposer la maquette gratuite pour leur commerce. |
| 12-16 | Offre | Site 290 € + abonnement [99 €] si validé : contenu, exclusions, sans engagement après 3 mois. |
| 16-20 | Closing | Date de la maquette ; infos à fournir (nom, horaires, photos : **ils les donnent, on ne les invente pas**) ; fixer le rendez-vous de validation. |
Objections : *« Trop cher »* → rappeler la maquette gratuite et que le prix est affiché ; *« J'ai déjà Facebook »* → un site est trouvé sur Google, les réseaux ne le remplacent pas (à dire sans chiffre inventé) ; *« Pas le temps »* → c'est justement le service, ils fournissent 5 minutes par mois ; *« Je réfléchis »* → proposer la maquette sans engagement, relance à J+3.

## 6. Anti-churn et encaissement
- **Rapport mensuel d'1 page** (pas hebdomadaire : trop long à 99 €) : visuels livrés, mise à jour du site, et **chiffres réels** uniquement (captures des statistiques que le client fournit). Message court à mi-mois.
- **Engagement :** 3 mois minimum, puis annuel prépayé avec 1 mois offert (11 mois payés pour 12) : **proposition à valider**.
- **Encaissement :** maquette gratuite → validation → **acompte 50 % (145 €)** par carte ou virement → solde à la livraison → **mandat SEPA** pour l'abonnement (0,35 € par prélèvement). Garder « vous validez avant de payer » : l'acompte arrive *après* la maquette validée.
- Retard de paiement B2B : défaut 30 jours, plafond 60 jours ; mentionner pénalités et indemnité de recouvrement de 40 € sur la facture (taux de pénalité : à vérifier).

## 7. Feuille de route J1-J30 (hypothèses de conversion à mesurer)
Entonnoir supposé : message → rendez-vous 20 %, rendez-vous → proposition 70 %, proposition → signature 35 %.
| Semaine | Actions | Messages / appels | RDV | Propositions | Signatures | Cash encaissé |
|---|---|---|---|---|---|---|
| S1 (J1-7) | valider offre et prix ; page offre sur le site ; compte Stripe ; fiche client modèle ; premiers messages réseau + 10 appels `suivi.csv` | 20 | 3 | 1 | 0 | 0 € |
| S2 (J8-14) | emails 1 et 2 ; appels ; 1re maquette gratuite | 20 | 4 | 3 | 1 | 145 € (acompte) |
| S3 (J15-21) | email 3 ; livrer le 1er site ; maquettes 2 et 3 | 15 | 4 | 3 | 1 | 290 € cumulés |
| S4 (J22-30) | relances ; 3e signature ; 1er rapport mensuel | 10 | 2 | 2 | 1 | **≥ 435 €** (870 € avec soldes, J30-J40) |
| **Total** | | **65** | **13** | **9** | **3** | |

**Critères de pivot** (si l'indicateur dérive **2 semaines de suite**) :
- moins de 10 contacts par semaine → problème d'exécution : bloquer 1 h par jour ;
- moins de 10 % de rendez-vous sur 30 contacts → changer l'angle du message ou la cible ;
- moins de 50 % de propositions après rendez-vous → mieux qualifier ;
- moins de 20 % de signatures sur 8 propositions → revoir le prix ou vendre le site seul, sans abonnement ;
- 0 signature à J21 → vendre d'abord le print à la carte (flyers, menus) et remettre l'abonnement à plus tard.
Bilan à J10 (règle existante) : au moins 2 intéressés = on continue.

## Questions ouvertes pour Ilan (non bloquantes)
1. Date de création de l'entreprise et ACRE obtenue ? (change tout le calcul des cotisations.)
2. Heures réelles par semaine et objectif net voulu ?
3. BNC ou BIC dans ton espace URSSAF ? Versement libératoire actif ?
4. Le prix de 99 €/mois te convient-il, ou on teste 79 € / 129 € ?
5. Feu vert pour afficher l'offre « Pack Présence » sur le site ?
