# La Page Blanche · démo (idée d'Ilan, 20/12/2026)

Concept : une page web blanche découpée en emplacements (4 tailles, 12 zones), vendus à des annonceurs
(visuel + lien). Inspiré du principe « une page, des cases à vendre ».

## État
- Démo statique `index.html` (noindex, formulaire en mode maquette `data-maquette`) : **rien publié, rien envoyé**.
- Annonceurs affichés = imaginaires (« Exemple · imaginaire »).
- **Prix : volontairement « à définir »** → à fixer par Ilan dans le script (`const PRIX = {bandeau:null, …}`).
- Durée d'un emplacement : à définir.

## À décider avant ouverture
1. Prix et durée par taille ; nombre de zones (grille 20×14 modifiable dans `ZONES`).
2. Paiement : devis puis virement / lien de paiement après accord écrit (rien d'automatique, budget 0 €).
3. Diffusion : la valeur d'une zone dépend du trafic. Ne promettre aucune visite ; compter sur les réseaux d'Ilan, flyers avec QR code, commerçants locaux.
4. Règles de contenu + modération (refus d'un visuel), mentions légales / CGV à ajouter (reprendre celles du site IL4N).
5. Nom définitif et adresse (sous-page du site IL4N ou site à part).

## Contrôle
`verif_site.cjs` : 0 erreur (mode maquette). Mobile iPhone 13 : 0 débordement.
