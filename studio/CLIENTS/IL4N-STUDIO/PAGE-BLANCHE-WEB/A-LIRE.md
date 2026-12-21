# Page Blanche · dossier à mettre en ligne (Cloudflare Pages, gratuit)

Ce dossier est **autonome** : `index.html` + images + `annonceurs.json`. Rien à installer, aucune compilation.

## Mettre en ligne (≈ 5 minutes, sans GitHub)
1. Créer un compte gratuit sur cloudflare.com (e-mail + mot de passe, pas de carte bancaire).
2. Tableau de bord → **Workers & Pages** → **Créer** → **Pages** → **Charger vos ressources** (Direct Upload).
3. Nom du projet : `page-blanche-il4n` (l'adresse sera `page-blanche-il4n.pages.dev`, si le nom est libre).
4. Glisser le fichier **PAGE-BLANCHE-WEB.zip** (ou le dossier), puis **Déployer**.
5. Ouvrir l'adresse, tester : une case, le formulaire (WhatsApp s'ouvre), le clic sur le logo il4n Studio.
(Les libellés de Cloudflare peuvent changer : suivre les mêmes étapes.)

## Après la mise en ligne (5 contrôles)
1. Ouvrir l'adresse sur téléphone : les 41 cases s'affichent, le logo il4n Studio est dans la case 12.
2. Toucher une case libre, remplir le formulaire : WhatsApp s'ouvre avec le message prêt.
3. Cliquer sur le logo : ton site s'ouvre.
4. Lancer le contrôle : `NODE_PATH=$(npm root -g) node studio/OUTILS/verif_site.cjs https://ton-adresse --en-ligne`.
5. Mettre l'adresse en bio Instagram, puis relancer `python3 MUR-PUB/PUB-QUOTIDIENNE/angles.py --lien https://ton-adresse` pour que tous les textes contiennent le vrai lien.

Facultatif : un nom de domaine à toi (payant, à ta charge) se branche ensuite dans Cloudflare → ton projet → Domaines personnalisés.

## Mettre à jour (nouvel annonceur)
1. Logo dans `annonceurs/` (PNG ou SVG léger) + une ligne dans `annonceurs.json` (id, zone 1 à 41, nom, logo, lien https, debut).
2. Re-zipper le dossier, Cloudflare → le projet → **Créer un déploiement** → glisser le zip.

## Réglages dans `index.html` (en haut du script)
- `PAIEMENT` : `virement:{titulaire:'…',iban:'…',bic:'…'}` et/ou `lien:{petit:'https://…',moyen:'…',grand:'…',bandeau:'…'}` (liens de paiement carte). Vide (choix actuel) = la page dit que les coordonnées de paiement sont envoyées après validation de l'aperçu ; l'IBAN n'est pas affiché publiquement.
- `PRIX`, numéro WhatsApp (`WA`) et e-mail (`MAIL`) du formulaire.

## À faire avant d'annoncer
- Mentions légales du site principal : y ajouter Cloudflare comme hébergeur de la Page Blanche.
- CGU / conditions de la Page Blanche : les « conditions en bref » de la page ne remplacent pas un texte juridique.
- Vérifier la mention « TVA non applicable, art. 293 B du CGI » sur impots.gouv.fr (changement d'article possible fin 2026).
