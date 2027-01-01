# Vidéo Blender (motion design), modèle du 31/12/2026
1. `node tex.js` : textures (papier, carte). Polices : `site-luxe/fonts/` (convertir en ttf ; enlever les tracés qui se croisent avec `fontTools.ttLib.removeOverlaps`, sinon trous dans les chiffres et l'euro).
2. `/home/user/bpy-env/bin/python chapeau.py SORTIE 720 1280 8 0-395` : scène et images. Environ 22 s par image, donc 2 h 30 pour 13 s : **lancer en arrière-plan**, la reprise saute les images déjà faites.
3. `son.py` : voix calée, sons fabriqués, −14 LUFS. 4. `monte.py final.mp4` : 1080×1920, 60 i/s, sous-titres mot à mot. 5. `qa_video.py` : 14 contrôles.
Environnement : `uv venv --python 3.11 /home/user/bpy-env`, puis `uv pip install --python /home/user/bpy-env/bin/python bpy fonttools brotli pillow skia-pathops`.
**Jamais la voix et le rendu en même temps** : ils se bloquent (rendu deux fois plus lent, voix arrêtée ; mesuré le 31/12).
Avant le rendu complet : 6 images d'essai en 270×480, 6 échantillons, regardées, puis 2 en grand.
Mesuré le 31/12 : 396 images en 2 h 05 (la tâche de fond s'arrête à 2 h, relancer). Deux pièges vus au dernier contrôle : un bruitage posé sur un mot le rend incompréhensible (rien pendant la voix, ou très bas) ; une étiquette ajoutée au montage ne cache jamais un mot de l'image. Écouter la transcription mot à mot, même quand la note est bonne.

## livre-anime/ : la boutique en papier qui sort du téléphone (01/01/2027)
Base des 4 versions du test « 1 000 € ». Changer le métier = changer `tex.js` (enseigne, produits, prix, couleurs). Ordre : photos détourées (`decoupe.py`, Pixabay), `node tex.js`, prise ElevenLabs, `cale.py` (phrases posées sur les repères), `scene.py img 720 1280 8 0-331`, `son.py`, `monte.py final.mp4`, `qa_video.py`. Images 233 à 282 figées exprès. Compter environ 45 minutes de calcul. À télécharger : polices Shrikhand et Familjen Grotesk (Fontsource), texture de bois dans `dl/`.
Piège vu : une ardoise posée trop bas passe sous le store pendant 5 images. Regarder l'instant du prix image par image.
