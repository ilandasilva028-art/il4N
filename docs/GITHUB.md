# GitHub au service de Claude · mode d'emploi
Mis en place le 21-23/12/2026.

## Contrôles automatiques
| Quand | Quoi | Où |
|---|---|---|
| Avant chaque `git commit` | scan des secrets + contrôle des maquettes de site indexées (faits sourcés + `verif_site.cjs`) | `.githooks/pre-commit` |
| À chaque push / PR | pareil, sur GitHub (croix rouge si erreur) | `.github/workflows/controle.yml` |
| À la main | `bash studio/OUTILS/verifier_sites.sh SITE/index.html` | |

- **Activer le crochet sur un nouveau clone (PC d'Ilan compris)** : `git config core.hooksPath .githooks`.
- `verif_faits.py` : tout téléphone, e-mail ou Instagram affiché doit figurer dans `studio/CLIENTS/<CLIENT>/CLAUDE.md`.
- `scan_secrets.sh` : bloque tokens Netlify/GitHub/API, clés privées, mots de passe en clair.
- Contourner (décision d'Ilan seulement) : `git commit --no-verify`.
- Les dossiers d'archive (ex. `EN-LIGNE-16-12`) ne sont contrôlés que s'ils sont modifiés.

## Tickets (Issues)
Deux modèles : « Retour client » et « Nouveau projet client » (`.github/ISSUE_TEMPLATE/`). Un ticket par retour ; fermer à la livraison ; la leçon va dans `docs/LECONS.md`.

## Pas encore fait (à décider par Ilan)
- **Netlify relié à GitHub** (lien de démo automatique à chaque push) : se fait dans le compte Netlify, avec ton accord. Gratuit.
- **Relecture** : `/code-review` et l'agent `directeur-artistique` sur demande. Pas de pull request sans demande.
- Dépôt déplacé : adresse actuelle `https://github.com/ilandasilva028-art/il4N` (à mettre à jour avec `git remote set-url origin …` sur le PC).
