# Modèles de sites prêts : artisan · commerce · barbier · restaurant · boulangerie · beauté
Le plus long est fait. Il reste à donner **l'identité du client**.

## Ce que le modèle contient déjà (source : `docs/CONVERSION-SITES.md`)
Accueil « métier + ville + action » · bouton principal + téléphone cliquable + barre d'appel fixe sur mobile · services/prix · preuve (réalisations, avis, bouton avis Google, garanties pour l'artisan) · 3 étapes « comment ça se passe » · adresse, horaires, lien carte · FAQ des vraies objections du métier · formulaire Netlify (anti-spam, page de remerciement, photos pour l'artisan) · mentions légales + confidentialité · SEO (title, description, JSON-LD LocalBusiness, robots, sitemap, favicon, image de partage auto 1200×630, balises Open Graph/Twitter, JSON-LD au bon type par métier + horaires) · page 404 · en-têtes de sécurité Netlify (`_headers`) · lien « Aller au contenu » · polices hébergées · accessibilité (focus visible, zones ≥ 44 px, reduced-motion).

## Design (mis à jour 11/12/2026, repris des démos bistrot/coiffeur/maçon)
- **3 accueils différents** : artisan (fond sombre, titre condensé en majuscules, illustration de chantier, bande de sécurité), commerce (crème et vert, titres Fraunces, illustration de boutique, bord festonné), barbier (noir et or, Cormorant italique, cadre en arche), restaurant (crème et bordeaux, « Réserver une table », FAQ allergènes), boulangerie (crème et brun, « Commander », bord festonné), beauté/coiffure (rose poudré et prune, cadre en arche, « Prendre rendez-vous »).
- **Alias acceptés** : vendeur/boutique → commerce ; bistrot/pizzeria/snack → restaurant ; pâtisserie → boulangerie ; coiffeur/coiffure/esthétique/salon → beauté.
- **Photo du client** : champ `photo_accueil` (sinon illustration). Autres champs facultatifs : `logo`, `badge` (une offre vraie), `bandeau`, `cta_libelle`, `reservation_url`, `og_image` (sinon générée), `ld_type`, `services[].categorie` (regroupe la carte).
- **Logo** généré depuis le nom (initiales) en attendant le vrai.
- **Icônes** par métier, listes de prix avec points de conduite (commerce, barbier), étapes reliées, sections numérotées, sections claires/sombres en alternance.
- **Animations légères** à l'apparition, désactivées avec `prefers-reduced-motion` ; sans JavaScript tout reste visible.
- **Polices libres hébergées** (SIL OFL), seulement celles du métier choisi. Aperçus : `modeles/apercus/`.

## Sites uniques (12/12/2026)
- **3 mises en page d'accueil** : `split` (texte + visuel côte à côte), `plein` (photo ou illustration en grand fond, texte par-dessus ; sur mobile la photo passe sous le texte), `centre` (titre centré, visuel dessous). Champ `variante_accueil` ; vide = choisie automatiquement d'après le nom du client, donc deux clients du même métier n'ont pas le même accueil.
- **Accroche du client** (`accroche`) en grand titre ; « Métier à Ville » reste dans le surtitre, le titre de page et Google.
- **Effets repris de la maquette cinématique** (`demos/cinematique/`) : titre qui apparaît mot par mot, lumière qui suit la souris, grain (ordinateur seulement), en-tête en verre dépoli, reflet sur les cartes, bandeau défilant avec les **vrais** services et communes du client (rien d'inventé ; absent s'il y a moins de 3 éléments). Tout est coupé si le visiteur a réduit les animations.
- **Photos compressées automatiquement** (`photo_accueil`, `realisations[].photo`) : copiées dans `assets/`, ≤ 1600 px, JPEG. Mesuré : photo de 372 Ko → vitesse mobile 88 ; compressée → 97.
- Ce qui rend un site vraiment unique reste **le contenu du client** : ses photos, son accroche, ses couleurs/logo (`couleurs`, `logo`), ses services. Voir `docs/AGENT-ARTISTIQUE-SITES.md` § Unicité.

## Identité de marque pour chaque client (12/12/2026)
Chaque génération crée aussi un dossier **`<sortie>-marque/`** (à remettre au client, **pas à déployer**) :
- **Palette propre au client** : ses couleurs s'il en donne (`couleurs`, les sections sombres sont dérivées de sa couleur principale), sinon la palette du métier décalée de 0/±10/±20° selon son nom. Contraste ≥ 4,5 corrigé automatiquement. Le site utilise la même palette.
- **Logo vectorisé** (texte converti en tracés, s'ouvre sans la police) : `logo-principal`, `logo-negatif`, `logo-noir` (une couleur), `logo-empile`, `monogramme`, `monogramme-negatif`, en **SVG + PNG** transparents. Le monogramme sert aussi de logo du site et de favicon.
- **Charte graphique** `charte.html` + `charte.pdf` (A4, 5 pages) : couverture, logo et zone de protection, couleurs (HEX, RVB, CMJN approx., contrastes), typographie, icônes, exemples (carte de visite, post, avatar), à faire / à éviter.
- Rien n'est inventé : nom, métier, ville, coordonnées viennent de la fiche ; le reste est « à compléter ». Logo et couleurs à **faire valider par le client** (ligne ajoutée dans `A_COMPLETER.md`). Si le client a déjà un logo (`logo`), on garde le sien.
- Code : `modeles/marque.py` (palette, logo, charte) et `modeles/marque-export.js` (PNG + PDF, nécessite node + Playwright). Exemple : `modeles/apercus/marque-exemple/`.

## Style de maquette
Champ `style` : marin, bistrot, braise, ondine, poudre, boutique, fournil (vide = style du métier). Tableau de choix : `docs/NOUVEAU-CLIENT.md`.

## Utiliser un modèle (3 étapes)
1. Copier `modeles/<type>/identite.json` (artisan, commerce, barbier, restaurant, boulangerie, beaute) et le remplir **avec des informations vraies fournies par le client**. Vide = « à compléter » jaune visible sur le site. Rien n'est inventé.
2. Générer : `python3 modeles/generer.py identite-client.json sortie/`
3. Lire `sortie/A_COMPLETER.md`, compléter, régénérer. Livraison : `python3 modeles/generer.py identite-client.json sortie/ --livraison` (refuse tant qu'il reste un « à compléter »).

Avant le glisser-déposer Netlify : **supprimer `A_COMPLETER.md`** du dossier, déposer le dossier COMPLET, tester le formulaire en vrai, relire le rendu à 390 px et 1280 px, remplir la grille `docs/CONVERSION-SITES.md` §8. Rien n'est déployé sans l'accord d'Ilan.

## Contrôle qualité (fait, à refaire sur chaque site livré)
`node modeles/qa.js sortie/` : erreurs console, débordement à 390 px, 1 seul h1, alt, ancres et fichiers liés, zones tactiles ≥ 44 px, contraste ≥ 4,5, formulaire Netlify (name, data-netlify, honeypot, form-name), JSON-LD valide.
Mesuré le 11/12/2026 sur les 6 modèles remplis avec une identité d'essai, Lighthouse mobile (simulé) : **Performance 98-99 · Accessibilité 100 · Bonnes pratiques 100 · SEO 100** (polices WOFF2 légères, un seul jeu par métier). Le générateur avertit si une couleur d'identité a un contraste < 4,5.
Les scores sont ceux du modèle avec contenu d'essai : à remesurer avec les vraies photos du client (≤ 200 Ko chacune).

## À faire à la main (pas dans le générateur)
Photos réelles (6 à 10, accord du client), vrais avis, Place ID Google, assurance (artisan), logo du client si il en a un. Couleurs : champ `couleurs` de l'identité (sinon palette du modèle).

## Limites connues
Une seule page + mentions/confidentialité/merci. Pas de panier ni de réservation en ligne intégrée (lien externe possible via `reservation_url`). Le médiateur de la consommation et l'adresse de l'hébergeur sont à vérifier. Modèle testé : génération sans erreur console, pas de débordement à 390 px ; **le formulaire n'a pas été testé en ligne** : aucun déploiement possible depuis cette session (Netlify non connecté). Test à faire au premier déploiement : demande avec photo, réception de l'e-mail de notification.

## Fonctionnalités par métier (automatiques, sans supplément)
- **Ouvert maintenant** : badge calculé sur les horaires de la fiche (heure de Paris). Jour non renseigné = pas de badge.
- **WhatsApp** : champ `whatsapp` (seulement si le client l'utilise) → bouton accueil, contact et barre mobile.
- **Formulaire adapté** : artisan = prestation + commune + photos ; restaurant = date, heure, personnes ; boulangerie = jour de retrait ; coiffeur/beauté = prestation + date ; commerce = prestation.
- **Avant / après** : réalisation avec `avant` + `photo` → curseur de comparaison.
- **Menu du jour** (restaurant) : `menu_du_jour` {titre, date, plats, prix} → carte en tête de « La carte ».
- **Lien de réservation** (Planity, TheFork…) : `reservation_url` → bouton principal + barre mobile.
- **Carte feuilletable** (restaurant, ≥ 2 catégories dans `services[].categorie`) : une page par catégorie, onglets, flèches, glisser au doigt, clavier ; sans JavaScript toutes les pages s'affichent l'une sous l'autre.
- **Chiffres qui comptent** : champ `chiffres` (vrais chiffres du client, 2 minimum) ; décompte au défilement, chiffre final direct sans animation.
- **Scène animée par métier** (boulangerie : four, flamme, vapeur ; barbier : enseigne, ciseaux) à la place de l'illustration générique quand il n'y a pas de photo ; animée seulement ordinateur + mouvement autorisé. Autres types : illustration fixe pour l'instant.
- **Style du titre** : `accroche` avec `*mots*` en valeur ; `decoupe: "oblique"` (accueil en biais, cadre photo oblique). Facultatifs.
- **Contraste sur photo** : `node modeles/qa-contraste-hero.js /chemin/absolu/site` mesure le contraste réel du texte d'accueil sur la photo (7 largeurs). À lancer quand `photo_accueil` est fournie. Seuil visé 4,5.

## Prérequis du générateur
`pip install fonttools brotli` avant `python3 modeles/generer.py` (sinon plantage dans `marque.py`).
