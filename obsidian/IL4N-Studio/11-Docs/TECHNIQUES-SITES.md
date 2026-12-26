# Comment on fabrique un site « à la il4n »
Tiré des sites qu'Ilan a gardés : le sien (`site/`), Bil's Hair, La Fabrique, Garcin, Gourmandises Pellegrino. Le code cité existe et a été testé.

## 1. Trouver l'idée (avant toute ligne de code)
1. Quel **objet** du métier tout le monde reconnaît ? 2. Quelle **question** le client pose en premier au téléphone ? 3. Quel **geste** répond à la question avec l'objet ?
Écrire « c'est celui où… ». Le résultat du geste remplit le bouton (« Réserver pour 4 »).

| Site | C'est celui où… | Ce que ça apporte au commerçant |
|---|---|---|
| il4n | on écrit son nom et tout le site se met à ses couleurs | le visiteur voit déjà SON flyer, son site |
| Bil's Hair | on rase un client dessiné, le prix suit | la carte des prix se comprend en jouant |
| La Fabrique | on entre dans les pièces d'une maison en coupe | chaque prestation a son lieu |
| Garcin | la maison de leur logo s'ouvre, on choisit couleur et fenêtres | la demande de devis se remplit seule |
| Pellegrino | on touche un gâteau, il vole dans la boîte | la commande est prête à envoyer |

Un seul grand geste par site. Les autres parties ont chacune **leur petit dessin vivant** (miroir à essuyer, fauteuil qui monte, volets), liés au même monde.

## 2. Dessiner
- **Tout en SVG dans la page**, formes pleines, 5 ou 6 couleurs prises sur l'enseigne ou le logo. Un dessin se construit du fond vers l'avant : ciel, mur, objet, ombre, reflet, petit détail drôle.
- **Le détail vient de la répétition** : `Briques.semer(90, …)` sème miettes, briques, pétales, mèches. Hasard fixe : le dessin ne change pas d'une visite à l'autre.
- **Un dessin utilisé deux fois** : `<symbol>` + `<use>`, ou copie par script. Jamais deux fois le même code.
- **Le nom du commerce en énorme** : `Briques.caler()` le fait tenir, de « Bo » à 60 lettres.
- **Lettres de caractère** proches de l'enseigne, 2 familles au plus, en woff2 dans le dossier, réduites aux signes utiles (`pyftsubset`). La Fabrique : 105 → 66 Ko.
- **Vraies photos** pour le produit, détourées ou dans un cadre dessiné. En webp, à la taille affichée (×2 au plus). La Fabrique : 710 → 434 Ko sans perte visible.
- **Le bas de page est une scène** : la devanture, la rue, le village, avec horaires et adresse dedans.

## 3. Faire bouger
- **Briques prêtes** (`modeles/briques/`, page d'essai `exemple.html`) : geste au doigt et au clavier, vol vers la boîte, décor qui s'ouvre sous le doigt, apparition, pause, ouvert/fermé avec jours fériés, mémoire du panier. Copier ce qui sert, rien de plus.
- N'animer que `transform`, `opacity`, `clip-path`, et `stroke-dashoffset` pour un trait qui se dessine (`pathLength="1"`).
- Réponse au clic : 100 à 300 ms. Scène d'arrivée : 0,5 à 1,2 s. `ease-out` à l'arrivée, jamais `transition:all`.
- Un `<g>` qui a un attribut `transform` ET une animation CSS : l'animation écrase l'attribut. Mettre deux `<g>` l'un dans l'autre.
- Une seule boucle `requestAnimationFrame`, qui s'arrête quand rien ne bouge. Hors écran, tout dort.
- **Trois filets** : visiteur qui veut le calme, visiteur au clavier (des boutons font la même chose que le geste), page sans JavaScript. Dans les trois cas : tout se lit.

## 4. Ce que le commerçant gagne
- En haut sur téléphone, sans descendre : nom, métier, ville, geste, bouton. Prix, horaires, téléphone et adresse trouvés en 10 s.
- Un seul bouton principal, même mot partout, barre fixe en bas du téléphone.
- « Ouvert jusqu'à 19 h » calculé à l'heure de Paris. Jour férié : jamais « ouvert », on écrit « à vérifier ».
- Carte Google chargée seulement au clic. Aucun appel à un autre site sinon.
- Prix écrits **une seule fois** (liste en haut du fichier) : le dessin, la carte et le total lisent la même liste.

## 5. Contrôler (dans cet ordre)
1. `node outils/controle-site/controle.js <dossier>` : 4 largeurs, débordement, saut au chargement, liens, poids, contraste, clavier, calme, sans JavaScript. **0 RATÉ** avant de montrer.
2. **Ouvrir `planche.png`** et la regarder : haut, milieu, bas. Le bas est-il aussi riche que le haut ?
3. Écrire un petit test du geste : souris, clavier, bouton, **cinq touches très rapides**, et le bon résultat à la fin : le dessin doit dire la même chose que le texte. Tester aussi un nom très long, un dimanche, un jour férié.
4. Changer la partie la plus faible, refaire 1 et 2.
5. Après mise en ligne (accord d'Ilan) : comparer les fichiers en ligne au dossier, puis une vraie demande envoyée ET reçue. Regarder aussi le dossier Spam de Netlify Forms.

## 6. Passer de « bien » à « extraordinaire » (essayé sur le glacier, `agents/tests/2026-12-25/sites/build.py`)
- **Un moment fort au défilement, sans JavaScript** : section de 300vh avec `view-timeline:--nom`, enfant `position:sticky;height:100svh`, chaque objet du dessin reçoit `animation-timeline:--nom;animation-range:contain 0% contain 100%`. Tout mettre dans `@supports (animation-timeline:view())` + `prefers-reduced-motion:no-preference`. Sans cela : un tableau fixe déjà complet. Écrire `animation-timeline` APRÈS `animation`.
- **Le moment fort reprend le choix du visiteur** (son cornet, son gâteau) : toutes les copies du dessin sont redessinées depuis la même liste.
- **Cartes qui s'empilent** (téléphone) : `position:sticky;top:calc(10px + var(--k)*54px)`, le titre en haut de chaque carte reste lisible.
- **Coulures entre deux parties** : un `::after` de 46 px, couleur de la partie, découpé par un `mask` SVG répété.
- **Nom géant en pied de page** : `<text textLength>` sur toute la largeur.
- **Haut sur ordinateur** : l'objet du métier haut de 80 % de l'écran, un grand disque derrière, le titre à 10rem, un repère local vrai à l'horizon.
- Repéré sur Awwwards (rien copié) : Gelato La Boca, site du jour 02/11/2024, cartes en couches et grand pied de page (awwwards.com/sites/gelato-la-boca) ; animations au défilement : infoq.com/news/2026/12/firefox-159-scroll-animations.

## 7. Pièges déjà payés
- Geste + `setTimeout` : si on touche vite, le dessin et le texte se séparent (boules empilées au même endroit, glacier du 26/12). Changer la liste d'abord, puis **redessiner tout depuis la liste** ; l'animation n'est qu'un habillage.
- « 0 RATÉ » ne juge pas le dessin. Regarder les bords de chaque dessin : rien de coupé, enseigne plus large que ses lettres, titre qui ne mord pas sur le décor.
- Un bouton doit mener à une action, même en maquette. Sans numéro : une petite fiche « à compléter », pas un lien vers la partie où l'on est déjà.
- Sur un faux téléphone, un bloc trop large fait « dézoomer » la page et `innerWidth` ment. Comparer à la vraie largeur (l'outil le fait).
- La page saute quand la police arrive : `preload` de la police du titre + police de secours réglée avec `size-adjust` (exemple : `site/pages.css`, lignes 5 et 6).
- Mesurer après `document.fonts.ready`, sinon le nom est calé sur la mauvaise police.
- Un lien du menu peut arriver au mauvais endroit : tester chaque ancre, menu fermé, avec `scroll-padding-top`.
- `[hidden]` ne cache rien si le CSS pose un `display` : garder `[hidden]{display:none!important}`.
- Page fabriquée par un script (`page.py`, `build.py`) : modifier la source, jamais le HTML final.
- Le dépôt GitHub est **public** : photos, logo et avis d'un client sans accord écrit n'y vont pas.
