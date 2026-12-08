---
name: dossier-imprimeur
description: Contrôler un PDF comme un imprimeur et préparer le dossier final propre (imprimeur + réseaux + aperçus + zip). À utiliser quand Ilan envoie un PDF ou demande « finalise », « prêt pour l'imprimeur », « dossier final ».
---

# Dossier final imprimeur + réseaux

## 1. Contrôle technique
```
python3 studio/OUTILS/verif_print.py fichier.pdf --fini 148x210 --fond-perdu 3 --qr "<URL exacte attendue>"
```
- ✗ TrimBox absente → `--fixer sortie.pdf` (n'altère pas le dessin).
- ✗ police non incorporée ou Type 3 → corriger la source, ne pas livrer.
- ⚠ image < 200 ppp → regarder : un dégradé flou, c'est OK ; une photo produit floue, il faut la signaler.
- Rendre les pages en PNG à 300 ppp, tracer coupe (3 mm) et sécurité (7 mm), **regarder** : aucun texte à moins de 4 mm de la coupe, cadres trop proches du bord signalés.
- Vérifier le contenu : infos identiques à la fiche client, jours de la semaine des dates, orthographe.

## 2. Ne jamais changer le design sans demande
On contrôle et on prépare. Toute retouche de mise en page se propose à Ilan d'abord.

## 3. Dossier
```
FINAL-<PROJET>/
  LISEZMOI.txt
  1-IMPRIMEUR/  <CLIENT>_<projet>_<format>_<CMJN|RVB>_fond-perdu-3mm.pdf + A-LIRE-IMPRIMEUR.txt
  2-RESEAUX/    post 1080×1350 · story 1080×1920 (bande du haut habillée avec un titre factuel) ·
                carrousel-2 (verso en 4:5) · recto/verso JPG « partage » (rognés au format fini) · LEGENDE.txt
  3-APERCUS/    JPG légers
```
- `A-LIRE-IMPRIMEUR.txt` : format fini, fond perdu, couleurs, polices incorporées, pas de traits de coupe, QR vérifié.
- `LEGENDE.txt` : uniquement les infos présentes sur le visuel, hashtags sobres.
- Zipper le dossier, commit + push, envoyer à Ilan, résumé en français avec les points de vigilance.
