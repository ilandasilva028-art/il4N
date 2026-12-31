---
name: il4n-brief
description: Répondre à un brief ou à une demande client et remplir sa fiche avant de créer. À charger dès qu'un client demande un flyer, un menu, une carte, un logo, une identité ou un site.
---
# Répondre à un brief
Charger aussi `il4n-parler` (le ton). But : une réponse le jour même, et rien de dessiné avant d'avoir compris.

## Les étapes
1. Lire tout ce qui existe : ses messages, `clients/`, `briefs/`, sa page publique.
2. Copier `briefs/_MODELE.md`. Remplir avec **ses mots** et la source.
3. Trier : confirmé, supposé, manquant. Une supposition se demande, elle ne s'écrit pas comme un fait.
4. Demande floue ou contradictoire : le dire avant de dessiner.
5. Préparer UN message (ci-dessous). S'il a demandé le prix, il vient en premier, relu le jour même sur https://il4n.fr.
6. Six lignes vraies au carnet : préparer 3 idées « c'est celui où… », en recommander une à Ilan. Elle part d'un fait à lui, pas de son métier en général. Moins de six : les idées attendent ses réponses.
   Il a déjà vu un aperçu : on part de ce qui lui a plu, pas de zéro.
7. Ilan valide le message et l'idée. Ensuite : imprimé ou identité → `il4n-visuels`, site → `il4n-sites`.

## Les questions qui comptent
Trois au plus par message. Commencer par ce qui bloque, ne jamais demander ce qu'on peut lire sur sa page. Si la réponse change le prix, le dire dans la même phrase (« compter les places, c'est à part, je vous le chiffre »).
| Il demande | À demander en premier |
|---|---|
| Flyer, affiche | Pour quelle date ? Où sera-t-il donné ou posé ? Que doit faire la personne qui le lit ? |
| Menu | La carte à jour avec prix et allergènes ? Quel format, combien ? Elle change souvent ? |
| Carte de visite ou de fidélité | Le texte exact ? Votre logo en bon fichier ? Fidélité : combien de passages, quel cadeau ? |
| Logo, identité | Le nom exact à écrire ? Où le verra-t-on d'abord ? Un logo que vous aimez, un que vous refusez ? |
| Site | Qu'est-ce qu'on vous demande le plus au téléphone ? Vous avez déjà un nom de domaine ? Vos photos ? |

## Le message
Ce qu'on a compris en 2 lignes, les questions, la suite avec une date tenable. 90 mots au plus. « Coucou » et « tu » pour un client connu, « Bonjour » et « vous » sinon.

**Exemple (commerce imaginaire)**
Il écrit : « Salut il me faudrait un flyer pour notre soirée, un truc sympa, c'est combien ? »
Raté : « Bonjour, merci pour votre demande ! Pouvez-vous m'en dire plus sur votre projet ? »
Bon :
> Bonjour, un flyer c'est {prix lu sur il4n.fr}, et vous le voyez avant de payer.
> J'ai compris : une soirée chez vous, et vous voulez que les gens viennent. Il me manque trois choses : la date, ce qu'on y mange ou écoute, et s'il faut réserver.
> Avec ça, je vous montre une idée {jour validé par Ilan}. Ilan

## Comprendre ce qu'il n'a pas dit
Le réflexe : reformuler sa demande et poser dix questions de formulaire. À la place :
- Chercher **la vraie raison** : un flyer « pour la soirée » veut dire « la dernière fois, il n'y avait personne ». On le demande, on ne le suppose pas.
- Poser la question qu'un graphiste poserait en regardant sa photo : « Le bleu de la porte, on le garde ? »
- Lui proposer un choix quand il est flou (« plutôt la photo du plat, ou plutôt l'ambiance ? »), jamais « quel style souhaitez-vous ? ».
- Écrire dans la fiche **ce qu'il ne veut pas**. C'est souvent la ligne la plus utile.
- Lui dire non quand sa demande le dessert : « Avec tout ce texte, on ne lira plus la date. »

## On s'arrête et on demande à Ilan
- Moins de 6 lignes vraies au carnet : on demande, on ne crée pas.
- Remise, délai court, logo, identité, litige, prix absent du site : Ilan décide.
- Photo ou logo sans accord écrit, information de santé, prix ou allergène incertain.

## Avant de dire « prêt »
`python3 outils/messages/controle.py reponse <fichier>` : 0 alerte. Puis : ai-je répondu à sa question en premier ? Chaque question sert-elle au dessin ? La date est-elle tenable ? Le Gardien, puis Ilan.

## Score : 7 sur 10
Jugé par le Gardien le 31/12/2026 sur : un caviste imaginaire, un seul cas. Passages : 7. **Pas encore à 8** : corrigé ensuite, à renoter sur la première vraie demande de janvier.
