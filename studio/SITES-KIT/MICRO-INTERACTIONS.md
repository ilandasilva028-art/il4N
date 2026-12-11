# Micro-interactions premium · règles pour TOUS les sites IL4N

Idée : même design, mêmes couleurs, mêmes fonctions — c'est le mouvement qui fait premium ou cheap.
Inspiration : reel Instagram « 13 Microinteractions for a better website » (partie 1), vu le 11/12/2026. Rien n'est copié.

**Kit prêt à brancher (testé)** : `micro.css` + `micro.js` (vanilla, sans librairie), démo : `demo.html`.
```html
<link rel="stylesheet" href="micro.css">
<script src="micro.js" defer></script>
```

## Règles
- On ajoute du mouvement, jamais d'effet gratuit, jamais de changement de design.
- 150 à 400 ms. Easing `cubic-bezier(.22,1,.36,1)` ; ressort léger `cubic-bezier(.34,1.56,.64,1)` pour les boutons.
- Animer seulement `transform` et `opacity` (60 fps sur mobile).
- `prefers-reduced-motion` respecté (géré par le kit).
- Effets souris (magnétique, halo) : desktop seulement, `(hover:hover) and (pointer:fine)` (géré par le kit).
- Pas de librairie lourde. GSAP seulement si le site l'utilise déjà.
- **Compteurs : uniquement des chiffres RÉELS donnés par le client** (années, nb d'avis, note). Jamais de « +500 clients » inventé.
  La vraie valeur est écrite dans le HTML : sans JS ou en mouvement réduit, elle s'affiche telle quelle.

## Les interactions et comment les brancher
| # | Interaction | Priorité | Dans le HTML |
|---|---|---|---|
| 1 | Bouton qui s'enfonce (ressort) | tous les sites | automatique sur `.btn`, `button` |
| 2 | Onglets : le fond glisse (position + largeur) | tous | `<div data-onglets><button aria-selected="true">…` |
| 3 | Chiffres qui comptent (tabular-nums) | tous | `<b data-compteur="25" data-suffixe=" ans">25 ans</b>` |
| 4 | Carte / accordéon qui grandit sur place | tous | `<div data-depliable><button data-bascule>…</button><div class="depli"><div>…</div></div></div>` |
| 7 | Icônes qui se transforment (burger→croix, flèche, +→−) | tous | `.burger` (3 `<i>`), `.fleche`, `.plus` dans un parent `.ouvert` ; menu : `data-menu aria-controls="nav"` |
| 9 | Sens des étapes (droite = avancer, gauche = retour) | tous (formulaires) | `IL4N.etape(conteneur, index)` |
| 12 | Interruptible | tous | automatique (tout en transitions CSS) |
| 5 | Bouton magnétique (10 px max) | si le design s'y prête | `data-magnet` sur le CTA principal |
| 6 | Halo sous la souris | si le design s'y prête | `data-spot` sur les cartes (`--mi-spot` pour la couleur) |
| 8 | Bouton icône qui révèle son libellé | si besoin | `.btn-revele` + `<span class="libelle">` |
| 10 | Tri / filtre animé (FLIP) | si liste filtrable | `IL4N.flip(liste, () => { … })` |
| 11, 13 | Glisser-déposer, annulation animée | rare en vitrine | à faire au cas par cas |

## Checklist avant livraison d'un site
- [ ] Effet press sur tous les boutons
- [ ] Onglets / filtres : indicateur qui glisse
- [ ] Chiffres clés en compteur, seulement des chiffres réels, `tabular-nums`
- [ ] Cartes / accordéons qui grandissent sur place
- [ ] Burger et flèches en rotation, pas de remplacement instantané
- [ ] Formulaire en étapes : droite = avancer, gauche = retour
- [ ] Aucune animation ne bloque un clic
- [ ] Effets souris coupés sur tactile
- [ ] `prefers-reduced-motion` respecté
- [ ] Test Playwright ordi 1440 + iPhone 13 : 0 erreur console, 0 débordement horizontal, pas de saut de mise en page
