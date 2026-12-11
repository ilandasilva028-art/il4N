# Le terrassier du ventoux · Maquette de site vitrine (v1, 08/12/2026)

**Statut : maquette de proposition. Non publiée, rien envoyé à l'entreprise.**

## Fichiers
- `MAQUETTE-SITE-TERRASSIER.zip` : le site complet (ouvrir `index.html` dans un navigateur, fonctionne sans internet).
- `../APERCUS/presentation_site.jpg` : image ordi + téléphone à montrer au prospect.
- `../APERCUS/ordi_page.png`, `mobile_page.png` : page entière ; `*_ecran.png` : premier écran.

## Contenu du site
Bandeau maquette · en-tête fixe avec bouton Appeler · accueil (titre, description, devis, téléphone, adresse, photo)
· bande défilante des métiers · 5 services · « Comment ça se passe » en 3 étapes · réalisations · localisation + itinéraire Google Maps
· emplacement avis · contact (téléphone, e-mail, adresse, formulaire) · pied de page « Site réalisé par il4n. »
Sur téléphone : bouton « Appeler » qui apparaît après le premier écran.

**v1.1 (11/12/2026) · micro-interactions premium** (kit IL4N `studio/SITES-KIT/`) :
boutons qui s'enfoncent, bouton « Demander un devis » magnétique (ordinateur), halo orange sous la souris sur les cartes services,
trait du menu qui glisse vers la section visible, menu burger sur mobile (devient une croix), formulaire en 2 étapes
(projet → coordonnées, glisse vers la droite / la gauche, barre de progression). Pas de compteur animé : aucun chiffre réel connu.
Testé ordinateur 1440 + iPhone 13 : 0 erreur, 0 débordement, animations coupées si « réduire les animations » est activé.

## Infos réelles utilisées (copiées de la page Facebook)
Nom, activité, description, 4 services de la bannière, téléphone, e-mail, adresse.

## À valider / à obtenir de l'entreprise avant mise en ligne
1. Textes des 5 services et des 3 étapes (rédigés de façon générale par IL4N, à faire valider).
2. « Réseaux » : c'est dans leur description mais pas sur la bannière → confirmer qu'on l'affiche.
3. Photos de chantiers en haute définition (avant/après, terrassement, assainissement…) : 4 emplacements vides.
4. Logo original en haute définition (on a seulement une capture).
5. Avis clients : seulement avec leur accord, recopiés à l'identique.
6. Horaires, zone d'intervention (non affichés car inconnus).
7. Mentions légales : raison sociale, SIRET, gérant, hébergeur (obligatoires).
8. Formulaire : à brancher (ex. Netlify Forms, gratuit) — pour l'instant il n'envoie rien.
9. Avant publication : enlever le bandeau jaune « Maquette » et la ligne `noindex` dans `index.html`, ajouter le vrai lien Facebook.

## Vidéo de présentation (v1.1)
- `TERRASSIER_site_en_mouvement.mp4` : 46 s, vertical 1080×1920 (story / reel / WhatsApp), musique.
- 6 plans : bouton qui réagit, halo sur les services, menu qui suit la lecture, devis en 2 étapes (ordi) ; menu tactile, bouton « Appeler » (téléphone).
- Mention « Maquette proposée par IL4N STUDIO · non publiée » sur chaque plan. À n'envoyer au prospect qu'avec l'accord d'Ilan.
- Refaire : `VIDEO/outils/` → `node enregistrer.cjs` puis `python3 monter.py`.
