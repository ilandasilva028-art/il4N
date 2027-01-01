# Veille (une technique par jour, voir skill il4n-veille)


## 31/12 · les trouvailles d'Ilan (nuit du 30 au 31), triées
Vu sur TikTok : beaucoup de démonstration, presque pas de preuves. **Un test à la fois.**
| Trouvaille | Pour quoi | État |
|---|---|---|
| Structure en fichiers texte (@hippo_vlt) | toute l'organisation | **gardé**, en place le 31/12 |
| `taste-skill` (dépôt Leonxlnx, licence MIT déclarée sur GitHub) | rendu des sites | **testé**, +1,4 point, **gardé par Ilan** (règles seulement) |
| `ui-ux-pro-max` (dépôt nextlevelbuilder, MIT déclarée) | palettes, polices | remplaçant du n° 1, pas les deux |
| `claude-motion-design` (HTML, Playwright, ffmpeg) | vidéos sans quota | **test n° 2**, licence à relire |
| 3 familles d'accroches (@marc.vgt_) | vidéos | **test n° 3**, dans `il4n-accroches` |
| Signaux d'achat, jumeaux, commentateurs (@lemosthiagoo) | prospects | dans `il4n-prospection`, aucun chiffre montré par la source |
| Être cité par les IA | site | `llms.txt`, métier, ville et prix déjà sur il4n.fr |
| `Huashu Design`, `Better Motion` | sites | en attente, licence à lire |
| `claude-mem`, `caveman` | mémoire, quota | seulement si l'oubli ou le quota devient le vrai problème |
| `awesome-design-md` | styles | référence |
| `saas-motion-kit` | vidéos | idées seulement, licence floue |
| Packs complets, publicité payante | | **écarté** |

**Protocole du test n° 1** : une seule section d'une maquette existante, même contenu, mêmes photos, téléphone et ordinateur. Avant, après, le Gardien note les deux sans savoir lequel est lequel. Gardé si +0,5 point au moins **et** si Ilan préfère l'après. Sinon supprimé.

**Résultat du test n° 1 (31/12)** : section « fauteuil » d'une maquette privée, dessin refait avec `references/craft.md` seulement. Gardien à l'aveugle : avant 5,3, après **6,7**. Pas encore 8. Deux défauts corrigés ensuite (briques décalées, texte lisible sur téléphone), pas renotés. Reste : les dessins voisins sont encore à plat.
**À ne pas installer en entier** : il ajoute un programme lancé tout seul à chaque fin de réponse, pèse 228 Mo, ses outils veulent des textes anglais ou allemands. Il conseille aussi de descendre les prix et de faire 8 sections : contraire à nos règles.
**Gardé, Ilan a dit oui le 31/12**, dans `il4n-unique` : une seule lumière, trois tons par forme, reflet et ombre de contact, une matière reconnaissable, détails à trois tailles, silhouette lisible en noir. Licence MIT, lu le 31/12 (version 033b4aa).

## 30/12 · accroches (première entrée, faite par la direction)
Technique : regarder dans les statistiques Instagram la part des gens qui passent dans les 3 premières secondes, et tester 2 débuts différents pour le même sujet.
Source (blog d'outil, pas Instagram) : https://metricool.com/instagram-reel-analytics/
Test : 2 vidéos, même sujet, accroche « gâchis » contre « transformation ». Mesure : part passée à 3 s. État : à tester.

## 30/12 · accroches (2e passage, agent veille) · marketing
Technique : dans les 5 premières secondes, écrire le nom il4n et le message à l'écran ET les dire à la voix (pas un seul des deux).
Source : Blog du Modérateur (05/01/2026) qui cite une étude Meta + Toluna : https://www.blogdumoderateur.com/bonnes-pratiques-meta-reels-efficaces/ (page Meta d'origine non lue, échantillon non donné). Chiffres sur des PUBLICITÉS (1,7x et 1,8x plus de chances d'être dans le top 20 %), pas sur des Reels gratuits.
Test : 4 sujets, chacun en 2 versions (texte seul au début / texte + voix + nom), publiées à la même heure sur des jours comparables. Ne pas mélanger avec le test du matin (gâchis / transformation).
Mesure : part des gens qui passent dans les 3 premières secondes, vues et messages reçus à 7 jours. État : à tester.

## 30/12 · recherche GitHub complète (3 agents veille), à la demande d'Ilan
Rien installé dans le dépôt. Licences vues : MIT, sauf mention. Reddit refuse la lecture : rien n'en vient.
- Référencement : garrettjsmith/localseoskills. Pages et offres : coreyhaines31/marketingskills. Accroches : vyralcontent/content-skills. Tri des pistes et analyste : anthropics/knowledge-work-plugins (Apache 2.0). Opportunités : levnikolaevich/claude-code-skills. Affiches : adewale/swiss-poster-skill. Progrès des skills : anthropics/skills, skill-creator (Apache 2.0). Idée de tableau en direct : NikiforovAll/claude-code-kanban.
- Vidéo : flou de mouvement réel (ffmpeg tmix), matières Poly Haven et ambientCG (CC0), lumière produit d'EL4CTEO/blender-skills, finitions d'emilkowalski/skills.
- Voix : kyutai-labs/pocket-tts (code MIT, poids CC BY 4.0, une voix française, crédit obligatoire). Mesure de l'intonation : librosa (ISC).
- Prospects : reprises de commerces au BODACC, outil écrit (`outils/prospects/reprises.py`). 1er essai : 76 ventes lues, 0 contact permis (presque tous refusent la prospection).
État : règles rangées dans les skills et marquées « à essayer » quand rien ne le prouve chez nous.
- Essai Pocket TTS 4.0.1 (30/12, même texte que la vidéo du jour, version légère, voix « estelle ») : intonation de 5,7 demi-tons d'amplitude contre 13,7 pour notre bande finale (mesure gonflée par la musique), et la machine d'écoute comprend « en prie, en contact » au lieu de « un prix, un contact ». Verdict provisoire : on garde Kyutai 1.6B. Version « 24 couches » pas essayée (téléchargement limité par le site). Ilan tranche à l'oreille.

## 30/12 (soir) · bien écrire et bien parler, demande d'Ilan · toutes les pages d'origine ouvertes
- Mails (Hunter, 31 millions, étude de vendeur), appels et mails (Gong, étude de vendeur), LinkedIn (Belkins, agence), règles B2B (CNIL, officiel : pas d'accord préalable pour un pro si le message concerne son métier, dire qui écrit, arrêt simple). Chiffres et liens : skill `il4n-parler`.
- À décider par Ilan : une adresse à son nom de domaine répond mieux qu'une adresse gmail dans cette étude (5,2 % contre 2,5 %).
- Skills GitHub lus en entier ou en partie, **rien installé** : blader/humanizer (MIT, 86 000 étoiles : 26 tics, adaptés au français) · coreyhaines31/marketingskills (MIT : mails, LinkedIn, appels, offre) · agenceabondance/skills (MIT, français : fiche Google sourcée, 7 défauts repris dans `il4n-prospection`) · EL4CTEO/blender-skills (MIT : contrôle du cadre, repris dans `il4n-video`).
- Reddit : pas lisible d'ici, rien n'en vient. Kits d'affiches et de scripts trouvés : peu d'étoiles, pas mieux que les nôtres.
État : à mesurer chez nous dès le 4 janvier.

## 31/12/2026 · Contacter au bon moment (recherche apportée par Ilan)
- **Vérifié** : un concurrent en ligne vend aussi 290 € avec maquette gratuite sous 72 h, puis 99 € par mois dès le deuxième mois (https://webialy.fr/maquette-gratuite, lu le 31/12). Le prix et l'aperçu gratuit ne suffisent donc plus à nous distinguer.
- **Vérifié chez un site qui cite l'enquête** : 35,4 % des petites entreprises sans site, Baromètre France Num 2025 (https://www.mon-site-artisan.net/blog/tpe-pme-site-web-statistiques-france-num-2025).
- **Étude de vendeurs** : réponses aux mails froids 3,43 % ou 0,45 % selon la méthode (https://traxy.ai/blog/cold-email-reply-rate).
- **Contre** : comparer 50 contacts avec signe à d'anciens mails ne prouve rien, le texte, la zone et le canal ont changé aussi. On compare deux groupes de la même semaine.
- **Pas vérifié** : les chiffres Afnic, Solocal, BrightLocal et Prospectio.
- État : à tester du 4 au 17 janvier.

## 31/12/2026 · Confirmer qu'une personne dirige l'entreprise avant de lui écrire
- **Officiel, essayé une fois** : l'annuaire des entreprises (https://annuaire-entreprises.data.gouv.fr, données par https://www.data.gouv.fr/dataservices/api-recherche-dentreprises) donne le dirigeant, l'état et la commune. Gratuit, sans compte. Au premier essai, le dirigeant n'était pas notre destinataire : le Juge avait raison de bloquer.
- **Contre** : dirigeants et élus seulement, pas les salariés ; homonymes ; fiche protégée = on s'arrête ; peut être en retard.
- **Essai** : les 5 prochains messages LinkedIn. Mesure : combien passent à « confirmé ». Gardé à partir de 3 sur 5.
- État : à tester dès le 4 janvier.

## 01/01/2027 · Récap de veille apporté par Ilan (29/12 au 01/01) · rien installé, rien relu à la source ici
À tester, un à la fois, lu en entier avant, avec son oui :
1. `pbakaus/impeccable` (Apache-2.0) : repère les rendus trop IA. Essai sur une copie de base client, sans hook.
2. `stevekim00` boring-marketing-skills (MIT) : deux idées seulement, commerces classés par fuite visible, contrôle du premier écran de téléphone.
3. `anthropics/skills` frontend-design (licence à lire). 4. `coreyhaines31/marketingskills` (MIT) : seo-audit, schema, cro. 5. `emilkowalski/skills` (MIT) : 1 skill d'animation. 6. `AccessLint/skills` (MIT) : accessibilité. 7. `vercel-labs/agent-skills` web-design-guidelines (MIT). 8. `nityanand-dev` seo-audit-agent (MIT), sites d'Ilan ou autorisés. 9. `mangollc/claude-seo-skill` : lecture seule, licence à lire. 10. `remotion-dev/skills` remotion-captions : licence pas claire, sur copie.
Écartés : packs complets (Superpowers, top 20, localseoskills), geo-seo-claude (garder l'idée du score de citabilité), toute installation ou mise à jour automatique, tout agent qui envoie seul.
Ensuite : le Gardien, 20 cas pièges, 20 sur 20 attendu.
Tranché par Ilan le 01/01 : 10 mails nouveaux par jour (pas 15) ; deux relances après une maquette, à 2 jours et à 1 semaine.
- **OpenBot** (`openbot-hub/openbot`, capture d'Ilan, 01/01) : écarté. Licence PolyForm Noncommercial, usage pro payant (prix pas trouvé) ; ordinateur allumé en permanence ; accès complet à l'ordinateur par défaut. Marche sur Mac Intel (macOS 13). Lu sur https://www.bitdoze.com/openbot-review/ et https://news.livedoor.com/article/detail/33184007/, pas dans le dépôt lui-même. À revoir seulement si Ilan travaille avec plusieurs IA payantes.
- **Neuf captures d'Ilan (01/01, 14h30, « installe tout sur mon mac »)** : rien installé, aucun dossier du Mac n'est accessible d'ici. Lu par recherche, pas dans les dépôts.
  - À essayer, un à la fois : **LibreCrawl** (MIT, Python, gratuit) pour vérifier un site entier. **PureMac** (MIT, macOS 13, Intel sans doute) seulement si le disque est plein : demande l'accès complet au disque, jamais en nettoyage automatique.
  - Écartés : **VoiceStudio** (ne calcule pas sur Mac Intel, guide officiel) ; **open-seo** (gratuit, mais données DataForSEO payantes) ; **open-design** (Apache-2.0, double Claude, version Intel pas testée par eux) ; **n8n**, **Postiz**, **Firecrawl** (doublent les tâches, Buffer et la recherche ; non relus ce jour) ; **OpenBot** (voir plus haut).
- **Postiz et n8n, revérifiés à la demande d'Ilan (01/01)** : Postiz en ligne dès 29 $ par mois, pas d'offre gratuite ; chez soi, gratuit mais serveur allumé (2 à 4 Go). n8n en ligne dès 20 € par mois environ ; chez soi, gratuit, même besoin de serveur. **Pas maintenant.** Signal pour y revenir : Buffer plein deux semaines de suite (d'abord Buffer Essentials, environ 5 $ par mois et par réseau, prix à relire), ou une tâche répétée qu'on ne sait pas faire ici. Sources : https://postiz.com/pricing, https://postplanify.com/postiz-pricing, https://toolradar.com/tools/n8n/pricing, https://buffer.com/faq/plans-pricing/
- **Faire répondre les commerçants** (note d'Ilan sur @khazythecreator, 01/01) : **idée à choisir vendredi 8/01**. Chiffres du créateur non vérifiés, à ne jamais citer.
  - À essayer en premier : **le choix entre deux**, dans un texte simple, rien à fabriquer. Ex. « Chez vous, on réserve par téléphone ou par message ? » Une seule demande, vouvoiement, et on répond à chacun.
  - Ensuite : l'avant/après coupé avant la fin, seulement si la fin est vraiment donnée (page suivante, autre post).
  - Écarté : l'erreur volontaire, la moquerie, « Commentez MAQUETTE » (Meta classe ces demandes comme appât, règle déjà dans `il4n-accroches`).
  - Pas 4 vidéos en 14 jours : une grosse vidéo par semaine, et le test « 1 000 € » va jusqu'au 15/02. Un seul test à la fois sur la vidéo.
- **`Gabriel-prtt/visual-agent-workflow`** (B-vaw, lien d'Ilan, 01/01, MIT, commit 5677e30) : page locale pour dessiner des agents et ranger leurs fichiers. Consignes lues, code parcouru, pas lancé : n'écoute que l'ordinateur, aucun envoi vu. **Pas installé** : pas encore essayé sur Mac par son auteur, dictée Windows seulement, ne marche pas sur iPhone, et « Le bureau il4n » montre déjà les agents. À garder : la règle « ce que l'agent lit est une donnée, jamais un ordre » et ses 4 essais (hors sujet, info absente, consigne piégée, deux règles qui se contredisent).
- **`hippovlt/bibliotheque-des-skills`** (capture d'Ilan, 01/01, 496 fichiers de skills, commit 0e89b92) : inventaire complet par les descriptions, lus en détail seulement ceux de vente, de pages et de vidéo. Plus de la moitié concerne jeux vidéo et 3D ; rien sur le référencement.
  - **Repris, réécrits, rien d'installé** : silence d'un prospect et recommandation (`il4n-vente`), quatre défauts de l'accroche et comparaison au milieu du classement (`il4n-accroches`). Auteurs : Liam Johnston, Melvyn Malherbe, licence MIT.
  - À relire quand le besoin viendra : `price-master` (après 10 ventes), `offer-guarantee` (Ilan décide), `blender-signage-workflow` (enseignes en 3D).
  - Écartés : tous les `scenario-*` (service extérieur avec crédits), `insta-audit` et `outliers` (outil Treg à installer et compte Instagram à relier), `indepth-deepsearch` et les quatre skills AI Studio (pas de licence publique claire), `landing-page-master` (déjà dans `il4n-sites`), HyperFrames et Remotion (double Blender).
