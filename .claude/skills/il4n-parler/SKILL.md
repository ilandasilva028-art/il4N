---
name: il4n-parler
description: Écrire et parler comme Ilan, pour que ça vende sans sentir l'IA. Obligatoire avant tout mail, DM, message LinkedIn, script de vidéo, légende, accroche ou script d'appel.
---
# Parler comme Ilan
Charger aussi `il4n-preuves` : nos chiffres passent avant ceux du web.
**Le test : Ilan pourrait-il le dire au comptoir, sans rougir ? Lire à voix haute. Si ça accroche, réécrire.**

## Les 7 règles
1. **Lui d'abord.** La 1re phrase parle de lui (son plat, sa rue, son geste). Ilan arrive après, en une ligne.
2. **Un détail vrai qui mène à la demande.** On enlève le détail et le message tient encore ? Alors le détail décore : refaire.
3. **Rien trouvé de vrai = pas de compliment.** On pose une question, ou on n'écrit pas.
4. **Des mots qu'on voit** : ardoise, vitrine, volet, 19 h. Jamais visibilité, solution, présence en ligne, image de marque.
5. **Une demande, facile à accepter en un mot.** « Je vous l'envoie ? » plutôt que « On prend rendez-vous ? ».
6. **Dire vrai, même petit.** « Je débute à Sarrians » vaut mieux qu'un faux « nos clients ».
7. **Couper la dernière phrase** si elle résume ou fait joli.

## Ce qui trahit l'IA
- « Ce n'est pas un flyer, c'est une invitation » (pas X, mais Y) · la petite phrase choc à la fin · trois mots en rafale · la question posée puis répondue tout de suite · « Imaginez… » · « Et si… ? »
- « J'espère que vous allez bien », « Je me permets », « Je suis tombé sur votre page », « J'adore votre univers », « N'hésitez pas », « Au plaisir d'échanger ».
- Tirets longs, gras, emojis en puces, phrases toutes de la même longueur, dix messages bâtis pareil.
- Une fausse hésitation ou une faute exprès : non plus. On parle simple, on ne joue pas.
- **Le lot trop bien rangé** : chaque message est bon, mais les cinq disent la même chose dans le même ordre. C'est notre tic du 31/12.

## Une forme par message (jamais deux fois la même dans un lot ; en essai, on compte les réponses)
1. **La question seule** : « Vous faites encore les plannings au cahier ? »
2. **Le fait, sans question** : « J'ai cherché vos horaires, j'en ai trouvé deux différents. »
3. **La chose déjà choisie pour lui** : « J'en ai un avec un balayage, il irait dans votre vitrine. »
4. **L'aveu** : « Je ne sais pas si ça vous sert, dites-moi non si c'est non. »
5. **Très court** : deux phrases et le prénom.
Plus de messages que de formes : en envoyer moins. Le fait de la forme 2 est vrai et vu le jour même.

## Mail (premier contact)
Objet : 3 à 6 mots, son nom ou son sujet, sans promesse. Corps : **35 à 75 mots** avant la signature (six formes : `il4n-prospection/ACCROCHES.md`). Lui → ce que j'ai vu → ce que je peux montrer → une question. Pas de prix, pas de pièce jointe, un seul destinataire. D'où vient l'adresse et « stop » : toujours.
> Objet : l'ardoise du midi
> Bonjour, votre ardoise change tous les jours, mais sur la photo Facebook on n'arrive pas à lire les plats. Je suis graphiste à Sarrians. Je peux vous préparer un exemple de menu à votre nom, lisible sur un téléphone. C'est gratuit, vous regardez et vous décidez. Je vous l'envoie ?

## DM Instagram : vendre un kit
**Pack Canva Coiffure = salons de coiffure seulement. Kit page Google = commerces dont la fiche est à remettre au propre (vérifiée avant).** 50 mots au plus, ni prix ni lien au premier message. On propose d'en montrer un morceau. Le prix vient dès qu'il répond, tout de suite et sans détour.
> Bonjour ! Lissage brésilien ou japonais, on doit souvent vous demander la différence. J'ai fait 75 modèles Canva pour les salons, vous changez le texte et c'est prêt. Je vous montre celui que je prendrais pour l'expliquer ? Ilan, graphiste à Sarrians

## LinkedIn : faire connaissance, rien à vendre
200 signes au plus. Une vraie question sur **son** métier, dont la réponse intéresse Ilan. Pas d'offre, pas de site, pas de « j'aide les… ». Une fois sur trois, pas de question du tout : une raison simple de se connaître. Dix questions malignes d'affilée, ça se voit. S'il répond : répondre à ce qu'il dit, encore sans vendre. On parle travail quand **lui** demande.
Bloqué par le Juge le 31/12, car il va à n'importe quel imprimeur : « quelle erreur voyez-vous le plus dans les fichiers qu'on vous envoie ? ». Il manque un détail vu chez lui :
> Bonjour, j'ai vu que vous faites de la dorure à chaud. Pour la partie dorée, il vous faut un fichier à part ? Ilan, graphiste à Sarrians

## Réponse à quelqu'un qui nous écrit
Le prix est permis, et même attendu. Contrôle : `controle.py reponse <fichier>` (prix et lien permis). 90 mots au plus, on répond d'abord à sa question.

## Appel
Nom, ville, raison vraie, question, silence. Dire qu'on ne se connaît pas, c'est permis. Jamais « Je vous dérange ? » ni « Comment allez-vous ? » (il entend un vendeur).
> Bonjour, c'est bien {le nom} ? Je m'appelle Ilan, je suis graphiste à Sarrians. Je vous appelle pour une chose. {Ce que j'ai cherché et pas trouvé.} Je peux vous préparer un exemple à votre nom, pour voir. Ça vous dit ?
Après la question, se taire. Il parle plus que toi. Script entier, ouverture avec humour et réponses aux « non » : `il4n-vente`.

## Script et accroche de vidéo
Écrire **en parlant**, puis noter. Une phrase = une image = un souffle (3 à 8 mots). On garde « ça », « on », « là ». La 1re seconde montre l'objet déjà en train de changer et dit la même chose que le texte. Trois accroches différentes à tester, pas trois mots différents. Moules : `il4n-accroches`.
> « Votre flyer finit en chapeau ? Normal, il en dit trop. »

## Avant de dire « prêt »
1. `python3 outils/messages/controle.py <mail|dm|linkedin|appel|reponse> <fichier>` : 0 alerte.
2. Mettre **tout le lot dans le même fichier** : l'outil signale maintenant les phrases reprises d'un message à l'autre. Puis relire à la suite : même ordre, même fin = réécrire.
3. Changer le nom du commerce : si ça marche encore, refaire.

## D'où ça vient (lu le 30/12/2026, chiffres de vendeurs d'outils, donc des indices)
- Mails : hunter.io/the-state-of-cold-email, 31 millions de mails de 2025. 4,5 % de réponses en moyenne ; 1 ou 2 personnes par entreprise 5,1 %, 3 et plus 3,5 % ; mails retouchés à la main 5,2 %, tout automatiques 4,4 % ; petites listes (21 à 50) 6,2 %, plus de 500 : 2,4 % ; **adresse à son nom de domaine 5,2 %, adresse gratuite (gmail) 2,5 %**.
- gong.io, 28 millions de mails : 100 mots ou moins, 3 ou 4 phrases ; vendre dès le 1er mail fait chuter les réponses, jusqu'à 57 %.
- Appels : gong.io, 300 millions d'appels, surtout américains : « Je vous dérange ? » 2,15 % de réussite, dire pourquoi on appelle puis demander la permission 11,18 %.
- LinkedIn : belkins.io, 11,5 millions de demandes : avec un mot personnel 8,2 % de réponses, sans 5,3 % ; mais un peu moins d'invitations acceptées, 25,3 % contre 27,6 % (https://belkins.io/blog/linkedin-outreach-study).
- Tics d'IA : github.com/blader/humanizer (MIT), lu et adapté au français. Mails : github.com/coreyhaines31/marketingskills (MIT), lu, pas installé.
Chez nous : à mesurer chaque vendredi. Dès 20 contacts par canal, nos chiffres remplacent ceux-ci.

## Score : 7,9 sur 10
Jugé par le Gardien le 30/12/2026 sur : les mêmes messages, notés ensemble. Passages : 7,9. **Pas encore à 8** : à repasser sur le prochain lot réel.
Texte changé le 31/12/2026 après cette note : à renoter sur un vrai travail.
