# Audit du site — Le Terrassier du Ventoux (leterrassierduventoux.com)
Audit du 09/12/2026, fait sur le **code source de la page d'accueil** (HTML complet lu) et sur 6 fichiers du site (robots.txt, sitemap.xml, llms.txt, og-image.png, favicon.svg, dossier photos). **Non testés** : rendu visuel, animations, vitesse, affichage mobile, envoi réel du formulaire. À vérifier à l'écran avant le RDV.

## Verdict
Le site est déjà **solide techniquement** (SEO, mentions légales, formulaire détaillé). Il ne faut pas lui vendre une refonte. Ce qui manque, c'est la **preuve** : vraies photos, vraie carte, avis, garanties. C'est exactement ce que tu as vu.

## Ce qui est bien (à ne pas casser, à lui dire)
- Titre et description Google par page, ville et téléphone inclus, balise canonique, aperçu de partage (Open Graph).
- Données structurées (type « entreprise de travaux », zone desservie, FAQ), robots.txt, sitemap.xml et llms.txt présents.
- Mentions légales complètes (société, siège, SIREN/SIRET, TVA, hébergeur, données personnelles, cookies).
- 9 services, matériel détaillé, 5 étapes, FAQ « Avant de creuser », calculateur de volume, horaires (lun.–ven. 7 h 30–18 h, samedi sur rendez-vous).
- Formulaire de devis en plusieurs étapes avec photos jointes ; barre mobile « téléphone + devis gratuit » ; respect de `prefers-reduced-motion`.

## Ce qu'il faut améliorer (par priorité)
| # | Constat vérifié | Amélioration |
|---|---|---|
| 1 | **Réalisations = 6 « exemples » illustrés** (dessins SVG, étiquette « Exemple », `photo: ""`). Le code dit lui-même : « Pour publier vos vrais chantiers… ». Le dossier `/photos/` n'existe pas (404). Lieux, durées et détails précis (Aubignan 8 jours, Monteux, Bédoin…) | Vraies photos de vrais chantiers : avant/pendant/après, commune, type de travaux, durée. 6 à 12 réalisations. Accord du client avant publication. **Ne pas garder des fiches inventées présentées comme réelles.** |
| 2 | **Carte = schéma SVG** (3 cercles 15/30/45 km, villes dessinées), pas de vraie carte | Vraie carte Google Maps ou OpenStreetMap avec la zone et le siège (Sarrians), lien « Itinéraire ». |
| 3 | **Aucun avis** (0 mention d'avis ni de témoignages ; pas de note dans les données structurées). Seul lien externe : page Facebook | Bouton « Laisser un avis Google » + lien vers la fiche Google. Avis réels uniquement, sans incitation. Ne pas ajouter de note (étoiles) sans vrais avis. |
| 4 | **Aucune mention d'assurance / garantie / décennale** | Section « Garanties et assurances » si il les a (à compléter avec lui). |
| 5 | **Pas d'e-mail affiché** (téléphone + formulaire + Facebook seulement) | Ajouter une adresse e-mail pro. |
| 6 | **Formulaire à tester** : le code n'affiche pas l'attribut Netlify habituel (`data-netlify`) | Envoyer une demande de test ; vérifier qu'elle arrive et que l'envoi de photos marche. |
| 7 | **Pas de médiateur de la consommation** dans les mentions | À vérifier avec lui (obligation pour les ventes aux particuliers) : ne rien affirmer avant vérification. |
| 8 | **Polices Google Fonts chargées depuis Google** | Héberger les polices sur le site (confidentialité, vitesse). Détail technique, faible priorité. |
| 9 | Pas de lien « aller au contenu » (accessibilité) | À ajouter ; vérifier contrastes et textes alternatifs des images. |
| 10 | Pas de fiche Google Business constatée ici | Vérifier qu'elle existe ; sinon la créer (visibilité locale + avis). |

## Questions à lui poser au RDV
Qui a créé le site et qui l'héberge (Netlify) ? Qui a les accès ? A-t-il de vrais chantiers en photos ? Une fiche Google ? Des avis clients ? Une assurance décennale ? Quel est son objectif (plus de devis, plus de chantiers, d'autres secteurs) ?

## Ce que tu peux lui proposer (sans prix inventé)
- **Formule A (gestion 100 €/an, 90 € la 1re année en offre)** : mises à jour, hébergement, galerie, avis.
- **Travaux ponctuels sur devis** : vraie galerie photos, vraie carte, bouton avis, section garanties. Prix à décider par Ilan après le RDV.
- Accroche : « Votre site est beau et rapide. Pour qu'un client vous appelle, il lui faut de la preuve : vos chantiers, votre zone sur une vraie carte, vos avis. »

## Limites de cet audit
Constats tirés du code et de 6 fichiers. Je n'ai pas vu le rendu à l'écran, ni testé le formulaire, la vitesse ou le mobile. Les autres pages du site, s'il y en a, n'ont pas été lues (c'est un site d'une seule page).
