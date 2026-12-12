# Checklist avant mise en ligne d'un site (20 points)
Statut : AUTO = fait par le générateur · À FAIRE = Ilan/agent · N/A = sans objet pour un site vitrine. Vérifier avant chaque dépôt Netlify ; rien n'est déployé sans l'accord d'Ilan.

| # | Point | Statut | Détail |
|---|---|---|---|
| 1 | Page RGPD | AUTO | `confidentialite.html` ; les champs « à compléter » (durée de conservation) doivent être remplis |
| 2 | Page CGU | N/A | Utile seulement si vente en ligne ou comptes clients (alors CGV/CGU à rédiger avec le client). Site vitrine : mentions légales suffisent |
| 3 | API hors front-end | N/A | Aucune clé ni API dans le code. Si une API apparaît : clé côté Netlify Functions, jamais dans le HTML |
| 4 | Force le HTTPS | AUTO | Netlify force HTTPS (à cocher dans Domain settings) + en-tête HSTS dans `_headers` |
| 5 | Bannière cookies | N/A (analyse sans cookie) | Le site n'en pose aucun. Obligatoire dès qu'on ajoute Google Analytics, pixel, YouTube embarqué… |
| 6 | Meta title | AUTO | Activité + ville + nom ; « à compléter » si manquant |
| 7 | Image réseaux | AUTO | `og-image.png` 1200×630 + balises og/twitter (si `url_site`) |
| 8 | Favicon | AUTO | `favicon.svg` (logo du client si SVG) |
| 9 | Sitemap + robots.txt | AUTO | Générés si `url_site` renseigné ; sinon « à compléter » |
| 10 | Textes des images | AUTO | `alt` sur toutes les images, vérifié par `qa.js` |
| 11 | Compresse images | AUTO | Photos en JPEG ≤ 1600/1200 px |
| 12 | Vitesse | AUTO | Lighthouse à relancer, viser ≥ 95 |
| 13 | Contraste | AUTO | Contrôle 4,5:1 dans le générateur et `qa.js` |
| 14 | Responsive | AUTO | Vérifier captures 360 px et ordi |
| 15 | Page 404 perso | AUTO | `404.html` |
| 16 | Liens cassés | AUTO | `qa.js` vérifie liens internes et ancres. Liens externes (réseaux, avis) à tester à la main |
| 17 | Validation formulaire | AUTO | Champs requis, types tel/date, page `merci.html`. Test d'envoi réel seulement après 1er déploiement |
| 18 | Anti-spam | AUTO | Champ piège (honeypot) Netlify ; activer aussi le filtre Akismet/reCAPTCHA Netlify si du spam arrive |
| 19 | Outil d'analyse | AUTO (sans cookie) | Champ `analytics` de la fiche : cloudflare (token), plausible (domaine) ou umami (script + id). Vide = aucun traceur. Sans cookie = pas de bannière ; la page confidentialité le mentionne. Compte à créer par Ilan, vérifier le prix actuel avant (certains sont payants) |
| 20 | Un seul CTA principal | AUTO | 1 bouton plein (action du métier), les autres en contour. Vérifier à l'œil : même libellé partout |

Avant de déposer : remplir `A_COMPLETER.md` (0 ligne jaune « à compléter » visible), déposer le dossier COMPLET sur Netlify, tester le formulaire, activer HTTPS.
