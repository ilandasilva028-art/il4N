---
name: il4n-prospection
description: Trouver de nouveaux commerces du Vaucluse, préparer mails et DM Instagram, suivre les relances. Pour prospects, DM, mail, relance, liste du jour.
---
# Prospection il4n
**Lire `il4n-preuves` : nos vrais chiffres passent avant les conseils du web.**
Charger aussi `il4n-maison`. Script téléphone : skill `il4n-vente`.

## 0. Le bon client d'abord (avant de chercher un nom)
Chercher un **besoin visible**, pas un métier. Un signe = une offre :
| Ce qu'on voit | Ce qu'on propose |
|---|---|
| Vient d'ouvrir, enseigne neuve, rien sur internet | site, ou carte de visite |
| Beaucoup de publications, mais « prix en message privé » ou « réservez par message » | site avec rendez-vous (montrer la maquette onglerie) |
| Menu photographié, flou ou écrit à la main | menu |
| Pizzeria, snack : commande au téléphone seulement | site avec commande (montrer la maquette pizza) |
| Événement, marché, portes ouvertes annoncé sous 6 semaines | flyer ou affiche |
| Commerce repris, ou « Récemment ouvert » / ouverture à venir sur Google | ce qui sert le jour de l'ouverture : menu, carte, flyer, puis site |
| Site cassé : page morte, bouton ou numéro qui ne marche pas | dire le fait, sans dramatiser ; vu sur téléphone, capture datée, revérifié le jour de l'appel |
| Fiche Google vide ou horaires faux | le constat d'abord, puis le site |
Le signe est **vu et daté** (lien gardé sur la page privée). Pas de signe = pas de contact.

## La fiche d'un prospect (5 lignes, page privée)
Qui · le signe vu (lien, date) · une offre · la première phrase, avec un détail que lui seul reconnaît · le canal. Si la première phrase marche pour un autre commerce, elle est à refaire.
La maquette d'un vrai commerce se montre à lui seul. À un autre, on montre un commerce imaginaire ou un travail autorisé.

## Rendre des comptes
Un appel = un seul but (rendez-vous, relance ou vente) et une case résultat. Celui qui nous a écrit et attend une réponse passe avant tout le monde. Un prospect encore dans son délai est « en attente », pas « raté ».
10 prospects vus, 3 gardés, c'est une bonne journée. Écrire pourquoi les autres sont écartés, en un mot chacun.

## 1. Trouver (10 bons valent mieux que 100)
- Nouvelles ouvertures : `python3 -I outils/prospects/nouveaux.py 120 <fichier hors dépôt>` (registre officiel, refus de prospection déjà écartés). Garder `lieu = local`, 25 km au plus.
- Reprises (lundi) : `python3 -I outils/prospects/reprises.py 60 <fichier hors dépôt>` (journal officiel BODACC). Le nouveau patron refait souvent son image : contact dans les 60 jours. Ne jamais parler du prix de vente ni de l'ancien patron.
- Sans site : recherche web `nom + ville`, page Facebook, Instagram, fiche provenceguide. Absence de site = « à vérifier sur Google Maps » tant qu'elle n'est pas vue.
- Instagram : chercher `métier + ville` (ex. « coiffeur Monteux »), lieux géolocalisés, comptes qui publient mais n'ont ni site ni lien de réservation.

## 2. Trier (sur 10, garder à partir de 7)
Numéro seulement caché dans le code d'une page = non public, on ne l'utilise pas.
Preuve vue (pas de site, enseigne ou menu provisoire) 3 · ouvert depuis moins de 4 mois 2 · métier qui vit du passage ou de Google 2 · local ou numéro public 2 · ni chaîne ni agence 1.
**Chaud** = signe de moins de 90 jours + problème que notre offre règle + décideur joignable. On appelle les chauds d'abord ; sans les trois, pas de maquette.

## 3. Une seule offre d'entrée par métier
Resto, snack, boulangerie : menu ou flyer · coiffure, beauté : carte fidélité + QR · artisan : carte de visite ou site. Le reste après le premier oui.

## 4. Canaux, dans cet ordre
1. **Passage** avec UN visuel à son nom (le plus fort, déjà écrit dans nos consignes).
2. **Appel** (skill vente).
3. **DM Instagram** (ci-dessous).
4. **Mail** (mails en masse depuis fin octobre, surtout hors Vaucluse : presque aucune réponse positive).

## 5. DM Instagram : préparé par l'agent, envoyé à la main par Ilan
Aucun outil connecté n'envoie de DM, et les envois automatiques à froid risquent le blocage du compte. Ne jamais prétendre qu'un DM est parti.
- Avant : suivre le compte et laisser un commentaire vrai et précis sur une publication.
- Message : 3 phrases, moins de 300 signes, aucun lien, une question oui/non.
  « Bonjour ! Je suis Ilan, graphiste à Sarrians. J'ai vu {détail vrai de leur page}. Je peux vous montrer une idée de {menu / carte / page} à votre nom, gratuitement ? »
- S'il répond oui : préparer le visuel à son nom, puis le prix du site.
- Jamais deux fois le même texte mot pour mot. 10 par jour au plus (repère maison, pas une règle Instagram).
- Fiche : collection `dms` de la page « Le bureau il4n » {jour, nom, ville, compte, constat, message, etat : « À envoyer » / « Envoyé » / « Répondu » / « Stop »}.

### Groupes Facebook : préparé par l'agent, publié à la main par Ilan
Aucun outil connecté ne publie dans un groupe. Un message par jour au plus, jamais le même texte dans deux groupes, règles du groupe lues d'abord (beaucoup refusent la pub ou la limitent à un jour).
- Une chose utile ou un avant/après, 4 lignes au plus, signé Ilan de Sarrians, une question facile. Pas de lien, pas de prix.
- Une fois sur trois au plus on parle de ce qu'on vend. Le reste : conseil, coup de main, question aux commerçants.
- Fiche : collection `posts` du bureau, reseau « Groupe Facebook », etat « À poster à la main ».

## 6. Mail
Modèle validé : `agents/ROUTINE-MATIN.md` (ne pas changer le sens). Objet `{Nom} : une idée pour vous`. Source de l'adresse + « répondez stop » obligatoires. Adresse jamais devinée.

## 7. Relances
Une seule par personne : mail à J+7, DM à J+5 (préparé, Ilan l'envoie). La relance apporte du neuf (le visuel fait), pas « je reviens vers vous ». Avant : liste stop et « Envoyés » (un autre outil d'Ilan écrit aussi). Refus ou « stop » = liste stop, pour toujours, sur tous les canaux.

## 8. Mesurer (vendredi)
Contactés · réponses · « oui, montrez-moi » · ventes, par canal. Changer une seule chose à la fois. 10 essais sans oui = changer.

## Confidentialité
Noms, téléphones, adresses, comptes : **seulement** sur les pages privées. Jamais dans le dépôt.

## Sources
Structure DM : https://swello.com/fr/blog/instagram-prospection/ (à tester chez nous) · mails et CNIL : https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique · aucune donnée fiable trouvée sur le taux de réponse des DM aux commerces.

## Appris dans les dossiers d'Ilan (30/12/2026)
- Jamais « je viens de finir un projet pour une cliente », « j'ai de la place cette semaine » ou « près de chez vous » si ce n'est pas vrai ce jour-là.
- Une seule offre par mail.
