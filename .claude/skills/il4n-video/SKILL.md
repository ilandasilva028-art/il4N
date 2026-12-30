---
name: il4n-video
description: Fabriquer des vidéos verticales de qualité avec une belle voix off française, gratuitement. Pour vidéo, reel, TikTok, voix off, montage, son.
---
# Vidéo et voix
Charger aussi `il4n-maison` et `il4n-accroches`. Code et outils sur la branche marketing (`claude/il4n-studio-marketing-campaign-6z7uld`) : `docs/PLAN-VIDEO-QUOTIDIEN.md`, `docs/AMELIORATION-CONTINUE.md`, `docs/VOIX-PRONONCIATION.md`.

## Image
1080×1920, 60 i/s, 10 à 15 s, −14 LUFS. Rendu par code (canvas + Playwright + ffmpeg, skill motion-reel) ; Blender pour un décor 3D rendu une fois.
- Une vraie matière au centre (photo d'Ilan, travail livré avec accord, capture réelle) ou un décor 3D, jamais que des cartes et du texte.
- La couleur et la mise en page viennent du métier ; jamais deux jours de suite pareil.
- Un changement visible toutes les 1,5 s au plus ; une idée par écran ; un fil (un objet qui devient le suivant).
- Zones sûres : rien d'utile dans les 8 % du haut, les 25 % du bas, les 16 % de droite.
- Sous-titres 2 à 4 mots, le mot dit s'allume.

## Voix off (0 €)
1. Meilleure : la vraie voix d'Ilan si un mémo existe (nettoyage, découpe, calage).
2. Sinon moteur local Chatterbox **v3** (MIT) ou VoxCPM2 (Apache-2.0). Jamais la voix d'une personne sans accord.
3. Texte parlé : phrases de 3 à 8 mots, nombres en lettres, silence avant le retournement. Écrire « flailleur » pour flyer.
4. Prise entière d'abord (intonation), puis réparer les phrases ratées ; 4 prises, garder la juste et la plus vivante ; débit ≥ 2,5 mots/s ; accélération 1,15 au plus, jamais ralentie.
5. Aucun bruitage de transition posé sur un mot clé.
6. Voix générée = le signaler à la publication (étiquette IA).
Choix de voix par Ilan : TikTok « Le premier » = narratrice « Femme intime » (clones jugés « bof »). il4n Studio : clone provisoire, **à trancher par Ilan**.

## Contrôle avant envoi
2 tours de planches **regardées** · transcription = texte exact · `docs/qa_video.py` 14/14 · prix relus sur le site. Raté = non publiée, et le dire.
Écartés : vidIQ, ElevenLabs payant, tout outil à crédits.
