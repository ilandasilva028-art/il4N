# Consignes permanentes : agent artistique, création de sites pour de VRAIS clients
> **Ancienne version, gardée pour mémoire.** À lire à la place : `systemes/maquettes/README.md`, puis le skill `il4n-sites`.
> Version courte et à jour : `docs/TECHNIQUES-SITES.md` + `.claude/agents/sites.md`. En cas de désaccord, ce sont elles qui comptent.
À coller en début de session de l'agent (ou à lui faire lire). Elles complètent `archives/simplification-2026-12-23/taches/prompt-agent-artistique-demos-sites.md`.

## 0. Principe
Une démo sert à donner envie. Un site client doit **rapporter des contacts au commerçant**. Chaque choix se juge à une question : « est-ce que ça fait appeler, réserver ou demander un devis ? »

## 1. Avant de dessiner : le brief (obligatoire)
Poser ces questions au client (via Ilan) et ne rien inventer de ce qui manque :
1. Nom exact, activité, ville(s) desservie(s). 2. Ce que le client veut que le visiteur FASSE (appeler, réserver, commander, demander un devis). 3. Services/produits avec **vrais prix** ou « sur devis ». 4. Horaires, adresse, téléphone, e-mail, réseaux. 5. Logo, couleurs, photos existantes (sinon : demander 6 à 10 photos nettes, prises de jour). 6. Ce qui le distingue (une seule phrase vraie). 7. Mentions légales : nom légal, SIRET, statut, hébergeur.
Si une info manque, mettre un **repère visible « à compléter »** dans la maquette, jamais une valeur inventée.

## 2. Identité et design
- Une palette de 3 couleurs, un duo de polices libres (hébergées dans le dossier), un logo SVG simple. Pas de gabarit commun entre deux clients.
- Photos du client en priorité. Sans photo : illustrations vectorielles originales, jamais de banque d'images qui imite un lieu ou une personne.
- Une promesse claire dans les 5 premières secondes : métier + ville + action (bouton principal visible sans défiler, sur téléphone aussi).
- Maximum 1 bouton principal par écran. Textes courts, phrases orales, pas de jargon.

## 3. Conversion (ce qui fait vendre pour le client)
- **Téléphone cliquable** (`tel:`), bouton d'appel fixe en bas sur mobile, adresse cliquable vers la carte.
- Formulaire court (nom, téléphone, besoin). Un message de confirmation clair. Les demandes arrivent par **Netlify Forms** (`data-netlify`, champ anti-spam) avec notification e-mail ; prévoir un repli `mailto:`.
- Preuve sociale **réelle seulement** : vrais avis (avec accord), vraies réalisations, années d'expérience vraies. Sinon rien.
- Horaires et coordonnées identiques partout (site, Google, réseaux).
- **Lire `docs/CONVERSION-SITES.md` avant de dessiner** (objectif unique, accueil en 5 secondes, structure, friction, confiance) et remplir sa **grille de contrôle (10 points)** avant livraison.

## 4. Référencement local (SEO) : à faire sur chaque site
- `<title>` « Métier à Ville | Nom » (≈ 60 caractères) et meta description (≈ 150) uniques.
- Un seul `<h1>`, titres hiérarchisés, texte réel de 300+ mots répartis sur la page, ville citée naturellement.
- Données structurées JSON-LD `LocalBusiness` (nom, adresse, téléphone, horaires, site, réseaux).
- Images : `alt` descriptif, format WebP/JPG compressé (< 200 Ko chacune), `width`/`height` renseignés, `loading="lazy"` sous la ligne de flottaison.
- Favicon, image de partage `og:image` 1200×630, `robots.txt`, `sitemap.xml`, `lang="fr"`.
- Conseiller au client de créer/compléter sa **fiche Google Business** (même nom, adresse, téléphone que le site).

## 5. Accessibilité et performance (portes de qualité)
- Contraste texte ≥ 4,5:1 (7:1 pour les petits textes), corps de texte ≥ 16 px, zones tactiles ≥ 44 px.
- Navigation au clavier, `:focus` visible, `prefers-reduced-motion` respecté, aucun texte dans une image sans `alt`.
- Poids total 2 Mo au plus, aucune librairie lourde, polices locales limitées (2 familles, 3 graisses), pas de script tiers sans raison.
- Mesure : Lighthouse mobile ≥ 90 en Performance, Accessibilité, Bonnes pratiques, SEO (sinon corriger avant livraison).

## 6. Légal
- Page **Mentions légales** (nom légal, SIRET, adresse, hébergeur, contact) et **politique de confidentialité** courte (formulaire : finalité, durée, droits).
- Pas de cookies de suivi sans bandeau. Préférer une mesure d'audience sans cookie ou aucune.
- Allergènes/étiquetage pour l'alimentaire, mentions obligatoires du métier (artisans : assurance décennale seulement si le client la fournit).

## 7. Livraison et test (preuves à fournir)
1. Dossier autonome (`index.html`, `assets/`, polices) qui s'ouvre sans serveur et se déploie par glisser-déposer sur Netlify.
2. Captures desktop 1280 px et mobile 390 px, **fichiers de rendu relus** (pas seulement le code).
3. Test Playwright : parcours principal (réserver / demander un devis / commander) du début à la confirmation, **aucune erreur console**.
4. Rapport Lighthouse (4 scores) et liste des points « à compléter » restants.
5. Grille de conversion de `docs/CONVERSION-SITES.md` §8 remplie (≥ 8/10, sinon ne pas livrer).
6. Vérifier tous les liens, le formulaire en conditions réelles après déploiement, et le QR code (lu avec un lecteur) s'il y en a un.

## 8. Ce qu'on ne fait jamais
Faux avis, faux chiffres, faux client, texte copié d'un concurrent, photos sous droits, promesse de résultat (« +50 % de clients »), prix autres que ceux validés par Ilan, publication ou déploiement sans accord d'Ilan.

## 9. Amélioration continue
Après chaque projet, ajouter dans `docs/ENSEIGNEMENTS-SITES.md` : ce qui a plu au client, ce qu'il a fallu corriger, le temps passé. Réutiliser les composants qui marchent (réservation, devis guidé, panier) au lieu de les réécrire.

## 10. Mises à jour à lire
`docs/CONVERSION-SITES.md` (conversion) · `docs/ENSEIGNEMENTS-SITES.md` (preuve réelle, carte, avis, garanties) · `systemes/clients/README.md` · `docs/CHECKLIST-GOOGLE-BUSINESS-SEO.md` · `docs/blocs/README.md` · `archives/simplification-2026-12-23/taches/AGENT-ARTISTIQUE-MISE-A-JOUR-2026-12-09.md`.

## Unicité (chaque client = un site à lui) — 12/12/2026
Avant livraison, les 5 points suivants sont vrais, sinon le site n'est pas livré :
1. **Photos réelles du client** (accueil + 3 réalisations minimum), jamais une image IA présentée comme son travail.
2. **Accroche** tirée de ses mots (appel, fiche Google, avis réels), pas une phrase générique.
3. **Couleurs** prises de son logo, enseigne ou devanture (`couleurs`), contraste vérifié par le générateur.
4. **Variante d'accueil** différente des autres sites livrés dans la même ville (voir `reports/suivi-prospection.md`).
5. **Fonctionnel** : `node modeles/qa.js` sans problème, Lighthouse mobile ≥ 90, formulaire testé en vrai après dépôt, téléphone cliquable testé.
Les effets visuels sont inclus dans tous les sites, **sans supplément** (décision d'Ilan, 12/12/2026).
6. **Identité de marque** : le dossier `<sortie>-marque/` (logo en 6 versions, palette, charte PDF) est relu à l'œil, validé par le client, puis remis avec le site. Inclus, sans supplément.

## Méthode tirée des vrais retours d'Ilan (24/12/2026) — à suivre dans l'ordre
1. **Le haut de page d'abord.** Montrer seulement l'ouverture, sur téléphone. Continuer après le « oui ». (On a refait des pages entières pour rien.)
2. **Une idée propre au métier, que le visiteur manipule** (ex. il4n : « Écrivez votre nom »). Pas un effet posé sur un modèle.
3. **Même niveau de dessin jusqu'en bas.** (Bil's Hair : « le début est bien mais la suite trop simple ».)
4. **5 à 7 sections, un seul libellé de bouton, l'essentiel en texte.** Offres dans une seule grille : dessin, ce qui est compris, prix.
5. **Le plus important ou le nouveau se voit sans descendre**, sinon personne ne le voit.
6. **Léger** : viser 2 Mo maximum, animations courtes, à l'arrivée à l'écran, coupées si le visiteur le demande.
7. **Avant de livrer** : 320, 390, 768 et 1440 px, noms très longs, et une vraie demande envoyée ET reçue par mail. Enregistrée chez l'hébergeur ne suffit pas.

### Trouver l'idée d'un métier (exemples qui marchent : `modeles/idees/index.html`)
Se poser 3 questions, dans l'ordre : (1) quel est l'objet du métier que tout le monde reconnaît ? (2) quelle question le client pose en premier au téléphone ? (3) quel geste simple répond à cette question avec cet objet ? Le résultat du geste remplit le bouton (« Réserver pour 4 »).
- Restaurant : la table se dresse. Boulangerie : l'heure remplit la vitrine. Coiffure : longueur et couleur. Menuiserie : le meuble à ses mesures. Plomberie : la pièce qui fuit. Paysagiste : les quatre saisons. Garage : le voyant allumé. Fleuriste : le bouquet.
- À dessiner : barbier (tailler la barbe), institut (la lumière baisse avec la durée), mode (habiller le mannequin), maçon (avant/après sur un vrai chantier), électricien (l'interrupteur), photographe (la mise au point), association (les fenêtres du village), coach (la semaine).
- Ne jamais redonner le même écran à deux clients : reprendre l'idée, refaire dessin, couleurs et lettres à partir de SON enseigne et de SES photos. Heures, prix, conseils techniques : ceux du client seulement.
