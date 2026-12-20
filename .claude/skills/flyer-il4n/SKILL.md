---
name: flyer-il4n
description: Créer un flyer, une invitation, une affiche ou un post réseaux pro pour un client d'IL4N STUDIO, du brief jusqu'au dossier final. À utiliser dès qu'Ilan demande un flyer, une maquette, une invitation, une affiche ou un visuel client.
---

# Flyer IL4N, du brief au dossier final

## 0. Préparer (obligatoire)
- Remplir le brief (`studio/CLIENTS/_MODELE/BRIEF.md`) : objectif, cible, message unique, action unique, source de chaque info. Lire / créer le `STYLE.md` du client.
- Pour un nouveau support : montrer d'abord **3 pistes** (sage · audacieuse · surprise) en vignettes, sauf si Ilan veut aller direct.
- Lire `docs/LECONS.md` et la fiche `studio/CLIENTS/<CLIENT>/CLAUDE.md`. Pas de fiche → copier `studio/CLIENTS/_MODELE/` et la remplir.
- Lire `docs/TECHNIQUES-GRAPHISTE.md` (règles de composition, mentions légales du support, checklist §9 à cocher avant livraison).
- Lister les infos disponibles **et leur source**. Ce qui manque : ne pas l'inventer, le signaler à Ilan.
- Récupérer les vrais visuels : logo client (non modifié), photos officielles des produits (site, boutique), puis `studio/OUTILS/detourage.py`.
- Regarder `studio/REFERENCES/` : c'est le niveau minimum attendu.

## 1. Concevoir (HTML + `studio/OUTILS/print-base.css`)
- Format A5 : `--w:148mm; --h:210mm; --bleed:3mm; --safe:6mm`. Fonds et décors qui touchent le bord dans `.bleed`, textes dans `.safe`.
- Hiérarchie : titre fort, mot-clé en script, accroche, produits mis en scène, infos pratiques, bloc contact (nom, tél., QR).
- Niveau de finition IL4N : liseré, décors en SVG faits maison (jamais d'image volée), produits posés au sol ou avec un reflet, ombres douces, palette cohérente avec le client.
- Polices TTF/woff2 libres (OFL) copiées dans `SOURCES/fonts/`.
- QR code : `segno`, puis vérifier qu'il se décode.

## 2. Regarder et corriger (au moins 2 passes)
- Rendre en PNG et **regarder l'image** : texte coupé, décor sur un texte, un logo ou un produit, blanc sur blanc, produits qui flottent, marges.
- Zoomer sur les zones denses (crop) avant de valider.

## 2b. Contrôler (obligatoire)
- `NODE_PATH=$(npm root -g) node studio/OUTILS/verif_visuel.cjs recto.html print 154 216` (ou `post`) → 0 erreur, regarder `test-plissement.jpg`.
- Noter les 10 critères de `docs/GRILLE-CRITIQUE.md` : aucun sous 8. Livrable important : agent `directeur-artistique`.

## 3. Exporter
```
NODE_PATH=$(npm root -g) node studio/OUTILS/rendu.cjs recto.html 154 216 ../EXPORTS/CLIENT_recto pdf
NODE_PATH=$(npm root -g) node studio/OUTILS/rendu.cjs verso.html 154 216 ../EXPORTS/CLIENT_verso pdf
python3 studio/OUTILS/assembler.py FINAL/1-IMPRIMEUR/CLIENT_A5_impression.pdf recto.pdf verso.pdf
NODE_PATH=$(npm root -g) node studio/OUTILS/rendu.cjs post.html post ../EXPORTS/CLIENT_post
```
Puis lancer `/dossier-imprimeur` pour le contrôle et le dossier final.

## 4. Livrer
- Aperçus filigranés (`studio/OUTILS/filigrane.py`) dans `LIVRAISON/A-ENVOYER/` si non validé.
- Dossier `FINAL-<PROJET>/` (1-IMPRIMEUR, 2-RESEAUX, 3-APERCUS) + zip, mise à jour du `LISEZMOI.md` et de la fiche client.
- Commit + push, envoyer les fichiers à Ilan, résumer en français : ce qui a été fait, ce qui a été vérifié, ce qui reste à valider. **Ne rien envoyer au client.**
