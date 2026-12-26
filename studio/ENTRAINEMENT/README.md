# Entraînement · 8 commerces imaginaires (25/12/2026)
`bash faire.sh` régénère et contrôle tout (`bash faire.sh 03` : un seul). Sources : `gen.py`. PDF et aperçus : `rendus/`. Numéros : tranches ARCEP réservées à la fiction.

| Support | Idée tirée du métier | Note grille (auto-évaluation) |
|---|---|---|
| 01 Pizzeria, flyer A5 | la pizza est le soleil qui se couche derrière le Ventoux | 9/10 |
| 02 Boxe, affiche A3 | les trois cordes du ring portent les infos | 9/10 |
| 03 Menuisier, carte | la carte est un vrai réglet au millimètre, verso en queue d’aronde | 9/10 |
| 04 Toilettage, post | le regard du chien fait la blague, mousse dessinée | 9/10 |
| 05 Pisciniste, DL | le mot « plouf » se reflète dans l’eau, étapes = profondeur | 8/10 |
| 06 Ongles, fidélité | dix visites = dix ongles à vernir au tampon | 8,5/10 |
| 07 Garage, post | le titre s’écrit dans le faisceau du phare | 9/10 |
| 08 Bistrot, menu A4 | terrain de pétanque, le cochonnet montre le plat maison | 8/10 |

Alertes de contrôle assumées : 02 (la tête passe devant le titre, voulu), 03 (faux positif : boîte de ligne du nom), 05 (« plouf » 2,6:1 au pire point, corps 65 pt).

Photos (libres, usage commercial) : pizza Joanie Simon, chien Tony Heally, piscine Bernard Hermant, phare Tristan Beischel (Unsplash) ; boxeur : compte Pexels (Pixabay). Polices : Google Fonts (OFL).

## v2 (niveau à atteindre) · `v2/`
Les 8 métiers refaits avec de vraies photos montées : `python3 <metier>.py` crée le fond, `bash v2/faire.sh [NN]` rend et contrôle. Promo tirée de la série : `studio/CLIENTS/IL4N-STUDIO/PROMO/SERIE-8-METIERS/`.
Photos ajoutées : boule Clara Devred, chien Linoleum Creative Collective, mains photo koala, eau Ryunosuke Kikuno, fumée Kristin O Karlsen (Unsplash), rabot Ralphs_Fotos (Pixabay), bois ambientCG.

**09 Snack « La Dalle », menu A4** (26/12/2026) : le burger casse la dalle de béton, chaque morceau porte une catégorie, le cheddar coule dans les fissures. `python3 snack.py` (fond, 25 s) puis `bash faire.sh 09`. Contrôle 100/100, PDF conforme. Photo : Eiliv Aceron (Unsplash).
**09 v3** : Ilan n'aimait pas le fond béton gris de la v2 → mur de carrelage rouge brillant + 4 dalles crème (`python3 snack-carrelage.py`, `bash faire.sh 09-snack-v3`).
**09, 3 fonds** : béton (v2) et carrelage rouge (v3) refusés par Ilan → `python3 snack-fonds.py feu|cheddar|vichy`, planche `rendus/09-snack_3-fonds.jpg`. En attente de son choix.
**09 envol** : Ilan a choisi le feu + « plus d'effet ». Frites, jalapeños, oignons, cornichon détourés (`python3 snack-morceaux.py`) puis `python3 snack-fonds.py envol` et `bash faire.sh 09-snack-envol`. Contrôle 100/100, PDF conforme. Photos : Mockup Graphics, hello aesthe, Wilhelm Gunkel (Unsplash), stevepb (Pixabay).
