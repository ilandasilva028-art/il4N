# Préférences d'Ilan : clips GTA 6 pour TikTok

À lire au début de chaque session avant de toucher à un clip. À compléter après chaque retour d'Ilan ou chaque chiffre TikTok.

## Règles fixes
- **Qualité d'image d'abord** (retour d'Ilan, 20/11 : « ça perd toute la qualité »). Cause : agrandir du 720p en plein écran 9:16 = ×2,7. Depuis : un seul redimensionnement lanczos + netteté + encodage CRF 11/14. `:full` n'est un vrai plein écran que si la source fait 1080p ou plus ; en 720p c'est un cadre 4:5 (×1,9). Le seul vrai remède reste d'enregistrer en 1080p/4K 60 i/s.
- **Pas de voix off** (décision d'Ilan, 20/11). L'option `--voix` existe mais ne s'utilise pas.
- **Contenu sexuel du jeu (scènes de groupe, nudité, répliques très crues) : jamais dans un clip** (règles TikTok, risque de blocage du compte).
- **Vidéos d'autres créateurs (enregistrement d'écran TikTok, etc.) : jamais remontées ni copiées.** Reprendre l'idée avec les captures et les vrais chiffres d'Ilan, ou Stitch/Duo dans l'appli.
- **Réponses de Claude : style court, « homme des cavernes »** (mots inutiles enlevés). Légendes, descriptions et textes à publier : normaux.
- **Sources : uniquement les captures d'Ilan.** Pas de clips de streamers ni de vidéos d'autres personnes (lien Xbox d'un tiers refusé le 18/11).
- Posts en **français**. La légende finit par une question facile à commenter. Jamais de « abonne-toi ».
- **Rien n'est publié sans la validation d'Ilan.**
- **Aucun écran de générique** (noms de l'équipe Rockstar), ni plein écran ni incrusté sur l'image.
- Aucune trace de **sous-titres incrustés par le jeu** dans le cadre.

## Ce qu'Ilan aime (retours du 18/11/2026)
- ✅ **Les beaux plans de la bande-annonce montés en musique** : ville au crépuscule, voiture de nuit, resort, néons, club, hydravion, fonds marins, phare, Lucia. Réponse d'Ilan : « ça m'a l'air pas mal ».
  → `make_tiktok.py capture.mov --mode plans`
- ❌ **Un clip centré sur une scène de dialogue** (le chauffeur Ryde suspendu) : « pas ouf ». Les dialogues en anglais demandent une traduction et l'image est moins spectaculaire.
- Musique **continue** sous le montage, jamais recollée plan par plan.
- Image au premier plan agrandie (860 px) quand il n'y a pas de sous-titres.
- Durée visée : 22 à 30 s. Coupes courtes (1 à 2,5 s), calées sur la musique. Le dernier plan est plus long (jusqu'à 4,5 s) pour laisser lire la question.

## Textes qui ont servi
| Clip | Accroche | Question | Retour |
|---|---|---|---|
| Jason & Lucia (v1) | CETTE SCÈNE DE GTA 6 / M'A MIS UNE CLAQUE | JASON OU LUCIA ? | publié ? (à compléter) |
| Chauffeur Ryde | CE CHAUFFEUR SE FAIT VIRER / PAR SES CLIENTS | TU LUI AURAIS MIS QUELLE NOTE ? | « pas ouf » |
| Beaux plans | C'EST PAS UN FILM. / C'EST GTA 6. | TU FAIS QUOI EN PREMIER ? PLAGE, BOÎTE OU OCÉAN ? | « pas mal » |
| Pas assez payés (gameplay) | ILS DEVAIENT JUSTE / SURVEILLER… | TU Y VAS OU TU RENTRES ? | à recevoir |
| L'eau de Leonida (muet) | L'EAU DE GTA 6 / EST IRRÉELLE | PLUS BEAU QUE LA VRAIE VIE ? | à recevoir |
| Peinture — A/B (A) | DANS GTA 6, TU PEUX / REPEINDRE TA MAISON | TU REPEINS EN QUELLE COULEUR ? | test A/B en cours |
| Peinture — A/B (B) | DES ANNÉES D'ATTENTE / POUR REPEINDRE UN MUR | TU REPEINS EN QUELLE COULEUR ? | test A/B en cours |
| L'interrupteur (comédie) | NE TOUCHE JAMAIS / À CET INTERRUPTEUR | TU APPUIES OU PAS ? | à recevoir |
| Sortie de prison (romance) | ELLE SORT DE PRISON / DEPUIS 10 MINUTES | COUPLE DE L'ANNÉE ? | à recevoir |
| La maison pourrie (mème) | bandeau : QUAND TON APPART EST NUL / MAIS QU'ELLE SORT / DE 9 MOIS DE PRISON | (dans la légende) | à recevoir |
| L'interrupteur v2 (mot par mot, relance, boucle) | NE TOUCHE JAMAIS / À CET INTERRUPTEUR + relance ELLE VA APPUYER ? | TU APPUIES OU PAS ? | à comparer avec v1 |
| Top 5 répliques (compil, liste numérotée) | LES 5 RÉPLIQUES / LES PLUS DRÔLES + relance ATTENDS LA N°1… | LAQUELLE EST LA MEILLEURE ? | à recevoir |
| C'est un jeu (compil beaux plans, musique) | C'EST UN JEU VIDÉO. / SÉRIEUSEMENT. + relance ET ÇA C'EST RIEN… | TON PLAN PRÉFÉRÉ ? | à recevoir |
| Il lui avait promis (histoire, 2 captures) | IL LUI AVAIT PROMIS / UNE VRAIE MAISON + relance QUELQUES JOURS PLUS TARD… | IL A ASSURÉ ? | à recevoir |
| 5 trucs à faire (compil, liste numérotée) | 5 TRUCS À FAIRE / DANS GTA 6 + relance ET LE N°1… | TU FAIS QUOI EN PREMIER ? | à recevoir |
| L'évasion de l'aquarium (action) | ILS SE SONT ÉCHAPPÉS / PAR L'AQUARIUM + relance LA SÉCURITÉ DÉBARQUE… | TU SAUTES OU PAS ? | à recevoir |
| Trop de portes (mème) | bandeau MOI QUI CHERCHE MON POTE / EN SOIRÉE / À 3H DU MAT | légende : identifie le pote | à recevoir |
| L'hôtel le plus fou (muet) | L'HÔTEL LE PLUS FOU / DE GTA 6 + relance Y'A UN TIGRE… | TU Y VAS CE SOIR ? | à recevoir |
| Berceau (peu monté, théorie) | UN BERCEAU CHEZ / JASON ET LUCIA ? | ILS ATTENDENT UN BÉBÉ ? | à recevoir |
| GTA 6 en 20 secondes (compil plein écran, musique) | GTA 6 / EN 20 SECONDES + relance REGARDE ÇA… | TON PLAN PRÉFÉRÉ ? | à recevoir |
| Il lui avait promis + voix off | idem + narration « Alors Jason a tenu parole… » | IL A ASSURÉ ? | comparer avec la version sans voix |
| Arrêtés (comédie) | ILS DEVAIENT JUSTE / LIVRER UN SAC… + C'ÉTAIT UN PIÈGE ? | TU T'ENFUIS OU TU TE RENDS ? | à recevoir |
| Le flic ripou (suspense) | CE FLIC N'EST PAS / LÀ POUR AIDER + IL VEUT LE SAC… | T'AVAIS VU VENIR ? | à recevoir |
| Pas pour les arrêter (action) | ILS NE VIENNENT PAS / POUR LES ARRÊTER + JASON EST TOUCHÉ… | ILS S'EN SORTENT ? | à recevoir |
| Touristes (casier 17, vote A/B) | ILS JOUENT LES TOURISTES… / C'EST UN PIÈGE | TON AVIS ? A : TOURISTES · B : COMPLICES | à recevoir |
| Dans le sac (devinette) | QU'Y A-T-IL / DANS CE SAC ? | DEVINE CE QU'IL Y A DEDANS | à recevoir |
| Peinture — version dynamique | DANS GTA 6, TU PEUX / REPEINDRE TA MAISON | TU REPEINS EN QUELLE COULEUR ? | à recevoir (plein écran, accéléré, ralenti, sons) |

## Hashtags
5 maximum : `#gta6 #gtavi #vicecity` + 1 sur le sujet (`#gta6trailer`, `#jasonetlucia`…) + `#gamingfr` pour le public français.
Pas encore comparés aux tendances : vidIQ n'a presque plus de crédits.

## Captures : conseils à Ilan
- Envoi dans le chat : moins de 25 Mo (au-delà, le fichier arrive tronqué). Google Drive : le connecteur ne prend que les fichiers de moins de 10 Mo.
- Couper les sous-titres du jeu avant d'enregistrer : l'image reste entière.
- 60 i/s si possible.

## Chiffres TikTok (à remplir)
| Clip | Date | Vues | Rétention moy. | % vues complètes | Décrochage à |
|---|---|---|---|---|---|
| | | | | | |

## Captures de gameplay (pas de cinématique) : ce qu'on a appris le 18/11
- Pas de musique dans le jeu : le mode `plans` en musique ne s'applique pas. Deux clips possibles :
  1. **Les répliques drôles** de la mission, sous-titrées en français, avec l'action en image. La chute en accroche, la seconde chute à la fin. `--cta-top` met la question en haut pour que le dernier sous-titre reste visible.
  2. **Les beaux plans sans le son** (`--mute`), pour publier avec un son TikTok tendance ajouté dans l'appli.
- Masquer l'interface du jeu : `--crop-top 45` (boussole, en 720p) et `--crop-bottom 110` (sous-titres). Le cadrage centré enlève déjà la mini-carte en bas à gauche.
- À éviter : menus pause et mode photo (image floue), notifications en haut à gauche, plans aux jumelles trop longs.

## Réglages techniques retenus
- Détection des génériques : plus de 33 % de l'image d'une seule couleur + luminosité ≥ 0,18 (`plans.py`, mesuré sur la capture du 18/11).
- Textes incrustés : OCR (`rapidocr`). On écarte un texte en bas de l'image, centré et lisible (sous-titre du jeu), ou un nom déjà vu sur un écran de générique. Le texte du décor (panneaux, « INMATE ») est gardé.
- Accroche : texte visible dès l'image 0, pendant 3 s.

## Checklist avant chaque prochaine vidéo
Mise à jour le 18/11/2026, à partir de la recherche sur la rétention TikTok et le montage gaming. Les chiffres externes sont des blogs : on les vérifie avec nos propres stats.

### Accroche (3 premières secondes)
- [ ] La promesse ou la chute est dans l'accroche, pas la mise en place (« Salut tout le monde » et intros de marque : jamais).
- [ ] 7 mots maximum, une seule idée, texte visible dès l'image 0.
- [ ] Les 2 premières secondes sont en mouvement (pas de fondu, pas de plan fixe).
- [ ] Deux accroches candidates notées avant le rendu, pour un test A/B (voir « Tests » plus bas).
- [ ] Chaque ligne d'accroche tient sans rétrécir (≈ 20 caractères max pour la 2ᵉ ligne rose) : sinon, rééquilibrer les deux lignes.

### Relance et boucle
- [ ] Une relance au milieu (`--rehook`) : une question ou un suspense de 4 mots max (« ELLE VA APPUYER ? », « ATTENDS… LE PIRE ARRIVE »). Jamais une promesse que la vidéo ne tient pas.
- [ ] Section « Rétention » du rapport tout en ✅ avant d'envoyer à Ilan.
- [ ] Fin en boucle (par défaut) sauf format romance (`--ending fade`).

### Rythme
- [ ] Un changement visuel toutes les 2 s environ (coupe ou zoom).
- [ ] Aucun plan de dialogue ou de conduite de plus de 4 s sans coupe : le découper.
- [ ] Le moment fort n'est jamais au milieu d'une phrase coupée.

### Dynamisme (à appliquer dès la prochaine vidéo)
- [ ] Au moins 3 gros plans en **plein écran** (`:full`), en alternance avec la bande.
- [ ] Les passages répétitifs sont **accélérés** (`:x2` à `:x4`) plutôt que coupés.
- [ ] Le moment clé est au **ralenti** (`:slow`), souvent en accroche.
- [ ] Sons de transition (impact + souffles) et étalonnage laissés activés, sauf s'il y a une raison de les couper.
- [ ] Pas deux plans de suite avec le même cadrage et la même vitesse.

### Varier les formats (une capture = plusieurs clips différents)
- **Comédie** : karaoké, ralenti sur le geste, gros plan plein écran sur la réaction, sons de transition.
- **Romance / cinéma** : plein écran, sous-titres classiques, sans zoom ni sons ajoutés (`--punch 0 --no-sfx`), fondu final (`--ending fade`).
- **Mème** : `--meme "L1|L2|L3"` (bandeau blanc, texte noir, 3 lignes max), pas de titre, question seulement dans la légende (`--cta ""`).
- **Peu monté** (moment émotion / théorie) : un seul passage, `--punch 0 --no-sfx`, sous-titres classiques, question qui lance le débat.
- **Satisfaisant** : accéléré, sans dialogue, son du jeu ou son TikTok.
- **Beaux plans** : `--mode plans`, musique continue.
- **Compilations** (plusieurs captures, `assemble.py`) : liste numérotée (top 5, « 5 trucs »), beaux plans en musique, histoire qui relie deux captures.

### Voix off (testée le 19/11)
- Voix de femme française de synthèse : Kokoro ff_siwis (rapide) ou Chatterbox (plus expressive, timbre pris sur Kokoro). Piper en secours. Choix final à faire par Ilan à l'oreille, jamais la voix d'une vraie personne sans accord.
- Phrases courtes (≤ 12 mots), placées sur les passages SANS dialogue du jeu.
- Toujours relire le mix final avec Whisper : chaque mot doit être compris. Noms anglais en phonétique : Jason[Djéïssonne].
- Créditer « Voix : SIWIS (CC-BY 4.0) ».

### Clips interactifs (idées qui font commenter)
- **Vote A/B** : « A : … · B : … » dans la question finale.
- **Devinette** : un mystère (« qu'y a-t-il dans ce sac ? ») et « devine en commentaire ».
- **Numéro** : listes #5→#1, « mets le numéro en commentaire ».
- **Identification** : « identifie le pote qui… » (mèmes).

### Fin et rétention
- [ ] Durée 20 à 30 s pour du gameplay, 22 à 30 s pour les beaux plans.
- [ ] La question arrive quand la chute tombe, pas seulement en fin de clip (`--cta-top` si les sous-titres doivent rester visibles).
- [ ] Si possible, la dernière image rejoint la première (boucle).
- [ ] La question est une question facile à répondre (« oui ou non », « plage ou boîte », « tu y vas ou tu rentres »).

### Sous-titres et son
- [ ] Sous-titres relus à la main : noms propres (Donnie, Brian, Lucia, Carol), argot, traduction.
- [ ] Aucune trace de sous-titres ou d'interface du jeu dans le cadre (`--crop-bottom`, `--crop-top`).
- [ ] Si le son du jeu est peu intéressant ou parlé en anglais : `--mute` et son TikTok ajouté dans l'appli.
- [ ] Son du clip vérifié (-14 LUFS, pas de clip).

### Détection des moments
- [ ] Un moment fort = pic audio + changement de plan + (si possible) texte à l'écran. Les moments sans rien de ça sont écartés.
- [ ] Les génériques, menus pause, mode photo, notifications et plans flous sont écartés, même s'ils sont beaux.
- [ ] Ne jamais garder un contenu que la capture n'a pas filmé soi-même (sources : captures d'Ilan uniquement).

### Tests
- [ ] Pour chaque capture, deux accroches différentes sur la même vidéo, publiées à quelques jours d'écart.
- [ ] Une seule variable change à la fois : l'accroche, ou la question, ou le son.
- [ ] Résultat noté dans le tableau « Chiffres TikTok » ci-dessus : vues, rétention moyenne, % de vues complètes, moment où les gens décrochent.
- [ ] Un test est concluant seulement à partir de quelques milliers de vues. En dessous, on ne tire aucune conclusion.

### Ce qu'on ne sait pas encore
- Le seuil de vues complètes qui fait pousser une vidéo : les sources vont de 35 à 70 %, aucune n'est officielle. On le calera sur nos propres chiffres.
- Quelle méthode de détection marche le mieux sur GTA : pas de benchmark indépendant trouvé. Une comparaison se fera sur nos captures.
- Si les relectures comptent vraiment : à vérifier avec les stats (la part de revisionnage est visible dans TikTok Analytics).
