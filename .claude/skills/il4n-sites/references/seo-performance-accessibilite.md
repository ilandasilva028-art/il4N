# SEO local, performance, accessibilité

## SEO local honnête et complet
Objectif : être trouvé et choisi dans sa ville. **Aucune position Google promise.**

### Sur la page
- Title : « Métier à Ville — Nom du commerce », unique par page.
- Meta description concrète : métier, ville, fait décisif, prix ou délai réel si vérifié.
- H1 unique métier + lieu ; titres suivants en ordre, sans saut de niveau.
- Texte réel du métier et de la ville, jamais de bourrage de mots-clés.
- Menu, tarifs, prestations en texte HTML filtrable, jamais en PDF ni en image.
- Adresse, horaires, téléphone en texte, cohérents partout sur la page.
- Open Graph avec vraie image, favicon, langue `fr`, URL propre.
- Sitemap.xml et robots.txt à la racine du domaine officiel, pas dans un sous-dossier.
- Maquette privée ou aperçu client : `noindex` tant que ce n'est pas le site officiel.

### Données structurées Schema.org
- Type exact du métier : HairSalon, Bakery, Florist, Restaurant, NailSalon,
  HealthAndBeautyBusiness, LocalBusiness à défaut.
- Déclarer seulement des faits vrais : nom, adresse, téléphone, horaires,
  géolocalisation si vérifiée, prix seulement si confirmés.
- Tester le schema avant livraison ; un schema faux est pire qu'aucun schema.

### Hors page
- Fiche Google complète : catégorie exacte, horaires à jour, services listés,
  photos récentes, lien de réservation direct vers le site.
- Nom, adresse, téléphone identiques sur fiche, site et annuaires.
- Avis réels datés, réponses du commerce ; jamais d'avis inventé ou acheté.
- Adresse du domicile jamais publiée : zone de service ou adresse masquée, sinon arrêt.
- Conversions à mesurer : appels, itinéraires, clics CTA, demandes terminées —
  pas seulement les visites. Snippet de mesure léger, aucun envoi externe sans accord.

### Ce qui ne se vend pas
- « Premier sur Google », nombre de clients garanti, gain de conversion promis.
- Le site convertit le trafic ; il ne crée pas le trafic tout seul. Le dire honnêtement.

## Performance mobile
- Viser, au 75e centile mobile : LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1.
- Images : WebP 400/800/1600, `srcset`, dimensions déclarées, hero préchargé,
  le reste en lazy, recadrage mobile dédié. Sharp pour préparer les images.
- JavaScript minimal : Astro en production (presque zéro JS par défaut), GSAP et
  Lenis seulement si la signature le demande, Swiper seulement si vraie galerie
  tactile, AutoAnimate ou FLIP léger pour paniers et listes.
- Rive / Lottie seulement en chargement différé avec une vraie animation métier ;
  sinon le runtime coûte plus que le décor ne rapporte.
- Polices : 1 à 2 familles, auto-hébergées si possible, `preconnect` léger,
  affichage du texte sans attendre la police.
- Mesurer avant de promettre : Lighthouse mobile, capture réelle, téléphone moyen en 4G.
  Viser performance 85+, accessibilité 95+, CLS proche de 0.
- La vitesse convertit, l'animation ne prouve rien : en cas de conflit, la vitesse gagne.

## Accessibilité
- Contraste : corps ≥ 4,5:1, grand texte ≥ 3:1, mesurés en valeurs exactes.
- Corps de texte ≥ 17 px, prix et numéro en chiffres nets, manuscrit en accent seulement.
- Cibles tactiles ≥ 44 px, focus visible au clavier, ordre de tabulation logique.
- HTML sémantique : landmarks, titres en ordre, boutons pour agir, liens pour naviguer.
- Alt réels sur les images qui portent une information, alt vide sur le décor.
- Onglets, glisser, slide-to-call : équivalent clavier et boutons de secours.
- `prefers-reduced-motion` coupe le non essentiel ; contenu visible sans animation.
- Erreurs de formulaire inline, en mots simples, reliées au champ concerné.
- Viser 0 violation axe-core WCAG 2 A/AA avant livraison.

## Sécurité et légal, avant vrais clients
- HTTPS à l'hébergement, aucune clé API côté front, validation des formulaires,
  anti-spam, téléphone normalisé contre les abus, index anti-double-réservation.
- Mentions légales et confidentialité complétées avec les informations réelles du
  client, jamais inventées ; SIRET seulement s'il est fourni.
- Réservation réelle : accès salon authentifié, autorisation salon uniquement,
  e-mail authentifié SPF/DKIM, confirmation client, sauvegardes, politique
  d'annulation, RGPD validé, migration des rendez-vous existants.
- Cookies à égalité si traceurs ; analytics inactif sans identifiant réel et accord.
- Tant que ce n'est pas branché : étiqueter prototype / démo, aucun envoi réel.
