# Techniques de vente · La Page Blanche

Règle d'Ilan : rien d'inventé. Donc **aucune fausse urgence, aucun faux compteur, aucun faux avis**. Les techniques ci-dessous sont toutes utilisables avec des faits vrais.

## 1. Sur la page (appliqué dans `page-blanche.html`)
| Technique | Comment | Fait |
|---|---|---|
| Bénéfice dans le titre | « Votre logo sur la page blanche » + un clic = leur site ou leur Instagram | oui |
| Prix affichés, simples | 3 prix par an, pas de devis pour commencer (l'argument « tarifs affichés » du site IL4N) | oui |
| Prix par mois (reformulation) | 10 €/an = moins d'1 € par mois ; 40 €/an = 3,33 € ; 100 €/an = 8,33 € | oui |
| Ancrage | on montre d'abord le Bandeau à 190 €, puis le Grand à 100 € : le Moyen et le Petit paraissent légers | oui |
| Rareté réelle | « X emplacements libres sur 41 », calculé depuis les vraies données | oui |
| Prix de lancement | « garanti à votre premier renouvellement » (écrit sur la page et dans les conditions) | oui |
| Réduction du risque | « Vous validez votre visuel avant de payer » (déjà un argument du site) | oui |
| Visualisation | le visiteur tape son activité, elle s'affiche dans la case choisie ; bouton « voir un exemple » (logos imaginaires étiquetés) | oui |
| Facilité | formulaire de 5 champs + bouton WhatsApp (numéro déjà sur le site) | oui |
| Un seul appel à l'action | « Choisir mon emplacement » partout | oui |
| Vente additionnelle | pas de logo prêt → il4n Studio le crée, sur devis | oui |
| Traitement des objections | FAQ : visites ? durée ? contenu refusé ? paiement ? changer le lien ? | oui |
| Confiance | lien vers les avis Google déjà sur le site, aucun chiffre d'avis cité | oui |
| Preuve sociale | **vide pour l'instant** : dès le 1er annonceur, ajouter « Ils sont sur la page » avec son vrai logo | plus tard |

## 2. Au quotidien (réseaux)
- **Un post par jour** : un annonceur différent à la une (logo + une phrase + « cliquez sur la page »). C'est LE vrai argument : l'annonceur est mis en avant chaque jour de rotation. **À confirmer par Ilan avant de le promettre.**
- Cycle de 7 jours : lun. annonce de la page · mar. « il reste X zones » · mer. un annonceur à la une · jeu. coulisses (création d'un visuel) · ven. un annonceur · sam. question aux commerçants (« votre logo serait où ? ») · dim. bilan de la semaine (vrais clics seulement).
- Répondre vite aux messages (rapidité = confiance), et toujours proposer WhatsApp.
- Compteur de clics par logo : si Ilan le met en place, l'envoyer à chaque annonceur chaque mois (preuve réelle → renouvellement).

## 3. Démarchage (commerçants de Sarrians et alentours)
Message court (WhatsApp / en boutique) :
> Bonjour, je suis Ilan, graphiste à Sarrians. Je lance une page où des commerces locaux affichent leur logo : un clic sur le logo ouvre votre site ou votre Instagram. À partir de 10 € par an. Je peux vous montrer à quoi ça ressemblerait avec votre logo, sans engagement ?

Techniques : commencer par les commerçants déjà connus (confiance) · montrer **leur** logo dans la page avant de parler prix (aperçu gratuit) · proposer le choix entre 2 tailles, pas « oui/non » · finir par une question simple (« je vous réserve la 7 ? »).

## 4. Objections et réponses honnêtes
| Objection | Réponse |
|---|---|
| « Combien de visites ? » | « Je ne promets pas de chiffre. La page est promue chaque jour sur Instagram. À 10 € l'an, vous testez pour moins d'1 € par mois. » |
| « C'est cher » | Reformuler par mois. Proposer la taille Petit. |
| « Je n'ai pas de logo » | « Je le crée, sur devis. Vous validez avant de payer. » |
| « Je vais réfléchir » | Proposer de lui envoyer l'aperçu avec son logo, et de le recontacter à une date qu'il choisit. |
| « Pourquoi vous ? » | Un graphiste local, tarifs affichés, vous validez avant de payer. |

## 5. À ne pas faire
- « Plus que 2 places ! » si c'est faux. « Offre jusqu'à minuit » sans vraie fin. Faux avis, faux logos de clients.
- Promettre des clients, des ventes ou un nombre de visites.
- Montrer un logo sans l'accord de son propriétaire (aperçus : envoi privé seulement).

## 6. À décider par Ilan
Décidé le 20/12/2026 : bandeau 190 €/an · Ilan poste chaque jour sur les réseaux · pas de TVA (« TVA non applicable, art. 293 B du CGI »).
Reste : mentions légales et CGU à adapter à la vente d'emplacements (celles du site IL4N).

## 7. Les 7 améliorations du concept : où elles en sont
| # | Amélioration | État |
|---|---|---|
| 1 | Public local (Sarrians et environs) | Fait : texte de la page |
| 2 | Annonceur à la une dans le post du jour | Fait : bandeau « À la une » qui **tourne seul chaque jour** (sans déploiement, donc sans consommer de crédits Netlify) ; l'annonceur du jour est le même que celui de ton post. Champ `une:true` pour en forcer un. Invisible tant qu'il n'y a personne. |
| 3 | Compteur de clics par logo + bilan mensuel | Code prêt (`netlify/functions/go.mjs`, `stats.mjs`, test de la logique OK avec un faux stockage). **Pas encore testé sur le vrai Netlify** et il faut un déploiement Git ou CLI (le glisser-déposer ne déploie pas les fonctions). Interrupteur `SUIVI_CLICS` sur la page, éteint. |
| 4 | Rareté réelle | Fait : « X emplacements libres sur 41 » calculé |
| 5 | Mur des fondateurs | Fait : étiquette « Fondateur » sur la case + bandeau (invisible tant que vide). Combien de fondateurs et quel avantage : décision d'Ilan |
| 6 | Annonceurs qui repartagent | Fait : après l'envoi du formulaire, boutons « envoyer la page à un commerçant » et « copier le lien » + message dans `POSTS-QUOTIDIENS.md` |
| 7 | Rappel avant renouvellement | Fait : `suivi.py rappels` (testé) : liste + message prêt, rien n'est envoyé tout seul |

## 7 bis. Corrections issues de l'analyse du 20/12
- Les liens portent automatiquement `utm_source=il4nstudio&utm_medium=page-blanche` : l'annonceur voit dans ses propres statistiques les visites venant de la page (marche sans fonction Netlify).
- Conditions écrites sur la page (durée 12 mois, prolongée si la page est indisponible plus de 7 jours, paiement après validation, facture, contenu refusé = rien à payer, renouvellement, aucune visite promise, liens publicitaires).
- Barre « Réserver » mobile : apparaît après le premier écran, disparaît sur le mur et le formulaire.
- Bandeau agrandi (3 rangées) : plus visible, plus facile à toucher sur téléphone. Prix : 190 €/an.
- La page blanche est remontée dans le premier écran, plus grande, avec un halo violet : c'est la première chose qu'on voit.
- Documents : `MODELE-FACTURE.md`, `TEST-7-JOURS.md`.

## 8. Pour ajouter un vrai annonceur
Ajouter une ligne dans `annonceurs.json` (voir A-LIRE.md) et déposer son logo dans `annonceurs/`. La page se met à jour : case prise, compteur, fondateurs, à la une.
