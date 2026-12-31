# Site IL4N (refonte du 23/12/2026)
> **Ancienne version, gardée pour mémoire.** **Ne plus déposer `site/`** : le site en ligne est `site-luxe/`, sur https://il4n.fr.
Dossier `site/` **complet** : à déposer en entier sur Netlify (Deploys > glisser-déposer). Il remplace tout le site.
- Aperçu avec le nom du prospect : `https://il4nstudio.netlify.app/?nom=Chez%20Nine&metier=restaurant` (restaurant, coiffure, artisan, boutique, bienetre, evenement).
- L'offre de fin d'année s'arrête toute seule le 31/12/2026 à minuit (`app.js`, ligne `const promo`).
- Changer un prix : dans `index.html`, `data-prix` ET le chiffre affiché, puis `llms.txt`.
- Formulaire : Netlify Forms `demande-flyer` (même nom qu'avant). Faire un envoi d'essai après la mise en ligne.
- Retour arrière : Netlify > Deploys > ancien déploiement > Publish deploy.
- Couleurs : ajouter `&encre=2` ou `&encre=3` au lien. Chaque demande de devis contient le lien de l'aperçu du client (`apercu`).
- La rue (`#rue`) : les étiquettes ajoutent à la commande ; leurs prix sont dans `index.html` (`data-prix`, `data-promo`).
- Identité : noir #111018, crème #fffdf8, doré #d6a96a (couleurs du logo), violet #674acc pour les boutons. Le point doré du logo termine les grands titres (`<i class="pt">`).
- Partie `#ilan` : pas de photo pour l'instant (à fournir par Ilan). L'avis LuZo Head Spa vient de sa capture Google ; vérifier qu'il est toujours en ligne avant la mise en ligne.
- `il4n.vcf` : fiche contact à enregistrer. `404.html` : page introuvable. La rue passe toute seule en version soir de 18 h à 7 h.
- `anime.js` : tout le mouvement (point doré qui traverse la page, flyer et site qui volent jusqu'à la rue, rue qui se déplie, feuille qui suit la souris, point qui file vers la commande). Sans ce fichier, ou si le visiteur demande moins d'animations, le site reste complet et fixe.
- Réalisations : dépliant LUZO en 3D (découpé dans les deux images `depliant-head-spa-*`), carte recto/verso, loupe « compte-fils » à la souris. Chat, lampadaire, hirondelles et lavande sont dans le dessin de la rue.
- Exemples (commerces imaginaires) : images `realisations/exemple-*.webp`, dessinées par `visuel/exemples-site/dessiner.py` puis `capturer.js`. Les anciennes sont dans `visuel/exemples-site/anciens/`.
- Ouverture (`.choc`) : affiche plein écran au nom du visiteur. Un grand dessin par métier dans `app.js` (`AFFICHES`), qui suit les couleurs choisies. À l'arrivée, six métiers défilent en 4 s, puis s'arrêtent ; un geste les coupe. Avec un lien `?nom=…&metier=…`, le nom du prospect s'affiche tout de suite, sans défilé. La partie contact reprend son nom et ses couleurs.
- Vente : `CONSEILS` dans `app.js` = la commande conseillée par métier (prix lus dans la page). Boutons au nom du visiteur, SMS prérempli sur téléphone, message de secours si l'envoi échoue. Bouton Pause (`.fige`) dans l'affiche et le pied de page : obligatoire, ne pas l'enlever.
- Détails : `MIN` et `FLY` dans le générateur = petits dessins des produits, qui prennent les couleurs du métier choisi (`#mm`). `DETAILS` dans `app.js` = objets autour du nom géant (ciseaux, truelle, abeille…). Le Ventoux du pied de page est `.ventoux`. « Imprimer ce bon » imprime seulement le bon (`.que-bon`). Avant d'ajouter une classe CSS, vérifier qu'elle n'existe pas déjà.
- Exemples au nom du visiteur : `PRECIS` dans `app.js` = 13 métiers reconnus dans le nom (pizzeria, japonais, café, barbier, garage, plombier, électricien, paysagiste, menuisier, boulangerie, fleuriste, toilettage, cave à vins), chacun avec son dessin, sa phrase et son bouton ; `FAMILLES` = mots qui donnent seulement la famille. Le métier cliqué à la main garde le dernier mot. Lien prospect : ajouter `&ville=Carpentras`. « En grand » (`.loupe`) agrandit la pièce avec son prix.
