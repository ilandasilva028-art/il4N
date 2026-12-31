# Quel outil, quel skill, quand (IL4N STUDIO) — 08/12/2026
> **Ancienne version, gardée pour mémoire.** À lire à la place : `agents/README.md` (qui fait quoi).
Principe : **moins d'outils actifs = moins de tokens**. Utilise surtout ceux de ce tableau ; le reste (finance, RH, data, chrome-extension, DataRobot, pitch bancaire…) ne sert pas à ton activité.

| Quand | Skill / outil | Pour quoi |
|---|---|---|
| Chaque matin | `/anthropic-skills:brief-du-matin` | Mails, agenda, tâches : le point du jour |
| Tu trouves des commerces | `small-business:lead-finder` puis `outreach-composer` / `call-list` | Liste de prospects + messages (envoi toujours validé par toi) |
| Avant un appel ou RDV | `anthropic-skills:preparer-rdv` · `reports/appels.md` | Préparer l'échange |
| Un client demande un prix | `anthropic-skills:devis` | Devis propre aux tarifs du site |
| Pas de réponse d'un prospect/client | `anthropic-skills:relance-client` · `small-business:invoice-chase` | Relances polies, factures impayées |
| Poster sur Facebook (groupes) | `anthropic-skills:posts-groupes-facebook` · `social-media-skills:caption-writer` / `hook-writer` | Textes qui respectent les règles des groupes |
| Idées/planning de contenu | `small-business:social-content-engine` · `social-media-skills:content-calendar` | Calendrier de posts |
| Flyer/visuel rapide | `canva:canva-create-flyer` (si Canva branché) ou ton agent artistique | Maquettes |
| Vidéo de promotion | Agent artistique + `remotion:*` / ffmpeg | Reels des sites exemples |
| Site client | Agent artistique (`docs/AGENT-ARTISTIQUE-SITES.md`) + `design:accessibility-review`, `ui-design-review:review` | Créer, puis contrôler la qualité |
| Mise en ligne | `netlify-skills:netlify-deploy`, `netlify-forms` | Déployer, formulaires |
| Référencement | `marketing:seo-audit`, `small-business:seo-ai-visibility` | Audit et citation par les IA |
| Avis Google | `small-business:review-reputation` | Répondre aux avis, en demander sans les inciter |
| PDF, factures, tableaux | `anthropic-skills:pdf`, `xlsx`, `docx` | Documents propres |
| Argent | `small-business:cash-flow-snapshot`, `tax-prep`, `close-month` | Trésorerie, mois, impôts (à vérifier avec URSSAF) |
| Session trop lourde | `/anthropic-skills:reduire-tokens` | Réduire la consommation |

## Mémoire : comment ça marche
1. **`CLAUDE.md` (racine du dépôt)** : lu automatiquement à chaque session, sur n'importe quel PC qui a le dépôt. C'est la vraie mémoire du projet : qui tu es, prix, règles, où trouver quoi.
2. **`reports/direction.md`** : l'état du moment (clients, CA, priorités). Mis à jour en fin de session.
3. **Obsidian** : copie lisible pour toi, pas lue automatiquement.
4. Commande `/memory` dans Claude Code : voir/éditer les fichiers de mémoire. Pour retenir une préférence, dis « retiens que… » ou ajoute une ligne dans `CLAUDE.md`.
5. Un client = `clients/<nom>/STYLE.md` + fiche Obsidian.

## À faire sur ton PC (je ne peux pas le faire à ta place)
1. `git pull` : tu reçois `CLAUDE.md`. Dans Claude Code, lance `/init` seulement si tu veux que Claude le complète ; sinon il est déjà prêt.
2. **Alléger** : dans `/plugin`, désactive les plugins que tu n'utilises pas (garde : anthropic-skills, small-business, marketing, social-media-skills, canva, netlify-skills, design). Moins de plugins = moins de tokens à chaque message.
3. **Connexions utiles** : Gmail et Calendar (déjà), Canva si tu t'en sers, Netlify. Ne branche pas ce que tu n'utilises pas.
4. **Commandes à connaître** : `/memory`, `/clear` entre deux sujets (économise), `/compact` si la session est longue, `/plugin`, `/mcp`.
5. **Deux conversations distinctes** : « Directeur » (stratégie, suivi, prospection) et « Agent artistique » (création). Chacune lit `CLAUDE.md`.

## Ce que je ne peux pas faire d'ici
Installer ou désactiver des plugins sur ton PC, ni modifier tes réglages. Je te donne la liste ; tu l'appliques en 5 minutes dans `/plugin`.

## Design IA (12/12/2026)
Voir `docs/STACK-DESIGN-IA.md` : MotionSites/AI Studio écartés (payant ou inadapté), Nano Banana pour fonds/textures, maquette cinématique `demos/cinematique/`.

## Ressources design reçues le 26/12 (vérifiées par recherche)
- **animejs.com** : animations, gratuit (MIT). Pour un effet difficile à faire à la main ; fichier copié dans le site, pas de chargement externe.
- **21st.dev** : composants React ; gratuit limité (2 copies par jour), payant ensuite. Idées seulement, nos sites sont en HTML simple.
- **ui.shadcn.com** : composants React, pas adaptés à nos sites.
- **minimal.gallery** : inspiration épurée, à l'opposé du goût d'Ilan (coloré, détaillé).
- **sceneai.art** : prompts, annoncé payant par un annuaire : ne pas acheter. **vibeprompts.dev** : introuvable en recherche.
