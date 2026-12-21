# Pack Présence · dossier de lancement (préparé le 21/12/2026)

Tout ce qu'il faut pour vendre le Pack Présence (site 290 € + Tranquillité 100 €/an + **abonnement réseaux 39 €/mois**).
Le raisonnement et les chiffres sont dans `docs/PLAN-CASHFLOW-30J.md`.

**Rien n'est publié ni envoyé.** Tout ce qui suit est prêt, il reste à Ilan de décider et d'agir (voir `06-CHECKLIST-ILAN.md`).

| Fichier | Contenu |
|---|---|
| `01-PROSPECTION.md` | script réseau, 3 emails à froid avec mentions obligatoires, trame d'appel 20 min, objections |
| `02-CONDITIONS-ABONNEMENT.md` | **brouillon** de conditions de l'abonnement (à relire avant usage) |
| `03-RAPPORT-MENSUEL-MODELE.md` | rapport d'une page à envoyer chaque mois |
| `04-SUIVI-PROSPECTS.csv` | tableau des prospects (vide, à remplir) |
| `05-KPI-30J.csv` | objectifs semaine par semaine du 21/12/2026 au 19/01/2027 + colonnes « réel » |
| `06-CHECKLIST-ILAN.md` | ce qu'Ilan doit faire lui-même, dans l'ordre |
| `exemple-mois/` | **exemple d'un mois d'abonnement** (4 visuels, post + story, « Exemple · commerce imaginaire ») à montrer aux prospects. **Note du directeur artistique : 8,1/10 (21/12/2026)** : message 8, hiérarchie 8, lisibilité 8, contraste 8, alignements 8, respiration 8, couleurs 8, finition 8, exactitude 9, mentions 8. Mineur : aligner le badge « Exemple » partout, grain ou photo pour monter à 9 |

## Produire un mois d'abonnement pour un vrai client
1. Copier `studio/CLIENTS/_MODELE/` vers `studio/CLIENTS/<CLIENT>/` ; remplir `CLAUDE.md`, `BRIEF.md`, `STYLE.md` avec les infos exactes du client.
2. Copier `studio/MODELES-RESEAUX/exemples/zinc-mois-abonnement.json`, mettre `"fictif": false`, remplacer **chaque** info par celle du client (champ `source` obligatoire).
3. `NODE_PATH=$(npm root -g) node studio/MODELES-RESEAUX/moteur/generer.cjs brief.json sortie/<client>-<mois>`
4. Regarder `_planche.jpg`, noter la grille `docs/GRILLE-CRITIQUE.md` (rien sous 8/10), relire `LEGENDES.txt`.
5. Livrer dans `LIVRAISON/FINAL-<MOIS>/2-RESEAUX/` + rapport du mois (`03-…`).
Objectif de temps : 1 h 35 par abonné et par mois ; **chronométrer les 3 premiers** et corriger le plan.

## Prospects de départ
`04-SUIVI-PROSPECTS.csv` contient les **10 artisans** déjà préparés le 14/11/2026 (Sarrians, Aubignan, Loriol-du-Comtat, Monteux). Source : dépôt `claude-code-ios`, branche `claude/il4n-directeur-artistique`, `il4n-studio/offre-site-vitrine/prospection/` (fiche + scripts d'appel personnalisés par entreprise).
Aucun numéro ni e-mail n'est rempli : à chercher sur Google Maps / PagesJaunes avant l'appel. **Revérifier le constat (« pas de site ») le jour de l'appel.** Premier produit à leur proposer : le **site à 290 €** ; l'abonnement réseaux vient ensuite.
