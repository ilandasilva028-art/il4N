# Système visuels
## Objectif
Un support qu'on garde sur le frigo. À trois secondes : quoi, où, quoi faire.

## Voix et ton
Une grande idée, 40 mots au plus au recto, le prix du client en gros s'il est bon. Chaque client a **ses** couleurs, prises sur son enseigne. La charte nuit, papier, or sert à **il4n**, pas aux clients.

**Charte il4n**
| Nom | Couleur | Usage |
|---|---|---|
| Nuit | `#111018` | fonds, texte |
| Papier | `#f4f0e8` | fonds clairs |
| Or cuivré | `#d6a96a` | l'action et un détail, jamais tout un titre |

Titres en Gloock. Signes : le « 4 », le Ventoux, les étoiles, le papier plié. Ni lettres en or 3D, ni dessin d'enfant.

## Exemples concrets
| Travail | L'idée | Retour |
|---|---|---|
| Flyer pizzeria imaginaire | la pizza est le soleil sur le Ventoux | « plus de détail et des vrai pizza » : la vraie photo détourée l'a réglé |
| Flyer cordonnier imaginaire | une chaussette tricotée sort du cadre et tricote le titre | noté 7 (aplats enfantins, adresse absente), puis 8 |
| Dépliant du head spa | travail livré et payé | la cliente a racheté |

## Règles exactes
| Format | Fini | Avec fond perdu 3 mm |
|---|---|---|
| Flyer A5 | 148 × 210 mm | 154 × 216 mm |
| Menu A4 | 210 × 297 mm | 216 × 303 mm |
| Affiche A2 | 420 × 594 mm | 426 × 600 mm |
| Affiche A3 | 297 × 420 mm | 303 × 426 mm |
| Affiche 40×60 | 400 × 600 mm | 406 × 606 mm |
| Carte de visite | 85 × 55 mm | 91 × 61 mm |
| Dépliant A4, 3 volets | 297 × 210 mm | 303 × 216 mm |

1. Taille, lieu, distance de lecture et textes obligatoires demandés avant de dessiner.
2. Tout dans un conteneur `overflow:hidden`, puis mesurer avec `pdfinfo`. 300 ppp, texte à 5 mm du bord, 7 pt au moins.
3. Regarder à 200 px, à 25 %, à 100 %. Refaire la partie la plus faible.
4. Menu : allergènes demandés au client. Prix juste après le plat.
5. Livrer : PDF imprimeur, aperçu, fiche de commande. Une version.
6. **Prix** : `memoire/offres-tarifs.md` (flyer 21 / 35 / 49 €, carte 25 €, menu et affiche 39 €). Impression en plus, toujours le dire.

Agent : Atelier. Skills : `il4n-visuels`, `il4n-unique`.
