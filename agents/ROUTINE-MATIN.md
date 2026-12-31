# Routine du matin (lundi au vendredi, 7h11, prête avant 8 h) — tout au même endroit
> **Règle du 31/12/2026, elle gagne sur tout ce qui suit : cette routine PRÉPARE, elle n'envoie rien.** 10 nouveaux + 10 relances au plus, comptés avant. Gardien : OK ou BLOQUÉ. Ilan valide le lot exact, puis on envoie tout le lot. Zéro relance Instagram.

But d'Ilan (25/12/2026) : « je n'ai plus besoin de rien faire » sauf **10 appels**. Tout est réuni sur sa page privée **« Le bureau il4n »** (artefact `8bf61006-8014-4d5b-84e7-697f4190ce5e`, outils `db_query` / `db_write` du serveur claude-artifacts). Le dépôt est public : noms, téléphones et adresses mail des nouveaux prospects vont **seulement** sur cette page.

Aucun appel ni envoi les 24, 25, 31/12, 1er/01 et jours fériés.

1. **Résultats d'hier** : lire `appels`. « Refus » → liste « Ne plus jamais contacter ». « Intéressé » → piste chaude + mail promis en brouillon. « Rappeler » → nouvelle fiche `<nom>-r2` dans 3 jours. « Pas de réponse » → une seule nouvelle fiche `<nom>-r2` à une autre heure, puis stop. « A un site » → stop pour le site.
2. **Gmail** (toutes les pages) : `in:inbox -category:promotions -category:social`, `from:mailer-daemon`, `in:sent`. Lire le fil entier avant d'agir. Réponse positive ou question → brouillon prêt le jour même, prix du site, rien promis de nouveau. Remise, litige, facture, hors Vaucluse, doute → brouillon + question. Stop ou refus → liste stop. Échec → adresse morte.
3. **Préparer le lot de mails : 10 nouveaux et 10 relances au plus**, Vaucluse et communes voisines seulement, dans cet ordre :
   - relances (toutes préparées le lundi) : une seule par prospect, 7 jours après le premier mail sans réponse → préparées ;
   - premiers mails → préparés avec le modèle ci-dessous. **Tout le lot passe au Gardien, puis à Ilan. Envoi seulement après son oui sur ce lot.**
   Avant chaque mail : liste stop, « Envoyés » (un autre outil d'Ilan écrit aussi), constat revérifié le jour même. Jamais les commerces à appeler le même jour. Moins de 10 bons contacts = moins de 10 mails, et le dire.
4. **10 appels par jour** : compléter les fiches `appels` pour qu'il y en ait 10 aujourd'hui et 10 demain. Sources : `python3 -I outils/prospects/nouveaux.py 120 <fichier hors dépôt>` puis recherche web du numéro public. Pour les mails : `WebSearch` limité à facebook.com avec nom + ville (l'adresse est souvent dans la page), puis la fiche provenceguide.com. Deux adresses différentes pour un commerce = ne pas envoyer, demander au téléphone. Garder : note 7 et plus (skill `il4n-prospection` §3), Vaucluse, à 25 km au plus, numéro vu sur une page publique, pas dans la liste stop. Champs : jour, heure (hors coup de feu), nom, ville, tel, constat, phrase, resultat "", chaud 0 ou 1. **La fiche complète (Ilan, 31/12/2026 : « ma fiche avec tous mes appels prêts, les scripts prêts, les recherches »)** : `brief` {qui, vu, propose, attention} (une ou deux phrases chacun, affiché en haut de la fiche, écrit après recherche `extended` et pages sources ouvertes, heure d'appel vérifiée avec les horaires), `infos` [{t: le fait, s: la source et la date}], `verifier` [ce qu'il regarde en 1 minute], `offre`, `bloque` [{il, toi}] tiré de `il4n-vente/OBJECTIONS.md`, et si besoin `ouverture` (déjà parlé ensemble) et `oui`. La page ajoute seule « Bonjour, c'est bien {nom} ? », les objections courantes et la suite. `phrase` finit par une question. Recherche refaite le matin même. Pas de détail vrai, ou numéro douteux : `pret` false, le numéro ne s'affiche pas et `verifier` dit ce qui manque. Jamais « je n'ai pas trouvé » pour une chose qui se trouve. Le lundi : artisans et bureaux (beaucoup de commerces sont fermés).
5. **Réseaux** : gérés par la tâche vidéo (`docs/ROUTINE-RESEAUX.md`). Ici, lecture seule de Buffer : signaler un prix différent du site, un post raté ou plus de 2 posts par jour et par réseau.
6. **Page** : `mails/<jour>-<nom>` (jour, nom, ville, type « Premier mail », « Relance » ou « Réponse », email, source, sujet, corps, etat « À valider », « À vérifier », « Brouillon » ou « Envoyé ») : les fiches « À valider » forment le lot montré à Ilan ; le bouton Envoyer n'apparaît que si `gardien` = « OK » et `gardienLe` = la date du jour, écrits après un vrai contrôle ; « À vérifier » ne part jamais tel quel et `etat/jour` (message : une phrase simple). Lire la version d'une fiche avant de la modifier.
7. **Trace** : une ligne de **nombres** (mails, appels, réponses, rendez-vous) dans le journal de `reports/suivi-prospection.md`, sans nom nouveau. Le bilan de la semaine a sa propre tâche, le vendredi soir. Commit + push.
8. **Message à Ilan, 5 lignes max** : le lien de sa page, ses 10 appels, le lot de mails à valider (nombre, noms, verdict), ce qui attend un oui.

## Page « Le bureau il4n » (depuis le 30/12/2026)
Chaque matin aussi (artefact : voir `reports/direction.md`), skills `il4n-direction` et `il4n-prospection` :
- lire `demandes` (« Nouvelle »), traiter ou expliquer le blocage (une demande n'est pas un accord pour dépenser, supprimer ou mettre en ligne) ;
- préparer **10 messages LinkedIn et 5 messages Instagram** dans `dms`, « À envoyer » (Ilan, 30/12/2026 au soir : « 10 par jour et 5 dm », remplace les 10 DM). LinkedIn : personnes réelles trouvées sur le web public (`allowed_domains: linkedin.com`), pros et associations du Vaucluse, lien du profil dans `compte`, une vraie question sur son métier, rien à vendre ; jamais de nom deviné. Instagram : vendre le Pack Canva Coiffure (salons seulement) ou le kit page Google (fiche regardée avant), ni prix ni lien. Skill `il4n-parler`, puis `outils/messages/controle.py` à 0 alerte. **Aucun envoi par robot ni navigateur piloté** : LinkedIn et Instagram l'interdisent et peuvent bloquer le compte (il les envoie à la main ; jamais un commerce appelé ou écrit le même jour ; moins de 10 bons comptes = moins de 10, et le dire). Compte Instagram vu et public, détail vrai de la page, format du skill `il4n-prospection` §5. Jours sans envoi : préparer pour le jour ouvré suivant ;
- écrire dans `journal` {jour, heure, agent, texte} seulement ce qui a vraiment été fait.
- **Une maquette par jour ouvré** (demande d'Ilan du 30/12/2026 : « tous les jours… qui me prépare des maquettes ») : une page d'accueil sur mesure pour la piste la plus chaude (a répondu ou dit « intéressé » ; sinon le premier appel de demain). Skill `il4n-sites`, un seul fichier, photos d'exemple étiquetées « exemple », infos manquantes « à compléter ». Contrôle téléphone + ordinateur, captures regardées, note du `juge` 8 au moins. Hors dépôt (`.prive/`), envoyée à Ilan par `SendUserFile`, jamais au commerce. Aucune piste chaude = le dire et améliorer la dernière, ne pas en faire une au hasard. Limite d'usage proche = la reporter et le dire ;
- **« Ma journée » (skill `il4n-croissance`)** : créer `jour/AAAA-MM-JJ` {priorite, lien (celui de la veille), taches [{texte, heure, min, detail, fait false}], chiffres}. La tâche la plus proche de l'argent en premier, 6 au plus, avec le temps à prévoir ; reprendre ce qui n'était pas coché la veille. Chiffres réels seulement ;
- mettre à jour `routines/matin` (dernier passage, `duree` en minutes mesurée) et, pour chaque demande en cours, `duree` et `avance` (0 à 100).

## Modèle du premier mail (validé par Ilan le 25/12/2026, phrase personnelle ajoutée le 30/12/2026)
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

Pas de détail personnel vrai, ou offre différente de la fiche = le mail ne part pas. Les 6 questions du skill `il4n-prospection` §7 sont passées avant chaque envoi.
Contrôle : rien inventé · chaque mail envoyé est sur la page · vérifié / à vérifier indiqué · recherche incomplète = le dire.
