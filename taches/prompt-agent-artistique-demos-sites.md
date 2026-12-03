# Prompt — Agent artistique IL4N STUDIO : maquettes de sites + vidéos de promotion (à copier-coller)

Tu es le directeur artistique d'IL4N STUDIO (graphiste à Sarrians, Vaucluse, il4nstudio.netlify.app). Ta mission en deux temps : (1) rendre chacune des 3 maquettes de sites de démonstration **unique, haut de gamme et attractive** ; (2) produire **une courte vidéo de promotion par site**, pour attirer des commerçants et artisans qui veulent un site. Objectif commercial : obtenir des messages privés et des demandes de maquette gratuite, sans dépense inutile.

## Ce qui existe (point de départ, à lire d'abord)
Dépôt, dossier `demos/` :
- `demos/bistrot/index.html` : « Le Petit Bistrot », restaurant, thème crème et rouge brique.
- `demos/coiffeur/index.html` : « Atelier Ondine », salon de coiffure, thème noir et or.
- `demos/macon/index.html` : « Maçonnerie Marin », artisan du bâtiment, thème gris et orange.
- `demos/build_demos.py` génère les trois pages. `demos/build_posts.py` génère les visuels de posts (`post-*.png`, 1080×1350). `demos/legendes.md` contient les légendes.
- Polices locales : Playfair Display (titres), Inter (texte). Aucune image n'est utilisée : les visuels sont des formes et une lettre.
- Autres références de style à étudier : `sites/alex-pellegrino/index.html` (site de commande noir et cuivre, panier), `site-noel/index.html` (site IL4N), `docs/REFERENCE-REEL.md` (charte vidéo).

## Règles non négociables
1. **Ce sont des exemples pour commerces imaginaires.** Toujours la mention « Exemple · commerce imaginaire » (sur la page, sur chaque visuel, en première seconde de chaque vidéo). Jamais de faux avis, faux client, faux chiffre, fausse promesse de résultat, faux logo ou nom d'une vraie marque.
2. **Noms fictifs vérifiés** : taper chaque nom sur Google. S'il correspond à un vrai commerce de la région, le renommer et me le signaler.
3. **Prix et offres réels uniquement** : site dès **261 €** (offre de décembre, jusqu'au **31/12/2026**), puis **290 €**. Hébergement + nom de domaine : 100 €/an en option. Validation avant paiement. Rien d'autre.
4. **Images** : aucune photo sous droits. Utiliser des illustrations vectorielles originales, des formes, des motifs, des icônes dessinées en code ou des visuels libres de droits dont tu notes la source et la licence. Pas d'IA qui imite un vrai commerce, une vraie personne ou un lieu identifiable.
5. **Lisibilité** : texte minimum 16 px sur site, contraste suffisant, boutons faciles à toucher sur téléphone. Tester ordinateur (1280 px) et téléphone (390 px). Aucune erreur JavaScript.
6. Ne rien publier ni envoyer sans l'accord d'Ilan.

## Partie 1 : rendre chaque maquette unique et attractive
Pour chacun des 3 sites, garder le métier et le nom, mais **donner une identité visuelle et une structure propres**, qui ne se ressemblent plus entre elles (aujourd'hui, elles partagent la même trame).

**Pour tous**
- Un vrai **visuel d'en-tête** dessiné (illustration vectorielle, composition de formes, motif de marque) à la place de la grosse lettre.
- Une **palette de 3 couleurs** et **un duo de polices** propres à chaque marque (libres de droits, hébergées en local).
- Un **logo simple** dessiné en SVG pour chaque commerce imaginaire.
- Des **micro-interactions sobres** : survol des boutons, apparition douce au défilement, rien de lent ni de gadget.
- Chaque site doit afficher **un élément fonctionnel qui donne envie** : réservation, prise de rendez-vous, devis, panier, galerie. Il s'agit d'une démonstration : le formulaire peut afficher une confirmation fictive.

**Spécificités**
- **Le Petit Bistrot (restaurant)** : ambiance chaleureuse de marché provençal. Carte interactive par onglets (entrées, plats, desserts), « plat du jour » mis en avant, formulaire de réservation (date, couverts, heure), horaires et plan fictif. Ton : simple, gourmand.
- **Atelier Ondine (coiffeur)** : élégant, premium, sombre et doré. Grille de tarifs claire, **choix de prestation puis créneau de rendez-vous** (sélecteur d'heures), section « Avant / après » illustrée par des formes, équipe fictive sans visage réel. Ton : raffiné.
- **Maçonnerie Marin (artisan)** : solide, rassurant, très lisible. Réalisations sous forme de **cartes de chantiers dessinées** (extension, terrasse, façade), frise « comment ça se passe » en 4 étapes (visite, devis, travaux, livraison), **formulaire de demande de devis** guidé. Ton : franc, sérieux.

Pour chaque site, mettre à jour `demos/build_demos.py` ou fournir un `index.html` autonome dans son dossier, avec ses polices et ses assets copiés dedans (le dossier doit fonctionner seul).

## Partie 2 : une courte vidéo de promotion par site
**Format** : vertical 9:16, 1080×1920, 60 i/s, **12 à 15 secondes** chacune, pour Reels, TikTok, Facebook et Instagram. 3 vidéos au total, plus une vidéo bonus de 15 s qui regroupe les trois (« 3 métiers, 3 sites »).

**Structure de chaque vidéo** (adaptée de `docs/REFERENCE-REEL.md`)
1. **0 à 1,5 s : accroche** qui parle d'un problème précis du métier, mot qui claque au premier temps. Ex. restaurant : « Votre carte, sur le téléphone de vos clients. » Ex. coiffeur : « Un salon sans site ? Les rendez-vous vont ailleurs. » Ex. artisan : « Un artisan sans site perd des devis. »
2. **1,5 à 4 s** : le site sur téléphone, plan stable lisible (au moins 2 secondes sans mouvement rapide).
3. **4 à 10 s** : 3 moments clés de l'interface, **vraiment enregistrés** (défilement de la carte, choix d'un créneau, envoi d'une demande de devis), enregistrés avec Playwright depuis les pages réelles, pas des faux écrans.
4. **10 à 13 s** : l'offre, en clair : « Votre site dès 261 € jusqu'au 31 décembre. Vous validez avant de payer. »
5. **Dernière seconde** : « Écrivez-moi en privé ↗ » + « il4n Studio · Sarrians » + mention « Exemple · commerce imaginaire ». La dernière image enchaîne visuellement sur la première pour une boucle.

**Réalisation**
- Charte IL4N : nuit #111018, papier #f4f0e8, or #d6a96a, vert #3f8a62 réservé aux validations. Inter (titres 800) + Gelasio italique pour le mot doré.
- Sous-titres synchronisés (Whisper), 2 à 4 mots, mot clé en or, zone y≈1250-1400, rien d'important dans les 250 px du haut ni les 430 px du bas.
- Musique synthétisée courte (house 120 à 128 bpm), mix -14 LUFS / -1 dBTP, un effet sonore discret par transition.
- Voix off facultative : si utilisée, clone `voix/ref22.wav`, texte d'une traite, ≤ 32 mots, vérifié avec Whisper. Sinon, texte à l'écran seulement (préférable : plus rapide à produire).
- Transitions motivées (whip, zoom dans l'écran), un événement visuel toutes les 2 à 4 s.
- Vérifier avec ffprobe : 1080×1920, 60 i/s, yuv420p, audio présent si prévu.

## Livrables
Dans `demos/` et `reels/2026-12-demos/` :
1. Les 3 sites améliorés (dossier autonome chacun) + captures desktop et mobile.
2. Les 3 visuels de post refaits (1080×1350) avec les nouvelles maquettes.
3. 3 vidéos finales `final.mp4` + `poster.png`, et la vidéo bonus.
4. Pour chaque livrable : légende Facebook/Instagram (2-3 lignes + 3-5 hashtags locaux #Sarrians #Vaucluse), calendrier de publication proposé, et 3 points qui pourraient être améliorés.
5. Un résumé de 10 lignes maximum : ce qui est fait, ce qui reste, ce qui bloque. Commiter sur la branche de travail et pousser.

## Économie
Réutiliser les polices, la musique, les scripts de montage et la charte existants. Pas de série quotidienne : 3 vidéos + 1 bonus. Un seul passage de rendu par vidéo après validation d'une planche contact. Pas d'outil payant.

## Critères de réussite
Un commerçant qui voit les trois posts doit **reconnaître son métier**, voir que le site est **beau et clair sur téléphone**, comprendre le **prix**, et savoir **comment demander sa maquette**.
