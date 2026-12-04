# Régine ROUX, conseillère LR : flyer A5 + post réseaux (maquette v1, à valider)

Prospect : boutique LR de Régine ROUX (https://shop.lrworld.com/?PHP=t7jwfxHufXYlwAFsE7MIpQ%3D%3D&casrnc=f6905).
Rien n'a été envoyé ni publié.

## Fichiers
| Fichier | Contenu |
|---|---|
| `REGINE-ROUX_flyerA5_v1_print.pdf` | Flyer A5 recto-verso, 148 × 210 mm + 3 mm de fond perdu, polices incorporées |
| `REGINE-ROUX_flyerA5_recto_v1.png` / `_verso_v1.png` | Mêmes pages en PNG 300 dpi |
| `REGINE-ROUX_post_v1.png` | Post Instagram / Facebook 1080 × 1350 |
| `REGINE-ROUX_apercu_v1.jpg` | Aperçu des 3 visuels côte à côte (à envoyer au prospect) |

## Informations utilisées (toutes relevées sur sa boutique le 04/12/2026)
- Nom : Régine ROUX · « Votre conseiller » sur la boutique
- Téléphone : 0667284324 (mis en forme 06 67 28 43 24)
- E-mail : rouxregine@hotmail.fr
- Rayons : Bien-être (LR Health Mission, LR Body Mission), Soins (visage, corps, cheveux, homme, enfant…), Parfums (pour elle, pour lui), Make-up (teint, regard, lèvres)
- Le QR code ouvre exactement le lien de la boutique (vérifié par décodage sur les exports).
- Photos produits : visuels officiels LR de la boutique (gamme Aloe Vera). Logo LR **non reproduit**.

Volontairement absents : aucun prix, aucune promo (les offres de la boutique s'arrêtent le 7 décembre), aucune promesse santé ou d'efficacité, aucune adresse (non trouvée).

## À faire valider par Régine
1. Ses coordonnées, et si elle veut ajouter une ville / zone, des horaires ou ses réseaux (rien inventé).
2. Les règles de communication LR pour ses partenaires : utilisation des photos produits et du nom LR sur un flyer imprimé.
3. Le lien du QR code (lien boutique actuel) ou son site `lrworld.com/rouxregine`.
4. Le choix des 4 produits mis en avant.
5. Retirer la mention « Maquette · à valider » avant impression.

## Légende proposée pour le post
🎁 Noël approche : et si vous offriez du soin ?
Soins, parfums, make-up et bien-être LR : dites-moi pour qui vous cherchez, on choisit ensemble le cadeau qui fera plaisir.
📞 06 67 28 43 24 · lien de ma boutique en message privé
#LR #AloeVera #idéescadeaux #Noël #soins

## Refaire les exports
Depuis ce dossier : `NODE_PATH=$(npm root -g) node SOURCES/rendu.cjs SOURCES/recto_v1.html 154 216 EXPORTS/REGINE-ROUX_flyerA5_recto_v1 pdf` (idem verso), `node SOURCES/rendu.cjs SOURCES/post_v1.html post EXPORTS/REGINE-ROUX_post_v1`, puis `pdfunite` des deux PDF.
