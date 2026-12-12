# IL4N STUDIO sous Hermes Agent (prospection + marketing)
Claude garde : sites, visuels, supports, maquettes. Hermes fait : prospection et marketing.

## Installer (sur ton ordi, pas dans le cloud)
1. Installer Hermes Agent (voir https://hermes-agent.nousresearch.com/docs), puis `hermes setup` et `hermes model`.
2. Cloner le dépôt `il4N` sur l'ordi. Copier les skills : `cp -r hermes/skills/* ~/.hermes/skills/` (ou déclarer `hermes/skills` comme dossier de skills externe).
3. Lancer `hermes` depuis la racine du dépôt (il y lit les fichiers `reports/` et `docs/`).
4. Test : « Utilise il4n-prospection : prépare les appels du jour. » Puis « il4n-marketing : calendrier de la semaine. »

## À savoir
- Format des skills : dossier + `SKILL.md` (standard agentskills.io). Les commandes exactes sont à vérifier dans la doc officielle.
- Coût : Hermes demande une clé API (OpenRouter ou Nous Portal) payante. Fixer un plafond de dépense avant.
- Hermes n'a pas accès à tes connecteurs Claude (Gmail, Canva, Buffer). Sans connecteur : il écrit les brouillons en fichiers, tu les copies. Ne lui donne Gmail qu'en brouillon.
- Les règles d'envoi sont dans `il4n-regles` : rien ne part sans ton accord.
- Échange avec Claude : `hermes/demandes-claude.md`.
