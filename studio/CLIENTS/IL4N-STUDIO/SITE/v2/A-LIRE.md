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
- Compléter mentions légales : statut, SIRET, adresse, durée de conservation.
- Confirmer que le 06 10 55 71 25 a WhatsApp.
- Netlify : déployer le dossier v2, vérifier Forms > détection activée + notification e-mail.
- Puis : `node verif_site.cjs https://il4nstudio.netlify.app --en-ligne`.
