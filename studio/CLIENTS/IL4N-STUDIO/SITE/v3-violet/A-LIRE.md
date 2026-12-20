# Variante violette (16/12)
Copie de v2 avec la palette noir + violet demandée par Ilan (réf. capture Dribbble « MuktaAgency », seulement les couleurs).
Noir #07060a · fond #0b0910 · cartes #14101c · violet bouton #8c2ad1 · violet texte #b860ff · lavande #d9a8ff.
Le point du logo reste or (#d6a96a) : ne pas le changer sans accord. verif_site 98/100.

## Animations uniques (16/12)
- Moment signature (dossier §1) : section `#demo`, on choisit un métier → un téléphone construit le site (barre, photo, nom tapé, prix, bouton, « En ligne »). 5 métiers imaginaires étiquetés « Exemple ». Défile seul toutes les 5 s jusqu au premier toucher ; flèches clavier ; relief 3D à la souris.
- Prix comptés jusqu au vrai montant (lu sur la page, donc 261 € pendant Noël, 290 € après).
- Tarifs en cascade, halo violet qui suit la souris + affiches en relief (ordinateur), bouton principal avec reflet régulier, effet ressort et aimant.
- Tout est coupé avec « réduire les animations ». verif 98/100, Lighthouse mobile 98/100/100/100.

## Page Blanche (20/12) · `page-blanche.html`
Page de vente des emplacements, même design que le site. **Non publiée** : `noindex`, formulaire en mode maquette (`data-maquette`, envoi simulé).
- Prix = ceux d'Ilan : Petit 10 €/an, Moyen 40 €/an, Grand 100 €/an ; Bandeau 190 €/an. Pas de TVA (art. 293 B du CGI, écrit sur la page). Modifiables dans le script (`PRIX`). Prix de lancement garanti au premier renouvellement (écrit sur la page).
- Vrais annonceurs : `annonceurs.json` → `{"annonceurs":[{"id":"cafe-du-coin","zone":5,"nom":"…","logo":"annonceurs/cafe.png","lien":"https://…","fondateur":true,"une":false,"debut":"2027-01-10","contact":"…"}]}` (`zone` = numéro de la case ; `lien` en https obligatoire). Logos : dossier `annonceurs/`.
- Compteur de clics : `netlify/functions` (`/go/<id>`, `/stats?cle=…`). Il faut : déploiement par Git ou CLI Netlify, variable `STATS_KEY` dans Netlify, puis `SUIVI_CLICS=true` dans la page. Tant que ce n'est pas fait, les logos ouvrent directement le lien.
- Avant mise en ligne : retirer `noindex`, retirer `data-maquette`, ajouter la page au `sitemap.xml`, relancer `verif_site.cjs --en-ligne`, adapter mentions légales / CGU (vente d'emplacements publicitaires).
- Documents de vente : `../../MUR-PUB/TECHNIQUES-VENTE.md`, `POSTS-QUOTIDIENS.md`, script `suivi.py`.
- **Crédits Netlify (plan gratuit) :** chaque déploiement en consomme ; au-delà du quota le projet est suspendu jusqu'à la fin du mois, **site principal compris** (chiffres à vérifier sur netlify.com/pricing, les sources divergent). Regrouper les ajouts d'annonceurs en un seul déploiement. L'annonceur « à la une » tourne seul : aucun déploiement quotidien.
- Facture : `../../MUR-PUB/MODELE-FACTURE.md`. Test de vente : `../../MUR-PUB/TEST-7-JOURS.md`.


### Mise à jour 20/12 · page unique
La page est maintenant une seule immense feuille blanche de 41 cases (2 grilles), avec au milieu : explications, prix, formulaire, bloc « Payer » (`PAIEMENT` à renseigner). Case de test : n° 12, il4n Studio (`annonceurs.json`). Voir `../../MUR-PUB/FONCTIONNEMENT.md`.

> 20/12 (suite) : la Page Blanche a quitté ce dossier. Elle vit dans `../../PAGE-BLANCHE-WEB/` (autonome, Cloudflare Pages). Les fonctions `/go` et `/stats` ci-dessus ne sont plus utilisées par elle.
