# Routine du matin (lundi au vendredi, 7h11, prête avant 8 h)
**Elle PRÉPARE, elle n'envoie rien.** Gardien : OK ou BLOQUÉ. Ilan valide le lot exact, puis le lot part.
**But** : quand Ilan ouvre « Le bureau il4n » (artefact `8bf61006-8014-4d5b-84e7-697f4190ce5e`, outils `db_query` / `db_write` du serveur claude-artifacts), ses appels sont prêts, scripts et recherches compris.
**Plafond du jour** : 10 nouveaux et 10 relances, mails et Instagram ensemble, comptés avant, envois des autres outils compris.
**Rien** les 24, 25, 31/12, 1er/01 et jours fériés. **Dépôt public** : noms, téléphones et mails vont seulement sur le bureau.
**Moins de bons contacts que prévu** : on en prépare moins, et on le dit. On ne remplit jamais avec du douteux.

Skills : `il4n-prospection`, `il4n-vente`, `il4n-parler`, `il4n-direction`. Lire la version d'une fiche avant de la modifier.

## Dans l'ordre (l'argent proche d'abord)
1. **Résultats d'hier** (`appels`) et demandes (`demandes`, « Nouvelle ») :
   | Résultat | On fait |
   |---|---|
   | Refus | collection `stop`, plus jamais |
   | Intéressé | piste chaude, mail promis en brouillon le jour même |
   | Rappeler | nouvelle fiche `<nom>-r2` dans 3 jours |
   | Pas de réponse | une seule fiche `<nom>-r2` à une autre heure, puis stop |
   | A un site | stop pour le site |
2. **Gmail**, toutes les pages : `in:inbox -category:promotions -category:social`, `from:mailer-daemon`, `in:sent`. Lire le fil entier. Réponse positive ou question : brouillon le jour même, prix du site. Remise, litige, facture, hors Vaucluse, doute : brouillon et question à Ilan. Stop : liste `stop`. Échec : adresse morte.
3. **Le lot de mails**. D'abord les relances (le lundi, une seule par personne, 7 jours après, tous canaux confondus), puis les premiers mails avec le modèle plus bas. Avant chacun : liste `stop`, `reports/suivi-prospection.md`, « Envoyés », constat revu le jour même. Jamais un commerce appelé le même jour.
4. **Les appels** : viser 10 fiches aujourd'hui et 10 demain.
   - **Trouver** : `python3 -I outils/prospects/nouveaux.py 120 <fichier hors dépôt>`, puis recherche web. Mail : `WebSearch` limité à facebook.com avec nom + ville, puis provenceguide.com. Deux adresses différentes : ne pas écrire, demander au téléphone.
   - **Garder** : note 7 et plus (`il4n-prospection` §3), Vaucluse et voisins à 25 km au plus, numéro vu sur une page publique au nom du commerce, absent de `stop`. Le lundi, artisans et bureaux : beaucoup de commerces sont fermés.
   - **Champs** : `jour`, `heure` (hors coup de feu, vérifiée avec ses horaires), `nom`, `ville`, `tel`, `constat`, `phrase` (finit par une question), `offre`, `resultat` "", `chaud` 0 ou 1, `pret`.
   - **La recherche** : `brief` {qui, vu, propose, attention}, une ou deux phrases chacun, écrit après une recherche `extended` et les pages sources ouvertes. `infos` [{t: le fait, s: source et date}]. `verifier` [ce qu'Ilan regarde en 1 minute]. `bloque` [{il, toi}] tiré de `.claude/skills/il4n-vente/OBJECTIONS.md`. Si besoin `ouverture` (déjà parlé ensemble) et `oui`.
   - Le matin même, refaire la recherche. **Pas de détail vrai ou numéro douteux : `pret` false**, et `verifier` dit ce qui manque. Jamais « je n'ai pas trouvé » pour une chose qui se trouve.
   - La page ajoute seule « Bonjour, c'est bien {nom} ? », les objections courantes et la suite.
5. **Réseaux** : lecture seule de Buffer, en cherchant par dates. Signaler un prix différent du site, un post raté, plus de 2 posts par jour et par réseau. Le reste : `docs/ROUTINE-RESEAUX.md`.
6. **Messages à coller par Ilan** (`dms`, « À envoyer »), jamais par un robot, jamais un commerce appelé ou écrit le même jour :
   - LinkedIn, 10 au plus : vraies personnes trouvées avec `allowed_domains: linkedin.com`, pros et associations d'ici, lien dans `compte`, une question sur leur métier, rien à vendre. `compte` contient toujours l'adresse exacte du profil (LinkedIn) ou `@compte` (Instagram) : le bouton « Copier et ouvrir » s'en sert.
   - Instagram, 5 au plus : Pack Canva Coiffure (salons seulement) ou kit page Google (fiche regardée avant). Ni prix ni lien. **Aucune relance.**
7. **Une maquette au plus**, si une piste a dit oui ou est notée 8 et plus. Skill `il4n-sites`, dans `.prive/`, note du Gardien 8 au moins, envoyée à Ilan par `SendUserFile`, jamais au commerce. Aucune piste chaude ou quota court : pas de maquette, et le dire.
8. **Contrôle, page, trace, message** :
   - `python3 outils/messages/controle.py <type> <fichier>` à 0 alerte, les 6 questions de `il4n-prospection` §7, puis le Gardien, message par message.
   - `mails/<jour>-<nom>` : jour, nom, ville, type (« Premier mail », « Relance », « Réponse »), email, source, sujet, corps, etat (« À valider », « À vérifier », « Brouillon », « Envoyé »). `gardien` = « OK » et `gardienLe` = date du jour seulement après un vrai contrôle : sans eux, pas de bouton Envoyer. « À vérifier » ne part jamais tel quel.
   - `jour/AAAA-MM-JJ` {priorite, lien, taches [{texte, heure, min, detail, fait false}], chiffres} : 6 tâches au plus, la plus proche de l'argent en premier, avec ce qui n'était pas coché hier. `etat/jour` (message : une phrase). `journal` {jour, heure, agent, texte} : seulement ce qui a été fait. `routines/matin` : dernier passage et `duree` mesurée.
   - `reports/suivi-prospection.md` : une ligne de nombres, sans nom. Une ligne dans `quota/journal.md`. Commit et push.
   - **À Ilan, 5 lignes** : ses appels prêts, le lot à valider (nombre, verdict), ce qui attend son oui.

## Modèle du premier mail (validé par Ilan le 25/12/2026, détail personnel ajouté le 30/12)
> **Objet** : {Nom} : une idée pour vous
>
> Bonjour,
>
> Je m'appelle Ilan, je suis graphiste à Sarrians, à {X} km de chez vous.
> {Le détail que lui seul reconnaît, vu sur sa page : un plat, une prestation, sa rue…}
> En cherchant {Nom} sur Internet, j'ai vu que {constat vérifié : pas de site / seulement une page Facebook / menu illisible en photo}.
>
> Je peux vous préparer un exemple de {l'offre de sa fiche : page d'accueil / menu / carte de fidélité} à votre nom. C'est gratuit : vous regardez, puis vous décidez.
> Je vous l'envoie ?
>
> Bonne journée,
> Ilan Da Silva, il4n Studio · 06 10 55 71 25 · il4n.fr
>
> J'ai trouvé votre adresse sur {source}. Pour ne plus recevoir de message, répondez « stop ».

Pas de détail vrai, ou une offre différente de la fiche : le mail ne part pas.
