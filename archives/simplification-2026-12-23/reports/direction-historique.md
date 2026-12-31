# Rapport de direction — IL4N STUDIO
**Dernière mise à jour : 08/12/2026** (l'historique daté est conservé plus bas)

## ÉTAT ACTUEL (08/12/2026)
**Chiffre d'affaires encaissé : 91 €** (FA-2026-001 25 € · 002 21 € · 003 15 €, toutes payées) **+ 30 € Aloe Vera** (flyer Pro, à facturer et encaisser selon le registre).
**Clients** : LuZo Head Spa (dépliant + affiche 40×60, payés) · Association Souffre-Douleurs (carte de visite) · Aloe Vera (flyer événement, nouveau flyer Pro du 04/12) · Alex Pellegrino (carte de fidélité + QR + autocollant à 30 € design seul ; site de commande sur devis 290 €, maquette faite).
**Offre en cours** : flyers −20 % (16/28/39 €) et site 261 € jusqu'au 31/12/2026 ; gestion 100 €/an (90 € la 1re année pendant l'offre).
**Site il4nstudio.netlify.app** : décors de Noël, dépliant LuZo en réalisations, avis Google corrigés. SEO préparé dans `site-noel/` (mentions légales, llms.txt, sitemap) : **pas encore déployé**, déposer le dossier COMPLET (Netlify remplace tout).
**Contenus prêts** : 3 vidéos « sites exemples » + bonus (`reels/2026-12-demos/`), posts de démos, maquettes de sites (`demos/`), agent artistique documenté (`docs/AGENT-ARTISTIQUE-SITES.md`, fichier tout-en-un `taches/AGENT-ARTISTIQUE-TOUT-EN-UN.md`).

**Machine à sites (12/12, 6 techniques tirées des 9 sites d'Ilan)** : carte feuilletable (restaurant), chiffres qui comptent (champ `chiffres`, vrais chiffres seulement), filet de sécurité des révélations, scènes SVG animées boulangerie + barbier, titre `*mot*` + `decoupe: oblique`, lisibilité sur photo (+ `modeles/qa-contraste-hero.js`).
QA 7 types OK à chaque étape ; Lighthouse 96-100 / 100 / 100 / 100. Détail et mesures : `docs/TECHNIQUES-APPRISES.md` (tableau « Déjà intégré »). Reste : scènes des 5 autres métiers, orange artisan à éclaircir.

**Appels (08/12)** : liste de 100 commerces sans site (`documents/liste-100-commerces.xlsx`) + `documents/Portfolio.html` ajoutés ; planning de 5 appels/jour du 09/12 au 19/01 dans `reports/planning-appels.md`, appels du jour dans `reports/appels-du-jour.md`. Aucun appel fait pour l'instant.

**ACRE (09/12)** : début d'activité 02/11/2026 → demande possible jusqu'au 01/01/2027 (à confirmer URSSAF). À déposer cette semaine.

### Priorités jusqu'au 31/12
1. **Appeler** les commerces de `reports/prospects.md` avec `reports/script-appel.md` (10 appels = levier n°1, plus rentable que tout nouvel outil).
2. **Déployer le site mis à jour** (SEO + mentions légales) puis créer la fiche Google Business et ajouter le site à Search Console.
3. **Boucler les clients en cours** : confirmer le pack d'Alex (design 30 € + site 290 €), facturer Aloe Vera, vérifier que le QR d'Alex pointe vers un site en ligne avant impression.
4. **Publier** les vidéos selon `reels/2026-12-demos/LIVRAISON.md` (calendrier du 04 au 22/12).
5. **Suivi** : tenir `reports/suivi-contacts.md` et le registre à jour (date d'encaissement pour l'URSSAF, ~24,6 % estimé (25,6 % pour les BNC en 2026 selon les sources : à confirmer)).

### Points ouverts
Taux URSSAF à confirmer · n° et date de la facture Aloe Vera · accord de Marie (LuZo) pour montrer le dépliant sur le site · alerte Stripe du 14/11 · résultat des appels (aucun noté pour l'instant).

### REPRISE (08/12) : en grande partie FAIT le 09/12 (ENSEIGNEMENTS-SITES, CHECKLIST-GOOGLE-BUSINESS-SEO, PROCEDURE-CLIENT, STYLE.md clients, references, blocs, finances.md). Reste : copie complète dans obsidian. Demande d'origine :
Créer les .md manquants et les ajouter à Obsidian + mettre à jour les infos : `docs/ENSEIGNEMENTS-SITES.md`, `docs/references/README.md`, `docs/blocs/README.md`, `clients/{luzo-head-spa,alex-pellegrino,aloe-vera}/STYLE.md`, `docs/CHECKLIST-GOOGLE-BUSINESS-SEO.md`, `docs/PROCEDURE-CLIENT.md` (devis → maquette → facture → livraison → avis), `reports/finances.md` (CA, méthode URSSAF, SANS IBAN). Puis copier dans `obsidian/IL4N-Studio/` et mettre à jour `13-Index-Dossiers.md`. Faits à reprendre : LuZo = Marie, dépliant 21 € + affiche 15 € payés, site prévu en janvier, avis à récupérer ; Aloe Vera = conseillère LR, flyer 30 € payé + nouveau flyer Pro 04/12 ; Alex = voir `obsidian/.../Alex Pellegrino.md`.

---
## Historique

Date : 2026-11-14 · Rédigé par : Directeur IA (analyse seule, aucun autre agent lancé)

## 1. Situation actuelle
**Offre (vérifiée sur il4nstudio.netlify.app aujourd'hui)**
- Site internet : 290 € création + option Tranquillité 100 €/an (390 € la 1re année). C'est le panier le plus élevé.
- Flyers Start 21 € / Pro 35 € / Prestige 49 € (offre décembre : jusqu'à -20 % jusqu'au 31/12).
- Menu restaurant 39 €, carte de visite 25 €, visuel réseaux 15 €, affiche 39 €, plaquette 45 €, Pack Lancement 97 €, Pack Artisan 129 €.
- Contacts publics sur le site : téléphone, Instagram @il4n_studio, e-mail, fiche Google Maps.

**Dépôt (ce qui existe)**
- 100 % production de contenu : reel validé (« Votre site web, de A à Z »), affiches, voix clonée, routine « 1 reel/jour » (`docs/ROUTINE-QUOTIDIENNE.md`).
- Aucun dossier `reels/` : la routine n'a encore livré aucune vidéo.

**Ce qui manque (constat)**
- Aucun suivi de prospects, de devis, de clients ni de chiffre d'affaires dans le dépôt.
- Aucune prospection sortante : tout repose sur des vidéos qui attendent que des inconnus viennent.
- Aucune mesure : on ne sait pas quel contenu amène un contact.
- Chiffre d'affaires et nombre de clients actuels : **inconnus** (non fournis).

## 2. Les trois priorités du jour
| # | Priorité | Objectif mesurable | Impact | Effort | Risque |
|---|----------|--------------------|--------|--------|--------|
| 1 | **Prospection locale directe** : 15 commerces de Sarrians/Carpentras/Avignon sans site ou avec site faible, message personnalisé | 15 contacts envoyés, ≥ 2 réponses, 1 devis d'ici 7 jours | Élevé (seul levier direct vers un devis) | 2 h | Faible (contenu à valider par Ilan avant envoi) |
| 2 | **Offre de saison novembre** : menus et cartes de fêtes (39 €) + flyer à -20 % jusqu'au 31/12 | 1 post Facebook/groupes locaux + 1 reel saisonnier publié, ≥ 3 messages entrants | Moyen-élevé (urgence naturelle, fêtes proches) | 1 h post, reel déjà outillé | Faible |
| 3 | **Mesurer et convertir** : fichier de suivi des contacts + ajouter téléphone/Instagram aux CTA | Tableau créé aujourd'hui ; chaque contact tagué par source | Moyen (sans mesure, rien ne s'améliore) | 30 min | Nul |

À **ne pas faire aujourd'hui** : nouveaux visuels, nouvelles voix, nouveaux outils. Le reel de référence suffit comme actif.

## 3. Missions attribuées
Aucun autre agent n'a été lancé. Voici l'agent compétent pour chaque mission, pour exécution sur ordre d'Ilan :

| Mission | Agent / skill recommandé | Livrable attendu |
|---------|--------------------------|------------------|
| P1 Liste de 15 prospects + 3 modèles de message | `small-business:lead-finder` puis `outreach-composer` (un seul agent suffit, pas de doublon) | `reports/prospects.md` : nom, ville, problème repéré, message prêt à envoyer |
| P2 Post + reel saisonnier « menus de fêtes » | `anthropic-skills:posts-groupes-facebook` (post) ; routine reel en thème S3 saisonnier (réutilise le reel existant, pas de nouvelle voix) | Texte de post + légende, reel S3 |
| P3 Suivi des contacts | Moi (Directeur) | `reports/suivi-contacts.md` (tableau prospects/devis/sources) |

## 4. Résultats obtenus
- Analyse du dépôt et du site : faite.
- Offres et prix confirmés à jour (voir §1).
- Priorités et répartition définies.
- Aucun livrable commercial produit à ce stade.

## 5. Blocages
- **Données manquantes** : CA, clients actuels, devis en cours, résultats des vidéos déjà publiées. Sans elles, les priorités sont des hypothèses raisonnées.
- **Validation humaine** : l'envoi de messages à des prospects et toute publication demandent l'accord d'Ilan (règle de la routine).
- **Coût** : la routine reel (Chatterbox, Whisper, rendu) est lourde en calcul et en tokens pour un seul reel/jour sans mesure de retour. Proposition : passer à 2-3 reels/semaine tant qu'aucun contact n'est attribué à un reel.
- **Environnement** : plusieurs connecteurs MCP (Notion, Gmail, etc.) sont indisponibles ou bloqués dans cette session ; non nécessaires pour les trois priorités.

## 6. Prochaines décisions (à trancher par Ilan)
1. Valider la priorité n°1 (prospection locale) et dire si l'on cible d'abord les **sites à 290 €** (panier fort) ou les **flyers/menus** (conversion plus rapide). Recommandation : menus de fêtes + site, en parallèle sur la même liste.
2. Autoriser l'ajout de téléphone et/ou @il4n_studio sous la pastille des reels (déjà publics sur le site) à la place de « Écrivez-moi en privé ».
3. Fournir : nombre de clients, CA des 3 derniers mois, devis en attente.
4. Réduire la cadence des reels (2-3/semaine) pour économiser tokens et temps.

## Objectifs de la semaine (à confirmer)
- 15 prospects contactés · 3 conversations ouvertes · 1 devis envoyé · 1 post saisonnier publié · tableau de suivi tenu à jour.

## Correctif (15/11/2026, après lecture de Gmail)
Le constat du 14/11 « aucune prospection sortante » était **faux** : il reposait sur le seul dépôt. Gmail montre une vague de prospection e-mail déjà envoyée (2-13 novembre, ~15 commerces) avec relance finale le 13/11, et **un client réel** : LuZo Head Spa (dépliant + facture le 14/11, site prévu en janvier). Bilan de la vague : 0 acceptation de maquette, 4 refus ou « stop », 1 e-mail non distribué. Le canal e-mail seul ne convertit pas, d'où la bascule décidée vers téléphone, visites et messages privés. Détail dans `reports/suivi-contacts.md`.

## 07/12 — SEO (vidéo outils) : fait / à faire par Ilan
**Fait (dans `site-noel/`, prêt à déployer, rien de publié)** : `mentions-legales.html` créée (le lien du pied de page et le sitemap pointaient vers une page 404), `llms.txt` (pour être cité par ChatGPT/Claude/Gemini), `sitemap.xml` corrigé, `index.html` resynchronisé avec le site en ligne (il contient des décors de Noël plus récents que ma copie).
**⚠ Netlify glisser-déposer remplace TOUT le site** : déposer le dossier `site-noel` complet (index, images, réalisations, mentions-legales, llms.txt, sitemap, robots).
**À faire par Ilan (comptes perso)** : Search Console (ajouter le site, envoyer le sitemap), fiche Google Business Profile (catégorie « Graphiste », zone Vaucluse, photos, demander des vrais avis), PageSpeed Insights sur il4nstudio.netlify.app, Rich Results Test (pas de fausses étoiles : seulement de vrais avis), Keyword Planner pour « graphiste Sarrians / flyer Carpentras / site internet commerçant Vaucluse ». « Ankh » = probablement Ahrefs (payant, inutile pour l'instant).

## 10/12 — Carnet d'appels et agents
**Fait** : carnet de 100 fiches, 10 appels/jour (mar–ven, 10/12 → 30/12), Vaucluse d'abord ; version poche « balades-appels » (`dossiers/appels-prets/`). Obsidian mis à jour : journal 10/12, `15-Agents/Agents IL4N`, copie du carnet. Aucun appel passé à ce jour ; aucun agent artistique lancé ce matin.
**À faire par Ilan** : premiers appels ; ACRE avant le 31/12 ; décider la prime des appelants (à l'encaissement ou devis minimum).
**10/12 après-midi** : suivi de prospection (`reports/suivi-prospection.md`), relances = tableau de bord (pas de doublons), brouillon Mme Akpa, 1 brouillon Facebook Buffer, machine du matin programmée (mar–ven 7h41, brouillons seulement), 6 vidéos recensées (cadrage à revoir), 22 leads du 84 classés (`documents/leads-classes-2026-12-10.xlsx`). Instagram déconnecté de Buffer.

## 11/12/2026 (soir) — RDV terrassier + modèles de sites
- RDV terrassier préparé : speech, script option Tranquillité, schémas (outils/prix), checklist reprise sur Netlify, contrôle des promesses → `dossiers/rdv-site-prospect/` + PDF `documents/dossier-rdv-terrassier.pdf`. À compléter : prénom, date, qui paie le domaine, modifs incluses/délai. Plan Netlify payant décidé (prix à vérifier à l'écran).
- Agent sites : `docs/CONVERSION-SITES.md` + grille de livraison ; modèles artisan/commerce/barbier + générateur `modeles/` (identité → site). QA locale OK, Lighthouse 100×4 sur les modèles d'essai. **Reste : tester le formulaire en ligne au premier déploiement (accord d'Ilan).**


- 11/12 nuit : modèles de sites passés à 6 métiers (+ restaurant, boulangerie, beauté), image de partage auto, 404, en-têtes sécurité, JSON-LD par métier. QA + Lighthouse 98-99/100/100/100 sur les 6. Formulaire toujours pas testé en ligne.
- 12/12 : pile design IA étudiée (docs/STACK-DESIGN-IA.md). Maquette cinématique demos/cinematique/ (Lighthouse perf 99, accès 100). Option « effet waouh » : prix à décider par Ilan.
- 12/12 : générateur → sites uniques : 3 variantes d'accueil (auto selon le nom), accroche client, effets cinématiques inclus sans supplément (décision Ilan), photos compressées auto. QA OK sur 10 sites d'essai, Lighthouse 97-99.
- 12/12 : chaque site généré a maintenant son identité de marque (dossier <sortie>-marque : logo vectorisé 6 versions SVG+PNG, palette unique, charte PDF 5 pages). QA OK 6 métiers, Lighthouse 98-99.
- 12/12 : process nouveau client → docs/NOUVEAU-CLIENT.md (fiche à envoyer + choix du style : marin, bistrot, braise, ondine, poudre, boutique, fournil). Champ style dans le générateur.
- 12/12 : test site Terrassier du Ventoux (son logo + couleurs) : qa OK, Lighthouse 99/100/100/100. Aperçus modeles/apercus/test-terrassier/. Rien envoyé ni déployé. 16 points à compléter (e-mail, photos, avis…).
- 12/12 : générateur + badge Ouvert maintenant, WhatsApp, formulaires par métier, avant/après, menu du jour. QA 6 métiers OK, Lighthouse 99/100/100/100. Aperçus modeles/apercus/fonctions/.
- 12/12 : dossier hermes/ (3 skills prospection/marketing/règles + demandes-claude.md). Non installé, non testé : Hermes à installer sur ton ordi.
- 12/12 : 5 agents (direction + prospection/visuel/sites/marketing) dans .claude/agents + agents/ (mémoire apprise). Pas encore lancés sur une vraie tâche.
- 12/12 : docs/BRIEF-DESIGN.md (règles de goût Emil/Taste, direction visuelle par client) lu par agents sites+visuel ; ease-out + appui bouton dans le générateur. outclass/uizze bloqués (non lus).
- 12/12 : PHASE DE TEST des 4 agents (agents/tests/2026-12-12/). Prospection : 10 prospects à vérifier sur Maps. Visuel : flyer/carte/réseaux OK. Sites : type association + bug mobile corrigé. Marketing : reel 13 s muet. Consignes des 4 agents corrigées. Rien envoyé/publié.
- 12/12 : docs/CHECKLIST-MISE-EN-LIGNE.md (20 points) ; HSTS + CSP frame-ancestors ajoutés aux _headers générés.
- 12/12 : mesure d'audience SANS cookie ajoutée au générateur (champ analytics, aucun traceur par défaut). Compte à créer par Ilan.
- 12/12 : analyse des 9 sites d'Ilan -> docs/TECHNIQUES-APPRISES.md ; menu mobile + bouton magnétique ajoutés au générateur.
- 13/12 : second cerveau — 3 repos lus, GUIDE-VAULT + 2 modèles Obsidian + docs/SECOND-CERVEAU.md. Anciennes notes pas migrées.
- 13/12 : propriétés type/auteur/statut ajoutées aux notes 01-Clients et 02-Prospects (statut « à vérifier » si absent).
- 16/12 : techniques de croissance ajoutées dans obsidian/IL4N-Studio/03-Offres/Techniques-croissance.md (à relire).

- 2026-12-18 : test video-shotcraft → reel 9:16 15 s affiche 39 € rendu (reels/reel-affiche-39e-test.mp4), exemple fictif, rien publié ni programmé. Remotion OK sur Linux avec --concurrency=2 + chrome-headless-shell de /opt/pw-browsers. Lien ~/.claude/skills refusé (non fait).
- 18/12 : améliorations des 5 tests d'agents intégrées dans .claude/agents/*.md (prospection, marketing, visuel, sites) + modeles/README.md + reports/marketing-semaine.md.
- 20/12 : routine du matin révisée dans agents/ROUTINE-MATIN.md (appels d'abord, garde-fou doublons, zone 84). Le déclencheur planifié n'est pas modifié : à valider par Ilan.
- 21/12 : offre « reel animé » rédigée dans docs/OFFRE-REEL-ANIME.md (prix à fixer par Ilan, rien publié).
- 22/12 : routine du matin faite ; piste chaude La Fabrique (Lyon), refus Mo's Carrosserie.
- 23/12 : routine du matin faite ; 1 refus (Les carreaux du Ventoux).


# Suite : `reports/direction.md` tel qu'il était le 31/12/2026
Copie complète avant allègement. Prix et décisions y sont datés, ne pas les suivre.

**Mise à jour : 31/12/2026.** Historique : `archives/simplification-2026-12-23/reports/direction-historique.md`.
**31/12 (bureau)** : tout se pilote depuis « Le bureau il4n » : appels, mails, groupes Facebook, posts, réveil de Claude. « Ma journée » n'est plus utilisée. Un rappel (`.claude/hooks/bureau.py`) allume le bureau à chaque message. Reste à tester : un vrai envoi le 4, l'iPhone.
**31/12 (test général)** : « Ma journée » refaite avec une fiche complète par appel, 4 appels prêts pour le 4. Bug du site trouvé et réparé en local (message du formulaire invisible). 4 routines réglées. Contrôle des messages : mode « réponse » ajouté. Fiche client unique : `briefs/_MODELE.md`.
**31/12 (fin de nuit)** : scripts d'appel, objections et accroches refaits. Revue des 402 fichiers .md : nouveau système `clients/`, `AGENTS.md`, mémoire de la vente, Accueil Obsidian réécrit, Hermes remis aux bons prix, avertissement sur les anciens fichiers. Ensuite : 17 fiches pour Ilan, anciens dossiers et notes déplacés dans `archives/`, rien supprimé. Dépôt en privé : oui d'Ilan, reste à faire par lui sur GitHub.

**31/12 (nuit)** : nouvelle structure demandée par Ilan : `AGENT.md` (règle unique), `memoire/`, `systemes/`, 9 fiches d'agents, un README par dossier, 15 skills notés. **Fin des envois et publications automatiques** : tout lot exact est validé par Ilan. Vidéo LinkedIn du 31/12 remise en brouillon. À faire ce jour par Ilan : déclaration de CFE. L'état du jour est désormais dans `memoire/etat-actuel.md`.
**30/12 (nuit)** : bureau réécrit en poste de pilotage (onglet Posts avec vues et commentaires). Pour le 04/01 : 5 mails, un par commerce (rouvrir les 2 sites en panne le matin même : s'ils marchent, ne pas envoyer). Pour le 31/12 : 2 messages Instagram et 1 modèle LinkedIn à envoyer par Ilan, image des vœux refaite (brouillon FB et IG). Vidéo Blender du 31 en rendu (`reports/video-2026-12-31.md`). 2 brouillons Facebook bloqués : « 17 € » écrit dans l'image. Règle d'Ilan : vidéos en motion design Blender, un mail ciblé par prospect. Consignes des autres agents en pause.

**30/12** : routine faite (29 non traité). 0 mail de moi : l'autre outil en a envoyé 10 ce jour, dont des 2es relances. 2 intéressés (brouillons sans adresse). Demande ACRE partie à l'Urssaf le 29.

**30/12 (soir)** : nouveau site fini en local, 8 pages (`site-luxe/`, générateur `outils/site_luxe.py`, aperçu en un fichier `outils/apercu_site.py`), PAS en ligne. À valider par Ilan : conditions de vente, accords écrits des clients montrés. Reste : léger décalage de page mesuré sur ordinateur (0,10). Plan de liens : `docs/PLAN-LIENS.md`. Fouille des dossiers rangée dans 9 skills, détail privé hors dépôt. LinkedIn : 5 commentaires préparés par jour, collés par Ilan. **Le 01/01 : retirer les offres −20 %, −10 % et 90 € de CLAUDE.md, des skills et des dossiers.**

**30/12 (organisation)** : 10 skills `.claude/skills/il4n-*`, agent veille (13h23 chaque jour), page « Le bureau il4n » (artefact `8bf61006-8014-4d5b-84e7-697f4190ce5e`, privée ; code `outils/bureau/`). À trancher : routine « Le premier » (autre niche), voix des vidéos il4n, TikTok à relier à Buffer.

**30/12 (après-midi)** : livrés à Ilan, rien publié ni envoyé : maquette pizzeria et brief du rendez-vous de 17h, vidéo head spa 23 s (une durée à confirmer avec la cliente), maquette onglerie version 2 (52 contrôles sur 52). Skills des bulles renforcés. À suivre : résultat du 17h, bureau complet, réseaux, puis phase de test notée des agents.

**30/12 (suite)** : vidéo head spa finale (Promenade 1 h 15, remise à Ilan). Nouveau site version luxe dans `site-luxe/` (accueil seul, aperçu privé `280a2454-52aa-469c-adde-c1969ff5d7ed`, PAS en ligne ; reste les pages site, flyers, vidéo, mentions au même style). il4nstudio.fr, il4n.fr et il4n-studio.fr libres au 30/12, achat par Ilan. Tâche du matin mise à jour (10 mails, 10 DM). Tâches vidéo et veille : texte non modifiable d'ici, à changer dans leur discussion (`docs/ROUTINE-RESEAUX.md`, `agents/ROUTINE-VEILLE.md`). Ensuite : test noté des agents.

**30/12 (soir, bulles)** : mouvement comme Obsidian, tout est attiré par le PDG et revient en place. goût d'Ilan : bulles plates et simples, pas d'effet bille ; d'abord que ça marche. à la demande d'Ilan, le bureau repasse en bulles : 10 agents, 14 skills (.md), 16 outils, 40 en tout. Le trait s'allume quand Claude note l'étape avec le skill ou l'outil (règle ajoutée dans CLAUDE.md) ; plus aucun trajet de skill simulé. Testé de 360 à 1366 px, 40 bulles sur 40 répondent. Sitemap envoyé à Google (dit par Ilan) ; indexation de l'accueil à confirmer.

**30/12 (soir, nouveau dessin du bureau)** : même lien, dessin repris du site (nuit, Ventoux, Gloock, cuivre, fiches crème) ; chaque agent est une constellation, le PDG est le 4 d'il4n. Nouvelle vue « L'équipe » et bloc « Claude attend ton geste ». Testé à 360, 390, 820 et 1366 px, 0 erreur. Pas encore vu sur l'iPhone d'Ilan.

**30/12 (soir, tableau de bord)** : Ilan ne veut PAS de Netlify pour le tableau de bord. Un seul lien : la page privée « Le bureau il4n » (8bf61006…), à remettre à jour sur le même lien à chaque changement (`construire.py` puis publish_files). Projet Netlify vide « bureau-il4n » créé par erreur, rien dedans, à supprimer si Ilan le veut. Search Console : code Google posé chez OVH et visible, propriété validée par Google (dit par Ilan, 30/12) ; reste à envoyer le sitemap et demander l'indexation de l'accueil.
**30/12 (soir, il4n.fr PRÊT)** : https://il4n.fr ouvert avec cadenas ; www et ancienne adresse netlify.app renvoient dessus (301). Lighthouse sur machine sans carte graphique : site-internet, video, flyers-menus 100 partout ; accueil 71 en vitesse, 100 ailleurs (animation 3D ; elle s'arrête maintenant seule sur les appareils lents). Tableau de bord Internet refait sans nom de client (`.prive/Bureau-pour-Cloudflare.zip`), à déposer par Ilan. Liens : textes prêts dans `docs/LIENS-TEXTES.md`, rien envoyé. À FAIRE par Ilan : Search Console, fiche Google, bios, onglet Spam des formulaires Netlify.
**30/12 (20h05, il4n.fr)** : zone OVH changée par Ilan et vérifiée (A 75.2.60.5, www vers Netlify, MX intacts). Site passé en https://il4n.fr et redéployé (6b355572a95c5da597182c00), fichiers identiques. Certificat https PAS encore actif : contrôle programmé vers 21h20. Ensuite : Search Console, fiche Google, bio des réseaux (à la main d'Ilan).
**30/12 (19h57, EN LIGNE)** : nouveau site déployé sur Netlify avec l'accord d'Ilan (« Tu peux tout faire pour moi et mettre en ligne mon site en .fr »). Déploiement 6b355421003eefd3ca2f8a70 ; ancienne version pour revenir en arrière : 6b2e901cc6a49c1c4c8f2d11. Tous les fichiers en ligne identiques au dossier. Offre −20 % / −10 % affichée par une ligne qui disparaît seule le 01/01. Formulaire : essai reçu par Netlify mais classé à part (indésirable probable), donc pas de mail ; un envoi du 24/12 est dans le même cas, à regarder par Ilan. RESTE : zone OVH à coller par Ilan ; ensuite `python3 outils/site_luxe.py https://il4n.fr` + index.html, app et vcf en il4n.fr (domaine principal Netlify = il4n.fr), redéployer, HTTPS, Search Console.
**30/12 (soir, domaine)** : Ilan a acheté **il4n.fr** (OVH, dns108). À brancher sur Netlify : domaine www.il4n.fr ; chez OVH, A racine vers 75.2.60.5, CNAME www vers il4nstudio.netlify.app., après retrait des A et TXT de www. Garder les MX. Ensuite : passer les adresses de `site-luxe/` (canonical, sitemap, llms, robots) en www.il4n.fr et refaire le zip.
**30/12 (soir, site prêt)** : `site-luxe/` relu en entier et prêt à déposer sur Netlify (pas Cloudflare : le formulaire passe par Netlify). Anciennes adresses toutes gardées, même nom de formulaire, lien « Lire les avis » corrigé (404), formules flyer détaillées, mention pros et associations. 0 raté sur 5 pages contrôlées. ATTENTION : l'offre −20 % / −10 % affichée sur l'ancien site n'est pas sur le nouveau, donc à mettre en ligne le 01/01, ou honorer l'offre jusqu'au 31/12. Feu vert d'Ilan attendu.
**30/12 (soir, décisions)** : Kit à 24 €, clients = pros et associations seulement, donc pas de médiateur de la consommation. Maquette pizzeria prête pour Cloudflare (dossier privé, bandeau « Maquette », cachée de Google, commande testée jusqu'au bout) : à déposer par Ilan. Maquette onglerie déposée en ligne d'après Ilan, adresse à noter, non vérifiée.
**30/12 (soir, site)** : `site-luxe/` retouché : bloc « Pas d'accord » retiré, lettres claires sans or, avis en grand, prix en 3 tableaux, kits en avant, devis en 3 questions (testé de bout en bout). 0 raté, 0 erreur axe-core, 0 débordement. Skill `il4n-sites` enrichi du fichier d'Ilan (36 techniques, 8 métiers). Toujours PAS en ligne. À voir avec Ilan : vérifier que Payhip affiche bien 24 € (page illisible d'ici) ; un avis Google vient d'un compte à son nom (Google l'interdit) : pas de moyenne affichée.
**30/12 (test de tous les agents, terminé)** : tous marchent, rien envoyé. Juge : flyer 8, site 7,5, réseaux 7 (sans voix ni vidéo), prospection 6,5. Aucun à 8 partout. Pas d'aspect IA marqué. Point faible : prospection (besoin mal prouvé, mail type sans détail personnel, trois offres différentes pour un même commerce). À faire valider par Ilan : une phrase personnelle dans le mail validé, et une seule offre partout. Ilan : tests arrêtés, garder les tokens pour veille, clients et posts.

**30/12 (tableau de bord)** : vue « En direct » : une ligne par agent (tâche, skills et outils, depuis quand), puis fini, puis au repos. Sur téléphone, tous les agents au travail visibles. Testé à 4 tailles.

**30/12 (soir, consigne d'Ilan)** : il s'occupe LUI-MÊME des envois à la cliente head spa (vidéo) et à l'onglerie (maquette), prévus le 31/12 : ne rien leur envoyer. Barbier de Lyon et pizzeria : dans la semaine, quand il a le temps, ne pas fixer de jour.

**30/12 (tout se gère ici)** : vidéo du jour (`trig_016S3VRoJgiMhbUuFSwVRoP3`, 6h53) et veille (`trig_015Tof4gtNL2vzNFDY6kmdWz`, 13h23) recréées dans la session direction ; les anciennes sont en pause, pas supprimées. Bureau : « Ma journée » (collections `jour`, `routines`), agent CEO, un seul champ « message au PDG », skills en .md, direct réel (`direct/maintenant`). Maquette onglerie : partie « à Vedène » retirée, 3 bugs de réservation corrigés (52/52, 6 téléphones simulés), fichier prêt pour Cloudflare Pages, à déposer par Ilan. Recherche GitHub rangée dans les skills. Voix Pocket TTS essayée : moins bonne aux mesures, on garde la nôtre (Ilan tranche). Épreuves notées : `agents/memoire/EPREUVES-2026-12-30.md`. Vidéo du 31/12 : script retenu dans `reports/video-2026-12-31.md`. À faire : réponse d'Angelo, lien de Sassa (compte Cloudflare d'Ilan), avis sur l'accueil de `site-luxe/`, oui ou non au pari « 60 appels ».

## Qui fait quoi (un seul responsable par sujet)
| Sujet | Où | Fichier |
|---|---|---|
| Réponses, appels, relances | Machine du matin (lun–ven 7h41) + page « Ma journée » | `agents/ROUTINE-MATIN.md`, `reports/suivi-prospection.md`, `reports/appels.md` |
| Réseaux (2 vidéos par jour dès la mise à jour de la tâche) | Tâche « Vidéo du jour » (6h53), branche `claude/il4n-studio-marketing-campaign-6z7uld` | `docs/ROUTINE-RESEAUX.md`, `docs/SCRIPTS-TENDANCE.md` + plan sur la branche marketing |
| Sites, visuels | Agents `sites` et `visuel` | `docs/PROCEDURE-CLIENT.md` |
| Argent | Ilan | `reports/finances.md` |

## Argent
Registre au 09/12 : 121 € encaissés, objectif 300 €/mois. À facturer : Alex Pellegrino 30 € (quand il valide). Points à régler : `reports/finances.md` §4.

## Pellegrino (24/12)
Nouveau site de commande prêt en maquette (`sites/gourmandises-pellegrino/`), testé en local, pas en ligne. Il manque les gâteaux, prix, allergènes et délais d'Alex : questions dans `sites/_sources/gourmandises-pellegrino/A-LIRE.md`. Site 290 € à confirmer avec Alex.

## Menuiseries Garcin (24/12)
Maquette prête, testée en local, pas en ligne, rien envoyé : Ilan la propose lui-même. Elle est dans l'archive remise à Ilan, pas dans le dépôt (public). Notes : `sites/_sources/menuiseries-garcin/A-LIRE.md`.
**Décision d'Ilan attendue : passer le dépôt GitHub en privé** (il contient le suivi des prospects).

## Sites sur Drive (24/12)
12 zips (un par site) dans le dossier Drive « Sites IL4N (24-12-2026) » du compte ilandasilva028.

## Priorités
1. **ACRE : déposer avant le 30/12** (prudence : FA-001 est datée du 31/10 ; délai à confirmer avec l'URSSAF).
2. **La Fabrique** : appel le 28 ou 29/12. C'est la seule réponse positive.
3. **Appels du 29/12** : 10 appels sur « Ma journée ».
4. **1er janvier** : l'offre de Noël s'éteint seule sur l'ancien site comme sur le nouveau ; vérifier.

## Décisions d'Ilan en attente
- Kit Visibilité : **24 €** (décidé par Ilan le 30/12). 9 brouillons Buffer à 17 € (texte et vidéo) : ne pas publier. Aucun post programmé à 17 €.
- Brouillons Buffer du 02/12 : à supprimer ? · Logo 20 € au site ? · Reel animé 25 € ? · **Mails hors Vaucluse de l'outil : arrêter ?** (30 envois le 24/12, dont 9 troisièmes messages ; « tout près de chez vous » écrit à des commerces de Draguignan ou d'Aix) · Clé Buffer « ilan » : expire le 31/12, à renouveler si un outil s'en sert.

## Décidé le 23/12 (« Oui à tout »)
Vidéo du jour publiée seule sur Facebook (**réglage pas encore fait** : la tâche ne se modifie que depuis la conversation « Agent marketing », Ilan doit y écrire l'accord) · réponses et une seule relance envoyées par la direction (84) · 8 posts du kit en brouillon (7 faits) · 3 tâches en pause arrêtées.

## Vérifié le 23/12
- Site en ligne : `mentions-legales.html` et `sitemap.xml` présents, `llms.txt` absent. Prix affichés : grille habituelle + 5 visuels 59 €, plaquette 45 €, Pack Artisan 129 €, Pack Canva 39 €, Kit Premium 24 €.
- Buffer : Facebook et LinkedIn connectés, **Instagram déconnecté**. Sur les 25 derniers posts, les vidéos Facebook touchent souvent 80 à 250 personnes, les images et textes 2 à 23. 0 commentaire.

## Journal
- **28/12** : routine du matin : 6 appels sur la page, 4 mails prêts pour le 29, rien envoyé. L'autre outil de mails tourne encore. Prix du Kit à corriger : posts 17 €, site 24 €.
- **28/12** : 5 coachs installés (`perso-…`, textes dans `coachs/`), lecture seule ; pas encore essayés.
- **27/12** : fiche Google prête à copier dans `documents/fiche-google/` (texte + 8 images) ; à créer par Ilan.
- **26/12** : ajout d'un agent `juge` et de `agents/EPREUVES.md` (méthodes Anthropic) ; pas encore essayé.
- **26/12** : head spa « L'Onde » : Ilan « pas trop mal ».
- **26/12** : glacier jugé « mouais bof » par Ilan ; essai head spa (haut de page, imaginaire, pas en ligne) dans `agents/tests/2026-12-26/head-spa/`, avis attendu.
- **26/12** : entraînement 2 de l'agent sites (glacier, pas en ligne) : 5 défauts corrigés, scène du mistral au défilement, fiche « Mon cornet » ; vérifié 0 raté, 186 Ko.
- **26/12** : les 4 agents mis à jour après recherche ; script d'appel passé à 3 phrases ; les appels aux commerces ne demandent pas de consentement préalable (L223-1 vise le consommateur).
- **26/12** : 1er exercice de l'agent sites rendu et relu (glacier imaginaire, pas en ligne) : bon dessin, 5 défauts à corriger notés dans `agents/memoire/sites.md`.
- **25/12 (nuit, agent sites)** : consignes de l'agent sites réécrites (3 fichiers à lire au lieu de 6), guide `docs/TECHNIQUES-SITES.md`, 10 briques prêtes (`modeles/briques/`), contrôle automatique (`outils/controle-site/`), exercice prêt (`agents/exercices/sites.md`). Il manque le « go » d'Ilan dans « Agent sites : test » pour l'exercice.
- **25/12 (nuit, suite)** : adresses mail cherchées pour les 22 commerces : 4 mails prêts pour le 29/12, 1 à vérifier, 1 à confirmer au téléphone, 16 sans adresse publique trouvée (détail sur « Ma journée »). Deux commerces ont peut-être déjà un site : fiches corrigées.
- **25/12 (nuit)** : but d'Ilan : ne plus rien faire sauf 10 appels. Page privée « Ma journée » créée (appels, mails, réseaux), routine du matin réécrite (lun–ven), 14 scripts tendance écrits (`docs/SCRIPTS-TENDANCE.md`), `docs/ROUTINE-RESEAUX.md` prête. **Bloqué** : la tâche vidéo ne se change que dans la discussion « Agent marketing ». **Oui d'Ilan** : les premiers mails partent seuls dès le 29/12 (modèle validé, Vaucluse et voisins, 10/jour max relances comprises). **Attend Ilan** : arrêter l'autre outil d'envoi (30 mails hors Vaucluse le 24/12) ; reconnecter Instagram, relier TikTok.
- **25/12 (soir)** : flyer d'essai « Chez Coco » refait après retour d'Ilan : vraie photo de pizza (libre, CC BY 2.0, mention sur le flyer), village détaillé. Règle ajoutée à l'agent visuel. Impression réelle non testée.
- 23/12 : simplification. 8 fichiers d’appels et de suivi fusionnés en 2, 4 anciens prompts et 7 carnets hors Vaucluse archivés, 5 contacts ajoutés à la liste « ne plus contacter ».
- 23/12 (soir) : site refait dans `site/` : aperçu au nom du prospect (`/?nom=…&metier=…`), bon de commande avec total, 6 styles. Pas encore en ligne.
- 23/12 (soir, 2) : site enrichi : rue provençale avec enseigne au nom du client et étiquettes à commander, version de nuit, 3 couleurs par métier, rouleau d'imprimerie, lien d'aperçu à copier.
- 23/12 (soir, 3) : site remis à l'image d'Ilan : vrai logo vectorisé, noir/crème/doré, point doré sur les titres, partie « Ilan, avec un 4 » + avis LuZo, panneau Sarrians, fiche contact, page 404. Manque : photo d'Ilan. Toujours PAS en ligne (accord attendu).
- 23/12 (soir, 4) : mouvement propre à il4n (`site/anime.js`) : le point du logo traverse la page et finit les titres, le flyer se découpe et vole jusqu'à la vitrine, la rue se déplie. 60 images/s sur ordinateur simulé, Lighthouse 98/100/100/100. Pas en ligne.
- 23/12 (soir, 5) : concurrents regardés. Codeur.com, page Avignon : Mathilde Cousin (Bollène, 5,0, 25 €/h, 10 projets) et Kévin Utri (L'Isle-sur-la-Sorgue, 5,0, 40 €/h, 11 projets) ; tarifs à l'heure, listes de compétences. Graphiste.com : vignettes à plat. Designjoy : prix, délai et témoignages sur la même page. Malt et Awwwards illisibles depuis la session. Ajouté au site : dépliant LUZO qui s'ouvre, carte qui se retourne, loupe d'imprimeur, avis LuZo près du prix, détails de la rue. À noter : le profil Codeur d'Ilan affiche 20 €/h et « Nouveau », sans note.
- 23/12 (soir, 6) : exemples du site refaits de zéro, 6 au lieu de 4 : site et menu Pampille, flyer Ondine, carte Rocher Bâtiment, affiche Bal des Vendanges, 5 visuels Céleste. Commerces inventés, annoncés comme tels. Prix du site et bouton « Ajouter » sous chacun. Sources : `visuel/exemples-site/`. Toujours pas en ligne.
- 23/12 (soir, 7) : Ilan a dit OUI à la mise en ligne du nouveau site. Tests complets passés (liens, prix, 8 largeurs, clavier, formulaire simulé, Lighthouse 96/100/100/100). Mentions légales complétées (téléphone, SIRET, TVA, hébergeur, données, avis). BLOQUÉ : le connecteur Netlify est sur le compte de démo (« ilan dasilva’s team », seul projet la-fabrique-demo-il4n), pas sur celui d'il4nstudio. À faire : rebrancher le connecteur sur le bon compte ou déposer le zip, puis tester un vrai envoi. À vérifier par Ilan : accord de LuZo, de l'association et de Régine Roux pour montrer leurs créations (la phrase « ont donné leur accord » a été retirée, pas de trace écrite) ; médiateur de la consommation s'il vend à des particuliers.
- 23/12 (soir, 8) : « visuellement être choquer » : ouverture du site refaite en affiche géante (nom en lettres énormes, un dessin plein écran par métier, décor qui explose au clic), contact aux couleurs du visiteur, nouvelle image de partage. Le lien `?nom=…&metier=…` ouvre sur le nom du prospect : à utiliser pour la prospection une fois en ligne. Toujours PAS en ligne : attend le bon compte Netlify ou le dépôt du zip.
- 24/12 (nuit) : recherche vente, loi, animation (`docs/RECHERCHE-VENTE-LOI-ANIMATION.md`). Site : conseil de départ par métier, boutons au nom du visiteur, SMS prérempli, message facultatif avec une commande, secours si l'envoi échoue, jours restants de l'offre, bouton Pause, mentions complétées. Conditions de vente en brouillon (`docs/CONDITIONS-DE-VENTE-BROUILLON.md`). À confirmer par Ilan : prix d'avant l'offre, date de l'avis LuZo, conseils par métier, délai de réponse, droits cédés. Toujours PAS en ligne.
- 24/12 (nuit) : passe de détails sur le site : un petit dessin par produit aux couleurs du client, objets par métier dans l'affiche, trois étapes dessinées, Ventoux en pied de page, bon de commande daté au nom du client et imprimable. Zip v4. Toujours PAS en ligne.
- 24/12 : exemples au nom du visiteur : le site reconnaît 13 métiers dans le nom et change le dessin, champ commune, chaque exemple s'ouvre en grand avec son prix. Lighthouse mobile 92/100/100/100. Zip v5. Toujours pas en ligne (Netlify `il4nstudio` pas branché).
- 24/12 (matin) : La Fabrique et Bil's Hair revus. La Fabrique : nouvel accueil net, Head Spa lisible, menu mobile réparé (arrivait 440 px trop bas), jours fériés, mentions à valider ; démo mise à jour, 90 contrôles OK en ligne. Bil's Hair v5 : choix de la prestation avec prix, enseigne en grand, 56 contrôles OK, PAS en ligne (accord du salon attendu). Prix et horaires : Planity lue le 21/12, pas relue (site non accessible d'ici). Un mail envoyé à chacun. Fichiers : `sites/la-fabrique/`, `sites/bils-hair/`.
- 24/12 : un mail de prospection est parti ce matin vers Draguignan (hors Vaucluse, adresse invalide), pas envoyé par la direction : l'outil d'envoi tourne encore. Décision d'Ilan attendue.
- À savoir : l'outil Gmail remplace les liens « https://… » par une adresse google.com/url (mails du 21, 22 et 24/12). Les liens importants partent par SMS ou depuis Gmail à la main.
- 24/12 : « rends-les uniques ». Bil's Hair v6 : client dessiné qu'on rase à la tondeuse, le prix suit. La Fabrique : machine à leviers aux couleurs de la façade (prix, durée, ticket), tapis roulant, babyfoot jouable. Testé en local, PAS déployé : la démo en ligne reste la version du matin jusqu'à l'accord d'Ilan.
- 24/12 (maquettes, suite) : Ilan refuse la machine de La Fabrique et trouve la suite de Bil's Hair trop simple. La Fabrique refaite à neuf : immeuble dessiné en coupe, 6 pièces où l'on entre, tarifs, photos encadrées, 4 tabliers. Bil's Hair v7 : accueil gardé, tout le reste redessiné. Contrôles locaux : 222/222 et 108/108, Lighthouse 96 et 95. Pas testé sur vrai téléphone. Rien en ligne, accord d'Ilan attendu pour la démo La Fabrique.
- 24/12 (La Fabrique, format compact) : Ilan demande de réduire la taille. La maison entière tient sur un écran, page presque deux fois plus courte (6 757 → env. 3 700 px sur ordinateur, 8 077 → env. 4 080 px sur téléphone), tarifs repliés par famille sur téléphone, fichier HTML 136 → 99 Ko. 234/234 contrôles. Pas en ligne, accord attendu.
- 24/12 (La Fabrique, poids) : fichier d'aperçu 2 060 → 718 Ko (chaque photo y était copiée 2 ou 3 fois). Photos du site 710 → 434 Ko, polices 105 → 66 Ko, taille des photos inchangée (773 px). Originaux dans l'historique Git. 234/234 contrôles. Pas en ligne, accord attendu.
- 24/12 (soir) : **nouveau site EN LIGNE** sur https://il4nstudio.netlify.app (Netlify rebranché par Ilan sur ilandasilva028, déploiement 6b2d379a2f51eba5c3b195a2, retour arrière possible dans Netlify). Vérifié en ligne : 34 fichiers identiques, prix identiques au dossier, 18/18 contrôles. Essai réel du formulaire reçu par Netlify à 15:18 UTC, mais PAS de mail reçu : sans doute classé indésirable (envoi par robot) ; Ilan doit refaire un essai depuis son téléphone. Liens Payhip à cliquer à la main. Suite : nom de domaine (achat par Ilan), puis changer l'adresse dans index.html, sitemap, robots, llms.txt et redéployer.
- 24/12 : bug signalé par Ilan corrigé et redéployé (6b2d3a422463c6a77899a8b1) : le point doré qui voyageait dans la page (visible à côté de la boutique) est retiré. Liens boutique testés (chaque bouton mène à la bonne adresse Payhip). Reste : mail du formulaire (vérifier les indésirables dans Netlify).
- 24/12 : deux offres vidéo EN LIGNE, prix donnés par Ilan : motion design sans voix ni 3D 90 €, vidéo 3D avec voix off 140 €. Aucun exemple vidéo sur le site pour l'instant.
- 24/12 : nouvelle version du site EN LIGNE (accord d'Ilan, déploiement 6b2d87b0fde3a1e28db2ddc4). 8 sections au lieu de 11, un seul bouton « Demander un devis gratuit », nouveautés (vidéos, kits) en haut, prix en grille avec dessins, panier « bon de commande » retiré. « Votre rue » et « Bon à tirer » sont cachées (attribut hidden), pas supprimées. Contrôlé en ligne : fichiers identiques, 106/106. Pas de nouvel envoi réel du formulaire.
- 25/12 : routine du matin, aucune réponse, aucun envoi. Idées par métier prêtes dans `modeles/idees/` (8 ouvertures interactives + 8 idées écrites). Bilan de la semaine dans `suivi-prospection.md`.
- 25/12 : audit SEO fait (`reports/audit-seo-2026-12-25.md`). Base technique bonne ; frein : une seule page, sans Carpentras ni Avignon. Ordre conseillé : domaine, profil Graphiste.com, textes, puis 3 pages. Rien modifié sur le site.
- 25/12 : corrections SEO et étiquette « Nouveau : votre vidéo, dès 90 € » **EN LIGNE** (accord d'Ilan, déploiement 6b2e5870af6a6e21c7fedde2, commit 0a423bd). Titre et description Google avec Carpentras, villes citées, animation du nom stabilisée (0,01 au lieu d'environ 0,3 sur grand écran). Vérifié en ligne : 38 fichiers conformes, 106 contrôles sur 106. Pas de vrai envoi du formulaire.
- 25/12 : **3 pages EN LIGNE** avec l'accord d'Ilan (`/site-internet`, `/flyers-menus`, `/video`, même site, déploiement 6b2e70481c4ff2441a71ee04). Un geste par page : l'écran qui rétrécit, les trois encres, le film au doigt. Liens depuis l'accueil et le bas de page ; le bouton devis commence la demande (`/?pour=site|flyer|video`). Contrôlé en ligne ; pas testé : vrai téléphone, vraie demande. Au changement de domaine : changer aussi l'adresse dans ces 3 pages. À compléter par Ilan : durée des vidéos.
- 25/12 (soir) : demande d'Ilan « boutons en haut + effort sur chaque design ». **EN LIGNE** avec son accord (déploiement 6b2e901cc6a49c1c4c8f2d11, contrôlé en ligne ; pas testé : vrai téléphone, vraie demande) : 3 boutons en haut de toutes les pages et de l'accueil ; décor propre à chaque page (boutique qui s'allume et rue de commerces ; atelier, table nappée, mur d'affiches ; pellicules à plat/3D, croquis qui prend ses couleurs, cinéma de plein air). Les 3 pages se fabriquent avec `python3 -I outils/pages-site/build.py` (ne pas modifier leur HTML à la main).
- 25/12 17h36 : vidéo de présentation du nouveau site publiée sur Facebook à la demande d'Ilan (15 s, 14/14). Fabrication : `outils/video-site/`. LinkedIn : pas publiée, à lui de dire. Instagram toujours déconnecté dans Buffer.
- 25/12 (soir) : agents améliorés à la demande d'Ilan. Prospection : outil `outils/prospects/nouveaux.py` (ouvertures récentes du 84, 50 locaux à 25 km au plus). Sites et visuel : `docs/GOUT-ILAN.md` + nouvelles règles. Exercices envoyés dans les 3 discussions, résultats à relire (`agents/tests/2026-12-25/`).
- 25/12 (soir) : prospection = 5 commerces retenus (dans la discussion « Agent Prospection commerciale », rien envoyé). Visuel = flyer d'essai réussi (`agents/tests/2026-12-25/visuel/`). Sites = attend le « go » d'Ilan dans sa discussion. Dépôt public avec des noms de prospects : passage en privé conseillé, décision d'Ilan.
