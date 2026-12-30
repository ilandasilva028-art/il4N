---
name: il4n-sites
description: Créer une maquette ou un site client unique, animé et qui fait appeler. Pour site, maquette, page d'accueil, mise en ligne.
---
# Sites
**Charger d'abord `il4n-unique`** (carnet de matière, liste noire). Charger aussi `il4n-maison`. Lire : `docs/TECHNIQUES-SITES.md` (idée, dessin, mouvement, pièges), `docs/NOUVEAU-CLIENT.md`.

1. Fiche client : vrais prix, horaires, couleurs de l'enseigne. Manque = « à compléter ».
2. Idée « c'est celui où… » : un objet du métier + la question du client + un geste. Cacher le nom : si ça va ailleurs, recommencer.
3. Haut de page sur téléphone, montré à Ilan avant la suite.
4. 5 à 7 parties, un dessin propre à chacune, pied de page en scène, un seul bouton partout.
5. `node outils/controle-site/controle.js <dossier>` jusqu'à 0 RATÉ, puis regarder `planche.png` ; refaire la partie la plus faible ; 5 touches rapides sur le geste.
6. Vendre : en 10 s, métier, ville, téléphone, horaires, bouton. Preuves vraies seulement (`docs/CONVERSION-SITES.md`).
7. Mise en ligne : accord d'Ilan, dossier COMPLET (Netlify remplace tout), `docs/CHECKLIST-MISE-EN-LIGNE.md`, formulaire envoyé ET reçu.
2 Mo au plus, lisible sans animation ni JavaScript. Photo, logo, avis d'un client : pas dans le dépôt public sans accord.

## Niveau « professionnel » (tous obligatoires)
- **Caractère** : 2 polices choisies d'après l'enseigne (jamais celles de la liste noire pour un titre), échelle contrastée, 45 à 70 signes par ligne.
- **Couleur** : 1 dominante du commerce, 1 accent réservé à l'action, contraste 4,5:1 mesuré.
- **Composition** : chaque partie a sa propre mise en page ; jamais deux parties bâties pareil.
- **Dessin** : SVG du fond vers l'avant (ciel, mur, objet, ombre, reflet, détail drôle), 80 formes et plus pour la scène principale.
- **Geste** : souris, doigt, clavier ; 100 à 300 ms ; le résultat remplit le bouton.
- **Vérité** : prix, horaires, adresse, qui est derrière, sinon « à compléter ».
- **Technique** : titre + description + données structurées, mentions légales, confidentialité, formulaire testé, 404, 2 Mo, Lighthouse mobile ≥ 90.
Exemple à ouvrir avant de coder : le site de la table ci-dessus le plus proche du métier, pour le niveau, pas pour le dessin.
