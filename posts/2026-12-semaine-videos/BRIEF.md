# Brief vidéo — semaine du jeudi 10 au mercredi 16 décembre 2026
**Pour : l'IA qui produit les vidéos · Commanditaire : IL4N STUDIO (graphiste et sites internet, Sarrians, Vaucluse)**
Préparé le 08/12/2026. Rien ne se publie sans validation humaine.

---

## 0. À lire avant de commencer (non négociable)

### Ce que tu peux dire (vérifié sur https://il4nstudio.netlify.app le 08/12/2026)
| Élément | Vrai aujourd'hui |
|---|---|
| Flyers | Start 21 € · Pro 35 € · Prestige 49 € (24 h possible) |
| Offre en ligne | **−20 % sur les 3 formules flyer, du 1er au 31 décembre inclus** |
| Site internet | **290 €** la création · option gestion **100 €/an** (hébergement, domaine .fr, mises à jour) |
| Autres | Menu 39 € · Carte de visite 25 € · Affiche 39 € · Visuel réseaux 15 € (5 pour 59 €) · Pack Artisan 129 € |
| Garanties | Tarifs affichés · vous validez avant de payer · devis gratuit sans engagement · un seul interlocuteur |
| Vrais clients | Cartes de visite d'une association (harcèlement scolaire, Puy-de-Dôme) · flyer d'un événement aloe vera · LuZo Head Spa (avis Google) |
| Avis | 2 avis Google 5 étoiles (LuZoHeadSpa ; Caroline D., association Les Souffre-Douleurs de l'École 63) |

⚠️ **Offre −10 % sur les sites (261 € / 90 €)** : elle existe dans la version Noël du site (`site-noel`, branche `claude/il4n-studio-direction-yjilkc`) mais **n'est pas en ligne le 08/12**. Ne la cite que si le commanditaire confirme qu'elle est en ligne. Sinon : 290 € / 100 €/an.

### Interdits
- Aucun chiffre de résultat (« +30 % de clients »), aucun faux avis, aucun faux client, aucune remise inventée.
- Aucun compte à rebours ou « places limitées » sans chiffre réel donné par le commanditaire.
- Tout exemple inventé porte **« Exemple · commerce imaginaire »** à l'écran ; le site d'IL4N porte **« Exemple : mon propre site »**.
- Pas d'écran ou de site inventé présenté comme réel. Si une image manque, dessine-la en code (typo, formes, icônes).
- Pas de musique protégée dans le fichier. Les comptes pro ont un accès limité aux sons tendance : **son original synthétisé** dans le fichier, le son tendance éventuel s'ajoute dans l'appli au moment de publier.
- Pas de nom complet, e-mail ou téléphone de client à l'écran.

### Charte (identique aux vidéos validées)
- Nuit `#111018` / `#1b1825` · papier `#f4f0e8` · blanc `#fffdf8` · **or `#d6a96a` = accent unique** · rouge Noël `#b0482f` (décor seulement) · vert `#3f8a62` (touches).
- Inter (900 titres, 500-800 texte) + Gelasio italique (le mot doré). Polices : `reel/fonts/`.
- Décor de saison sobre : vrais flocons à 6 branches, guirlande discrète. Rien de kitsch.

### Format technique (chaque vidéo)
- 9:16, 1080×1920, 60 i/s, H.264 yuv420p, **12-20 s**, mix −14 LUFS / −1 dBTP.
- **Accroche dans la 1re seconde**, en mouvement à l'image 0, ≤ 7 mots, lisible bras tendu.
- Un nouvel événement visuel toutes les 2-4 s. Une seule promesse par vidéo.
- Rien d'important dans les 250 px du haut ni les 430 px du bas (interface des applis).
- **Sous-titres synchronisés** (mots Whisper), groupes de 2-4 mots, Inter 800 blanc ~64 px, mot clé en or, vers y ≈ 1450.
- Fin : carte « Écrivez-moi en privé ↗ » tenue ≥ 1,5 s après la voix ; dernière image qui enchaîne sur la première (boucle).
- Voix off : clone validé du commanditaire (`voix/ref22.wav`, Chatterbox multilingue, `exaggeration 0.5`, `cfg_weight 0.5`), **texte entier d'une traite**, 3 prises, vérification Whisper mot à mot, chiffres écrits en lettres, ≈ 2,5 mots/s. Chaque phrase démarre au début de son plan (voir `video-site-noel/audio/vo_sync.py`).
- Outils déjà prêts dans le dépôt : pipeline motion-reel (`reel/`, `video-site-noel/` = modèle le plus récent), musique `beats.py --synth`, `sfx.mjs`, `mix.mjs`.

### Contrôle qualité avant livraison
Planche contact (1 image par beat) + planche « téléphone » demi-taille, au moins 2 tours de correction ; transcription Whisper du mix = texte exact ; ffprobe (1080×1920, 60 i/s, son présent) ; les mentions « Exemple » sont visibles.

### Livrables par vidéo
`posts/2026-12-semaine-videos/JJ-<sujet>/` : `final.mp4`, `couverture.png` (image la plus lisible), `voix.txt`, `legende.md`, `critique.md` (3 défauts restants).

---

## 1. Calendrier

| Jour | Sujet | Tendance utilisée | Promesse unique | Heure |
|---|---|---|---|---|
| **Jeu 10** | Bilan de ma 1re année | Récap de fin d'année / coulisses authentiques | Je suis prêt pour vos projets 2027 | 19h |
| **Ven 11** | Les 5 étapes du commerçant en décembre | Sketch « 5 stages of… » | Votre flyer de fêtes, prêt à temps (−20 %) | 12h30 |
| **Sam 12** | Même menu, pas le même effet | Avant/après, résultat d'abord | Menu de fêtes lisible, 39 € | 11h |
| **Dim 13** | Coulisses : un flyer de A à Z | Behind the scenes / « une journée » en accéléré | Vous validez avant de payer | 18h |
| **Lun 14** | POV : votre client cherche vos horaires | POV + sondage en story | Votre site, créé et géré | 12h30 |
| **Mar 15** | Dernière ligne droite avant Noël | Urgence réelle (date limite) | Commandez avant le [date à confirmer] | 19h |
| **Mer 16** | Ce que disent mes clients | Preuve sociale, vraies captures | Un graphiste qui écoute | 19h |

Plateformes : Instagram (Reel), Facebook (Reel), TikTok, Threads (texte + couverture).

---

## 2. Les 7 vidéos

### Jeu 10 — « Ma première année » (16-18 s)
- **Tendance** : récap de fin d'année, ton sincère, contre-pied des vidéos trop parfaites.
- **Accroche (0-1,5 s)** : « 2026, c'était ma première année. » (mot « première » en or)
- **Plans** :
  1. 0-2 s : typo sur fond nuit, chiffre « 2026 » qui se remplit en or.
  2. 2-5 s : « Mon premier vrai client » → capture réelle des cartes de visite de l'association (`video-avis/assets/cartes_asso.png`), étiquette « Pour un vrai client ».
  3. 5-8 s : « Mes premiers avis » → 5 étoiles qui tombent une à une + citation courte (« Il écoute et conseille… »).
  4. 8-11 s : « Mon propre site » → téléphone avec `reel/assets/shots/clean_mobile_scroll.png`, mention « Exemple : mon propre site ».
  5. 11-14 s : « Et l'an prochain ? » → « Votre projet ? » en gros.
  6. 14-17 s : carte de fin.
- **Voix** : « Deux mille vingt-six, c'était ma première année. Mon premier vrai client. Mes premiers avis cinq étoiles. Mon propre site. Et en deux mille vingt-sept… votre projet ? Écrivez-moi en privé ! » (≈ 32 mots)
- **Interdit** : chiffre d'affaires, nombre de clients non confirmé.

### Ven 11 — « Les 5 étapes du commerçant en décembre » (15-17 s)
- **Tendance** : sketch « 5 étapes », humour, texte qui défile vite, chaque étape sur un temps fort.
- **Accroche** : « Les 5 étapes du commerçant en décembre. »
- **Plans** (une étape par 2 s, chiffre géant + phrase) :
  1. « Je vais faire une belle affiche cette année. »
  2. « Bon… je la fais ce week-end. »
  3. « Je la fais sur Word, ça ira. »
  4. « 23 décembre. Toujours rien. » (flocons qui s'arrêtent, son « tok »)
  5. « Ou alors… je demande à quelqu'un. » → bascule or, capture réelle du tableau des flyers (`pub-menu-fetes/assets/shots/live_table.png`).
  6. Carte de fin : « −20 % sur les flyers jusqu'au 31/12 · vous validez avant de payer ».
- **Voix** : lire les 5 étapes sur un ton complice, puis « Flyer à partir de vingt et un euros, moins vingt pour cent jusqu'au trente et un décembre. Écrivez-moi en privé ! »

### Sam 12 — « Même menu. Pas le même effet. » (14-16 s)
- **Tendance** : avant/après inversé (le résultat d'abord, puis le point de départ).
- **Accroche** : « Votre menu donne faim ? » sur le **menu APRÈS** déjà à l'écran.
- **Plans** : APRÈS (2 s) → « ou il ressemble à ça ? » AVANT → balayage or AVANT→APRÈS → vraie capture « Menu de restaurant 39 € » (`pub-menu-fetes/assets/shots/live_autres.png`) → 3 étapes (vous envoyez vos plats / je mets en page / vous validez) → fin.
- **Images** : `pub-menu-fetes/assets/menu_avant_raw.png`, `menu_apres_raw.png` (papier = recadrage `[124,70,500,770]`). **« Exemple · commerce imaginaire » visible sur chaque plan du menu.**
- **Voix** : « Votre menu de fêtes donne faim ? Ou il ressemble à ça ? Même menu, pas le même effet. Trente-neuf euros, prêt à imprimer, et vous validez avant de payer. Écrivez-moi en privé ! »
- Base possible : `pub-menu-fetes/` (vidéo déjà validée, sans voix) — ajouter la voix et les sous-titres, renforcer l'accroche.

### Dim 13 — « Un flyer de A à Z, en accéléré » (15-18 s)
- **Tendance** : coulisses authentiques en accéléré (la fatigue des contenus IA rend le « vrai travail » plus crédible).
- **Besoin** : **un enregistrement d'écran réel** du commanditaire en train de créer un flyer (Canva / Figma / autre). Le demander. Sans enregistrement : remplacer par la vidéo « Flyers -20 % » existante, ne pas inventer de faux écran de logiciel.
- **Plans** : brief (texte du client flouté) → croquis → choix des couleurs → 3 propositions → « le client valide » (coche) → fichier HD prêt.
- **Voix** : « Un flyer, de A à Z. Vous me racontez, je propose, vous choisissez. Et vous ne payez qu'une fois la création validée. Écrivez-moi en privé ! »

### Lun 14 — « POV : votre client cherche vos horaires de fêtes » (14-16 s)
- **Tendance** : POV + texte minimal, à coupler à une **story sondage** (« Vos horaires de fêtes sont en ligne ? Oui / Pas encore »).
- **Accroche** : « POV : votre client cherche vos horaires. » (dessiné en code : barre de recherche, curseur qui clignote, résultats flous génériques — aucun vrai commerce).
- **Plans** : recherche → « …et il tombe sur ceux de l'été dernier. » → bascule → téléphone avec le site d'IL4N (« Exemple : mon propre site », `video-site-noel/assets/mobile_hero.png` **uniquement si le site de Noël est en ligne**, sinon `reel/assets/shots/clean_mobile_scroll.png`) → « Vous m'envoyez un message, je mets votre site à jour. » → prix 290 € + gestion 100 €/an → fin.
- **Voix** : « Votre client cherche vos horaires de fêtes… et tombe sur ceux de l'été. Je crée votre site, et je le mets à jour pour vous : un message, et c'est fait. Écrivez-moi en privé ! »

### Mar 15 — « Dernière ligne droite avant Noël » (12-15 s)
- **Tendance** : urgence de fin d'année — **uniquement avec une date réelle**.
- **À confirmer par le commanditaire avant production** : la dernière date de commande pour une livraison avant Noël (ex. flyer Prestige, 24 h possible). Sans réponse : ne pas faire cette vidéo, la remplacer par une redite du vendredi.
- **Accroche** : « Votre flyer de Noël, pas encore fait ? »
- **Plans** : calendrier dessiné qui tourne jusqu'à la date limite (cercle or) → 3 formules avec délais réels (72 h / 48 h / 24 h possible) → −20 % jusqu'au 31/12 → fin.
- **Voix** : « Votre flyer de Noël n'est pas encore fait ? Commandez avant le [date en lettres] : livraison en vingt-quatre heures possible, et moins vingt pour cent jusqu'au trente et un décembre. Écrivez-moi en privé ! »

### Mer 16 — « Ce que disent mes clients » (14-16 s)
- **Tendance** : preuve sociale brute (vraies captures, pas de mise en scène).
- **Accroche** : « Ce que mes clients disent de moi. »
- **Plans** : vraie capture Google de l'avis LuZoHeadSpa (`posts/2026-11-avis/src/avis_capture.png`) avec zoom lent et surlignage or de « il écoute et conseille » → avis de Caroline D. (`posts/2026-11-avis-x2/src/avis_caroline.png`) + carte réalisée → « Le prochain avis, c'est peut-être le vôtre. » → fin.
- **Voix** : « Ce que mes clients disent de moi ? Réactif, impliqué, à l'écoute. Votre projet peut être le prochain. Écrivez-moi en privé ! »
- **Vérifier** : accord des deux clientes ; « Caroline D. » (nom raccourci) sauf accord.

---

## 3. Légendes (à adapter au montage final)
Format Instagram/Facebook : 2-4 lignes, promesse + preuve + « 👉 Écrivez-moi en privé. » + 3-5 hashtags parmi `#Vaucluse #Sarrians #Carpentras #Avignon #commercelocal #graphiste #flyer #siteinternet #Noël`.
TikTok : 1 phrase + 2-3 hashtags. Threads : 1-2 phrases, sans hashtag ou un seul.

## 4. Après la production
1. Livrer les 7 dossiers ; résumer les 3 défauts restants par vidéo.
2. Le commanditaire valide.
3. **Seulement après validation** : programmation dans Buffer (connecté), en brouillon d'abord, aux heures du calendrier.
4. Bilan lundi 21/12 : messages privés reçus, vues à 3 s, enregistrements, par vidéo.

## Sources tendances (consultées le 08/12/2026, blogs de veille, à prendre comme des pistes)
- [Instagram Trends: December 2026 — New Engen](https://newengen.com/insights/instagram-trends/)
- [Instagram Reels Trends — Later](https://later.com/blog/instagram-reels-trends/)
- [TikTok Trends December 2026 — Mean CEO](https://blog.mean.ceo/tiktok-trends-december-2026/)
- [Instagram Trends December 2026 for small businesses — Creative SEO Expert](https://creativeseoexpert.com/instagram-trends-december-2026/)
- [Christmas Reels Ideas for Small Business — 30 Second Productions](https://www.30secondproductions.com/news/holiday-videos/christmas-reels-ideas-for-small-business)
