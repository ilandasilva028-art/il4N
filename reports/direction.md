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
