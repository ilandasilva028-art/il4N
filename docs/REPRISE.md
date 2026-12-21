# Reprise de session — IL4N STUDIO (état au 16/11/2026)

À coller dans une nouvelle conversation Claude Code (dépôts `ilandasilva028-art/il4N` et `ilandasilva028-art/claude-code-ios`) :

> Tu reprends le travail d'IL4N STUDIO (Ilan Da Silva, graphiste à Sarrians, il4nstudio.netlify.app, budget 0 €).
> Lis d'abord `docs/REPRISE.md`, `docs/REFERENCE-REEL.md` et `docs/ROUTINE-QUOTIDIENNE.md` du dépôt il4N.
> Branche de travail : `claude/awesome-johnson-7m7st3`. Ne publie et n'envoie rien sans mon accord. Aucun prix ni chiffre inventé.

## Ce qui existe
| Sujet | Où | État |
|---|---|---|
| Agent « IL4N — Directeur artistique » + 7 Skills + outils (export PDF/PNG, preflight, QR) | dépôt claude-code-ios, branche `claude/il4n-directeur-artistique`, dossier `il4n-studio/` (`install.sh`) | prêt ; installation sur le Mac d'Ilan non confirmée |
| Plan de direction + analyse marché (site vitrine 290 €) | claude-code-ios `il4n-studio/direction/` | étape 1 faite (1 467 établissements, 0/16 indépendants avec site) |
| Démo site « Mistraline » (fictif) + générateur `build.py` + film HyperFrames | claude-code-ios `il4n-studio/offre-site-vitrine/` | prête, non publiée |
| Prospection : fiche 10 artisans, scripts d'appel par entreprise, `suivi.csv` | claude-code-ios `il4n-studio/offre-site-vitrine/prospection/` | **appels à faire par Ilan** |
| Vidéo prospection 10 s (musique, sans voix) + légendes | claude-code-ios `…/video-prospection/publication/` | prête, non publiée |
| Reels Noël : flyers −20 % et site 261 € (voix clonée ref22, sous-titres) | il4N `reels/2026-11-noel/*/livraison/final.mp4` + `LIVRAISON.md` | prêts ; **flyers à publier avant le 25/11** |
| Visuels fixes Noël (post + story : flyers, site, menu 39 €) | il4N `posts/2026-11-noel-20/` | prêts, non publiés |
| Plan cash flow 30 jours (offre « Pack Présence », calculs, feuille de route) | il4N `docs/PLAN-CASHFLOW-30J.md` | V2 du 20/12/2026 (500 € nets, 25 h/sem, abonnement réseaux 39 €/mois) |
| Dossier de lancement Pack Présence : prospection, conditions (brouillon), rapport mensuel, suivi, KPI, checklist, exemple d'un mois de visuels | il4N `studio/OFFRE-PACK-PRESENCE/` | prêt le 21/12/2026 ; **Ilan : ACRE, choix v2/v3, Stripe, mise en ligne** |
| Site v2 avec l'offre « Abonnement réseaux » (98/100 en mode mise en ligne, 0 erreur) + zip à déposer | il4N `studio/CLIENTS/IL4N-STUDIO/SITE/v2/` et `site-v2-pret-a-deployer.zip` | **non en ligne** (accord d'Ilan + Netlify) |
| Cartes de visite v1 à v7 (sobre, billet, ticket, ticket découpé + CutContour, ticket gagnant, MAXI MAQUETTE à gratter, MAXI MAQUETTE carte) | il4N `studio/CLIENTS/IL4N-STUDIO/CARTES-VISITE/LIVRAISON/` (+ `LISEZMOI.md`) | prêtes ; **Ilan doit choisir et imprimer** |

Numéros de suivi des cartes déjà attribués : 0001-0024 (billet), 0025-0051 (tickets), 0052-0078 (gagnant), 0079-0114 (maxi à gratter), 0115-0141 (maxi carte). Prochain numéro libre : **0142**.

## À faire (par ordre)
1. **Site** : corriger le tableau « Quel flyer choisir ? » (Flyer Start affiche 17 €, la carte 16 €) — avant de publier la vidéo flyers.
2. Publier le reel « Noël −20 % flyers » (légende dans `reels/2026-11-noel/LIVRAISON.md`) avant le 25/11 ; variante « offre de décembre » à prévoir après.
3. Choisir la carte de visite et imprimer (planche A4 maison ou imprimeur).
4. Faire les 10 appels de prospection et remplir `suivi.csv` ; bilan après 10 jours (≥ 2 intéressés = on continue).

## Leçons techniques (à garder)
- PDF imprimeur depuis Chromium : polices **TTF** (pas OTF/CFF ni variables → Type3), pas de `text-stroke`, dégradés ou opacité (rasterisés).
- Voix clonée Chatterbox : accélération ≤ ×1,05 ; vérification Whisper avec le modèle **medium** (small se trompe).
- Mentions « tu as gagné » : le lot doit être réel et sans obligation d'achat ; pas de noms de jeux FDJ ; pas de dépôt dans la rue.

## Qualité des visuels (20/12/2026)
Outils en place : `verif_visuel.cjs` (contrôle auto), `docs/GRILLE-CRITIQUE.md` (10 critères, rien sous 8), agent `.claude/agents/directeur-artistique.md`, `BRIEF.md` + `STYLE.md` dans `studio/CLIENTS/_MODELE/`.
À faire : remplir un `STYLE.md` pour chaque client existant (Régine Roux, Pellegrino, IL4N, Terrassier).
