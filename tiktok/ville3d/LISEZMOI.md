# « La ville » : essai 3D cubique (27/12/2026), règle 1 choisie par Ilan
Source : document collé par Ilan (mécanique « In this town » : règle de ville étrange, héros faible, niveaux, suite). On garde la mécanique, jamais leurs textes, personnages ni miniatures. Pas d'assets ni de nom Roblox.
- Outil : Blender 5.3.1 en module Python (`/home/user/blender-env`, `pip install bpy==5.3.1`, python 3.13), Cycles sur processeur, 0 €. Rien acheté, aucun code tiers exécuté.
- `kit.py` : héros cubiques (humeurs, bras, jambes), maisons, monstre en cartons et papiers, ciel, lampes, caméra. `test_image.py sortie.png largeur échantillons`.
- Temps mesurés pour une image (4 cœurs) : 720 px = 17 s, 1080 px = 88 s. Vidéo de 60 s en 720 px à 12 images/s = 720 images, soit environ 3 h 25 (calcul, pas encore essayé).
## 5 règles de ville proposées
1. Ici, un projet abandonné devient un monstre. (recommandée)
2. Ici, chaque « non » rapporte une pièce.
3. Ici, ton nom de famille choisit ton métier.
4. Ici, chaque porte a un niveau.
5. Ici, on n'a droit qu'à un seul essai.
Ensuite, dans l'ordre : choix d'Ilan, script, voix, plan des images, aperçu basse qualité, son accord, rendu final.

**Décision d'Ilan (27/12) : vidéos de 20 secondes jusqu'aux 10 000 abonnés, et la règle 1 d'abord.** Épisode 1 = `videos/30-le-monstre/` : `film3d.py` (scènes Blender) puis `scene.js` (textes, niveau, sons) et `rendre.cjs`.
Ne jamais lancer la voix et le rendu Blender en même temps : chacun devient 10 fois plus lent.

## Leçons de l'épisode 3 (32 · Niveau mille)
- `cache(objet)` agit aussi sur les enfants : cacher le parent d'abord, l'enfant ensuite (sinon le bout de lame cassé réapparaît).
- Avant le rendu long, comparer chaque image à la phrase dite (« une moitié d'épée » = on doit voir une moitié).
- L'objet de l'accroche doit être visible à l'image 0, sur un fond qui le détache.
- Aucun mot à l'écran ne doit couvrir l'indice de fin : le descendre dans ce plan.
- Un mot court en fin de phrase (« mille ») est vite avalé par la voix : le placer au milieu.

## Leçons de l'épisode 4 (33 · Un échec de plus)
- Le meilleur rebondissement applique la règle du monde à l'adversaire (le géant échoue, donc il monte).
- Plan sur le visage du géant : tête à z ≈ 9, caméra z ≈ 8, y ≈ -4. Yeux éteints puis allumés = choc gratuit.
- Ne pas mettre en pause (`kill -STOP`) un rendu lancé par une tâche de fond : elle se termine. Faire toutes les voix avant le rendu.
- Largeur maxi d'un mot : 770 px (il grossit de 22 % en apparaissant).
