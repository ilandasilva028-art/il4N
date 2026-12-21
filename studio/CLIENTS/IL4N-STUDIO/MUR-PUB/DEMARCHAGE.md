# Démarchage · La Page Blanche (semaines 2 et 3)

Objectif : 5 à 10 commerces rencontrés par semaine, à Sarrians et environs. Rien d'inventé : seuls les prix et conditions de la page sont annoncés.

## Avant de sortir
- La page est en ligne (Cloudflare) et testée sur ton téléphone.
- Pour chaque commerce visé : **l'aperçu de sa case** (outil ci-dessous). Cela se prépare avec le logo trouvé sur sa page publique ou sa vitrine ; il ne sert qu'à lui montrer, il n'est publié nulle part sans son accord.
- Sur toi : téléphone chargé, cartes de visite, `MODELE-FACTURE.md` à portée de main.

## Faire l'aperçu d'un commerce
```
NODE_PATH=$(npm root -g) node studio/CLIENTS/IL4N-STUDIO/MUR-PUB/apercu_commerce.cjs logo.png "Nom du commerce" 25 apercu-nom.png
```
(25 = numéro de la case, de 1 à 41.) Le logo n'est jamais modifié ; l'image porte la mention « Aperçu · non publié ».

## Qui visiter (catégories, pas de noms inventés)
Commerces de proximité avec un logo et un site ou un Instagram : restauration, coiffure et beauté, artisans, fleuristes, garages, boutiques. Commence par ceux que tu connais déjà ou qui t'ont déjà commandé un visuel.

## Le pitch (30 secondes)
> « Bonjour, je suis Ilan, graphiste ici à Sarrians. J'ai créé une page web avec des cases : chaque commerce met son logo, et un clic dessus ouvre son site ou son Instagram. Je la publie chaque jour sur mes réseaux. Voilà votre logo dans une case. Ça coûte 10 € par an pour un petit, 40 € pour un moyen. Vous validez l'aperçu avant de payer. »

Puis **un seul appel à l'action** : « Je vous réserve cette case ? »

## Objections
| Ils disent | Tu réponds |
|---|---|
| « Ça rapporte combien de clients ? » | « Je ne promets pas de nombre de visites. Je promets une publication chaque jour et votre logo visible 12 mois. À 10 €, c'est moins d'1 € par mois. » |
| « C'est cher » | Proposer le Petit : « 10 € par an, moins d'1 € par mois. » |
| « Je n'ai pas de logo » | « Je le crée, sur devis. » (porte d'entrée vers ton activité de graphiste) |
| « Je vais réfléchir » | « Je vous envoie l'aperçu par WhatsApp. Les cases se prennent dans l'ordre des demandes. » Ne jamais dire qu'il n'en reste plus si c'est faux. |
| « Qui verra la page ? » | « Elle est publiée chaque jour sur @il4n_Studio. Je ne promets pas de chiffre. » |
| « Je préfère payer plus tard » | « Vous ne payez qu'après avoir validé l'aperçu. » |

## Après un oui
1. Il remplit le formulaire de la page (ou tu le fais avec lui) : la demande arrive sur ton WhatsApp.
2. Tu confirmes l'aperçu, tu lui envoies tes coordonnées de virement, tu fais la facture (`MODELE-FACTURE.md`).
3. Paiement reçu : logo dans `PAGE-BLANCHE-WEB/annonceurs/`, ligne dans `annonceurs.json`, nouveau zip dans Cloudflare.
4. Tu lui envoies le message de repartage de `POSTS-QUOTIDIENS.md`. Avec son accord, tu le mets « à la une ».

## Suivi des visites (à recopier)
| Date | Commerce | Case proposée | Réponse | Prochaine action |
|---|---|---|---|---|
| | | | | |

## À ne pas faire
- Pas de chiffre de visites, de clients ou de résultats promis. Pas de fausse rareté.
- Pas de logo d'un commerce publié sans son accord écrit (WhatsApp suffit).
- Pas de pression : un « non » aujourd'hui, un rappel dans un mois.
