---
name: il4n-sites
description: Créer une maquette ou un site client unique, animé et qui fait appeler. Pour site, maquette, page d'accueil, mise en ligne.
---
# Sites
**Charger d'abord `il4n-unique`** (carnet de matière, liste noire). Charger aussi `il4n-maison`. Lire : `docs/TECHNIQUES-SITES.md` (idée, dessin, mouvement, pièges), `docs/NOUVEAU-CLIENT.md`.

0. Brief rempli dans `briefs/` ? Sinon : `il4n-brief`. Exercice : écrire « commerce imaginaire ».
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

**Selon le besoin** : `references/lecons-ilan.md` (luxe, réservation, formulaire), `references/seo-performance-accessibilite.md` (Google).

## Le site qu'une IA ferait, et le nôtre
| Réflexe | Chez nous |
|---|---|
| Titre qui promet (« L'art du pain ») | ce qu'on demande au comptoir : « Pain chaud à 7 h et à 16 h » |
| Accueil, services, avis, contact, dans cet ordre | l'ordre de SES appels : la question la plus posée arrive en premier |
| Trois services de même taille | celui qui fait vivre la maison prend la place, les autres tiennent en une ligne |
| Un effet sur chaque partie | un geste fort, et une partie qui ne bouge pas du tout |
| Fond crème, lettres à empattements, doré | relire « Nos tics à nous » dans `il4n-unique` |
Avant de coder, écrire à Ilan : l'idée, **les deux qu'on a jetées**, et ce que ce site ne fera pas.
Les textes viennent de ses phrases à lui. Une phrase qu'il ne dirait pas à un client sort de la page.

## Toute maquette (demande d'Ilan, 01/01/2027 : « plus unique avec des animation et un vrai bon cta »)
1. **Une vraie scène animée** qui part du problème du client (la porte coince), pas un dessin à plat ni des réglages. Elle avance en défilant et finit sur le problème réglé.
2. **Le bouton est un objet du métier** qu'on actionne (la poignée s'abaisse), avec un verbe du client et l'effort annoncé (« 3 questions »).
3. **La demande continue la scène** : chaque réponse la fait avancer.
4. Sans animation ni JavaScript, la page dit la même chose. Images légères, 2 à 3 Mo au plus en tout.

## Un seul bouton
Test des 5 secondes : quelqu'un qui ne connaît pas dit ce que c'est et pourquoi ça compte. Le bouton dit ce qu'on obtient (« Voir mon exemple »), jamais « En savoir plus ».
Un verbe du client (« Prendre rendez-vous », « Commander »), le même partout : haut de page, après l'offre, après les preuves, avant la fin, fixe en bas sur téléphone (caché quand un autre est visible). Trois questions au plus avant la confirmation, erreurs en mots simples, récapitulatif visible.

## Le waouh qui sert (retours d'Ilan du 30/12/2026)
- **Zéro jeu à apprendre.** Vernir des ongles à la main : « les gens vont pas l'utiliser ». Le geste doit être celui qu'ils font déjà : défiler, toucher une photo, envoyer une capture.
- **Ses vraies photos dès la première version**, jamais des photos de banque sauf l'accueil. Les demander, ou les prendre sur ses pages publiques et les faire valider.
- **Une scène forte juste après l'accueil** : l'objet du métier découpé dans la vraie photo, qui vole puis se pose à sa place en défilant, la couleur de la page changeant avec lui. Le bouton de la scène emporte la photo dans la commande (« Je veux la même »).
- Aucune partie ne redescend : chaque partie a son idée, sinon on l'enlève.

## Appris dans les dossiers d'Ilan (30/12/2026)
- Avant une maquette, chercher ce qui existe déjà pour ce client : mails, site d'essai, photos reçues.

**Être cité par les IA** (ChatGPT et autres) : métier, ville et prix écrits en clair dans la page, mêmes nom et téléphone partout, avis réels, `llms.txt`. On le fait, on ne promet jamais d'y apparaître.

## Score : 8,2 sur 10
Jugé par le Gardien le 30/12/2026 sur : site d'une retoucheuse imaginaire. Passages : 7,5 puis 8,1 puis 8,2.
Texte changé le 31/12/2026 après cette note : à renoter sur un vrai travail.
