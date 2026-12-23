# Site IL4N (refonte du 23/12/2026)
Dossier **complet** : à déposer en entier sur Netlify (Deploys > glisser-déposer). Il remplace tout le site.
- Aperçu avec le nom du prospect : `https://il4nstudio.netlify.app/?nom=Chez%20Nine&metier=restaurant` (restaurant, coiffure, artisan, boutique, bienetre, evenement).
- L'offre de fin d'année s'arrête toute seule le 31/12/2026 à minuit (`app.js`, ligne `const promo`).
- Changer un prix : dans `index.html`, `data-prix` ET le chiffre affiché, puis `llms.txt`.
- Formulaire : Netlify Forms `demande-flyer` (même nom qu'avant). Faire un envoi d'essai après la mise en ligne.
- Retour arrière : Netlify > Deploys > ancien déploiement > Publish deploy.
- Couleurs : ajouter `&encre=2` ou `&encre=3` au lien. Chaque demande de devis contient le lien de l'aperçu du client (`apercu`).
- La rue (`#rue`) : les étiquettes ajoutent à la commande ; leurs prix sont dans `index.html` (`data-prix`, `data-promo`).
