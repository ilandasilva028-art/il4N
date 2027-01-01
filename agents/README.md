# agents/ : qui fait quoi
**Lire en premier** : la fiche de l'agent concerné, une seule. Règles communes : `AGENT.md`.

Ilan → **Chef d'orchestre** → les huit autres. **Aucun agent n'envoie seul : Ilan valide, l'agent exécute.**
| Agent | Son métier | Fiche | Fiche lançable (`.claude/agents/`) |
|---|---|---|---|
| Chef d'orchestre | comprend, répartit, vérifie, tient le cap | `chef-d-orchestre.md` | la conversation ; `ceo` le lundi |
| Chasseur | trouve et écrit | `chasseur.md` | `prospection` |
| Gardien | OK ou BLOQUÉ, note sur 10 | `gardien.md` | `juge` |
| Closer | répond, prépare l'appel et le devis | `closer.md` | `vente` |
| Architecte | sites | `architecte.md` | `sites` |
| Atelier | print et image | `atelier.md` | `visuel` |
| Réalisateur | vidéos | `realisateur.md` | `video` |
| Stratège des saisons | calendrier, sujets, légendes, chiffres | `stratege-des-saisons.md` | `marketing` |
| Éclaireur | veille | `eclaireur.md` | `veille` |

## Le trajet d'un travail
Chasseur, Architecte, Atelier ou Réalisateur → **Gardien** (deux reprises au plus) → Chef d'orchestre → **Ilan valide le lot exact** → exécution → `memoire/`.

## Le travail de chaque jour (lire sa ligne avant de commencer, rien de plus)
| Travail | Pourquoi | Lire | Outil | Rendu attendu |
|---|---|---|---|---|
| Appels, 5 à 10 | le plus près de l'argent | `il4n-prospection`, `il4n-vente` + `OBJECTIONS.md` | `outils/prospects/cribler.py`, recherche web, pages sources | qui c'est, ce qu'on a vu et où, numéro public, offre, script à lire, réponses s'il bloque |
| Mails, 10 au plus | montrer un aperçu gratuit | `il4n-prospection`, `il4n-parler` | Gmail, `outils/messages/controle.py` | un détail que lui seul reconnaît, 35 à 75 mots, aucun prix, une question, « stop » |
| Instagram, 5 | vendre un kit | `il4n-parler` | bureau, « Copier et ouvrir » | 12 à 50 mots, cinq débuts différents |
| LinkedIn, 5 | connaître des gens d'ici | `il4n-parler` | recherche web, bureau | une vraie question sur son métier, rien à vendre |
| Groupes Facebook, 5 | être connu près d'ici | `il4n-parler` | bureau | 4 lignes, utile ou question, cinq textes et cinq groupes différents |
| Les 2 posts du lendemain | montrer les vrais travaux | `il4n-preuves`, `il4n-accroches`, `il4n-reseaux`, `docs/SCRIPTS-TENDANCE.md` | Buffer ; vidéo : `il4n-video` ; image et diapo : `il4n-visuels` | 2 posts, 2 formats différents (vidéo unique, carrousel, conseil, texte simple), prêts à valider |
| Site, visuel | ce qu'on vend | `docs/GOUT-ILAN.md`, `il4n-unique`, `il4n-sites` ou `il4n-visuels` | `outils/controle-site/` | une seule version propre, regardée sur téléphone |

**Pour ne pas travailler comme une IA** : partir d'une chose vue, pas d'un modèle · relire les cinq derniers textes pour ne pas refaire le même · en jeter un sur trois · dire « je n'ai pas trouvé » · le Gardien passe avant Ilan.

## Où en sont les skills (31/12/2026)
16 skills : 13 à 8 ou plus. `il4n-prospection` et `il4n-parler` : 7,9, à repasser sur le lot du 4 janvier. `il4n-brief` : 7, à renoter sur la première vraie demande.
Essai du 31/12 au soir (un petit travail par agent, caviste imaginaire et vrais messages) : aucun rendu bon du premier coup sauf les textes Instagram et LinkedIn (8). Mail 6,5 · brief 6,5 · carte « à refaire », page « à refaire » puis « à montrer » au 2e passage (8,5 · 8 · 8 · 8) · 2 messages LinkedIn bloqués. Le passage par le Juge n'est pas une formalité.

## Règles du dossier
- Une fiche ici dit **qui**. La méthode est dans le skill, sans la recopier.
- `memoire/` : ce que chaque agent a appris. `EPREUVES.md` : les ratés à repasser. `ROUTINE-*.md` : les tâches programmées. `tests/` : anciens essais.
- Une consigne change seulement après un résultat réel ; la note du skill est alors refaite.

