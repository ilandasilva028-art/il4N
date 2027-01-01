---
name: il4n-prospection
description: Trouver de nouveaux commerces du Vaucluse, préparer mails et DM Instagram, suivre les relances. Pour prospects, DM, mail, relance, liste du jour.
---
# Prospection il4n
Lire `il4n-maison`, `il4n-preuves` et `il4n-parler` avant : nos vrais chiffres passent avant les conseils du web. Au téléphone et après un oui : skill `il4n-vente`.
**La règle d'or : un besoin vu et daté, une seule offre, une phrase que lui seul peut recevoir.** Trois bons valent mieux que dix moyens.

## 1. Où chercher
- **Le crible, en premier** : `python3 -I outils/prospects/cribler.py <sortie.csv hors dépôt> <exclus.txt>` (environ 40 secondes). Il lit 8 000 commerces à 25 km sur OpenStreetMap, enlève chaînes, exclus et sites ouverts, ouvre les autres sites un par un et cherche un site caché sous une autre adresse. `exclus.txt` = les noms, téléphones et mails de `stop`, `appels`, `mails` et `reports/suivi-prospection.md`. Prendre les notes 8, 7 puis 6.
- **Il dégrossit, il ne choisit pas.** Essai du 01/01/2027, 12 regardés à la main : 2 bons, 1 possible, 9 à écarter ou à confirmer. Pour chacun, dans l'ordre : encore ouvert ? déjà un site ? un détail à lui ? Un seul « non » = suivant.
- **Site mort** : on appelle plutôt qu'on n'écrit, et on ne dit pas « cassé ».
- **Ouvertures** (secours) : depuis fin 2026, presque toutes les entreprises de ce registre refusent la prospection (24 sur 25 dans un essai) : l'outil les écarte, c'est la règle, il rend donc peu. `python3 -I outils/prospects/nouveaux.py 120 <fichier hors dépôt>` (registre officiel, refus de prospection déjà écartés). Sa colonne `tri` sert seulement à classer : ce n'est pas la note sur 10. `lieu = local` se déduit du métier ; une adresse de lotissement, résidence ou villa = domicile, on n'y passe pas.
- **Reprises** (lundi) : `python3 -I outils/prospects/reprises.py 60 <fichier hors dépôt>` (journal officiel). Contact dans les 60 jours. Ne jamais parler du prix de vente ni de l'ancien patron.
- **Vus en ligne** : `métier + ville` sur le web, Facebook, Instagram ; provenceguide.
- **Zone** : 25 km autour de Sarrians, Vaucluse et communes voisines. Professionnels et associations seulement.

- **Le bon moment** (Ilan, 31/12) : écrire la semaine où le commerce change de patron, recrute, ouvre ou refait sa vitrine. Le signe est daté et on a le lien.
- **Test du 4 au 17 janvier** : chercher d'abord un signe de moins de 30 jours (ouverture, reprise, nouveau service, événement, saison qui arrive). Noter sur chaque fiche « signe récent » ou « besoin vu ». Les deux partent, on compare les réponses : ne pas jeter un vrai défaut constaté le jour même (site en panne, horaires faux).
- **Les jumeaux** : même métier que nos vrais clients et cas réels, autre ville de la zone. Ne jamais nommer un client sans son accord écrit.
- **Ceux qui commentent** chez les graphistes et agences d'ici : un commentaire public montre un intérêt, pas un accord. On vérifie le besoin comme pour les autres, et on ne dit pas « je vous ai vu chez… ».

## 2. Prouver le besoin (sinon on n'écrit pas)
| Ce qu'on a VU | L'offre, une seule |
|---|---|
| Vient d'ouvrir, aucun site après les 3 vérifications | page d'accueil |
| Prix ou rendez-vous « en message privé », aucun outil de réservation | site avec rendez-vous |
| Menu photographié, flou ou écrit à la main | menu |
| Commande au téléphone seulement (pizzeria, snack) | site avec commande |
| Événement annoncé dans moins de 6 semaines | flyer ou affiche |
| Coiffure, beauté, sans carte de fidélité visible et déjà bien équipé en ligne | carte de fidélité + QR |
| Page morte, numéro ou bouton cassé, horaires qui se contredisent | dire le fait, puis proposer la réparation |
**Les 3 vérifications « pas de site »** : recherche `nom + ville`, liens de ses pages Facebook et Instagram, fiche Google Maps. Maps non vue : on écrit « je n'ai pas trouvé votre site », jamais « vous n'avez pas de site », et Ilan regarde Maps avant l'appel.
**Le contre-test** : a-t-il déjà ce qu'on va lui proposer ? (Planity, Fresha, site, carte, menu propre.) Si oui, autre offre ou écarté. « J'ai déjà » est notre première cause de refus.
Une preuve = lien + date + ce qu'on voit, en une phrase.

**Vendre le kit page Google : regarder sa fiche avant (30 secondes sur Maps).** Un seul défaut vu suffit, on le nomme : horaires absents ou faux · pas de photo récente · catégorie trop vague · services ou produits vides · avis sans réponse · pas de site · nom rempli de mots-clés (interdit par Google, à corriger d'abord). Ne jamais promettre de monter : Google dit que rien ne s'achète. Source : https://support.google.com/business/answer/7091?hl=fr

## 3. Noter sur 10 (à partir de 7 on garde)
Besoin prouvé et contre-test passé 4 · signe de moins de 90 jours 2 · contact public et décideur joignable 2 · métier qui vit du passage ou de Google 1 · ni chaîne ni agence 1.
Besoin non prouvé = 6 au plus, même si le reste est parfait. **Chaud** = 8 et plus : on appelle d'abord ceux-là. **La maquette se fait après un oui**, quelle que soit la note ; avant un oui, seulement pour un 8 et plus.

## 4. La fiche (6 lignes, page privée)
1. Qui, ville, distance · 2. Le signe : lien, date · 3. **L'offre** · 4. Le détail que lui seul reconnaît (un plat, une prestation, un mot de sa page, sa rue) · 5. La première phrase · 6. Canal, note, ce qui reste à vérifier.
**Le numéro** : le chercher sur le web, il doit sortir au nom de ce commerce. Au nom d'un autre : « à vérifier », on n'appelle pas. Où regarder : provenceguide.com, bottin.fr, la fiche Google, Fresha ou Planity pour la beauté.
Le détail vient de sa page, daté. Jamais une info privée, jamais un compliment vague (« j'adore votre univers »).

## 5. Les textes : même offre partout
**Ordre des canaux** : passage avec un visuel à son nom, appel, message Instagram, mail. Un seul canal par jour et par commerce.

**Mail** : une des six formes de `ACCROCHES.md`, avec les relances et les réponses. Le détail personnel est obligatoire, 35 à 75 mots. Pas de prix. D'où vient l'adresse et comment dire « stop » : toujours. Adresse jamais devinée.

**Message Instagram** (envoyé à la main par Ilan, aucun outil ne le fait) : 5 par jour au plus. Il vend un kit, un seul : **Pack Canva Coiffure** (salons de coiffure uniquement) ou **kit page Google** (fiche regardée avant, défaut vu). Ni prix ni lien au premier message, une question oui/non ou pas de question (formes : `il4n-parler`). Exemple et longueur : `il4n-parler`. Avant : suivre le compte, un commentaire vrai.

**Message LinkedIn** (à la main aussi) : 5 par jour. But : faire connaissance avec des gens intéressants d'ici (imprimeurs, photographes, artisans, présidents d'association). Une vraie question sur leur métier, partie d'un détail public (lien noté), le lien entre la personne et l'entreprise confirmé, **rien à vendre**. Pas de détail ou pas de preuve : on n'écrit pas. Preuve gratuite : l'annuaire officiel, https://annuaire-entreprises.data.gouv.fr (nom de l'entreprise + 84), donne le dirigeant et si elle est active. Il ne montre que les dirigeants : pour un salarié, Ilan ouvre le profil. Fiche protégée : on s'arrête. Essayé une fois le 31/12 : le dirigeant n'était pas notre destinataire. Noter qui a répondu : c'est lui qu'on recontacte, pas les autres.

**La première phrase** (appel, mail, message) : `ACCROCHES.md`, une par situation. Ce que j'ai cherché + ce que son client ne trouve pas + je peux vous le montrer. Jamais « votre seule page est Facebook, je crée des sites ».

**Appel** : script entier et réponses aux objections dans `il4n-vente` et son `OBJECTIONS.md`.

**Groupe Facebook** (publié à la main ; collection `groupes` du bureau, texte seul, **5 par jour** (Ilan, 31/12), cinq textes et cinq groupes différents, **espacés** (champ `heure` : 08:30, 12:15, 15:00, 17:30, 20:00), jamais le même groupe deux jours de suite, le groupe conseillé écrit dans `angle`) : une chose utile ou un avant/après, 4 lignes, une question facile, ni lien ni prix. Espacées dans la journée, règles du groupe lues ; un groupe qui supprime ou refuse : on le retire. On parle de ce qu'on vend une fois sur trois.

## 6. Relance
Après un premier message : une seule par personne, tous canaux confondus, par mail, à J+7. Après une maquette sans réponse : deux, à J+2 puis J+7 (`il4n-vente`). **Zéro relance Instagram** (Ilan, 31/12/2026). Les nombres du jour : `AGENT.md`, comptés avant. Elle apporte du neuf : le visuel fait, ou une question plus simple. Jamais « je reviens vers vous ». Avant : `reports/suivi-prospection.md`, la collection `stop` de « Ma journée » et « Envoyés » (un autre outil d'Ilan écrit aussi). « Non » ou « stop » = plus jamais, sur aucun canal.
**Ancien contact chaud ou devis sans réponse** : une dernière fois après 6 mois, une seule, avec du neuf, si la personne n'a jamais dit non et n'est pas exclue. Compte dans les 10 relances.
**Le patron et le commerce sur deux canaux** : c'est la même personne pour nous. Deux jours différents, chaque message compte dans le plafond, et un « non » de l'un vaut pour les deux.
**Le guide gratuit « 5 erreurs Google »** : proposé dans les posts, ou envoyé après une réponse. Jamais de lien dans un premier message.

## 7. Avant de dire « prêt »
`python3 outils/messages/controle.py <mail|relance|dm|linkedin|appel|reponse> <fichier>` : 0 alerte. Puis six questions :
1. Si je change le nom, le texte marche encore ailleurs ? Alors il est à refaire.
2. Le constat est-il revérifié aujourd'hui ?
3. A-t-il déjà ce que je propose ?
4. La même offre dans le mail, le message et l'appel ?
5. Tout est vrai ? Jamais « je viens de finir un projet », « j'ai de la place cette semaine », « près de chez vous » si ce n'est pas exact.
6. Il peut répondre d'un mot ?
Puis le Gardien (`agents/gardien.md`) : OK ou BLOQUÉ, message par message. Puis Ilan valide le lot exact.
Un « non » = pas prêt. Moins de 10 bons = moins de 10, et on le dit.

**Exemple (commerce imaginaire)**
Raté : « Bonjour, j'ai vu que vous n'avez pas de site. Je peux vous aider à développer votre visibilité. »
Bon : « Bonjour, votre ardoise du midi change tous les jours, mais sur la photo on n'arrive pas à la lire. Je peux vous montrer une idée de menu à votre nom, gratuitement ? Ilan, graphiste à Sarrians »

**Chercher comme un client, pas comme un fichier**
- Se donner une vraie envie : « il est 19 h, je veux une pizza à Monteux ». Noter où ça coince, mot pour mot. C'est ça, la première phrase.
- Lire ce que ses clients écrivent, pas seulement sa page : la question qui revient trois fois vaut mieux qu'un défaut de site.
- Écrire **un** message, l'oublier, puis le suivant depuis une nouvelle recherche. Jamais dix d'un coup avec le nom qui change.
- Un lot = une forme différente par message (`il4n-parler`). Rien de vrai à dire : on n'écrit pas, et on l'annonce.

## 8. Mesurer (vendredi)
Par canal : contactés, réponses, « oui, montrez-moi », ventes. Changer une seule chose à la fois. 20 contacts au moins avant de conclure ; 10 essais sans un oui = on teste une autre première phrase.

## La loi, en deux lignes
Mail à un pro : dire qui écrit, d'où vient l'adresse, comment arrêter (CNIL : https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique). Appel : numéro professionnel publié, jamais un numéro personnel ni un numéro caché dans le code d'une page.

## Score : 7,9 sur 10
Jugé par le Gardien le 30/12/2026 sur : les messages préparés pour janvier. Passages : 6,5 puis 7,2 puis 7,9. Premières phrases d'appel, le 31/12 : 7 puis 7,5, corrigées ensuite, pas renotées. **Pas encore à 8** : à repasser sur le prochain lot réel.
Texte changé le 31/12/2026 après cette note : à renoter sur un vrai travail.
Le 01/01/2027 : les modèles de mails (`ACCROCHES.md`) ont eu 8, et 6 mails réels de 8 à 8,5. Le reste du skill n'a pas été renoté.
