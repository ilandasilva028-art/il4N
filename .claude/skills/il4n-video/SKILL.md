---
name: il4n-video
description: Fabriquer des vidéos verticales de qualité avec une belle voix off française. Pour vidéo, reel, TikTok, voix off, montage, son.
---
# Vidéo et voix
**Charger d'abord `il4n-unique`** (carnet de matière, liste noire). Charger aussi `il4n-maison`, `il4n-accroches` et `il4n-parler`. Tout l'utile est ici et dans `outils/`. Le long journal des essais (branche `claude/il4n-studio-marketing-campaign-6z7uld`, `docs/AMELIORATION-CONTINUE.md`) n'est à ouvrir que pour une panne.

## Image
**Pour un client, l'offre décide** : 90 € = motion design à plat, sans voix ni 3D ; 140 € = 3D avec voix. Ce qui suit vaut pour nos propres vidéos et pour l'offre à 140 €.
1080×1920, 60 i/s, 10 à 15 s, −14 LUFS. **Motion design Blender par défaut (Ilan, 30/12/2026)** : un vrai objet du métier qui se transforme, matières et lumière réelles. Modèle prêt : `outils/video-blender/` (lire son README). Le rendu prend environ 2 h 30 : le lancer la veille, en arrière-plan. Si le temps manque : canvas (skill motion-reel), et le dire.
- Une vraie matière au centre (photo d'Ilan, travail livré avec accord, capture réelle) ou un décor 3D, jamais que des cartes et du texte.
- La couleur et la mise en page viennent du métier ; jamais deux jours de suite pareil.
- Un changement visible toutes les 1,5 s au plus ; une idée par écran ; un fil (un objet qui devient le suivant).
- Zones sûres : rien d'utile dans les 8 % du haut, les 25 % du bas, les 16 % de droite.
- **À essayer sur la prochaine vidéo (pas encore prouvé chez nous)** : flou de mouvement réel sur les objets rapides (4 sous-images par image, jamais sur le texte) ; matières et lumières photographiées Poly Haven ou ambientCG (CC0, téléchargées à la main) ; une grande lumière douce sur le côté, un appoint faible, un contre-jour étroit ; objectif de 50 à 85 mm ; usure seulement là où la main passe. Avant/après à montrer.
- **Sous-titres (Ilan, 01/01)** : gros, sans boîte noire, contour nuit, le mot dit en or. 2 à 4 mots coupés par le sens (« pour vous appeler », jamais « pour vous » puis « appeler »). Prix en chiffres, plus grand. Quand le bouton final arrive, le sous-titre s'en va. Modèle : `outils/video-blender/livre-anime/monte.py`.

## Voix off
1. Meilleure : la vraie voix d'Ilan si un mémo existe (nettoyage, découpe, calage).
2. Sinon **ElevenLabs** (ci-dessous). En secours **VoxCPM2** (Apache-2.0, usage commercial permis, français), gratuit, déjà installé, mais lent : environ 20 minutes par prise le 01/01. Jamais la voix d'une personne sans accord.
   **Si l'environnement a disparu** : `uv venv --python 3.11 /home/user/vox-env`, puis `uv pip install --python /home/user/vox-env/bin/python --torch-backend cpu voxcpm==2.0.3 torch==2.8.0 torchaudio==2.8.0 "torchcodec<0.8" soundfile` (torch plus récent = plantage, vu le 30/12). Voix : `outils/voix/voix_voxcpm.py`. Contrôle des mots et du débit : `outils/voix/controle.py` (avec `/home/user/tts-env/bin/python`).
   **ElevenLabs : Ilan a pris l'abonnement le 01/01/2027.** Par le connecteur ElevenLabs de Claude (vérifié le 01/01), modèle `eleven_v4`, intention entre crochets ([confident], [excited], [warmly]), minutage de chaque mot fourni avec la prise. VoxCPM2 reste en secours. **La voix de la maison est Hugo** (« Punchy French Creator », `3Tp5mYhT9wrfnry9pzvV`), choisie par Ilan le 01/01 : toujours elle, sauf sa vraie voix. 4 prises au plus par script : environ 300 crédits la prise de 14 s, sur 40 000 par mois. **Faire valider le texte par le Juge avant la voix**, sinon on paie deux fois. Cloner seulement sa voix à lui, avec son accord. Jamais de clé dans un fichier ni dans une conversation : carte sécurisée.
   Écartés le 01/01 : VoiceStudio (modèle livré non commercial, rien pour un Mac Intel), MOSS-TTS-Nano (licence contradictoire). À surveiller : Qwen3-TTS.
3. Texte parlé : phrases de 3 à 8 mots, nombres en lettres, silence avant le retournement. Écrire « flailleur » pour flyer et « vingt-té-un » pour vingt et un, dans le texte de la voix seulement. Contrôle du script : `python3 outils/messages/script_lint.py <fichier>`, une phrase par ligne.
4. Prise entière d'abord (intonation), puis réparer les phrases ratées ; 4 prises, garder la juste et la plus vivante ; débit ≥ 2,5 mots/s ; accélération 1,15 au plus, jamais ralentie.
5. Aucun bruitage de transition posé sur un mot clé.
6. Voix générée = le signaler à la publication (étiquette IA).
Choix de voix par Ilan : TikTok « Le premier » = narratrice « Femme intime » (clones jugés « bof »). il4n Studio : voix de synthèse CML-TTS 928_486 (CC-BY, à créditer), utilisée depuis le 26/12, provisoire, **à trancher par Ilan**.

## Le cadre
**Un seul texte à l'écran, en haut** (sous les 8 % du bord ; pas de petit titre au-dessus : Ilan l'a fait enlever le 01/01. « Commerce imaginaire » et « voix générée par IA » s'écrivent alors toujours dans la légende), sujet compris sans le son. **Une voix validée par Ilan est verrouillée** : on n'en change plus sans lui.
Calculer où tombe l'objet principal sur la première image, la dernière et la plus serrée : dans la zone libre, et assez grand. Le vérifier à l'œil sur une image réduite à la taille d'un téléphone.

## Contrôle avant envoi
2 tours de planches **regardées** · transcription = texte exact · `outils/video-blender/qa_video.py` 14/14 · prix relus sur le site. Raté = non publiée, et le dire.
Écartés : vidIQ et les autres outils à crédits. ElevenLabs : voir « Voix off ».

## Unique comme les sites
- Avant le script : le carnet de matière, puis « la vidéo où… » (une transformation d'objet vue nulle part ailleurs dans nos vidéos ; lire la liste des vidéos passées).
- Storyboard de 5 cases avant le code : image 0, **relance (5 à 7 s, une deuxième surprise à l'image)**, preuve, chute, action. Méthode : `il4n-accroches`.
- Trois vidéos par semaine au plus. Pas d'idée neuve : un carrousel ou un conseil à la place.
- Caméra qui a une raison (suit l'objet), mouvements à ressort avec léger dépassement, rythme irrégulier calé sur la voix, une coupe sèche, un silence.
- Son du métier synthétisé (four, ciseaux, papier) plutôt qu'une nappe.
- Voix : la vraie voix d'Ilan vaut mieux que tout clone. Sinon texte écrit comme on parle (« ça », « on »), sans fausse hésitation, une respiration avant la bascule, une phrase dite plus bas. Refuser une prise monocorde (mesurer chaque phrase).
- Pas d'images ni de personnages générés par IA, pas de fausse personne filmée.
- **Ce qui sent la machine** : objet parfait qui flotte et tourne sur lui-même, caméra qui avance sans fin, tout net, tout neuf, chaque mouvement de même durée, musique qui monte pile sur le logo.
- **À la place** : l'objet a un poids (il tombe, il s'arrête, il bouge encore un peu), il a servi (farine, trace de doigt, coin corné), il est posé quelque part. Un plan tient 2 secondes sans rien d'ajouté.
- **Couper le son, puis couper l'image** : chacun doit tenir seul. Le son du métier commence avant l'image.

## Score : 8,3 sur 10
Jugé par le Gardien le 31/12/2026 sur : la vidéo du 31/12, contrôles 14/14. Passages : 6,5 puis 8,3.
Texte changé le 31/12/2026 après cette note : à renoter sur un vrai travail.
