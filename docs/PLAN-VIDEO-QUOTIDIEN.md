# Plan vidéo quotidien — il4n Studio (11/12/2026 → 31/01/2027)
**Fusion de la stratégie v2 (`reports/strategie-posts-v2.md`) et de la campagne « Lancez 2027 » (`reports/campagne-janvier-2027.md`).**
Lu chaque matin par la tâche planifiée « Vidéo du jour il4n Studio ». Mis à jour le 10/12/2026.

---

## 1. Les règles (tirées des vrais chiffres Buffer, 170 posts, 28/10 → 10/12)
1. **Une seule vidéo par jour**, tous les jours. Jamais plusieurs posts le même jour sur un même réseau (le jour à 11 posts a fait 0 à 10 personnes par post).
2. **Vidéo uniquement** (une vidéo Facebook touche 91 personnes en moyenne, une image seule 1).
3. **10 à 15 s** (127 personnes en moyenne sur cette durée, contre 7 sous 10 s). 18 s maximum si la voix l'exige.
4. **Accroche dans la 1re seconde**, ≤ 7 mots, mouvement à l'image 0 (on décroche après 2 à 5 s sur Instagram).
5. **Le résultat d'abord** (avant/après inversé), l'explication ensuite.
6. **4 piliers** sur la semaine : 3 avant/après · 1-2 preuves (vrai client, avis) · 1-2 conseils/humour · 1 offre claire.
7. **Ton calme** : jamais « le moins cher », « le prix le plus bas », « arrêtez de payer 500 € ». On dit le prix, simplement.
8. **Un seul nom : il4n Studio** (jamais IL4NFC, jamais IL4N STUDIO dans les textes). Relire l'orthographe.
9. **Une question en fin de légende** (2 commentaires en 6 semaines : il faut faire répondre).
10. **Heures** : Facebook 18h30 (créneau 17h-20h, le meilleur), Instagram 19h (on teste contre 8h). Week-end : 11h.

## 2. Ce qui peut être dit (à revérifier chaque jour sur https://il4nstudio.netlify.app)
- Flyer Start 21 € · Pro 35 € · Prestige 49 € (24 h possible) · carte de visite 25 € · menu 39 € · affiche 39 € · visuel réseaux 15 € (5 pour 59 €) · plaquette 45 € · Pack Lancement 360° 97 € · Pack Artisan 129 € · site 290 € + gestion 100 €/an.
- **Jusqu'au 31/12 inclus** : −20 % sur les 3 formules flyer (affiché sur le site).
- **Offre −10 % sites (261 € / 90 €)** : seulement si elle est affichée sur le site le jour même. Sinon 290 € / 100 €/an.
- **À partir du 01/01/2027** : prix normaux, **aucune offre** tant qu'Ilan n'en a pas décidé une et qu'elle n'est pas sur le site.
- Vrais clients (accord donné) : cartes de visite de l'association (harcèlement scolaire, Puy-de-Dôme), flyer d'un événement (sans montrer la marque LR ni les coordonnées de la conseillère), avis Google de LuZoHeadSpa et de Caroline D.
- Tout le reste = « Exemple · commerce imaginaire » visible à l'écran. Le site d'il4n = « Exemple : mon propre site ».
- Jamais : faux avis, faux client, chiffre de résultat, remise inventée, fausse urgence, faux écran de logiciel, musique protégée dans le fichier.

## 3. Production (identique pour chaque jour)
- Pipeline motion-reel du dépôt. **Modèles à copier** : `video-premiere-annee/` (univers or/nuit, comète, cartes flottantes, sous-titres) et `video-site-noel/` (prix barré + compteur, tampon, téléphone, guirlande). `pub-menu-fetes/` pour l'avant/après menu.
- 9:16, 1080×1920, 60 i/s, 10-18 s, −14 LUFS, voix devant (`mix.mjs --music-db -4 --sfx-db -2 --vo-db 4`).
- Voix, **dans cet ordre de priorité** :
  1. **La vraie voix d'Ilan** : si `posts/quotidien/<date>/voix_ilan.*` existe (mémo vocal du téléphone), l'utiliser : nettoyage (`highpass=90, afftdn, compression 4:1, loudnorm`), découpe par phrase avec Whisper, calage `vo_sync_dyn.py`.
  2. **Bibliothèque** `voix/bibliotheque/` pour les phrases qui reviennent (« Écrivez-moi en privé ! »…) : ne jamais les régénérer.
  3. **Clone dynamique** pour le reste : `/home/user/tts-env/bin/python docs/voix_auto.py phrases.txt <film>/voix/dyn` (une phrase par ligne, chiffres en lettres). Le script réécoute chaque prise et recommence jusqu'à ce qu'elle soit exacte, puis garde la plus vivante. Phrase en échec après 9 essais → la reformuler (plus longue, mots simples). Calage : `audio/vo_sync_dyn.py <prises>` (jamais ralenti, max 1,15). Détails : `docs/AMELIORATION-CONTINUE.md` §7.
- **Script de la veille** : chaque jour, écrire le texte du LENDEMAIN dans `posts/quotidien/<demain>/script.txt` (une phrase par ligne, ≤ 30 mots, à lire à voix haute en 12 s) pour qu'Ilan puisse l'enregistrer s'il le souhaite.
- **Script d'abord** : `python3 docs/script_lint.py posts/quotidien/<date>/script.txt` doit donner **≥ 85/100 et aucun ❌** avant de générer la voix (accroche ≤ 6-8 mots et qui coupe le défilement, pas de salutation, une idée par phrase, un chiffre, un appel à agir, mots pièges du clone).
- **Sous-titres** : copier `audio/subs_make.py` de `video-quotidien/2026-12-13/` : découpage 100 % automatique (plus de `SIZES` à la main), mot clé et prix en or, chaque mot a son horaire. Dans `film.js`, reprendre `subtitles()` et `SUB_Y` du 13/12 : **les mots s'allument au moment où ils sont dits** (mot actuel un peu plus grand), cadre qui grandit avec eux.
- **Zone de sécurité** (interface TikTok / Reels / Shorts) : rien d'important dans les 8 % du haut, les 25 % du bas (> 1440 px) ni les 16 % de droite. Les sous-titres sont à `SUB_Y = 1420` : cartes et textes doivent finir avant 1350 px.
- Contrôle : planches contact + téléphone, **au moins 2 tours**, aucun cadre vide au début d'un plan, rien d'important dans les 250 px du haut ni les 430 px du bas, transcription Whisper du mix = texte exact, ffprobe.
- Fin : « Écrivez-moi en privé ↗ » tenue ≥ 1,5 s après la voix. Une vidéo sur deux : ajouter « Commente [MOT] » (mot-clé lié au sujet) dans la légende.
- **Plans réels** : si `assets/plans-reels/` contient des plans d'Ilan (mains, écran, ville), en mettre au moins 1 par vidéo, de préférence dans les 2 premières secondes.
- **Dynamique (règles fixes depuis le 12/12)** :
  - accroche **visuelle ET vocale dans la première demi-seconde** (pas d'intro, pas de logo au début) ;
  - **un changement visible toutes les 1,5 s maximum** (nouveau plan, zoom, carte qui entre, mot qui frappe) ;
  - **aucun blanc de plus de 0,9 s** dans la voix : la phrase suivante peut démarrer un peu avant son plan (J-cut) ;
  - débit ≥ 2,5 mots/s, phrases de 3 à 7 mots, une idée par phrase ;
  - un son (whoosh, pop, tick) sur chaque entrée importante, pas plus de 1 par demi-seconde.
- **Humain / réel** : au moins un élément vrai par vidéo dès qu'il existe (plan filmé par Ilan, capture d'écran réelle du site, vrai avis client autorisé, photo d'un vrai travail livré). Jamais de faux client ni de faux visage généré.
- **Contrôle final obligatoire** : `/home/user/tts-env/bin/python docs/qa_video.py final.mp4 "texte exact de la voix"` doit afficher **SCORE 14/14** (le contrôle vérifie aussi le rythme : rien d'immobile > 1,5 s, voix avant 0,6 s, aucun blanc > 0,9 s, débit ≥ 2,5 mots/s). Sinon corriger et relancer (3 essais max, puis livrer la meilleure version en le disant).
- Lire aussi `docs/AMELIORATION-CONTINUE.md` (veille, séries, voix, boucle d'apprentissage).

## 4. Légendes (un fichier `legendes.md` par jour)
- **Facebook** : 2-4 lignes, promesse + preuve + question + « 👉 Écrivez-moi en privé. » + 3-5 hashtags locaux (#Vaucluse #Sarrians #Carpentras #Avignon #commercelocal + 1 métier).
- **Instagram** : même texte, 5 hashtags, la question en dernière ligne.
- **TikTok** : 1 phrase (tutoiement accepté) + 3 hashtags. Son tendance ajouté par Ilan dans l'appli s'il le souhaite.
- **Threads** : 1-2 phrases, sans hashtag, pas de lien.
- **Groupes Facebook (le mercredi seulement)** : texte de 80-120 mots, une cible précise (restaurateurs, artisans du bâtiment, coiffeurs…), l'offre, une question. À poster par Ilan, dans les groupes qui l'autorisent.

## 5. Calendrier

| Date | Jour | Sujet | Pilier | Accroche (≤ 7 mots) | Promesse / offre | Base visuelle |
|---|---|---|---|---|---|---|
| 11/12 | ven | Les 5 étapes du commerçant en décembre | Conseil/humour | « Les 5 étapes du commerçant en décembre. » | Flyer dès 21 €, −20 % jusqu'au 31/12 | Typo animée + capture tableau flyers (`pub-menu-fetes/assets/shots/live_table.png`) |
| 12/12 | sam | Même menu, pas le même effet | Avant/après | « Votre menu donne faim ? » | Menu 39 €, vous validez avant de payer | `pub-menu-fetes/` (menus avant/après, « Exemple ») |
| 13/12 | dim | Logo flou → logo net | Avant/après | « Votre logo est flou ? » | Identité / Pack Artisan 129 € | Logo dessiné en code (exemple fictif) |
| 14/12 | lun | POV : votre client cherche vos horaires de fêtes | Offre | « POV : il cherche vos horaires. » | Site 290 € + gestion 100 €/an (ou 261 €/90 € si affiché) | `video-site-noel/assets/` |
| 15/12 | mar | LU ou JETÉ ? | Conseil | « Votre flyer : lu ou jeté ? » | 3 règles d'un flyer gardé, flyer dès 21 € | Visuels `posts/2026-11-lu-jete/` animés |
| 16/12 | mer | Ce que disent mes clients | Preuve | « Ce que mes clients disent de moi. » | Un graphiste qui écoute | `posts/2026-11-avis/`, `posts/2026-11-avis-x2/` |
| 17/12 | jeu | **Série « Ce que je ferais pour… » ép. 1 : la carte d'un restaurant** | Avant/après + série | « Ép. 1 : ce que je ferais pour un restaurant. » | Menu 39 € · « Commente CARTE » | Menu exemple (`pub-menu-fetes/`), « Exemple · commerce imaginaire » |
| 18/12 | ven | Flyers de fêtes −20 % | Offre | « Votre flyer de fêtes, pas encore fait ? » | −20 % jusqu'au 31/12, Prestige 24 h possible | Tableau flyers + bandeau offre |
| 19/12 | sam | Fil Instagram d'une boutique, avant/après | Avant/après | « Votre Instagram donne envie ? » | Visuels réseaux 15 € (5 pour 59 €) | Carrousel boutique (exemple) |
| 20/12 | dim | **Série « Une couleur change tout » ép. 1 : le bâtiment** | Conseil + série | « Une couleur change tout. » | Carte de visite 25 € | Carte bâtiment exemple, 3-4 palettes animées |
| 21/12 | lun | POV : menu de réveillon sur Word | Avant/après | « POV : ta carte de réveillon… » | Menu 39 € | Menus avant/après |
| 22/12 | mar | Vrai client : l'association | Preuve | « Mon premier vrai client. » | Cartes de visite 25 € | `video-avis/assets/cartes_asso.png` |
| 23/12 | mer | Fermé le 25 ? Dites-le | Conseil | « Vos clients savent que vous fermez ? » | Visuel horaires 15 € | Visuel horaires dessiné en code (exemple) |
| 24/12 | jeu | Dernier jour pour vos horaires de fin d'année | Conseil | « Vos horaires du 31 sont en ligne ? » | Site géré : un message, c'est à jour | Téléphone + site d'il4n |
| 25/12 | ven | Joyeux Noël | Marque | « Joyeux Noël de la part d'il4n. » | Aucune offre | Univers or/nuit, logo, flocons |
| 26/12 | sam | Vos vœux de janvier | Offre | « Vos vœux 2027 sont prêts ? » | Visuel réseaux 15 € | Carte de vœux dessinée (exemple) |
| 27/12 | dim | Affiche du réveillon, avant/après | Avant/après | « Votre soirée du 31 se voit ? » | Affiche 39 € | Affiche dessinée (exemple) |
| 28/12 | lun | **Ma première année** (R1, déjà prête) | Preuve | « 2026, c'était ma première année. » | Votre projet en 2027 | `posts/2026-12-semaine-videos/10-premiere-annee/final.mp4` (à reprogrammer, ne pas refaire) |
| 29/12 | mar | 3 choses à mettre à jour en janvier (R2) | Conseil | « 3 choses à changer en janvier. » | Horaires, tarifs, carte | Typo + check-list |
| 30/12 | mer | Derniers jours du −20 % flyers | Offre | « Plus que 2 jours. » | −20 % jusqu'au 31/12 inclus | Tableau flyers + compteur jours réel |
| 31/12 | jeu | Bilan de l'année en 3 images | Preuve | « 2026 en 3 images. » | Merci, et en 2027 ? | Vrais travaux (asso, avis, site) |
| 01/01 | ven | Bonne année 2027 | Marque | « Bonne année 2027 ! » | Aucune offre | Univers or/nuit, logo |
| 02/01 | sam | Sondage : vos horaires de janvier sont en ligne ? | Conseil | « Vos horaires de janvier : à jour ? » | Site géré | Typo quiz oui/non |
| 03/01 | dim | Comment se passe une commande (reprise) | Preuve | « 3 étapes, zéro surprise. » | Vous validez avant de payer | Vidéo du 20/12 recoupée |
| 04/01 | lun | POV horaires périmés (R3) | Offre | « POV : il trouve vos horaires de décembre. » | Site 290 € + gestion 100 €/an | Site d'il4n |
| 05/01 | mar | Galette des rois : affiche en 24 h (R5) | Offre | « Galette des rois : affiche prête ? » | Flyer Prestige 49 €, 24 h possible | Affiche dessinée (exemple boulangerie) |
| 06/01 | mer | **Série « Je refais… » ép. 1** (carte, logo ou affiche d'un vrai commerce du coin **avec son accord écrit** ; sinon commerce imaginaire étiqueté) | Avant/après + série | « Je refais la carte d'un commerce du coin. » | Menu 39 € / Pack Artisan 129 € | Plans réels d'Ilan si disponibles |
| 07/01 | jeu | LU ou JETÉ, version vidéo (R6) | Conseil | « Lu ou jeté ? » | Flyer dès 21 € | Visuels LU/JETÉ |
| 08/01 | ven | Site créé et géré (R7) | Offre | « Je crée votre site. Et je le gère. » | 290 € + 100 €/an | Site d'il4n |
| 09/01 | sam | **« Ce que je ferais pour… » ép. 2 : un salon de coiffure** | Avant/après + série | « Ép. 2 : ce que je ferais pour un coiffeur. » | Flyer Pro 35 € · « Commente FLYER » | Flyer coiffure exemple (section réalisations) |
| 10/01 | dim | Ce que disent mes clients | Preuve | « Ils l'ont dit mieux que moi. » | — | Avis Google |
| 11/01 | lun | Vos soldes se voient de la rue ? (R8) | Offre | « Vos soldes se voient de la rue ? » | Affiche A3 39 € | Vitrine/affiche dessinée (exemple) |
| 12/01 | mar | Menu avant/après (R9) | Avant/après | « Même menu. Pas le même effet. » | Menu 39 € | Menus avant/après |
| 13/01 | mer | Début des soldes (2e mercredi de janvier, à vérifier) | Offre | « Les soldes, c'est aujourd'hui. » | Visuels réseaux 5 pour 59 € | Story soldes (exemple) |
| 14/01 | jeu | Ce que disent mes clients (R10) | Preuve | « Réactif, impliqué, à l'écoute. » | — | Avis Google |
| 15/01 | ven | Vos nouveaux tarifs 2027 (R11) | Offre | « Vos nouveaux tarifs sont affichés ? » | Flyer Pro 35 €, 48 h | Flyer tarifs (exemple) |
| 16/01 | sam | **« Une couleur change tout » ép. 2 : la coiffure** | Conseil + série | « Votre couleur dit quoi de vous ? » | Identité / Pack Artisan 129 € | Palettes animées sur exemple |
| 17/01 | dim | Coulisses d'une création | Preuve | « De l'idée au fichier imprimé. » | Vous validez avant de payer | Étapes animées (sans faux logiciel) |
| 18/01 | lun | 3 erreurs sur Google (R12) | Conseil | « 3 erreurs qui vous cachent sur Google. » | Site géré | Typo + fiche dessinée (exemple) |
| 19/01 | mar | Comment se passe une commande (R13) | Preuve | « Comment ça se passe, concrètement ? » | 3 étapes | Étapes animées |
| 20/01 | mer | **« Ce que je ferais pour… » ép. 3 : un artisan du bâtiment** | Avant/après + série | « Ép. 3 : ce que je ferais pour un artisan. » | Carte de visite 25 € · « Commente CARTE » | Carte bâtiment exemple |
| 21/01 | jeu | Pack Artisan 129 € (R15) | Offre | « Logo, cartes, plaquette : 129 €. » | Pack Artisan 129 € | Pack dessiné (exemple) |
| 22/01 | ven | Vous lancez votre activité ? | Offre | « Vous ouvrez en 2027 ? » | Pack Lancement 360° 97 € | Pack (exemple) |
| 23/01 | sam | **« Je refais… » ép. 2** (même règle d'accord) | Avant/après + série | « Je refais… épisode 2. » | Selon le support | Plans réels d'Ilan si disponibles |
| 24/01 | dim | Preuve : vrai projet du mois (si accord client), sinon avis | Preuve | « Un vrai projet de janvier. » | — | Vrai projet ou avis |
| 25/01 | lun | Saint-Valentin : votre menu est prêt ? (R16) | Offre | « Saint-Valentin : votre menu est prêt ? » | Menu 39 € | Menu dessiné (exemple) |
| 26/01 | mar | Flyer événement avant/après (R17) | Avant/après | « Votre soirée se voit ? » | Flyer Prestige 49 € | Flyer (exemple) |
| 27/01 | mer | Saint-Valentin : visuel réseaux | Offre | « Un visuel qui donne envie de réserver. » | 15 € / 5 pour 59 € | Story (exemple) |
| 28/01 | jeu | Les 5 étapes du commerçant… en janvier (R18) | Conseil/humour | « Les 5 étapes du commerçant en janvier. » | Flyer dès 21 € | Typo animée |
| 29/01 | ven | Site créé et géré | Offre | « Votre site, sans y toucher. » | 290 € + 100 €/an | Site d'il4n |
| 30/01 | sam | Bilan du mois : ce que j'ai créé en janvier (R19) | Preuve | « Janvier, en vrais projets. » | — | Vrais projets du mois (avec accord), sinon reporter |
| 31/01 | dim | Merci + ce qui arrive en février | Marque | « Merci pour ce mois de janvier. » | Saint-Valentin | Univers or/nuit |

**Posts texte des groupes (le mercredi)** : 16/12 restaurateurs (menu de fêtes) · 23/12 tous commerces (horaires de fêtes) · 30/12 tous commerces (flyers −20 % jusqu'au 31/12) · 06/01 restaurateurs/boulangers (galette, carte d'hiver) · 13/01 boutiques (soldes) · 20/01 artisans du bâtiment (carte de visite 2027) · 27/01 restaurateurs (Saint-Valentin).

## 6. Mesure (chaque lundi, dans le `legendes.md` du lundi)
Relever dans Buffer (7 derniers jours) : portée moyenne par vidéo Facebook (base 91, objectif 150), temps moyen regardé Instagram (base 2-5 s, objectif > 5 s), commentaires, et noter les 2 meilleures vidéos pour en refaire une variante la semaine suivante. Les demandes de devis sont comptées par Ilan.

## Règles ajoutées le 20/12/2026 (audit qualité)
- **Diffusion avant perfection** : si Buffer échoue 2 jours de suite, la routine envoie le message « à poster à la main » avec jour et heure (voir `posts/quotidien/PACK-A-POSTER.md`). Ne pas bloquer sur la voix d'Ilan : la version provisoire se publie, la version avec sa voix suit.
- **Première image lisible** : le titre de l'accroche est déjà entièrement affiché à t = 0 (seule la 2e ligne s'anime). Couverture prise à ~1,5 s.
- **Pas de date périmée** : jamais de « il reste N jours » dans une vidéo ; écrire « jusqu'au 31 décembre ».
- **Mesure** : renseigner `posts/quotidien/SUIVI.csv` ; un mot-clé de commentaire différent par vidéo une fois sur deux.
- **Carte de fin** : 1,5 à 2 s suffisent.
