# Fausses maquettes IL4N · les 6 services (08/12/2026)

**Rien n'est publié.** Tous les commerces sont imaginaires (mention « Exemple(s) · commerce(s) imaginaire(s) » sur chaque visuel).

## Fichiers
- `IL4N_maquettes_services.mp4` : reel 9:16, 1080×1920, 60 i/s, 24,4 s, musique du reel IL4N rallongée + bruitages, −14 LUFS. Sans voix.
- `IMAGES/IL4N_maquette_1…6-*.jpg` : les 6 maquettes en format story (1080×1920), avec titre.
- `IMAGES/IL4N_planche_6-services.jpg` : les 6 côte à côte.
- Calques séparés pour CapCut (fond / objets transparents / titre transparent, 1350×2400) : `../rendus/film/`.

## Les 6 maquettes (commerces fictifs)
| # | Service | Commerce imaginaire |
|---|---|---|
| 1 | Flyer recto-verso | Le Zinc Rouge, bar à vin (« Tapas & vinyles ») |
| 2 | Menu | Maison Olivette, bistrot provençal |
| 3 | Cartes de visite | Ébène, coiffure & barbier (téléphone masqué « 06 •• •• •• •• ») |
| 4 | Posts réseaux | Brûlerie Ocre, torréfacteur (profil + 3 posts) |
| 5 | Identité visuelle | Lune & Lavande, fleuriste (logo, couleurs, polices, sac, sticker, étiquette) |
| 6 | Site vitrine | Les Jardins de Clémence, paysagiste (vrai site HTML responsive dans `../scenes/site/`) |

## Montage (beats à 128 bpm)
Accroche « Votre commerce mérite une image pro. » + mots Flyers/Menus/Cartes/Posts/Logos/Sites → drop à 3,75 s →
6 plans de 2,8 s (transition « whip » vertical) → fin : logo il4n., « Faites bonne impression. »,
« Maquette d'abord, vous validez avant de payer. », pastille « Écrivez-moi en privé ↗ », il4nstudio.netlify.app.

## Légende proposée (à valider)
```
Flyers, menus, cartes de visite, posts, logos, sites… je m'occupe de toute l'image de votre commerce. ✨
Exemples réalisés pour des commerces imaginaires. Maquette d'abord, vous validez avant de payer.
Écrivez-moi en privé ↗
#Sarrians #Carpentras #Vaucluse #CommerceLocal #GraphisteVaucluse
```

## Refaire / modifier
- Une maquette : modifier `scenes/0X_*.html`, puis `node outils/scenes.cjs 0X complet` (aperçu) et
  `SORTIE=../rendus/film node outils/scenes.cjs _ fond,objets-seuls,titre-seul 1.25` (calques du film).
- Le film : `film/index.html` (minutage) → `node outils/film_rendu.cjs ../video/muet.mp4 60`,
  son : `python3 outils/audio.py audio/mix.wav`, puis assemblage ffmpeg (loudnorm −14 LUFS).
