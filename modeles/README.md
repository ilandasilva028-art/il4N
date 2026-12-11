# Modèles de sites prêts : artisan · commerce (vendeur) · barbier
Le plus long est fait. Il reste à donner **l'identité du client**.

## Ce que le modèle contient déjà (source : `docs/CONVERSION-SITES.md`)
Accueil « métier + ville + action » · bouton principal + téléphone cliquable + barre d'appel fixe sur mobile · services/prix · preuve (réalisations, avis, bouton avis Google, garanties pour l'artisan) · 3 étapes « comment ça se passe » · adresse, horaires, lien carte · FAQ des vraies objections du métier · formulaire Netlify (anti-spam, page de remerciement, photos pour l'artisan) · mentions légales + confidentialité · SEO (title, description, JSON-LD LocalBusiness, robots, sitemap, favicon) · polices hébergées · accessibilité (focus visible, zones ≥ 44 px, reduced-motion).

## Utiliser un modèle (3 étapes)
1. Copier `modeles/<type>/identite.json` (artisan, commerce, barbier) et le remplir **avec des informations vraies fournies par le client**. Vide = « à compléter » jaune visible sur le site. Rien n'est inventé.
2. Générer : `python3 modeles/generer.py identite-client.json sortie/`
3. Lire `sortie/A_COMPLETER.md`, compléter, régénérer. Livraison : `python3 modeles/generer.py identite-client.json sortie/ --livraison` (refuse tant qu'il reste un « à compléter »).

Avant le glisser-déposer Netlify : **supprimer `A_COMPLETER.md`** du dossier, déposer le dossier COMPLET, tester le formulaire en vrai, relire le rendu à 390 px et 1280 px, remplir la grille `docs/CONVERSION-SITES.md` §8. Rien n'est déployé sans l'accord d'Ilan.

## À faire à la main (pas dans le générateur)
Photos réelles (6 à 10, accord du client), vrais avis, Place ID Google, assurance (artisan), image de partage 1200×630, logo du client si il en a un. Couleurs : champ `couleurs` de l'identité (sinon palette du modèle).

## Limites connues
Une seule page + mentions/confidentialité/merci. Pas de panier ni de réservation en ligne intégrée (lien externe possible via `reservation_url`). Le médiateur de la consommation et l'adresse de l'hébergeur sont à vérifier. Modèle testé : génération sans erreur console, pas de débordement à 390 px ; formulaire non testé en ligne.
