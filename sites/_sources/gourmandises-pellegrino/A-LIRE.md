# Les Gourmandises Pellegrino, site de commande (24/12/2026)
- Site : `sites/gourmandises-pellegrino/` (index.html + mentions.html, 232 Ko en tout). Pas en ligne, `noindex`. L'ancienne maquette reste dans `sites/alex-pellegrino/`.
- Idée : un étal de marché dessiné. On touche un gâteau, il vole dans la boîte. On choisit son marché (7 villages dessinés) ou l'envoi, on laisse son nom, la boîte se ferme avec un ruban.
- Vrai (carte d'Alex) : nom, téléphone, e-mail, Instagram, planning des marchés, 9 cases + étoile, fouet et spatule, noir et cuivre.
- **Exemples à remplacer** : les 8 gâteaux. Aucun prix n'est inventé : « prix à compléter ». Dès qu'un prix est mis, le total se calcule seul.
- Changer un gâteau ou un prix : liste `GATEAUX` en haut de `page.py`, puis `python3 page.py ../../gourmandises-pellegrino`. Contrôle : `node test.js`.

## À demander à Alex
1. La liste de ses gâteaux et biscuits, le prix de chacun, vendu à la pièce, au sachet ou au poids ?
2. Les allergènes de chaque gâteau.
3. Combien de jours avant faut-il commander ? Minimum de commande ?
4. Envoi par la poste : oui ou non, quels gâteaux, quels frais ? (Aujourd'hui cupcake, gâteau au chocolat et tarte sont bloqués à l'envoi : à valider.)
5. Le planning des marchés est-il toujours bon ? Les heures ?
6. Comment on paie : sur le marché, virement, lien de paiement ?
7. Statut, adresse, SIRET, médiateur de la consommation (mentions légales).
8. Photos du stand et des gâteaux, s'il y en a. Récompense de la carte de fidélité.

## Mise en ligne (après accord d'Ilan et d'Alex)
Passer `MAQUETTE = False`, relancer `page.py`, déposer le dossier complet `gourmandises-pellegrino/`, activer la détection des formulaires Netlify et l'alerte e-mail vers lesgourmandisespellegrino@gmail.com, faire une vraie commande d'essai, puis retirer `noindex`. L'adresse prévue sur le QR est lesgourmandisespellegrino.netlify.app : la garder.
