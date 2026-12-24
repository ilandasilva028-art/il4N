# TikTok « Toi contre toi » : la niche et la méthode

**Promesse (23/12/2026) : « Ce que tu vis sans jamais le dire, en 15 secondes. »** Bonshommes animés, en français, sans voix. Deux personnages à nous : **BLEU** et **ORANGE** (avec des yeux).
Public : ceux qui donnent beaucoup, portent beaucoup et n'en parlent pas. Test avant de fabriquer : **« à qui on l'enverrait ? »** Pas de réponse claire = on change d'idée.

**La série : L'IMMEUBLE (validée par Ilan le 24/12).** Toutes les nouvelles histoires se passent dans le même immeuble : « Derrière chaque fenêtre, quelqu'un ne dit rien. » Décor commun : `moteur/immeuble.js` (`window.I`). Chaque épisode : une fenêtre s'allume → on entre → on comprend pourquoi l'habitant est comme ça → sa fenêtre reste allumée les épisodes suivants (4e : allumée depuis l'épisode 1) → « Quelle fenêtre on ouvre demain ? » avec les étages. Le chat noir est caché dans chaque épisode. Habitants : 1er les fêtards · 2e celui des séries · 3e la dormeuse · 4e l'ancien coureur (rouge, a retrouvé sa couleur) · 5e vide, avec le chat · 6e la voisine qui encourage. Bleu attend au rez-de-chaussée, Orange monte.

Test en cours sur 10 vidéos, une seule niche mais deux séries :
- **A · Les silencieux** (amitié, famille, amour, fatigue) : question « Écris son prénom » / « Envoie-la-lui ».
- **B · Toi contre toi** (motivation contre discipline) : question « Bleu ou orange ? ».
Décision au bilan, sur 3 chiffres par vidéo : % de gens qui regardent en entier, partages pour 1 000 vues, vues (médiane de la série). La série qui gagne sur 2 chiffres sur 3 prend 4 vidéos sur 5. Si aucune ne décolle : changer l'accroche et le sujet avant le style. 5 vidéos par série = une indication, pas une preuve.

Tout est calculé par le code : 0 €, aucune image, musique originale.

## Ce que disent les données (relevé vidIQ du 23/12/2026)
| Compte | Ce qui a marché | Ce qui a raté |
|---|---|---|
| @roadmillionaire_ (FR, 19,5 k) **= modèle principal** | 2,4 M et 1,2 M : 15-17 s, muet, émotion, « identifie-le en commentaire », « Partie 2 » | ses vidéos de 62 s : 1,5 k à 5 k |
| @drleonkessel (106 k) | 5,6 M, 3,8 M, 1,6 M (FR) : une métaphore, 2 phrases courtes, 22-26 s | |
| @neuronvisuals (166 k) | 16,4 M (procrastination, 14 s), 3,7 M (12 s) | 6 vidéos/jour + même son + même hashtag depuis le 22/12 : ~200 vues |
| @velarren (1,1 k) | 1,4 M et 715 k : réveil, le 6 ou le 9 | sujets sans enjeu (thé, poubelle, cinéma) : 1 k à 11 k |
| @footballvintage49 (FR, 20 k) | 721 k : talentueux contre travailleur, « t'es lequel ? » | |

Ce sont des corrélations, pas des preuves : on teste, on mesure.

## Règles d'une vidéo
1. **13 à 17 s**, muette, compréhensible sans le son. Action dès l'image 0, titre lisible tout de suite.
2. **Une seule métaphore physique** (feu, sac, batterie, escalier), sur un sujet qui touche tout le monde : effort, amitié, famille, amour, regard des autres, temps.
3. Un compteur qui avance (date, heure, %, distance) : il donne envie d'attendre la fin.
4. Retournement ou réconfort vers 70 %, puis phrase de fin ≤ 8 mots et **une** question facile (« Bleu ou orange ? », « Écris son prénom »).
5. Zones sûres : rien d'utile au-dessus de y=140 ni sous y=1440 ; texte entre x=50 et x=1030, plutôt < 930 sous y=850.
6. **1 vidéo par jour, pas plus.** 3 à 4 hashtags liés au sujet, jamais le même bloc partout.
7. On reprend la **mécanique**, jamais l'idée, le dessin, le texte ou le nom d'un autre. Pas de statistique inventée, pas de sujet santé/suicide.
8. Une vidéo qui dépasse 5× la médiane du compte → sa « Partie 2 » dans les 48 h.

9. **Accroche (demande d'Ilan, 24/12)** : ouvrir sur le moment le plus injuste ou le plus fort (≈1,5 s, une phrase courte et concrète), puis rembobiner au début. Ne pas dévoiler la fin.
10. **Un monde vivant** : décors qui racontent (voisins, objets qui s'accumulent, lumières), un détail à revoir une 2e fois, et une fin qui donne une 2e chance.

## Fabriquer
`tiktok/videos/NN-nom/scene.js` (partir de la plus proche), puis depuis `tiktok/moteur/`, avec `NODE_PATH=$(npm root -g)` :
- `node rendre.cjs ../videos/NN-nom --planche` → 15 images à regarder (4 s) ;
- `node rendre.cjs ../videos/NN-nom` → `final.mp4` 1080×1920 60 i/s, −14 LUFS + `couverture.png` (~1 min).
Musique : `ambiance.style:'piano'` pour l'émotion, sinon électro. `final.mp4` n'est pas versionné : le relancer s'il manque.
Contrôle : personnage coupé ? texte superposé ? yeux du bon côté ? 1re image forte ? fin lisible ≥ 2 s ?
Ne jamais utiliser `ctx.filter='blur'` par objet (rendu 7× plus lent) : utiliser `E.doux`.

## Publier (0 €, **sans vidIQ** : refusé par Ilan le 23/12/2026, c'est payant)
Ne plus utiliser aucun outil vidIQ, même pour la veille ou les statistiques.
1. Par défaut : envoyer `final.mp4` + légende à Ilan, qui publie ou programme depuis l'appli TikTok.
2. Si TikTok est connecté à Buffer (offre gratuite, 3 comptes maximum) : préparer le post dans Buffer, puis ne le programmer qu'après **l'OK d'Ilan sur la vidéo du jour**.
Visibilité, commentaires et accord musique : choix d'Ilan, à noter ici → `(à confirmer)`.
Heure de départ à tester : 18 h 30.
Résultats : captures d'écran des statistiques TikTok envoyées par Ilan (ou chiffres Buffer si connecté). Veille concurrents : recherche web gratuite, 1 fois par semaine.

## Argent
Programme de récompenses TikTok : vidéos **> 1 min**, 10 000 abonnés, 100 000 vues sur 30 jours (selon des guides tiers, à vérifier dans TikTok Studio). Donc : d'abord grandir avec du 15 s, tester la minute seulement ensuite.
