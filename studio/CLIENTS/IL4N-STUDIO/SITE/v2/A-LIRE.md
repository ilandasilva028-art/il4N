# Site IL4N v2 · 16/12/2026 (NON mis en ligne)

Copie de travail du site en ligne (`../EN-LIGNE-16-12/` = sauvegarde exacte du 16/12).
Contrôle `verif_site.cjs --en-ligne` : 54/100 → **94/100, 0 erreur**.

## Changements
- Page **mentions-legales.html** créée (le lien du pied de page donnait une 404). Champs jaunes à compléter.
- Formulaire : branché Netlify (data-netlify + anti-robot), champ « logo ou photo », bouton **WhatsApp** pré-rempli.
- Images en WebP : 1,5 Mo → 348 Ko.
- Description Google raccourcie (204 → 140 caractères).
- Animations : soulignement or dessiné sous « bonne impression. », titres mot par mot, repères de coupe sur les cartes, barre de lecture.
- Contrastes corrigés (petits titres dorés, anciens prix, message de Noël), textes et boutons plus lisibles sur mobile.

## Avant mise en ligne (accord d'Ilan obligatoire)
- ✅ Mentions légales complétées (EI, SIRET, adresse, 1 an) le 16/12.
- ✅ WhatsApp confirmé sur le 06 10 55 71 25.
- Netlify : déployer le dossier v2, vérifier Forms > détection activée + notification e-mail.
- Puis : `node verif_site.cjs https://il4nstudio.netlify.app --en-ligne`.

## 16/12 · checklist « 20 points avant lancement » (vidéo TikTok) appliquée
Pages `confidentialite.html` (RGPD) et `cgu.html` · `_headers` (HTTPS strict + sécurité, cache images) · aucune clé d'API dans le code ·
pas de cookies → pas de bannière (dit sur la page Confidentialité) · page 404 · formulaire validé en français + anti-robot (piège + délai 3 s) ·
un seul bouton principal « Demander un devis gratuit » (bouton mobile masqué quand celui du haut ou le formulaire est visible) ·
JPG compressés (−40 %) · zones tactiles ≥ 44 px, textes ≥ 12 px.
Contrôles : verif_site 98/100 · Lighthouse mobile 98/100/100/100, ordi 100/100/100/100 (perf/accessibilité/bonnes pratiques/SEO).
Reste : **outil d'audience** → demande un compte gratuit à Ilan (ex. Cloudflare Web Analytics, sans cookie), puis mettre à jour la page Confidentialité.
