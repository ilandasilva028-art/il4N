# La Page Blanche · comment ça fonctionne

## Ce que voit le visiteur
Une seule page immense : 41 cases blanches (1 Bandeau 190 €, 2 Grands 100 €, 8 Moyens 40 €, 30 Petits 10 €, par an, TVA non applicable art. 293 B).
Au milieu de la page : explications, prix, formulaire de réservation, bloc « Payer ». Un clic sur un logo ouvre le site ou l'Instagram de l'annonceur.

## Le parcours d'un commerçant
1. Il touche une case libre (son prix s'affiche), remplit le formulaire (nom, activité, e-mail, lien) : le bouton ouvre **WhatsApp** avec le message déjà écrit (ou e-mail).
2. **Toi** : tu reçois la demande sur ton WhatsApp. Tu prépares l'aperçu de son logo dans la case, tu le lui envoies.
3. Il valide → tu lui envoies tes coordonnées de virement (le bloc « Payer » de la page affiche seulement le montant) → tu lui remets la facture (`MODELE-FACTURE.md`).
4. **Toi** : tu ajoutes son logo dans `PAGE-BLANCHE-WEB/annonceurs/` et une ligne dans `PAGE-BLANCHE-WEB/annonceurs.json` (id, zone, nom, logo, lien https, debut), puis tu publies le site. La case se remplit toute seule.
5. 12 mois plus tard : `python3 suivi.py rappels` te dit qui relancer.

## Automatique / manuel
- Automatique : compteur de cases libres, prix, case « à la une » du jour (tourne chaque jour), liens avec UTM, mur des fondateurs.
- Manuel : valider l'aperçu, encaisser, facturer, ajouter l'annonceur, publier, poster chaque jour (`POSTS-QUOTIDIENS.md`).

## Hébergement
La page est un dossier autonome `PAGE-BLANCHE-WEB/` (zip prêt), pensé pour Cloudflare Pages gratuit : voir `PAGE-BLANCHE-WEB/A-LIRE.md`. Elle est séparée du site principal (Netlify), donc aucun risque de suspension de ton site.

## Reste à décider
- Paiement : choix d'Ilan (21/12) = l'IBAN n'est **pas** affiché sur la page ; tu l'envoies par WhatsApp ou e-mail une fois l'aperçu validé. Carte : à ajouter plus tard via `PAIEMENT.lien` (un lien par taille) une fois un compte de paiement créé.
- Compteur de clics : retiré de cette version (il dépendait de Netlify). Le code reste dans `SITE/v3-violet/netlify/` ; à refaire sur Cloudflare (Pages Function + KV) si tu veux des stats.

## Plan des 30 jours : où sont les outils
- Semaine 1 : `POSTS-SEMAINE-1/` (visuels + légendes) et `POSTS-QUOTIDIENS.md`.
- Semaines 2-3 : `DEMARCHAGE.md` + `apercu_commerce.cjs`.
- Semaine 4 : bilan avec `TEST-7-JOURS.md`.
