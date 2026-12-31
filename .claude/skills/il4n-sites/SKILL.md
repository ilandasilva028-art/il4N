---
name: il4n-sites
description: Créer une maquette ou un site client unique, animé et qui fait appeler. Pour site, maquette, page d'accueil, mise en ligne.
---
# Sites
**Charger d'abord `il4n-unique`** (carnet de matière, liste noire). Charger aussi `il4n-maison`. Lire : `docs/TECHNIQUES-SITES.md` (idée, dessin, mouvement, pièges), `docs/NOUVEAU-CLIENT.md`.

1. Fiche client : vrais prix, horaires, couleurs de l'enseigne. Manque = « à compléter ».
2. Idée « c'est celui où… » : un objet du métier + la question du client + un geste. Cacher le nom : si ça va ailleurs, recommencer.
3. Haut de page sur téléphone, montré à Ilan avant la suite.
4. 4 blocs forts (5 écrans de téléphone), un dessin propre à chacun, pied de page en scène, un seul bouton partout.
5. `node outils/controle-site/controle.js <dossier>` jusqu'à 0 RATÉ, puis regarder `planche.png` ; refaire la partie la plus faible ; 5 touches rapides sur le geste.
6. Vendre : en 10 s, métier, ville, téléphone, horaires, bouton. Preuves vraies seulement (`docs/CONVERSION-SITES.md`).
7. Mise en ligne : accord d'Ilan, dossier COMPLET (Netlify remplace tout), `docs/CHECKLIST-MISE-EN-LIGNE.md`, formulaire envoyé ET reçu.
2 Mo au plus, lisible sans animation ni JavaScript. Photo, logo, avis d'un client : pas dans le dépôt public sans accord.

## Bibliothèque d'Ilan (30/12/2026) : à ouvrir pour CHAQUE site client
Ordre : 1. `references/metiers-8.md`, le métier du client (fait décisif, 6 techniques, pièges) · 2. `references/techniques-36.md`, seulement les 6 numéros choisis · 3. `references/veille-et-checklist.md`, note sur 10 avant de montrer, **8 au moins** · au besoin `references/seo-performance-accessibilite.md` et `references/methode-complete.md`.
- **Premier écran** : qui, où, fait décisif, prix, une preuve datée, un seul bouton.
- **Longueur** : 4 blocs, 5 écrans de téléphone pour une page de commerce. Plus long = accord d'Ilan (son site à lui montre ses créations, il est plus long). Remplace « 5 à 7 parties ».
- **Demande en 3 questions**, une à la fois : besoin, quand, numéro à la fin. Sans JavaScript, tout reste visible. Exemple qui marche : `site-luxe/` (formulaire). Piège mesuré : un champ `required` caché bloque « Continuer » → `noValidate`, puis `reportValidity()` à la fin.
- **Prix en tableau** : nom, une ligne de détail, prix aligné à droite ; 3 groupes au plus. **Avis** : un seul en grand, à côté du travail livré, avec la source et le mois.
- **Lisible** : texte 17 px, touches 44 px, 320 et 390 px sans débordement, 0 erreur axe-core.
- **Mouvement sans secousse** : changer la taille avec `scale()`, jamais avec largeur et hauteur (mesuré : 0,12 → moins de 0,1).
- Aucun faux avis, même marqué « exemple ». Aucun gain promis. Preuve = 1 à 2 effets, pas les 13.
- Techniques différentes d'un client à l'autre : noter les numéros utilisés dans `agents/memoire/sites.md`.

## Niveau « professionnel » (tous obligatoires)
- **Caractère** : 2 polices choisies d'après l'enseigne (jamais celles de la liste noire pour un titre), échelle contrastée, 45 à 70 signes par ligne.
- **Couleur** : 1 dominante du commerce, 1 accent réservé à l'action, contraste 4,5:1 mesuré.
- **Composition** : chaque partie a sa propre mise en page ; jamais deux parties bâties pareil.
- **Dessin** : SVG du fond vers l'avant (ciel, mur, objet, ombre, reflet, détail drôle), 80 formes et plus pour la scène principale.
- **Geste** : souris, doigt, clavier ; 100 à 300 ms ; le résultat remplit le bouton.
- **Vérité** : prix, horaires, adresse, qui est derrière, sinon « à compléter ».
- **Technique** : titre + description + données structurées, mentions légales, confidentialité, formulaire testé, 404, 2 Mo, Lighthouse mobile ≥ 90.
Exemple à ouvrir avant de coder : le site de la table ci-dessus le plus proche du métier, pour le niveau, pas pour le dessin.

## Se faire trouver sur Google (fait en même temps que le dessin, jamais après)
Nom, téléphone et horaires identiques sur la fiche Google, le site et les données structurées. Catégorie de la fiche : la plus précise, le moins possible (aide officielle Google). Ne jamais vendre un « fichier spécial pour l'IA » : Google dit qu'il n'en faut pas.
1. **Une phrase de recherche** choisie avant de coder : « métier + ville » comme le dit un client (« onglerie Vedène »). Titre : `Métier à Ville | Nom, service phare` (60 signes), un seul H1, description 150 signes qui donne envie de réserver.
2. **Du vrai texte dans la page** : noms des services, ville, horaires lisibles sans JavaScript, jamais dans une image ni créés seulement par le code.
3. **Données structurées** : le type le plus précis (`NailSalon`, `Bakery`, `DaySpa`, `Restaurant`, jamais `LocalBusiness` par paresse), faits confirmés seulement, aucune note Google recopiée. Vérifier avec le test des résultats enrichis.
4. **Même nom, adresse, téléphone, horaires** au signe près que sur la fiche Google. Dire au client que la fiche compte autant que le site : catégorie principale juste, horaires tenus à jour, adresse visible, avis récents (jamais payés).
5. Mise en ligne : canonical, sitemap, robots ouvert, `noindex` retiré, Search Console, 404.
6. Ne jamais promettre une place sur Google. Une ville = une page seulement s'il y a quelque chose de vrai à dire dessus.
Sources : https://developers.google.com/search/docs/appearance/structured-data/local-business · enquête d'experts, pas une preuve : https://whitespark.ca/local-search-ranking-factors

## Haut de gamme (demande d'Ilan du 30/12/2026 : « plus luxueux », « toujours avec des animations », son site actuel est « trop enfantin »)
- **Le luxe, c'est la matière et le vide** : papier, encre, métal, tissu, lumière rasante ; une seule chose par écran ; de grandes marges décidées, jamais du vide oublié.
- **Peu de couleurs, une rare** : elle sert à l'action et à un détail, jamais au décor. Ni noir et or, ni crème et serif par réflexe.
- **Lettre** : un caractère à fort contraste très grand, un texte courant sobre ; chiffres alignés, vraies apostrophes, aucune majuscule criarde.
- **Mouvement lent et précis** : une chose bouge à la fois, longue fin de course (0,8 à 1,4 s), rien qui rebondit, pas de confettis, pas de personnage rigolo. L'effet montre un savoir-faire (gaufrage, dorure, pliage, coupe).
- **Enfantin = à enlever** : contour noir épais, aplats vifs, étiquettes de prix en étoile, dessins de dessin animé, tout qui bouge ensemble.
- Le prix reste visible et simple : haut de gamme ne veut pas dire flou.

## Un seul bouton
Test des 5 secondes : quelqu'un qui ne connaît pas dit ce que c'est et pourquoi ça compte. Le bouton dit ce qu'on obtient (« Voir mon exemple »), jamais « En savoir plus ».
Un verbe du client (« Prendre rendez-vous », « Commander »), le même partout : haut de page, après l'offre, après les preuves, avant la fin, fixe en bas sur téléphone (caché quand un autre est visible). Trois questions au plus avant la confirmation, erreurs en mots simples, récapitulatif visible.

## Le waouh qui sert (retours d'Ilan du 30/12/2026)
- **Zéro jeu à apprendre.** Vernir des ongles à la main : « les gens vont pas l'utiliser ». Le geste doit être celui qu'ils font déjà : défiler, toucher une photo, envoyer une capture.
- **Ses vraies photos dès la première version**, jamais des photos de banque sauf l'accueil. Les demander, ou les prendre sur ses pages publiques et les faire valider.
- **Une scène forte juste après l'accueil** : l'objet du métier découpé dans la vraie photo, qui vole puis se pose à sa place en défilant, la couleur de la page changeant avec lui. Le bouton de la scène emporte la photo dans la commande (« Je veux la même »).
- Aucune partie ne redescend : chaque partie a son idée, sinon on l'enlève.

## Réservation : pièges trouvés le 30/12/2026 (onglerie)
Tester à 360×640 et 390×664 (barres du navigateur), pas seulement 390×844. L'erreur s'affiche dans la barre collée du bas et le champ fautif prend le curseur. Une demande abandonnée ne suit pas la suivante, mais la photo donnée par la cliente, si. Un prix vu sur une photo et le prix affiché doivent être le même. Jours fériés fermés.

## La demande est une scène, pas un formulaire (essai retoucheuse, 30/12/2026 : 7,5 puis 8,1)
- **Chaque réponse fait avancer l'objet du métier** : la couture avance d'une épingle. Une seule valeur pilote tout le dessin, donc rien ne se désaccorde.
- Un titre ne passe jamais sous un objet qui bouge : il a sa place à lui.
- **La fin dit ce qui s'est passé, sans défiler** : le titre change (« Ourlet fini. »), une ligne au-dessus du récapitulatif, l'objet choisi en grand à la place du vide.
- Bouton « Continuer » visible sans défiler à 1366×768, même avec l'option ouverte.

## Aller vite et consommer peu
- Rendez-vous : `outils/moteur-reservation/moteur.js` (testé, `node outils/moteur-reservation/test.js`). On ne réécrit que l'habillage.
- Photos : banque gratuite, une planche-contact regardée une fois, WebP, crédit dans les mentions. Écarter toute main ou visage d'enfant.
- Écrire la page entière d'un coup, une planche ordinateur + une planche téléphone, corriger en un seul passage, tester en un seul script.
- Livrer : lien privé, un fichier unique sans internet, la liste de ce qui manque.

## Appris dans les dossiers d'Ilan (30/12/2026)
- Avant une maquette, chercher ce qui existe déjà pour ce client : mails, site d'essai, photos reçues.

**Être cité par les IA** (ChatGPT et autres) : métier, ville et prix écrits en clair dans la page, mêmes nom et téléphone partout, avis réels, `llms.txt`. On le fait, on ne promet jamais d'y apparaître.

## Score : 8,2 sur 10
Jugé par le Gardien le 30/12/2026 sur : site d'une retoucheuse imaginaire. Passages : 7,5 puis 8,1 puis 8,2.
