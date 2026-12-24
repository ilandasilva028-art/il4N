# Menuiseries Garcin (Avignon-Montfavet) : maquette du 24/12/2026
**État : maquette, pas en ligne, rien envoyé. C'est Ilan qui la propose.**

## Le site
Version 2 (24/12, à la demande d'Ilan : plus unique, à leurs couleurs) : la maison EST leur logo (double toit noir, porte et fenêtre bleues) et se dessine à l'arrivée. Tout est en bleu #00A1E4, noir, gris et blanc ; la seule autre couleur est celle que le client choisit (19 RAL). 10 menuiseries s'ouvrent et se ferment, jour/nuit, village de maisons-logo en bas. « Ajouter à mon projet » remplit la demande de devis. Ses chantiers sont derrière des volets. Showroom avec ouvert/fermé selon ses horaires.

## Hors du dépôt
Le dépôt GitHub est public : photos, logo, avis (`img/`, `avis.json`) et la maquette finie (`sites/menuiseries-garcin/`) n'y sont pas, faute d'accord du client. Tout est dans l'archive `menuiseries-garcin.zip` remise à Ilan le 24/12/2026.

## Infos reprises (relevées le 24/12/2026)
Sources : menuiseries-garcin.fr (accueil, à propos, contact, mentions, produits, références) et l'annuaire public des entreprises.
721 avenue des Aulnes, 84140 Avignon · 04 13 95 02 17 · menuiseriesgarcin@gmail.com · lundi à vendredi 8h-12h / 14h-18h · SARL, SIRET 841 601 677 00013 · gérant Jean-Luc Garcin. Bleu #00A1E4, noir, blanc.

## À confirmer avec le client
- Accord pour son logo (y compris la maison dessinée d'après lui), ses 4 photos et les 3 avis (son site interdit la reprise sans autorisation).
- « Plus de 15 ans » : écrit sur son site, mais la société date de 2018 et l'ancien site dit 11 ans.
- Qualibat RGE : numéro et date de validité. Aides : conditions à jour.
- Assureur décennal, RCS, TVA, médiateur, durée de conservation des données (surlignés dans `mentions.html`).
- La note Google n'est pas affichée : les chiffres diffèrent selon les pages.

## Refaire / mettre en ligne
`python3 page.py <dossier>` puis `node test.js <dossier>`. `prepa.py` a servi à recadrer les photos.
Mise en ligne, seulement après l'accord d'Ilan et du client : `MAQUETTE = False` dans `page.py`, retirer la ligne `noindex` (index et mentions), déposer le dossier COMPLET, activer les formulaires Netlify, régler l'e-mail de réception, faire un vrai envoi de test.
