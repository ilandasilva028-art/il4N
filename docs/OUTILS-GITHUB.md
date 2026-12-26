# Projets GitHub pour les vidéos (recherche et essais du 26/12/2026)

Machine : 4 cœurs, pas de carte graphique. « Essayé » = lancé ici, sur le texte ou le décor du flyer.

| Projet | Sert à | Licence | Résultat |
|---|---|---|---|
| OpenBMB/VoxCPM (VoxCPM2) | voix | Apache-2.0 (code et modèle) | **Essayé, retenu.** 48 kHz, dit « flyer » et « vingt-et-un » sans astuce, voix décrite par une phrase. 2 à 5 min par prise. |
| Blender (paquet `bpy` 5.3) | rendu 3D | GPL-3.0 (les images nous appartiennent) | **Essayé, retenu** pour les plans forts et les couvertures. 145 s par image 1080×1920 (40 échantillons). |
| N8python/n8ao + three EffectComposer | ombres douces dans nos films | CC0 | Essayé : plus de 50 s par image en pleine taille, trop lent sans carte graphique. À retenter en demi-taille. |
| kyutai-labs/pocket-tts | voix rapide | CC-BY 4.0 (modèle) | Pas essayé. Même famille que la voix actuelle. |
| OpenMOSS/MOSS-TTS-Nano | voix rapide 48 kHz | Apache-2.0 | Pas essayé. |
| Ameobea/three-good-godrays | rayons de lumière | libre, usage commercial permis | Pas essayé : même limite que n8ao. |
| heygen-com/hyperframes | montage HTML → vidéo | Apache-2.0 | Pas utile : notre moteur fait déjà ça. |
| fishaudio/fish-speech, index-tts | voix | licence particulière | Écartés : usage commercial à vérifier. |

## Mesures de voix (même texte)
| Voix | Mélodie (écart-type) | Aigus jusqu'à |
|---|---|---|
| Actuelle (Kyutai) | 3,5 demi-tons | 12 kHz |
| 1. Même timbre, jouée par VoxCPM2 | 4,7 | 17 kHz |
| 2. Homme énergique | 3,2 | 20 kHz |
| 3. Homme bande-annonce | 4,8 | 16 kHz |
| 4. Femme complice (premier « flyer » un peu mou) | 3,3 | 19 kHz |

## Lancer
- Voix : `PYTHONPATH=/home/user/vox-libs /home/user/kyutai-env/bin/python docs/voix_voxcpm.py LISTE sortie graine`. Calcul en float32 obligatoire ici.
- Image : `/home/user/blender-env/bin/python docs/blender_prix.py SORTIE.png 1080 1920 40` (police : Archivo figée en .ttf, voir le début du fichier). Séquence : ajouter le nombre d'images.

## Séquence
72 images en 720×1280 (14 échantillons) : 29 min pour 3 s de vidéo, agrandies ensuite en 1080×1920. À réserver aux plans forts.

## Première vidéo complète (flyer, posts/2026-12-espace/7-flyer-blender)
- Accroche et prix faits dans Blender (`docs/blender_flyer.py`, textures par `docs/blender_textures.cjs`) : 108 images en 864×1536, 10 échantillons, environ 30 s chacune. Le reste est notre moteur habituel.
- Voix : VoxCPM2, timbre actuel en référence, « ton dynamique et souriant ». Couper la respiration du début (0,5 s ici).
- Contrôle 14/14.
