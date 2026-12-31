---
name: il4n-prospection
description: 'Prospection d''IL4N STUDIO : trouver des commerces locaux, préparer appels et brouillons de mails, tenir le suivi et les relances. À utiliser pour "prospects", "appels du jour", "relance", "brouillon de mail".'
---
# Prospection IL4N STUDIO
Charge d'abord `il4n-regles`. Fichiers du dépôt : `reports/appels.md`, `reports/suivi-prospection.md`, `reports/direction.md` (état + priorités, à lire en premier).

## Cibles
Petits commerces et artisans de Sarrians, Carpentras, Avignon, Vaucluse : restaurants, boulangeries, coiffeurs/barbiers/beauté, artisans (maçon, terrassier…), coachs. Priorité : sans site ou site faible.

## Étapes
1. **Trouver** : recherche web de commerces sans site ou avec un site faible. Noter nom, ville, téléphone, source dans `.prive/`. Numéros d'annuaires tiers = « à vérifier sur Google Maps ». Écarter ceux déjà dans `reports/suivi-prospection.md` en refus/stop.
2. **Qualifier** : une offre précise par commerce (menu, flyer, site…). Le prix ne se dit qu'après une question.
3. **Appel** : script dans `.claude/skills/il4n-vente/SKILL.md`, première phrase dans `.claude/skills/il4n-prospection/ACCROCHES.md`. Restaurants : mardi-vendredi 10h-11h30 ou 14h30-16h. Ilan appelle lui-même ; Hermes prépare la liste du jour dans `.prive/` (jamais dans le dépôt, il est public).
4. **Mail** : rédiger un BROUILLON (Gmail create_draft si disponible, sinon fichier texte). Court, personnalisé (un détail vrai sur le commerce), une seule question. Jamais d'envoi.
5. **Relance** : une relance par mail à J+7, préparée puis validée par Ilan, jamais sur Instagram, puis stop. Un « non » = remerciement, statut « perdu », aucun nouveau contact.
6. **Suivi** : mettre à jour `reports/suivi-prospection.md` (statuts : à vérifier → contacté → réponse → maquette demandée → maquette envoyée → devis → gagné/perdu) et 3 lignes dans `reports/direction.md`.

## Sortie à Ilan
5 lignes max : combien de nouveaux prospects, les appels du jour, ce qui attend son accord.
Si un prospect veut une maquette : écrire la demande dans `hermes/demandes-claude.md`.
