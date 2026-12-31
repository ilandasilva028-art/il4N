# Enseignements sites — IL4N STUDIO (à lire par l'agent artistique)
Mis à jour le 09/12/2026. À compléter après chaque projet (ce qui a plu, ce qu'il a fallu corriger, temps passé).

## 1. Audit d'un site professionnel réel (terrassier, 09/12/2026)
Un site déjà très bon techniquement (SEO, mentions légales, formulaire en étapes, FAQ, calculateur) peut encore **manquer de preuve**. Ce qui lui manquait :
- **Réalisations illustrées, pas photographiées** : 6 fiches « Exemple » avec lieux et durées précis, sans aucune photo. Un visiteur veut voir de VRAIS chantiers.
- **Carte = schéma** (cercles) : une vraie carte rassure et aide à situer la zone.
- **Aucun avis, aucun bouton avis.**
- **Aucune mention d'assurance / garantie.**
- **Pas d'e-mail affiché**, formulaire jamais testé en conditions réelles.
**Règle à retenir :** une maquette sans photo du client peut utiliser des illustrations, mais le site livré doit les remplacer par de vraies photos, étiquetées honnêtement (« Exemple » tant que ce n'est pas réel). Ne jamais présenter une fiche inventée comme un vrai chantier.

## 2. Les blocs « preuve » à mettre dans tout site de métier
1. **Réalisations réelles** : photo, commune, type de travaux, année, durée si connue. Accord du client avant publication.
2. **Vraie carte** : OpenStreetMap (iframe `openstreetmap.org/export/embed.html`) ou Leaflet ; Google Maps seulement avec chargement après consentement (RGPD). Zone d'intervention écrite à côté + lien « Itinéraire ».
3. **Avis** : bouton « Laisser un avis Google » (lien `search.google.com/local/writereview?placeid=<PLACE_ID>`, Place ID à récupérer sur la fiche Google du client), lien vers la fiche, et **vrais** témoignages avec accord. Pas de note en étoiles (aggregateRating) sans vrais avis. Pas d'incitation (règle Google).
4. **Garanties** : assurance décennale / RC pro, seulement si le client la fournit (document).
5. **Contact complet** : téléphone cliquable, e-mail, formulaire testé, horaires, adresse.
6. **Mentions légales complètes** + confidentialité + hébergeur ; médiateur de la consommation à vérifier si vente aux particuliers.

## 3. Ce qui a marché dans nos démos (03/12)
Trois sites exemples (restaurant, coiffeur, artisan) avec identité propre, logo, illustrations SVG, réservation / rendez-vous / devis guidé, captures et posts 1080×1350, 3 vidéos de 14 s. À réutiliser : devis guidé, réservation, panier. Ne pas réécrire ce qui existe (`demos/`, `sites/alex-pellegrino/`).

## 4. Pièges techniques déjà rencontrés
- **Netlify glisser-déposer remplace TOUT le site** : livrer le dossier complet.
- **PDF d'impression** : une forme qui dépasse rétrécit le PDF Chrome ; tout dans un conteneur `overflow:hidden`, mesurer le PDF rendu, fond perdu 3 mm.
- **QR code** : ne jamais imprimer avant que le site cible soit en ligne et le QR lu avec un lecteur (cas Alex Pellegrino).
- Polices Google Fonts chargées depuis Google : préférer des polices hébergées dans le dossier.
- Un lien de menu doit mener à une page qui existe (mentions légales, llms.txt).

## 5. Ce que dit le marché (étude du 09/12/2026, sources dans `dossiers/etude-de-marche/`)
Site vitrine : 800–3 000 € chez un freelance généraliste, ~3 500 € en médiane, un indépendant local à 150 € (3 pages). IL4N : 290 € (261 € en offre) + 100 €/an. **Ne pas se battre sur le prix : se démarquer par la qualité, la preuve réelle, la gestion à l'année et la proximité.** Le site doit sembler sérieux malgré un prix bas : réalisations visibles, périmètre clair.

## 6. Journal des projets
| Projet | Ce qui a plu | À corriger | Temps |
|---|---|---|---|
| Démos restaurant / coiffeur / artisan | à compléter | à compléter | à compléter |
| Alex Pellegrino (site de commande) | à compléter | à compléter | à compléter |
| Terrassier (audit) | — | voir section 1 | — |
