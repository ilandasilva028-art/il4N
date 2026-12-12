# Mémoire agent sites
Une ligne par apprentissage : date · technique/script · source · résultat réel (ou "à tester").
2026-12-12 · nouveau type `association` + style `ocre` (generer.py : THEMES, illus village/clocher, champs `activite`+`motif`, ld Organization) · test sur démo fictive « Les Amis du Clocher » (agents/tests/2026-12-12/sites/) · qa.js OK, Lighthouse mobile 98/100/100/100 ; les 6 types existants restent OK à qa.js.
2026-12-12 · bug trouvé : prix longs (« Cotisation : 40 €/an ») écrasaient le nom des activités à 390 px (liste à points) · corrigé en CSS (`.list li` passe à la ligne ≤ 600 px) · vérifié sur capture mobile. Captures plein écran : lancer Playwright en `reducedMotion:'reduce'`, sinon les sections `.rv` restent vides.
2026-12-12 · carte feuilletable restaurant (carte_html + JS_CARTE dans generer.py, source 07) · 7 types QA OK, Lighthouse resto 98/100/100/100 · repli sans JS = pages empilées ; hauteur stable (pages superposées en grille)
2026-12-12 · chiffres qui comptent (champ chiffres, chiffres_html + JS_CHIFFRES, source 03/08) · jamais déduits de annees (texte libre) ; Lighthouse artisan 99/100/100/100 · flex centré pour éviter 2+1 orphelin à 390 px
