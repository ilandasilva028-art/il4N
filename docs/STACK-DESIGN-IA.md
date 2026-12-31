# Pile « design IA » : ce qu'on garde (étudié le 12/12/2026)
> **Ancienne version, gardée pour mémoire.** Les essais d'outils sont dans `reports/veille.md`.

Source : une publication de réseau social envoyée par Ilan (MotionSites, MotionSites Studio, Google AI Studio, Nano Banana, Claude Code).
Règle : on ne paie rien tant que ça n'apporte pas un client. Tout reste soumis aux règles de `CLAUDE.md` (rien d'inventé, rien de publié sans accord).

## Verdict outil par outil

| Outil | C'est quoi | Coût (à vérifier sur le site, non lu) | Pour nous |
|---|---|---|---|
| **MotionSites** (motionsites.ai) | Bibliothèque de prompts pour sites animés/3D (héros cinématiques, fond vidéo, effet « verre liquide »). Ne crée pas de site : on colle le prompt dans un outil d'IA. | Aperçus gratuits, prompts copiables payants d'après les avis (chiffres contradictoires). | **On prend l'idée, pas l'abonnement.** Les techniques sont reproduites dans notre maquette `demos/cinematique/` et dans le modèle de prompt ci-dessous. |
| **MotionSites Studio** | Transforme une idée en prompt prêt à coller. | Inconnu (site non lisible d'ici). | Pas utile : le modèle de prompt ci-dessous fait le même travail, gratuitement. |
| **Google AI Studio** (aistudio.google.com) | Création d'applis avec Gemini + mise en ligne gratuite (« Starter Tier » : 2 applis actives max, Cloud Run). | Gratuit sans carte (éligibilité variable selon le compte). | **Pas pour les sites clients** : 2 applis max, région imposée, pas de domaine client simple. Netlify reste notre hébergement. Utile seulement pour tester une petite appli interne. |
| **Nano Banana** (images Gemini) | Génération/retouche d'images dans l'appli Gemini. « Nano Banana 3 » : **non confirmé** (la dernière version vérifiable dans mes recherches est 2 / 2.1). | Appli Gemini : environ 20 images/jour gratuites (selon les articles, peut changer). | **Utile** pour les fonds de héros, textures, visuels réseaux et maquettes de démo. **Jamais** pour faire passer une image IA pour une vraie photo du client (plat, chantier, salon). |
| **Claude Code** | L'outil utilisé ici. Transforme le prompt en vrai site. | Déjà en place. | C'est notre « moteur » : générateur `modeles/`, QA, Lighthouse. |

Non testé depuis cette session : MotionSites, Studio et AI Studio (sites bloqués par le réseau de la session ou derrière une connexion Google). Nano Banana : pas d'accès Gemini ici, à faire par Ilan dans l'appli Gemini.

## Ce qu'on a pris : la maquette « cinématique » (`demos/cinematique/`)
Restaurant imaginaire « Maison Braise » (noindex, marqué exemple). Sans bibliothèque externe, sans vidéo, sans photo.
- Lumière chaude qui « respire » et suit la souris, grain de film, vignette.
- Titre qui monte mot par mot, mot clé en dégradé.
- Assiette en 3 couches avec vraie profondeur (perspective 3D, s'incline avec la souris).
- Étiquette en verre dépoli (backdrop-filter), en-tête en verre.
- Bandeau défilant, cartes avec reflet qui suit la souris, apparitions au défilement.
- Garde-fous : `prefers-reduced-motion` coupe tout, sans JavaScript tout reste visible, barre d'appel mobile, zones tactiles ≥ 44 px.
- Mesuré (Lighthouse mobile simulé) : **Performance 99 · Accessibilité 100**. SEO bas uniquement parce que la démo est en `noindex` (voulu). Rendu vérifié à l'œil en 1280 et 390 px.

**Décision d'Ilan (12/12/2026) : pas de supplément.** Les effets sont intégrés à tous les sites générés (`modeles/generer.py`, voir `modeles/README.md` § Sites uniques).

## Modèle de prompt « héros cinématique » (à coller dans Claude Code)
```
Crée un héros cinématique pour [NOM], [MÉTIER] à [VILLE].
Ambiance : [ex. braise chaude / luxe noir et or / atelier brut]. Couleurs : [fond], [accent 1], [accent 2].
Polices : titre [serif/condensée], texte [sans-serif] (déjà dans modeles/assets/fonts).
Effets : lumière radiale animée qui suit la souris, grain de film, titre qui apparaît mot par mot,
objet du métier en 3 calques avec perspective 3D, une étiquette en verre dépoli, bandeau défilant.
Contraintes : HTML/CSS/JS sans bibliothèque, prefers-reduced-motion respecté, lisible sans JS,
bouton principal « [ACTION] » + téléphone cliquable, barre d'appel mobile, contraste ≥ 4,5,
Lighthouse ≥ 95. Aucun texte, avis, prix ou horaire inventé : « à compléter » sinon.
Base : demos/cinematique/index.html.
```

## Prompts Nano Banana (appli Gemini, gratuit)
- Fond de héros : « Fond abstrait sombre, lumière chaude orangée floue venant de droite, grain de film, sans texte, sans personne, 16:9, haute résolution. »
- Texture métier : « Gros plan texture [bois brûlé / farine sur plan de travail / béton brut], éclairage latéral doux, sans texte, sans logo. »
- Toujours : sans texte (on met le texte en HTML), sans faux client, garder le fichier source.
Avant d'utiliser une image IA sur un site client : accord du client, et jamais présentée comme une photo réelle de son travail.
