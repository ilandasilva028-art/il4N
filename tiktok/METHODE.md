# TikTok « Toi contre toi » : la niche et la méthode

**Niche (demandée par Ilan, 26/12/2026) : « Le premier ». Réveiller les jeunes qui se lancent** : lancer son projet, ne pas le lâcher, devenir le premier à réussir (le premier millionnaire) de sa famille. Voix off française, bonshommes **2D** (« l'ancien style »), compréhensible sans le son.
**BLEU** attend, doute ou lâche. **ORANGE** commence moche et tient. Trois familles : LANCE-TOI · LÂCHE PAS · LE PREMIER (l'émotion de la famille : c'est elle qui nous rend uniques, pas les voitures ni les billets).
Test avant de fabriquer : **« à quel pote qui a un projet on l'enverrait ? »** Pas de réponse claire = on change d'idée.
**Interdit** : promettre de l'argent, chiffre ou témoignage inventé, pousser à quitter l'école ou son travail, vendre une formation.

**La base à garder (Ilan, 24/12 puis 26/12 « repart sur l'ancien style »)** : 2 grands bonshommes 2D (T ≥ 430), une seule idée, un seul lieu. Pas de 3D ni d'espace sauf s'il le redemande. Modèles : `videos/21-la-porte` et `videos/20-bientot`. Scripts : `SCRIPTS.md`.
Plus de qualité dans le même style : visages (`E.perso(…,{bouche:-1…1, sourcils:-1 inquiet…1 décidé, parle:0…1})`), sous-titres mot à mot (`moteur/mots.py` puis `E.soustitres(t,y)`), bulles à droite (`al:'d'`) pour ne jamais cacher une enseigne, un détail qui évolue (lumière sous la porte, traces de mains).

Décision au bilan, sur 3 chiffres par vidéo : % de gens qui regardent en entier, partages pour 1 000 vues, vues (médiane de la famille). La meilleure famille prend 4 vidéos sur 5.

Tout est calculé par le code : 0 €, aucune image, musique originale.

## Ce que disent les données (relevé vidIQ du 23/12/2026)
| Compte | Ce qui a marché | Ce qui a raté |
|---|---|---|
| @roadmillionaire_ (FR, 19,5 k) **= modèle principal** | 2,4 M et 1,2 M : 15-17 s, muet, émotion, « identifie-le en commentaire », « Partie 2 » | ses vidéos de 62 s : 1,5 k à 5 k |
| @drleonkessel (106 k) | 5,6 M, 3,8 M, 1,6 M (FR) : une métaphore, 2 phrases courtes, 22-26 s | |
| @neuronvisuals (166 k) | 16,4 M (procrastination, 14 s), 3,7 M (12 s) | 6 vidéos/jour + même son + même hashtag depuis le 22/12 : ~200 vues |
| @velarren (1,1 k) | 1,4 M et 715 k : réveil, le 6 ou le 9 | sujets sans enjeu (thé, poubelle, cinéma) : 1 k à 11 k |
| @footballvintage49 (FR, 20 k) | 721 k : talentueux contre travailleur, « t'es lequel ? » | |

Ce sont des corrélations, pas des preuves : on teste, on mesure.

## Règles d'une vidéo
1. **20 s environ jusqu'aux 10 000 abonnés** (décision d'Ilan, 27/12), avec voix off, compréhensible sans le son. Action dès l'image 0, titre lisible tout de suite.
2. **Une seule métaphore physique** (feu, sac, batterie, escalier), sur un sujet qui touche tout le monde : effort, amitié, famille, amour, regard des autres, temps.
3. Un compteur qui avance (date, heure, %, distance) : il donne envie d'attendre la fin.
4. Retournement ou réconfort vers 70 %, puis phrase de fin ≤ 8 mots et **une** question facile (« Bleu ou orange ? », « Écris son prénom »).
5. Zones sûres : rien d'utile au-dessus de y=140 ni sous y=1440 ; texte entre x=50 et x=1030, plutôt < 930 sous y=850.
6. **2 vidéos par jour, pas plus (demande d'Ilan, 24/12)** : 12 h 30 et 18 h 30, deux sujets différents, une musique différente (tonalité `racine`, `bpm`). 3 à 4 hashtags liés au sujet, jamais le même bloc partout.
7. On reprend la **mécanique**, jamais l'idée, le dessin, le texte ou le nom d'un autre. Pas de statistique inventée, pas de sujet santé/suicide.
8. Une vidéo qui dépasse 5× la médiane du compte → sa « Partie 2 » dans les 48 h.

9. **Accroche (demandes d'Ilan, 24/12)** : quelque chose casse, tombe ou claque **dès l'image 0**, avec le son au même instant ; titre de 6 mots maximum qui fait se demander « pourquoi ? » ; plan serré puis recul ; ne pas dévoiler la fin ; le titre suivant relance (compte à rebours). Modèles : 15 (« Sa mère n'appelle plus. », un lien casse) et 16 (« Il s'était fait une promesse. », les croix tombent). Les accroches de `SCRIPTS.md` sont à réécrire selon cette règle avant de fabriquer. **Méthode complète et contrôle : `ACCROCHES.md` (30/12).**
10. **Un détail qui raconte** (lampe qui baisse avec la batterie, objet qui change), pas une foule de détails.

## Fabriquer
`tiktok/videos/NN-nom/scene.js` (partir de la plus proche), puis depuis `tiktok/moteur/`, avec `NODE_PATH=$(npm root -g)` :
- `node rendre.cjs ../videos/NN-nom --planche` → 15 images à regarder (4 s) ;
- `node rendre.cjs ../videos/NN-nom` → `final.mp4` 1080×1920 60 i/s, −14 LUFS + `couverture.png` (~1 min).
Prêts dans le moteur : `E.bulle` (dialogue), `E.ap` (apparition), `E.bloc` (titre entre deux temps). Rendre les 2 vidéos en parallèle (~80 s).
Musique : `ambiance.style:'piano'` pour l'émotion, sinon électro. `final.mp4` n'est pas versionné : le relancer s'il manque.
Contrôle : personnage coupé ? texte superposé ? yeux du bon côté ? 1re image forte ? fin lisible ≥ 2 s ?
Ne jamais utiliser `ctx.filter='blur'` par objet (rendu 7× plus lent) : utiliser `E.doux`.

## Voix off (Ilan, 24/12 : « ajouter une voix très réaliste »)
**Voix officielle choisie par Ilan le 24/12 : la narratrice « Femme intime »** (inventée, n'imite personne ; référence `narrateurs/voix-femme-ref.wav`). La même dans toutes les vidéos. Les clones de la voix d'Ilan ont été jugés « bof » : ne plus les utiliser, sauf s'il le demande. **Chatterbox Multilingual v3** en local (MIT, 0 €) : test du 24/12, aucune prise avec bruit parasite, alors que la v2 en avait souvent. Ne plus utiliser la v2. Jamais la voix d'une autre personne sans son accord.
0. Écrire la narration avec les 7 règles « Pour que ça frappe » de `SCRIPTS.md`.
1. `narration.json` dans le dossier de la vidéo : `[{"t":début,"max":fin au plus tard,"texte":"…"}]`, 25 à 35 mots, nombres en lettres, phrases orales.
2. Générer **tout le texte d'une traite** : `/home/user/tts-env/bin/python moteur/voix-prises.py videos/NN-nom` (3 prises, en arrière-plan).
3. `moteur/voix.py noter` : texte ≥ 0,98 et « propre » (jamais une prise marquée PARASITE), puis la meilleure ressemblance et la vie la plus proche de la vraie voix.
4. `moteur/voix.py caler <dossier> prise1 prise2 …` → `voix.wav` : garde la meilleure prise pour chaque phrase (réécoutée seule) ; une phrase ratée partout se refait avec `voix-prises.py <dossier> 5 6 phrases=3-3` ; accélération ≤ ×1,05, sinon déplacer la phrase ou raccourcir.
5. `rendre.cjs` mélange tout seul la voix (musique baissée dessous). `rendre.cjs … --son` refait seulement le son en quelques secondes.
6. Vérifier la transcription du `final.mp4`. À la publication, rappeler à Ilan l'étiquette « contenu généré par IA ».
7. Deux moteurs pour la même voix : `voix-prises.py` (Chatterbox v3) et `voix-vox.py <dossier> fidele 1 2` (VoxCPM2, à lancer seul). Mélanger les prises dans `caler` seulement si la ressemblance est ≥ 0,90 partout.
Réinstaller si le conteneur est neuf : `uv venv --python 3.11 /home/user/tts-env` puis `uv pip install --python /home/user/tts-env/bin/python "git+https://github.com/resemble-ai/chatterbox@ab55923c27757c90cfcc407baa57dc25a7d25217" faster-whisper soundfile "setuptools<81"` ; VoxCPM2 : voir l'en-tête du script.
Écartés : Voxtral, XTTS, OmniVoice, Higgs Audio, Fish S2 (licence non commerciale), vidIQ (payant).

Si Ilan envoie sa vraie voix enregistrée : l'utiliser à la place du clone (`caler` marche pareil).

## Livrer chaque jour (Ilan, 24/12)
Les 2 vidéos + pour chacune **3 descriptions prêtes à copier : TikTok, Instagram, YouTube Shorts (titre + description)**, règles et exemples dans `DESCRIPTIONS.md`.

## Publier (0 €, **sans vidIQ** : refusé par Ilan le 23/12/2026, c'est payant)
Ne plus utiliser aucun outil vidIQ, même pour la veille ou les statistiques.
1. Par défaut : envoyer `final.mp4` + légende à Ilan, qui publie ou programme depuis l'appli TikTok.
2. Si TikTok est connecté à Buffer (offre gratuite, 3 comptes maximum) : préparer le post dans Buffer, puis ne le programmer qu'après **l'OK d'Ilan sur la vidéo du jour**.
Visibilité, commentaires et accord musique : choix d'Ilan, à noter ici → `(à confirmer)`.
Heures de départ à tester : 12 h 30 et 18 h 30.
Résultats : captures d'écran des statistiques TikTok envoyées par Ilan (ou chiffres Buffer si connecté). Veille concurrents : recherche web gratuite, 1 fois par semaine.

## Argent
Programme de récompenses TikTok : vidéos **> 1 min**, 10 000 abonnés, 100 000 vues sur 30 jours (selon des guides tiers, à vérifier dans TikTok Studio). Donc : d'abord grandir avec du 15 s, tester la minute seulement ensuite.

## Version 3D (demandée par Ilan le 26/12 : « plus de détails, meilleure accroche et de la 3D »)
Modèle : `videos/18-demain/scene.js`. Moteur : `moteur/3d/engine3d.js` + three.js (MIT, gratuit). Une scène qui utilise `E3` le charge toute seule.
- Mêmes bonshommes et mêmes poses (`E.P`), en volume : `E3.perso(couleur).pose(pose,x,y,z,angle,{humeur,regard,ecarquille})`. Humeur -1 = apeuré, 1 = décidé.
- Décor prêt : `E3.jardin()` (maison, chemin, clôture, arbres, lampadaire, nuages). Ambiances `AMB` : matin, soir, nuit, lever du jour.
- 3 choses qui font la qualité : la caméra bouge et change d'angle, la lumière change avec l'histoire, l'accroche fonce vers la caméra.
- `fps:30` (environ 6 min de rendu). Ne pas générer de voix en même temps. Avant le rendu : regarder 32 images serrées autour des changements de caméra (objets coupés, bonshommes dans le décor).
- Contrôler les images ENTIÈRES (1080×1920), jamais recadrées : le 26/12, un sol coupé en bas de la 18 était passé inaperçu. Objet gênant trop près de l'objectif : `E3.coupe(distance)`, pas `cam.near`.
- Deuxième décor prêt : l'arrêt de bus de `videos/19-ca-va/scene.js` (passants, pluie, horloge, masque).
- **Niveau de détail (Ilan, 26/12)** : le moteur donne tout seul visages (bouche, iris, paupières), cheveux, sweat à capuche, baskets, ciel nuageux et ombres de contact. Réglages : `pose(…,{sourire:-1…1, bouche:0…1, poing:1})` (poing = tient un objet) ; ambiance `nuages:0…1` et `clairN` (blancheur) ; `E3.temps(t)` fait avancer le ciel. Rendu d'environ 10 min par vidéo.
- **Univers « espace » (Ilan, 26/12)** : `moteur/3d/espace.js` → `ESPACE.perso()` (combinaison, casque), `ESPACE.base()` (sol lunaire, dômes, fusée, serre, antenne), `ESPACE.rover()`, `ESPACE.ciel()` (nébuleuses, Terre, planète à anneaux). Modèle : `videos/19-ca-va-espace/scene.js`. Même histoire et même voix qu'une version terrestre, seul le décor change.

### Voix : réglages retenus le 26/12 (vidéos 20 et 21)
- Prises `fidele` avec `PAS=20` : ressemblance 0,95 à 0,96. Les prises « (ton …) » changent le timbre (0,77 à 0,89) : ne pas les utiliser.
- Dernier mot souvent coupé en fin de prise : contrôler sa durée (moins de 0,3 s = suspect). Refaire les dernières phrases seules (`phrases=6-7`) et donner cette prise en premier à `voix.py caler`.
- Après `caler`, lancer `mots.py` (sous-titres mot à mot). Dans `narration.json`, `"saute":2` cache les mots déjà écrits en titre (« Jour un »).
- **MOSS-TTS Local v1.5** (`voix-moss.py`, à lancer seul) fonctionne avec transformers 5.0.0 + kernels 0.10.5 installés à part (`pip --target`, puis `PYTHONPATH`). Test du 26/12 sur la vidéo 21 : texte exact, ressemblance 0,97, propre, intonation plus vivante (6,4 contre 5,0 demi-tons) mais plus lente (27 s contre 20 s) et 9 min de calcul par prise. Comparaison envoyée à Ilan : attendre son choix avant de changer de moteur.
