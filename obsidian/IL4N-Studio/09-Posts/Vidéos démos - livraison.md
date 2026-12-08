# Vidéos « exemples de sites » : décembre 2026 (à valider par Ilan, rien n'est publié)

| Vidéo | Fichier | Durée | Accroche |
|---|---|---|---|
| Restaurant | `bistrot/livraison/final.mp4` + `poster.png` | 14 s | « Votre carte, sur le téléphone de vos clients. » |
| Coiffeur | `coiffeur/livraison/final.mp4` + `poster.png` | 14 s | « Un salon sans site ? Les rendez-vous vont ailleurs. » |
| Artisan | `macon/livraison/final.mp4` + `poster.png` | 14 s | « Un artisan sans site perd des devis. » |
| Bonus | `bonus/livraison/final.mp4` + `poster.png` | 15 s | « 3 métiers. 3 sites. Et le vôtre ? » |

**Contrôles** (ffprobe / EBU R128) : 1080×1920, 60 i/s, yuv420p, H.264 + AAC 48 kHz ; -14,3 LUFS ; pic réel entre -1,9 et -1,2 dBTP.
« Exemple · commerce imaginaire » visible dès la première image, puis en bas de l'écran pendant toute la démonstration et sur la carte de fin.
Sans voix off (texte à l'écran seulement, comme recommandé) : pas de transcription Whisper à vérifier.
Écrans de téléphone = **vraies interactions enregistrées** avec Playwright sur `demos/<site>/index.html` (touchers, choix, envoi du formulaire), pas de faux écrans.
Musique house 124 bpm et effets synthétisés dans `outils/musique.py` (aucun son externe, aucun droit à payer).

## Légendes (Facebook / Instagram / TikTok)
**Restaurant**
🍽️ Votre carte, sur le téléphone de vos clients. Ici : la carte en onglets, le plat du jour et une réservation en trois gestes.
Exemple pour un restaurant imaginaire. Votre site dès 261 € jusqu'au 31 décembre, vous validez avant de payer. Écrivez-moi en privé ↗
#Sarrians #Vaucluse #Carpentras #restaurant #siteweb

**Coiffeur**
✂️ Prestation, jour, créneau : c'est réservé. Un site qui donne envie de prendre rendez-vous, même le soir après la fermeture.
Exemple pour un salon imaginaire. Votre site dès 261 € jusqu'au 31/12, vous validez avant de payer. Écrivez-moi en privé ↗
#Vaucluse #Sarrians #coiffeur #salondecoiffure #siteweb

**Artisan**
🧱 Vos chantiers en vitrine et une demande de devis guidée, en trois questions, depuis le téléphone.
Exemple pour une entreprise imaginaire. Votre site dès 261 € jusqu'au 31/12, vous validez avant de payer. Écrivez-moi en privé ↗
#artisan #bâtiment #Vaucluse #Sarrians #siteweb

**Bonus « 3 métiers, 3 sites »**
Restaurant, coiffeur, artisan : chaque métier a son site, avec sa propre identité. Et le vôtre ?
Exemples pour des commerces imaginaires, réalisés par il4n Studio à Sarrians. Votre site dès 261 € jusqu'au 31 décembre. Écrivez-moi en privé ↗
#Sarrians #Vaucluse #commerçants #artisans #siteweb

## Calendrier proposé (posts + vidéos)
| Jour | Contenu | Canaux |
|---|---|---|
| Ven. 04/12 | Vidéo bonus « 3 métiers, 3 sites » | Reels Instagram + Facebook, TikTok |
| Dim. 06/12 | Post restaurant (`demos/post-bistrot.png`) | Instagram + Facebook |
| Mar. 08/12 | Vidéo restaurant | Reels + TikTok |
| Jeu. 10/12 | Post coiffeur | Instagram + Facebook |
| Sam. 12/12 | Vidéo coiffeur | Reels + TikTok |
| Mar. 15/12 | Post artisan | Instagram + Facebook + groupes d'artisans (si les admins l'acceptent) |
| Jeu. 17/12 | Vidéo artisan | Reels + TikTok |
| Mar. 22/12 | Story : vidéo bonus + « offre valable jusqu'au 31/12 » | Story Instagram + Facebook |

## 3 améliorations possibles par vidéo
- **Restaurant** : montrer aussi l'ordinateur 1 seconde (la carte en grand) ; tester l'accroche « Votre plat du jour, vu avant midi » ; une version 1:1 pour le fil Facebook.
- **Coiffeur** : ajouter le glissement « avant / après » (très visuel) à la place des tarifs ; accroche alternative plus douce pour les salons qui ont déjà Planity ; version claire pour un salon non « luxe ».
- **Artisan** : montrer le filtre « Terrasses » plus longtemps (1 s de plus) ; accroche alternative « Vos chantiers méritent une vitrine » ; version avec la voix d'Ilan (≤ 32 mots) pour les groupes Facebook où la vidéo démarre avec le son.
- **Bonus** : faire défiler les trois sites sur ordinateur en fond ; finir sur « Votre métier ? Je fais la maquette » ; tester 10 s au lieu de 15 s.

## Refaire une vidéo
Dans `reels/2026-12-demos` (Playwright déjà présent) :
1. `NODE_PATH=$(npm root -g) node outils/enregistre.mjs <site>` (depuis la racine du dépôt) : enregistre les interactions ;
2. `NODE_PATH=$(npm root -g) node outils/render.mjs <site|bonus> --planche` : planche contact (1 image / 0,5 s) à valider ;
3. `NODE_PATH=$(npm root -g) node outils/render.mjs <site|bonus>` puis `bash outils/assemble.sh <site> 14 3.0` (bonus : `15 2.6`).
Les images de rendu et captures brutes ne sont pas versionnées (`.gitignore`) : elles se régénèrent.
