---
name: il4n-prospection
description: Trouver de nouveaux commerces du Vaucluse, préparer mails et DM Instagram, suivre les relances. Pour prospects, DM, mail, relance, liste du jour.
---
# Prospection il4n
Charger aussi `il4n-maison`. Script téléphone : skill `il4n-vente`.

## 1. Trouver (10 bons valent mieux que 100)
- Nouvelles ouvertures : `python3 -I outils/prospects/nouveaux.py 120 <fichier hors dépôt>` (registre officiel, refus de prospection déjà écartés). Garder `lieu = local`, 25 km au plus.
- Sans site : recherche web `nom + ville`, page Facebook, Instagram, fiche provenceguide. Absence de site = « à vérifier sur Google Maps » tant qu'elle n'est pas vue.
- Instagram : chercher `métier + ville` (ex. « coiffeur Monteux »), lieux géolocalisés, comptes qui publient mais n'ont ni site ni lien de réservation.

## 2. Trier (sur 10, garder à partir de 7)
Preuve vue (pas de site, enseigne ou menu provisoire) 3 · ouvert depuis moins de 4 mois 2 · métier qui vit du passage ou de Google 2 · local ou numéro public 2 · ni chaîne ni agence 1.

## 3. Une seule offre d'entrée par métier
Resto, snack, boulangerie : menu ou flyer · coiffure, beauté : carte fidélité + QR · artisan : carte de visite ou site. Le reste après le premier oui.

## 4. Canaux, dans cet ordre
1. **Passage** avec UN visuel à son nom (le plus fort, déjà écrit dans nos consignes).
2. **Appel** (skill vente).
3. **DM Instagram** (ci-dessous).
4. **Mail** (environ 200 mails froids début décembre : 0 réponse positive).

## 5. DM Instagram : préparé par l'agent, envoyé à la main par Ilan
Aucun outil connecté n'envoie de DM, et les envois automatiques à froid risquent le blocage du compte. Ne jamais prétendre qu'un DM est parti.
- Avant : suivre le compte et laisser un commentaire vrai et précis sur une publication.
- Message : 3 phrases, moins de 300 signes, aucun lien, une question oui/non.
  « Bonjour ! Je suis Ilan, graphiste à Sarrians. J'ai vu {détail vrai de leur page}. Je peux vous montrer une idée de {menu / carte / page} à votre nom, gratuitement ? »
- S'il répond oui : préparer le visuel à son nom, puis le prix du site.
- Jamais deux fois le même texte mot pour mot. 10 par jour au plus (repère maison, pas une règle Instagram).
- Fiche : collection `dms` de la page « Le bureau il4n » {jour, nom, ville, compte, constat, message, etat : « À envoyer » / « Envoyé » / « Répondu » / « Stop »}.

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
