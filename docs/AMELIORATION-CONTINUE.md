# Amélioration continue — vidéos il4n Studio
Mis à jour le 11/12/2026. Lu par la tâche « Vidéo du jour » en plus de `docs/PLAN-VIDEO-QUOTIDIEN.md`.

## 1. Veille : ce qui marche ailleurs (vidIQ, vidéos qui font 10 à 380 fois la moyenne de leur auteur, 30 derniers jours)

| Compte | Format | Résultat | Pourquoi ça marche | Ce qu'on reproduit (honnêtement) |
|---|---|---|---|---|
| @odacid.studio (IG, 2,2 k abonnés) | « Je refais la DA d'un lieu qui mérite mieux » : processus en accéléré, de l'idée au rendu, boucle | 280 k vues (383× sa moyenne) | Accroche provocante (« L'IA a remplacé les designers »), on voit le **vrai travail**, transformation complète | **Série « Je refais… »** : la carte, le logo ou l'affiche d'un commerce du coin, **avec son accord** (proposé lors de la prospection, c'est aussi une maquette gratuite pour lui). Sans accord : commerce imaginaire, étiqueté « Exemple ». |
| @agence_richez (IG, 1,6 k) | « Juste pour le kiff — épisode 1 » : balade dans la ville, on repère un commerce, on refait son identité | 62 k (38×) | Ancrage **local**, format en **épisodes**, voix + musique | Série « Balade à Carpentras / Sarrians / Avignon », ép. 1, 2, 3… (avec accord du commerce) |
| @lucas_skyward (IG, 6,5 k) | « La couleur d'accent change tout sur un site. La preuve en 4 palettes » (BTP, restaurant…) | 58 k (117×) | Conseil concret **par métier**, preuve visuelle immédiate | « Une couleur change tout » : 1 métier par vidéo (bâtiment, coiffure, restaurant), avant/après de palette sur un exemple |
| @jack.marketing (IG, 16 k) | « Ép. 45 : ce que je ferais pour l'Instagram d'un architecte d'intérieur » + « Commente PAGE » | 58 k | **Série numérotée** par métier, appel à commenter un **mot-clé** | « Ép. X : ce que je ferais pour [métier] » + « Commente CARTE et je t'envoie la maquette » |
| @callagan.morice (TikTok) | Défi lancé par un commentaire (« Imagine un nouveau logo pour… ») | 161 k | Interaction, défi, processus visible | Répondre en vidéo à une vraie question ou un vrai commentaire reçu |
| @emmakeitmann (TikTok) | « POV : tu découvres enfin le résultat » avant/après | 1,4 M | Révélation, POV | Nos avant/après en POV : on garde |

**Points communs des meilleures vidéos** : (1) on voit **une personne ou ses mains** et le **vrai processus**, (2) un format en **série/épisodes**, (3) une **accroche qui pique** dès la 1re seconde, (4) l'ancrage **local**, (5) la **boucle**, (6) un **appel à commenter** un mot-clé.

**Ce qui nous manque** : il4n n'apparaît jamais (ni visage, ni mains, ni écran de travail réel) et la voix est synthétique. C'est le plus gros levier.

## 2. Ce qu'on change (dès maintenant)
1. **Banque de plans réels (à tourner une fois par Ilan, 20 min, au téléphone, vertical)** :
   - 5 plans de **mains** : dessin sur papier, souris/tablette, impression qui sort, flyer posé sur un comptoir, carte de visite tendue.
   - 3 plans **d'écran** réels (enregistrement d'écran pendant une vraie création, 10-20 s chacun).
   - 3 plans **en ville** (rue de Sarrians/Carpentras, vitrine, marché) sans visages de passants reconnaissables.
   - 2 plans **visage** (bonjour face caméra, « écrivez-moi en privé »), si Ilan le souhaite.
   → Déposer dans `assets/plans-reels/`. La tâche quotidienne en met au moins 1 par vidéo, dans les 2 premières secondes si possible.
2. **Nouvelles séries** (ajoutées au plan, 2 par semaine) :
   - « Je refais… » (avec accord du commerce, sinon exemple étiqueté).
   - « Ép. X : ce que je ferais pour [métier] » + mot-clé à commenter.
   - « Une couleur change tout » (1 métier par épisode).
3. **Appel à commenter un mot-clé** une fois sur deux (« Commente CARTE »), en plus de « Écrivez-moi en privé ». Ilan répond en privé avec la maquette ou les prix.
4. **Accroches qui piquent** (sans mentir) : « Votre menu fait fuir ? », « L'erreur que je vois sur trop de vitrines », « 3 secondes pour convaincre ».
5. **Contrôle qualité automatique** avant toute livraison : `docs/qa_video.py final.mp4 "texte de la voix"` doit afficher **SCORE 14/14** (format, 60 i/s, durée, son, −14 LUFS, crête, aucune image noire, aucune image figée hors fin, voix = texte, et depuis le 12/12 le rythme : rien d immobile > 1,5 s, voix avant 0,6 s, aucun blanc > 0,9 s, débit ≥ 2,5 mots/s). Sinon on corrige et on relance.

## 3. La voix
**Constat** : le clone vient d'un enregistrement improvisé de 67 s (téléphone, volume faible −32 dB, hésitations « voilà »). Le clone reproduit ce ton hésitant. Les essais du 11/12 comparent l'ancienne référence et une référence nettoyée (`voix/tests/`).

**Ce qui améliore le plus, par ordre d'effet** :
1. **Nouvel enregistrement de référence** par Ilan (5 minutes) : lire le texte ci-dessous, téléphone à 15-20 cm de la bouche, pièce calme avec rideaux/meubles (pas de salle de bain), voix souriante et énergique comme pour une pub, sans hésitation. 3 lectures, on garde la meilleure.
2. **Réglages** : `exaggeration` 0,55-0,75 et `cfg_weight` 0,35-0,5 selon les essais retenus ; 3-4 prises ; garder la prise juste **et** la plus vivante.
3. **Traitement** : filtre passe-haut 80 Hz, réduction de bruit légère, présence +3 dB vers 3 kHz, de-esser, compression douce, normalisation. Déjà dans `vo_sync.py`.
4. **Alternative** : ElevenLabs (voix française naturelle) si Ilan reconnecte le connecteur dans claude.ai ; ou sa vraie voix enregistrée pour les vidéos importantes (pubs).

**Texte à lire pour la nouvelle référence (≈ 45 s)** :
> Bonjour ! Moi c'est Ilan, graphiste à Sarrians, dans le Vaucluse. Je crée les flyers, les menus, les cartes de visite et les sites internet des commerçants et des artisans du coin. Ce que j'aime ? Prendre une carte toute simple et la rendre vraiment appétissante. Chez moi, les prix sont affichés, et vous validez la création avant de payer. Pas de mauvaise surprise ! Vous ouvrez une boutique ? Vous changez vos horaires ? Vous préparez un événement ? Écrivez-moi en privé : on regarde ça ensemble, simplement. À très vite !

## 4. Boucle d'apprentissage (chaque lundi)
1. Relever dans Buffer les 7 derniers jours : portée moyenne par vidéo Facebook, temps moyen regardé Instagram, commentaires.
2. Noter dans le tableau ci-dessous les 2 meilleures et les 2 moins bonnes vidéos, avec leur format.
3. Règle : un format qui fait **2× la moyenne** revient la semaine suivante en variante ; un format **2 semaines de suite sous la moyenne** sort du plan.

| Semaine | Meilleures (format) | Moins bonnes (format) | Décision |
|---|---|---|---|
| 14/12 | à remplir | à remplir | à remplir |

## 5. Problèmes connus de la tâche quotidienne (11/12)
- La 1re exécution a produit et envoyé la vidéo, mais **n'a pas pu pousser sur GitHub** : le dépôt n'est pas dans les sources de la tâche. À ajouter par Ilan dans les réglages de la tâche planifiée (claude.ai).
- **Buffer** n'est pas rattaché à la tâche : à ajouter dans les mêmes réglages (connecteurs).

## 6. Résultat des essais de voix (11/12/2026)
Même phrase (27 mots), 2 prises par réglage, mesurées avec Whisper et une analyse de la hauteur de voix :

| Réglage | Durée | Débit | Variation de la voix (vie) | Transcription |
|---|---|---|---|---|
| A : ancienne référence (ref22), 0,55 / 0,5 | 14,9 s | 1,8 mot/s (lent, hésitant) | 4,1 demi-tons | juste |
| **B : référence nettoyée (ref_v2), 0,55 / 0,5** | **12,4 s** | **2,2 mots/s** | **4,4 demi-tons (la plus vivante)** | **juste** |
| C : référence nettoyée, expressive 0,75 / 0,35 | 11,2 s | 2,4 mots/s | 1,9 demi-ton (plus monocorde) | juste |

→ **B retenue par défaut** (`voix/ref_v2.wav`), en attendant l'avis d'Ilan à l'oreille (fichiers dans `posts/voix-essais/`) et surtout un nouvel enregistrement de référence.
Note : Whisper écrit « fin » pour « faim » (même son en français) : ce n'est pas une erreur de la voix.

## 7. Voix dynamique (12/12/2026) — nouvelle méthode par défaut
Demande d'Ilan : « une voix plus dynamique ». Ce qui rendait la voix plate :
1. **une seule prise entière** à réglage calme (0,55 / 0,5) ;
2. le calage **ralentissait** les phrases courtes (jusqu'à 0,94×) pour remplir chaque plan.

Nouvelle méthode (testée sur la vidéo du 12/12, QA 10/10) :
- **une prise par phrase**, réglage énergique `exaggeration 0.85-0.9`, `cfg_weight 0.3`, `temperature 0.65-0.8`, 4 graines par phrase ;
- les phrases très courtes (« Ou il ressemble à ça ? », « Écrivez-moi en privé ! ») dérapent plus souvent à haute énergie : en générer plus, à 0,75 / 0,4 si besoin ;
- choix automatique : mots exacts (Whisper) d'abord, puis la plus grande variation de hauteur et le débit le plus rapide ;
- calage `audio/vo_sync_dyn.py` : **jamais ralenti**, accéléré seulement si la phrase déborde (max 1,15) ;
- traitement : coupe-bas 90 Hz, −2,5 dB à 230 Hz, +3,5 dB à 3,2 kHz, compression 4:1.

À ne pas faire (testé) : accélérer tout à 1,06× (le « il » disparaît) ; EQ très brillante + de-esser (« effet » devient « essai »).

| | Ancienne voix (calme) | Nouvelle voix (dynamique) |
|---|---|---|
| Plage de hauteur (10-90 %) | 5,8 demi-tons | **7,6 demi-tons (+31 %)** |
| Débit | 2,4 mots/s | **2,9 mots/s (+20 %)** |
| Temps de voix pour le même texte | 13,5 s | **11,2 s** |
| Transcription | juste | juste |

Écoute comparée : `posts/quotidien/2026-12-12/voix_avant_apres.m4a` (ancienne, puis nouvelle).

## 8. Leçons de la vidéo du 13/12 (logo flou → net), QA 14/14
- **Prise entière d'abord** (0,8 / 0,3, 4 graines) pour l'intonation continue (retour client : phrase par phrase = saccadé), puis **réparer seulement les phrases fautives** avec `docs/voix_auto.py`, et assembler.
- **Mots pièges du clone** (à éviter dans les textes) : « amateur », « redessiné », les liaisons de noms propres (« Pack Artisan » entendu « pas cartisan »). Réécrire en langage parlé simple : « ça fait pas pro », « enfin net », « logo, cartes et plaquette ». Plus oral = plus humain ET moins de bugs.
- Le début d'une phrase courte générée seule est la partie la plus fragile : préférer la couper dans une prise entière.
- **Jamais un whoosh / thud de transition sur un mot clé** : il le masque (« enfin net » devenait « en fin de nez »). Placer la transition juste après le mot.
- `voix_auto.py` corrigé : les nombres en lettres sont comparés aux chiffres de Whisper, et le choix récompense aussi le débit (une prise traînante n'est pas dynamique).
- Sous-titres : `SIZES` de `subs_make.py` à refaire chaque jour (une phrase jamais coupée sur deux sous-titres).

## 9. Veille outils du 13/12 : ce qu'on a repris (et pourquoi pas le reste)
Dépôts examinés (lus, aucun exécuté, aucun copié dans ce dépôt) : `fahniazz/claude-shorts-skills` (MIT), `soyenriquerocha/editor-pro-max` (MIT), `Chamanrajragu/purffle-shorts` (MIT), `ali-abassi/remotion-templates` (sans licence).

**Repris, réécrit à notre façon :**
| Idée | D'où | Chez nous |
|---|---|---|
| Contrôle du script avant production (accroche courte, pas de salutation, une idée par phrase, chiffre, appel à agir) | « Script Doctor » de purffle-shorts | `docs/script_lint.py` (français, avec les mots pièges du clone). Exemple : il a corrigé l'accroche du 14/12. |
| Sous-titres découpés automatiquement : 2-4 mots, jamais finir sur « le / de / est / pas / même », coupure aux virgules et aux pauses | `caption_chunks` de purffle-shorts, règles de claude-shorts-skills | `audio/subs_make.py` (programmation dynamique). Plus de réglage manuel par vidéo. |
| Mot qui s'allume au moment où il est dit, mot actuel légèrement agrandi | `WordByWordCaption` d'editor-pro-max | `subtitles()` du `film.js` du 13/12 (cadre qui grandit avec les mots) |
| Zone de sécurité : rien dans les 8 % du haut, 25 % du bas, 16 % de droite | claude-shorts-skills (captions) | sous-titres à `SUB_Y = 1420` (cadre fini à 75 %), cartes remontées |

**Pas installé :**
- **Remotion et ses 1 000 gabarits** (editor-pro-max, remotion-templates) : un second moteur de rendu (Chromium, 710 Mo) pour des effets que `motion-reel` fait déjà. Plus d'outils = plus de bugs, ce que le client veut éviter. `remotion-templates` n'a **aucune licence** : on ne reprend pas son code.
- **purffle-shorts en entier** : génère des vidéos avec stock footage / voix génériques, à l'opposé de « réel et humain ». Utile seulement pour ses idées.
- **claude-shorts-skills (3D cartoon, Minecraft)** : hors sujet pour il4n Studio. Sa skill « captions » livre des sous-titres sur fond vert pour After Effects : pas notre flux.

**À tester ensuite (idées notées, pas faites) :** barre de progression fine en bas (editor-pro-max) ; compteur de rétention par segment avec les chiffres Buffer/Metricool ; découpe automatique des silences si on utilise la vraie voix d'Ilan (`detect-silence.ts`, même principe que `ffmpeg silencedetect`).

## 8. Décors 3D avec Blender (23/12/2026)
Demande d'Ilan : plus de qualité et de détails. Essai sur l'accroche du 23/12 : porte de magasin rendue en 3D au lieu d'un dessin à plat (`posts/quotidien/2026-12-23/avant-apres-3d.png`).
- **Installation** (Python 3.13, environ 400 Mo) : `python3 -m venv /tmp/bl && /tmp/bl/bin/pip install bpy`
- **Modèle** : `video-quotidien/2026-12-23-3d/assets/porte_blender.py LARGEUR HAUTEUR ÉCHANTILLONS SORTIE.png decor|panneau`
- **Méthode** : ne pas rendre chaque image en 3D (2 à 3 min par image). Rendre le **décor** une fois et l'**objet qui bouge** à part (fond transparent), puis animer dans `film.js` avec une ombre douce. Le script affiche `PIVOT` : c'est le point de rotation.
- **Temps** : environ 3 min pour les deux rendus. Brouillon en 540×960 d'abord.
- **Pièges** : deux murs qui se superposent donnent des bandes noires ; renforcer la lumière pour l'objet clair, sinon il sort gris.
- L'étiquette « Exemple · commerce imaginaire » reste obligatoire, encore plus quand le rendu est réaliste.

## 9. Voix plus vivante (23/12/2026)
- Mesurer **chaque phrase**, pas seulement l'ensemble : l'accroche du 23/12 ne variait que de 0,6 demi-ton (plate).
- Qwen à `TEMP=1.15`, 4 prises par phrase, ponctuation expressive (« ?! », « ! », « : »). Garder la prise juste, ressemblante (≥ 0,92) et la plus variée.
- `docs/voix_expression.py entrée.wav sortie.wav facteur montée [question]` (`pip install praat-parselmouth`) : élargit l'intonation. Facteur 1,1 à 1,8 ; `question` = 2,5 pour faire monter la fin d'une vraie question. Au-delà, ça devient artificiel.
- Résultat : accroche 0,6 → 10,8 demi-tons ; voix entière 4,5 → 6,2.

## 10. Nouvelle exigence visuelle (23/12/2026), d'après la vidéo LUZO Head Spa
Demande d'Ilan : « améliorer ces vidéos encore plus et m'en faire une par jour ». Modèle : `video-quotidien/luzo-head-spa/`.

**Ce que disent les chiffres Facebook (16 au 22/12, petit échantillon, à confirmer)**
- Les vidéos touchent beaucoup plus de monde que les images et textes (souvent 80 à 250 personnes, contre 2 à 23).
- Meilleures portées : « Google dit Fermé » (246 et 212), « demander un avis Google » (211), « 20 minutes pour ta fiche Google » (184), « une couleur change tout » (141).
- Plus faibles : carte de réveillon (36), « ce que je ferais pour un restaurant » (76).
- Donc : partir d'un **problème vécu par le commerçant** (être trouvé, fermé par erreur, mal noté), et ne montrer l'offre qu'ensuite.
- 21/12 : quatre vidéos sur la même page le même jour, dont une en double. Viser une seule vidéo par jour.

**Les 6 exigences de chaque vidéo**
1. **Une vraie matière** au centre : photo ou plan d'Ilan, vrai travail (accord du client), vraie capture. À défaut, un décor 3D Blender (§8). Jamais uniquement des cartes et du texte.
2. **La photo vit** : eau, vapeur, lumière, reflet animés (`luzo-head-spa/assets/eau.py` : deux phases fondues, boucle parfaite). On n'anime que le décor, jamais une personne.
3. **Une direction par sujet** : couleurs, polices et formes viennent du métier montré. Pas le même fond noir et or tous les jours ; jamais deux jours de suite la même mise en page.
4. **Un fil visuel** du début à la fin (un trait, une forme, un objet qui devient le suivant) au lieu de diapositives.
5. **Une idée par écran**, prix séparé du reste, accroche lisible dès la toute première image.
6. **Son assorti** : `luzo-head-spa/audio/score.py` compose une musique et des sons propres au sujet. Rythmé pour une offre, doux pour le bien-être.

**Contrôle avant envoi** : comparer la planche contact à celle des deux jours précédents. Si on dirait la même vidéo, changer la mise en scène.

### Bilan Buffer du 21 au 27/12 (petit échantillon : pistes, pas preuves)
Personnes touchées, page Facebook :
- « Votre flyer finit à la poubelle ? » **277, 11 partages** ; « Au début, ce sont juste des morceaux » **263, 10 partages** (parti le 27/12 au matin après l'échec du 26) ; « Votre nom, dessiné en 2 secondes ? » **219, 10 partages**.
- « Google dit Fermé » 248 et 214 ; avis Google 212 et 191 ; « Et si vous posiez le téléphone ? » 200 ; « Vos clients savent que vous fermez ? » 192.
- En bas : restaurant épisode 1 : 77 ; carte faite sur Word : 40 ; images fixes : 3 à 26. LinkedIn : 1 à 23.
Leçon : ce qui se partage, c'est **un objet que l'on voit se transformer** (flyer, morceaux, nom dessiné). Accroches de la semaine : problème du commerçant, dit cash, montré par une scène (`posts/2027-01-accroches-cash/`).

## 11. Veille du 23/12/2026 et format « croquis → réel »
Source : vidIQ, deux recherches (France, 3 derniers mois ; monde, 2 derniers mois). « × » = vues comparées à la médiane du compte. Un seul relevé : ce sont des pistes, pas des preuves.

| Compte | Ce qu'on voit | Vues |
|---|---|---|
| @zalabadesign (cuisines) | un croquis blanc se dessine sur la photo, puis le résultat fini, en boucle | 3,2 M (99×) |
| @spice.up.studio (France) | dessin à la main sur une vitrine, « Le meilleur moyen pour attirer les regards sur ton commerce » | 178 k (58×) |
| @oneloop.in | « Si je gérais l'Instagram de votre café » : page vide, puis page finie | 273 k (158×) |
| @refine_social | quatre avant/après de pages Instagram | 92 k (50×) |
| @fideleflow (France) | dessin animé : « si moi j'ouvrais un barbershop » | 160 k (19×) |

**Points communs** : on voit la transformation, le métier du client est nommé, texte court, presque toujours musique seule pour les avant/après, 9 à 15 s en monde.
**Repris** : `video-quotidien/il4n-croquis/`. `assets/scene.py` rend la boutique imaginaire en 3D (avant, après, plans serrés, table), `assets/traces.py` transforme les visuels en traits posés exactement sur l'image, `film.js` les dessine au crayon.
**À décliner** : changer le métier (fleuriste, garage, boulangerie) en gardant le crayon comme signature.


## 12. Série « crayon » (24/12) : ce qui est réutilisable
- `video-quotidien/serie-crayon/` : `commun.js` (crayon, tracés, bandeau offre + prix, écran de fin), `assets/scenes.py` (camion, boulangerie, téléphone + fleurs, papeterie, galette et fleur en 3D), `score.py` (musique et bruitages par film). Un nouveau métier = un décor avant/après + un `film.js` d'environ 40 lignes.
- Chaque film ouvre sur **un objet du métier en très grand ou en mouvement** dès l'image 0 (galette, feu rouge, fleurs qui tombent). Un début sombre et fixe est à refaire.
- Un texte clair sur un objet clair est illisible : le mettre dans une étiquette pleine.
- Envoi vers Buffer : passer par l'adresse GitHub de la vidéo (`upload_asset` avec `url`), l'envoi direct du fichier est bloqué ici.

## 13. Un film = un geste (retour d'Ilan du 24/12)
Les trois premiers films « crayon » se ressemblaient : même phrase, même balayage, même bandeau de prix, même fin. **Avant d'écrire un film, choisir le geste du métier et tout en tirer** : transitions, arrivée des lettres, objet qui porte le prix, écran de fin et bruitages.
| Film | Geste | Lettres | Prix | Fin |
|---|---|---|---|---|
| Galette | tourner, couper, partager | en arc autour de la galette, rebonds | pastille dentelée qui tourne | la galette roule et devient le point du logo |
| Camion | freiner, couler, ouvrir | arrivent étirées, comme une voiture | plaque d'immatriculation | panneaux routiers, le camion repart |
| Fleurs | pousser, éclore, se balancer | éclosent une à une | étiquette de bouquet sur sa ficelle | une fleur s'ouvre et devient le point |

- Partagés : la police, le crayon, « Écrivez-moi en privé », la mention « Exemple ». Rien d'autre.
- Aucun plan fixe : même quand on lit, un élément secondaire bouge (vapeur, balancement, mascotte).
- `commun.js` : `lettres()` anime un texte lettre par lettre ; `assets/eclosion.png` : éclosion en 22 images ; calques `van_rue` / `van_seul_*` pour déplacer le camion dans la rue. Anciennes versions dans `serie-crayon/v1/`.

### Film du 24/12 : le calendrier de l'avent
- Geste : **ouvrir des portes**. Décor Blender rendu en deux états (`assets/calendrier.py ferme|ouvert`) ; les battants sont redessinés en perspective dans `film.js` (`battant()`), donc animables sans nouveau rendu 3D.
- L'image suit la voix : `docs/voix_qwen.py` (prises) → `docs/voix_expression.py` (intonation) → `docs/voix_montage.py` (monte la voix et écrit `voix.js`). `film.js` et `audio/score.py` lisent `voix.js` : avec la vraie voix d'Ilan, on relance le montage et tout se recale.
- Ne pas lancer la voix et un rendu Blender en même temps : la première prise est passée de 20 s à 4 min.

### Film « En orbite » (24/12) : la vraie 3D en mouvement
- Demande d'Ilan : « une vidéo dans l'espace pour voir le motion design à fond ». Geste : **mettre en orbite**.
- `video-quotidien/espace/film.js` : Three.js 0.186.1 (MIT, copié dans `lib/`) dessiné dans le moteur motion-reel. Environ 0,3 s par image sans carte graphique : la caméra peut voler librement, contrairement aux décors Blender fixes.
- Caméra : liste `PLANS` (un plan = une fonction du temps), `vue()` passe de l'un à l'autre en courbe, sans coupe. Étoiles étirées selon la vraie vitesse de la caméra. Titres en relief accrochés à la caméra (`mot()`).
- Supports à deux faces (`plaque()`) : devant dépareillé, derrière assorti ; ils se retournent sur le mot.
- `voix.js` contient aussi `K`, l'heure des mots importants : les plans tombent sur les mots.

- Montrer chaque nouveau support au moins 0,7 s de face : dans la première version, le site « après » passait trop vite.

### Quatre films 3D du 24/12 (kit `video-quotidien/kit3d/kit.js`, caméra `travel()`)
| Film | Geste | Décor | Musique originale |
|---|---|---|---|
| Dominos | renverser, puis relever | plateau jaune, la file dessine une coche | ska au marimba, coupé net sur « Stop ! » |
| La corbeille | froisser, défroisser | cuisine turquoise | funk, papier froissé |
| Le rideau | baisser le rideau | rue violette au crépuscule | synthé doux, grésillement de néon |
| Paysagiste | dérouler | jardin sec qui devient vert | folk au ukulélé |

- La conversion au timbre d'Ilan brouille parfois un mot net à l'origine (« baisse le rideau »). Remède : isoler la phrase, la ralentir (`atempo=0.82`), convertir, puis `PHRASE=2:phrase.wav` dans `docs/voix_client.py`.
- Une seule voix en calcul à la fois : 1 à 2 min par prise seule, 9 à 11 min quand un autre calcul tourne. `MAXI` limite la durée d'une prise.

## 14. Voix « jouée » (24/12) : nouvelle méthode par défaut
Demande d'Ilan : « la voix la plus dynamique ». Le clone direct copie le ton posé de l'enregistrement de référence. On sépare donc le jeu et le timbre :
1. `docs/voix_acteur.py` : une voix inventée (Qwen3-TTS VoiceDesign) joue le texte **entier, d'une traite**, avec une consigne de jeu (`JEU=…`). 5 ou 6 prises, environ 1 min chacune.
2. `docs/voix_timbre.py` : transfert de timbre (Chatterbox VC) avec `voix/acteur/ref_energie.wav`, les passages les plus vivants de la vraie voix d'Ilan. Garde le rythme et l'intonation.
3. Découper par phrase et composer une courbe d'énergie qui monte (accroche, tension, apaisement, montée finale), puis `voix_expression.py` sur les phrases encore plates.
4. `docs/voix_clarte.py "dossier/*.wav"` : chaque phrase est relue sans bruit, puis avec du bruit. Écarter celle qui se déforme (« flotte » → « flèche »).
- Résultat « En orbite » : variation d'intonation 2,3 → 4,1 demi-tons, même texte en 10,5 s au lieu de 13,9 s, ressemblance 0,93 (seuil 0,92).
- Un silence de 0,24 s avant le mot fort (« … partout ! ») vaut mieux qu'accélérer.
- Uniquement pour les vidéos d'Ilan. La vraie voix enregistrée reste le meilleur choix.

## 15. Accroche et rétention (24/12/2026)
Ce que disent les sources (blogs et outils surtout, aucune étude indépendante solide ; les seuils de 55 à 65 % à 3 s se contredisent) : on garde les principes, on mesure sur nos propres comptes.
1. **Mouvement dès l'image 0** : un objet du métier agit tout de suite (ciseaux qui coupent, goutte qui tombe, enfant seul). Jamais de fondu ni de logo au début.
2. **La voix commence à 0,1 s** et le titre complet est lisible sans le son dès la première image.
3. **Une phrase = un changement visuel** (caméra, objet ou lumière).
4. **Pas de blanc de plus de 0,24 s dans une phrase** : `docs/voix_client.py` les resserre (SILENCE=…). Débit visé : 150 à 200 mots par minute, plus lent si le sujet est grave.
5. **Une question ou un manque au début, la réponse à la fin.**
6. **Tester deux accroches sur le même film** : seules les 2 premières secondes changent. Comparer la rétention à 3 s dans les statistiques avant de généraliser.
7. **Sous-titres tirés du texte validé**, jamais de la reconnaissance vocale.

**Tout centré (demande d'Ilan, 24/12).** Titres, sous-titres, étiquette « Exemple », bouton, logo et sujet principal sont au milieu de l'image (x = 540). Une liste ou un tableau garde ses colonnes, mais le bloc entier est centré.

## 16. Veille « espace » du 24/12/2026 et film « Signal perdu »
Source : vidIQ, une recherche (3 derniers mois, 5 crédits inclus). « × » = vues comparées à la médiane du compte. Un seul relevé : pistes, pas preuves.
| Compte | Ce qu'on voit | Vues |
|---|---|---|
| [@anchorlinedigital](https://www.instagram.com/reel/DexJzycEnBE) (agence) | cubes 3D qui foncent vers nous, trois mots, 7 s, en boucle | 688 k (445×) |
| [@claudian3710](https://www.tiktok.com/@claudian3710/video/7706951559611026721) | avion en papier qui vole dans l'espace, en boucle | 305 k (351×) |
| [@shokh_mot1on](https://www.instagram.com/reel/DhNwFQHBjDO) (188 abonnés) | une question, une barre de recherche, voix et bruitages, boucle | 58 k (322×) |
| [@collabios.eu](https://www.instagram.com/reel/Dfz9Dwpj4rA) (France, 755 abonnés) | histoire de vaisseau racontée à la voix | 12 k (113×) |

**Points communs** : une seule idée, une question ou une énigme dès la première seconde, des objets qui viennent vers la caméra, une boucle.
**Repris** dans `video-quotidien/signal/` (geste : **allumer**) : arrivée à la vitesse de la lumière, barre de recherche « 0 résultat », petite planète-boutique avec un visage, fin qui repart en vitesse lumière pour enchaîner sur le début.
**Voix** : les mots isolés (« Croquez », « Un fleuriste ») se déforment à la conversion de timbre. Les convertir par groupes de deux ou trois phrases, puis couper dans les silences.

## 17. Accroches : ce que disent nos chiffres, et le test « Demi-tour » (24/12/2026)
Relevé Buffer sur les 40 derniers posts (petit échantillon : pistes, pas preuves).
1. **Un problème reconnu en une seconde** est ce qui touche le plus de monde : « Google dit Fermé » (247 et 212 personnes), avis Google (214 et 211), « Même menu, pas le même effet » (205, et 11 partages).
2. **Le conseil utile se partage** : « 5 photos à prendre » (10 partages). Les images fixes restent entre 2 et 22 personnes.
3. **Aucun commentaire** : on finit par une question facile, à laquelle on répond par oui ou non.

**Film `video-quotidien/demitour/`** (geste : **faire demi-tour**), 11,9 s, un seul film et deux débuts :
- **A, l'action** : « Il allait entrer chez vous… Demi-tour ! » On voit partir le client avant de savoir pourquoi.
- **B, la contradiction** : « Vous êtes ouvert. Google dit : fermé ! » Le problème est dit en deux secondes.

**Méthode** : `variante.js` choisit le début ; le corps est calé à l'image près, donc seules les 3,6 premières secondes de B sont recalculées. Publier A et B à au moins une semaine d'écart, même jour et même heure, puis comparer la rétention à 3 s et la portée.

### Film du 26/12 : « Vos vœux, déjà oubliés ? » (geste : déplier)
- `video-quotidien/2026-12-26/film.js` : avalanche de 120 cartes identiques, un souffle, puis une seule carte s'ouvre en livre pop-up. Chaque mot (« boutique », « équipe », « nom ») dresse un étage de papier.
- Réutilisable : `papier(l, h, dessin)` découpe n'importe quel dessin en feuille épaisse avec ombre ; les titres se déplient lettre par lettre depuis leur pied.
- Le visuel du téléphone est une vraie photo de la carte 3D, prise au chargement : une seule source, toujours cohérente.
- Fonds de couleur dessinés en 2D derrière un sol transparent (`ShadowMaterial`) : on change toute la couleur du film sans toucher au décor.

## 18. Accroche en trois temps (28/12/2026), d'après un TikTok de @kallaway.marketing envoyé par Ilan
Analyse faite avec vidIQ. À appliquer à chaque script :
1. **Le sujet** : dès la première phrase, on sait de quoi on parle (dit, écrit et montré en même temps).
2. **L'envie** : une preuve vraie, un problème vécu ou une surprise, pour que la personne se penche vers l'écran.
3. **Le retournement** : on casse ce qu'elle attendait.
Sa vidéo : 3 changements d'image dans les 5 premières secondes, puis un toutes les 1,5 à 2,5 s ; trois étapes floutées qu'on dévoile une à une ; fin par « commente un mot ». Il affirme que retarder le sujet fait fuir, sans montrer ses données.
Nos accroches trop mystérieuses (« Votre concurrent vous dit merci ») ratent l'étape 1 : poser le sujet avant.

| Sujet | L'envie | Le retournement |
|---|---|---|
| Un client vous cherche sur Google. | Il tape votre nom, prêt à acheter. | Et c'est votre concurrent qu'il appelle. |
| Vous distribuez des flyers. | Tout le monde en prend un. | La poubelle aussi. |
| Votre affiche est belle. | Les gens la regardent. | Personne ne sait ce que vous vendez. |
| Votre menu est très complet. | Le client lit tout. | Et il prend un café. |
| Vous publiez sur Facebook. | Tous les jours, sans faute. | Vos horaires, eux, sont introuvables. |
