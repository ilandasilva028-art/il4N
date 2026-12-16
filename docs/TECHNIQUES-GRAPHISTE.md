# Techniques de graphiste · flyer, menu, carte de fidélité et autres

Ce que font les graphistes pros, résumé et applicable. **À relire avant chaque création print.**
Les points juridiques viennent des sources en bas de page : les revérifier en cas de doute (les textes changent).

---

## 1. La méthode pro (toujours dans cet ordre)
1. **Brief** : objectif (faire venir, faire appeler, faire réserver ?), cible, **UN seul message**, l'action attendue (appeler, scanner, venir), où et comment le support sera distribué.
2. **Collecte des infos exactes** : textes, prix, horaires, logo en haute déf., photos. Rien d'inventé : un trou = « à valider ».
3. **Références / moodboard** : 5–10 visuels du même secteur + `studio/REFERENCES/`. Repérer ce qui marche (couleurs, typo, ambiance).
4. **Hiérarchie sur papier** avant le design : 1) accroche 2) visuel/offre 3) détails 4) contact + action.
5. **Maquette** → **contrôle** (checklist §9) → **aperçu filigrané** au client → corrections → **BAT** (bon à tirer validé par écrit) → fichier imprimeur.

## 2. Les fondamentaux de composition
- **Test des 3 secondes** : en 3 s, on doit savoir QUOI, QUI, et QUOI FAIRE. Sinon, trop d'éléments.
- **Test des yeux plissés** : en plissant les yeux, on ne doit voir que 2–3 masses : le titre, le visuel, l'action.
- **3 niveaux de taille maximum** (titre / sous-titre / texte), avec un écart net entre eux (×2 environ), pas 8 tailles voisines.
- **Un seul point focal** : un élément énorme (titre, produit, prix) ; le reste le sert.
- **Grille et alignements** : tout s'aligne sur quelque chose (bord, colonne, axe). Pas d'élément « posé au hasard ».
- **Proximité** : ce qui va ensemble est groupé (adresse + téléphone + horaires), séparé du reste par de l'espace.
- **L'espace vide est un outil** : marges généreuses = haut de gamme. Remplir chaque cm² fait « pas cher ».
- **Sens de lecture** : en Z pour un flyer (haut-gauche → haut-droite → diagonale → bas-droite où se place l'action), en F pour les textes longs.
- **Contraste** de taille, de graisse, de couleur : c'est lui qui crée la hiérarchie, pas les encadrés.
- **Texte sur photo** : seulement sur une zone calme, ou avec un voile/dégradé sombre ; jamais sur une zone chargée.

## 3. Typographie
- **2 polices maximum** (une de caractère pour les titres + une lisible pour le texte) ; jouer ensuite sur les graisses.
- **Tailles minimum en print** : texte courant 8–9 pt (carte de visite 7–8 pt), mentions légales 6 pt minimum, titres de flyer 30 pt et plus.
- **Interlignage** : 120–145 % du corps pour le texte ; plus serré (90–110 %) pour les gros titres.
- **Longueur de ligne** : 45–75 caractères. Au-delà, l'œil se perd.
- **Capitales** : toujours un peu espacées (+5 à +10 %) ; jamais de longs paragraphes en capitales.
- **Crénage** des gros titres à l'œil (AV, To, Ty…).
- **Jamais** : faux gras, faux italique, texte déformé (étiré/écrasé), contour sur un texte fin.
- **Pas de mot seul** en fin de paragraphe (veuve/orpheline) : couper la ligne autrement.
- **Typographie française** :
  - espace insécable avant `: ; ! ?` et à l'intérieur des guillemets `« … »` ;
  - apostrophe typographique `’` ;
  - prix au format `12,50 €` (virgule, espace insécable, € après) ;
  - heures au format `9 h 30` ou `9h30`, la même forme partout ;
  - téléphone au format `06 15 88 52 98` (espaces, sans points ni tirets mélangés).
- **Chiffres alignés** (tabulaires) pour les colonnes de prix et les horaires.

## 4. Couleur
- **Règle 60-30-10** : 60 % couleur dominante (fond), 30 % secondaire, 10 % accent (action, prix, mot clé).
- **3 couleurs + neutres** suffisent. Reprendre celles du logo du client.
- **Contraste lisible** : texte foncé sur clair ou l'inverse ; éviter rouge sur vert, jaune sur blanc, gris clair sur blanc.
- **Écran (RVB) ≠ papier (CMJN)** : les couleurs vives ou fluo à l'écran (rose néon, vert pomme, bleu électrique) **ternissent à l'impression**. Prévenir le client, et vérifier la conversion de l'imprimeur.
- **Noir** :
  - petits textes en noir 100 % seul (K100), sinon un léger décalage des encres rend le texte flou ;
  - grands aplats en « noir riche » (environ C40 M30 J30 K100), plus profond ;
  - encrage total ≤ 300 % pour que ça sèche bien.
- **Test noir et blanc** : convertir l'aperçu en gris. Si la hiérarchie disparaît, le contraste est insuffisant.

## 5. Préparation pour l'imprimeur (ce que vérifie un pro)
- **Fond perdu 3 mm** de chaque côté : le fond et les images qui touchent le bord dépassent de 3 mm.
- **Zone tranquille** : aucun texte ni logo à moins de **3–5 mm** du trait de coupe (la coupe bouge de ±1 mm).
- **Pas de cadre fin près du bord** : avec la tolérance de coupe, le cadre sera visiblement inégal. Bordure ≥ 5 mm ou pas de bordure.
- **Images à 300 ppp** à la taille réelle (150 ppp acceptable pour une grande affiche vue de loin). Une image web agrandie = flou.
- **Polices incorporées** ou vectorisées ; **TrimBox** présente (nos outils : `rendu.cjs`, `assembler.py`, `verif_print.py`).
- **Filets ≥ 0,25 pt**, sinon ils disparaissent à l'impression.
- **QR code** ≥ 2 cm de côté, avec une marge blanche autour, **scanné et testé** avant livraison (lien exact).
- **Recto-verso** : vérifier le sens (les deux faces dans le même sens).
- **Dépliant 3 volets** : le volet qui rentre à l'intérieur fait 2–3 mm de moins que les autres.
- **Imprimer une fois à 100 %** au bureau pour juger les tailles réelles (texte trop petit, QR, marges).

### Papier et finitions (à conseiller au client)
| Support | Papier courant | Finition conseillée |
|---|---|---|
| Flyer | couché 135–170 g (250–350 g si haut de gamme) | brillant pour photos éclatantes, mat pour élégance |
| Carte de visite | 350–400 g | pelliculage mat ou « soft-touch » ; dorure ou vernis sélectif pour le premium |
| Carte de fidélité | 350 g **mat non pelliculé** côté tampons | le pelliculage empêche le tampon et le stylo de tenir |
| Menu de table | 300–350 g pelliculé, ou plastifié | résiste aux taches et se nettoie |
| Affiche | 135–170 g couché | — |
| Invitation | 300–350 g, papier texturé possible | dorure, coins arrondis |

## 6. Par support

### Flyer
- **Formats** : A6 (main à main), A5 (le plus courant), DL 99×210 (boîte aux lettres, comptoir), A4 (rare).
- **Recto = accroche** : titre-bénéfice court (ce que le client y gagne), visuel fort, offre, action. **Verso = infos** : détails, horaires, plan/QR, coordonnées.
- **Une seule offre.** Deux offres = aucune n'est retenue.
- **Appel à l'action** clair (« Appelez le… », « Scannez pour réserver ») + **urgence réelle** si elle existe (date limite donnée par le client, jamais inventée).
- **Preuve** si le client en a une vraie (années d'activité, avis réels, labels).
- **Mentions légales en France** (flyer distribué au public) :
  - le nom et l'adresse de l'imprimeur, par exemple « Imprimé par [imprimeur], [ville] ». Cette obligation vient de la loi du 29 juillet 1881. Si le client imprime lui-même, on écrit « Imprimé par nos soins » ;
  - « Ne pas jeter sur la voie publique » (Code de l'environnement, art. L541-10-1) ;
  - ces deux mentions ne sont pas exigées sur les cartes de visite.
  - → Demander à Ilan / au client le nom de l'imprimeur ; sinon emplacement « Imprimé par … à compléter ».

### Menu / carte de restaurant
- **Structure** dans l'ordre du repas : entrées → plats → desserts → boissons. **5 à 7 choix par catégorie** au maximum (trop de choix = commande plus lente et moins chère).
- **Zones regardées en premier** : haut-droite puis centre d'une double page (« triangle d'or »). On y place les plats que le restaurateur veut vendre (marge, plat signature).
- **Encadré ou pictogramme** pour 1 ou 2 plats signature maximum (au-delà, plus rien ne ressort).
- **Ancrage** : un plat plus cher placé en haut de catégorie fait paraître les autres raisonnables. Seulement avec les vrais prix et plats du client.
- **Prix** :
  - les placer juste après la description, dans la même police et sans les mettre en valeur ;
  - éviter la colonne de prix alignés à droite avec pointillés, qui pousse à choisir « le moins cher » ;
  - beaucoup de cartes retirent le symbole €, mais la preuve de l'effet est faible : c'est un choix de style à valider avec le client.
- **Descriptions** courtes et sensorielles (origine, cuisson, texture) avec les **mots exacts du client**. Pas de superlatifs inventés.
- **Mentions obligatoires en France** (à demander au client, ne jamais deviner) :
  - prix TTC service compris, prix de **toutes les boissons**, avec la **contenance** (cl) ;
  - pour les formules, « boisson comprise » ou « boisson non comprise » ;
  - **origine des viandes** (bœuf, porc, volaille, mouton : pays d'élevage et d'abattage, ou « origine UE / hors UE » pour les viandes cuisinées) ;
  - **allergènes** : nommés précisément sur la carte ou dans un document tenu à disposition. Un QR code seul ne suffit pas. On peut écrire « Liste des allergènes disponible sur demande » si le client a ce document ;
  - logo **« fait maison »** uniquement si le client le revendique et remplit les conditions ;
  - carte des vins avec la provenance et la contenance servie.
- **Lisibilité en salle** (lumière tamisée) : texte ≥ 10–11 pt, fort contraste, pas de script pour les descriptions.

### Carte de fidélité
- **Format** carte de visite 85×55 mm. **Recto** : la marque (logo, ambiance). **Verso** (ou recto selon le design) : les cases à tamponner.
- **8 à 10 cases**, assez grandes pour un tampon (Ø 8–10 mm minimum), numérotées.
- **Récompense claire** dans la dernière case (« la 10e offerte », « -10 % ») : **uniquement la récompense décidée par le client**.
- **Effet « progression offerte »** : une carte de 10 cases avec 2 déjà tamponnées « offertes » est plus souvent complétée qu'une carte de 8 vierges (étude Nunes & Drèze, 2006). À proposer au client comme option.
- Zone **nom du client**, éventuellement **conditions** (validité, une carte par personne) si le client en a.
- Papier **mat non pelliculé** côté tampons (voir §5). Rappeler au client d'utiliser une encre de tampon à séchage rapide.
- Rappel des coordonnées / réseaux / horaires sur l'autre face : la carte reste dans le portefeuille, c'est une publicité permanente.

### Carte de visite
- 85×55 mm. Nom, activité, téléphone, e-mail, site/réseau, adresse si commerce. **Pas plus.**
- Logo au recto, infos au verso (ou tout au recto si minimaliste). QR vers le site ou une vCard.
- Texte 7–8 pt minimum, marges ≥ 4 mm.

### Affiche
- Lisible **de loin** : titre énorme, 7 mots maximum pour l'essentiel, une image.
- Test : regarder l'aperçu réduit à 25 % sur l'écran ; si le titre et la date ne se lisent plus, c'est trop petit.
- Date, lieu et heure très visibles (vérifier le jour de la semaine !).

### Invitation / événement
- Hiérarchie : QUOI (événement) → QUAND (date + heure, jour de la semaine vérifié) → OÙ → réponse (RSVP, contact, date limite).
- Ambiance plus « cadeau » : papier épais, dorure, enveloppe, motifs.

### Dépliant / brochure
- Couverture = flyer (accroche). Intérieur = argumentaire structuré (titres, puces, photos). Dos = contact, plan.
- Penser au **sens de dépliage** : le lecteur voit d'abord la couverture, puis le volet rabattu.

## 7. Les « trucs » qui font pro (rendu)
- **Mise en scène produit** : détourage propre, **ombre portée douce** sous l'objet, **reflet** léger, lumière cohérente (une seule direction).
- **Textures discrètes** (papier, grain léger) pour éviter l'effet « plat numérique ».
- **Liseré fin intérieur** (à ≥ 5 mm du bord) ou **filet doré** : effet premium immédiat.
- **Icônes d'un seul style** (même épaisseur de trait, même famille), jamais mélangées.
- **Photos cohérentes** : même température de couleur, même traitement.
- **Maquette de présentation** (mockup) : montrer la carte/le flyer en situation (sur une table, en main) → le client se projette et valide plus vite.
- **Décors** (houx, étincelles…) : ne jamais couvrir texte, logo ou produit.

## 8. Ce que les pros évitent
- Trop de polices, trop de couleurs, trop d'effets (ombre + contour + dégradé sur le même texte).
- Texte centré partout (OK pour 3 lignes, illisible pour un paragraphe).
- Tout en gras ou tout en capitales → plus rien ne ressort.
- Clip-art, images pixellisées, logo déformé ou recoloré sans accord.
- Infos importantes collées au bord de coupe.
- Coordonnées minuscules ou absentes, pas d'action demandée.
- Fautes d'orthographe (relire lettre par lettre les noms, numéros, prix, dates).

## 9. Checklist finale (avant tout envoi)
- [ ] Test 3 secondes et yeux plissés OK.
- [ ] Toutes les infos recopiées à l'identique de la source (noms, prix, téléphone, horaires, adresse).
- [ ] Dates : jour de la semaine vérifié. Téléphone : composé à la main. QR : scanné.
- [ ] Orthographe et typographie française (espaces insécables, €, apostrophes).
- [ ] Fond perdu 3 mm, zone tranquille, 300 ppp, polices incorporées → `verif_print.py` CONFORME.
- [ ] Mentions légales du support (flyer : imprimeur + voie publique ; menu : origine, allergènes, boissons).
- [ ] Aperçu en noir et blanc lisible ; aperçu à 100 % : tailles réelles OK.
- [ ] Aucun décor sur un texte ; aucun texte blanc sur fond clair.
- [ ] Aperçu filigrané avant validation ; BAT écrit avant impression.

---

## Sources
- Mentions légales flyers : [graphiste.com](https://graphiste.com/blog/mentions-legales-flyers/), [Documentissime](https://www.documentissime.fr/actualites-juridiques/les-mentions-obligatoires-sur-les-flyers-tracts-publicitaires-1030-imprimer.html), [Ville d'Ambérieu (PDF)](https://ville-amberieuenbugey.fr/wp-content/uploads/2021/03/1_COM_Mentions-legales.pdf), [La Poste · conseils flyers](https://www.laposte.fr/entreprise-collectivites/actualites/exemples-flyers-professionnels-techniques-conseils-pour-attirer-attention), [La micro by Flo](https://lamicrobyflo.fr/?p=1909)
- Menus restaurant : [Service-public · réglementation bar/restaurant](https://www.service-public.gouv.fr/particuliers/vosdroits/F34287), [DGCCRF · restaurants](https://www.economie.gouv.fr/dgccrf/Publications/Vie-pratique/Fiches-pratiques/restaurants), [Service-public · allergènes](https://entreprendre.service-public.gouv.fr/vosdroits/F32192), [Generali · fait maison](https://www.generali.fr/professionnel/actu/mention-fait-maison-reglementation-restauration/), [LegalPlace](https://www.legalplace.fr/guides/affichage-obligatoire-restaurant/)
- Psychologie des menus (preuves parfois faibles, à utiliser avec prudence) : [Eats365](https://www.eats365pos.com/blog/post/menu-design-psychology-restaurant), [Loaded](https://www.loadedhub.com/resources/menu-psychology-increase-average-spend), [Fooderise · prix psychologique](https://www.fooderise.com/en/blog/prix-psychologique-menu)
- Carte de fidélité : Nunes & Drèze, « The Endowed Progress Effect », *Journal of Consumer Research*, 2006.
