# Leçons d'Ilan pour les sites

## Haut de gamme (demande d'Ilan du 30/12/2026 : « plus luxueux », « toujours avec des animations », son site actuel est « trop enfantin »)
- **Le luxe, c'est la matière et le vide** : papier, encre, métal, tissu, lumière rasante ; une seule chose par écran ; de grandes marges décidées, jamais du vide oublié.
- **Peu de couleurs, une rare** : elle sert à l'action et à un détail, jamais au décor. Ni noir et or, ni crème et serif par réflexe.
- **Lettre** : un caractère à fort contraste très grand, un texte courant sobre ; chiffres alignés, vraies apostrophes, aucune majuscule criarde.
- **Mouvement lent et précis** : une chose bouge à la fois, longue fin de course (0,8 à 1,4 s), rien qui rebondit, pas de confettis, pas de personnage rigolo. L'effet montre un savoir-faire (gaufrage, dorure, pliage, coupe).
- **Enfantin = à enlever** : contour noir épais, aplats vifs, étiquettes de prix en étoile, dessins de dessin animé, tout qui bouge ensemble.
- Le prix reste visible et simple : haut de gamme ne veut pas dire flou.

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
