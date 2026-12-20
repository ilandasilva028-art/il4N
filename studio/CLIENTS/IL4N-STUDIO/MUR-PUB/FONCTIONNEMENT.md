# La Page Blanche · comment ça fonctionne

## Ce que voit le visiteur
Une seule page immense : 41 cases blanches (1 Bandeau 190 €, 2 Grands 100 €, 8 Moyens 40 €, 30 Petits 10 €, par an, TVA non applicable art. 293 B).
Au milieu de la page : explications, prix, formulaire de réservation, bloc « Payer ». Un clic sur un logo ouvre le site ou l'Instagram de l'annonceur.

## Le parcours d'un commerçant
1. Il touche une case libre (son prix s'affiche), remplit le formulaire (nom, activité, e-mail, lien) ou t'écrit sur WhatsApp.
2. **Toi** : tu reçois la demande (Netlify Forms, e-mail). Tu prépares l'aperçu de son logo dans la case, tu le lui envoies.
3. Il valide → tu lui envoies le lien de paiement (ou il utilise le bloc « Payer » une fois un moyen de paiement configuré) → tu lui remets la facture (`MODELE-FACTURE.md`).
4. **Toi** : tu ajoutes son logo dans `SITE/v3-violet/annonceurs/` et une ligne dans `annonceurs.json` (id, zone, nom, logo, lien https, debut), puis tu publies le site. La case se remplit toute seule.
5. 12 mois plus tard : `python3 suivi.py rappels` te dit qui relancer.

## Automatique / manuel
- Automatique : compteur de cases libres, prix, case « à la une » du jour (tourne chaque jour), liens avec UTM, mur des fondateurs.
- Manuel : valider l'aperçu, encaisser, facturer, ajouter l'annonceur, publier, poster chaque jour (`POSTS-QUOTIDIENS.md`).

## Reste à décider (rien n'est publié)
- Moyen de paiement : renseigner `PAIEMENT` dans `page-blanche.html` (PayPal.me, lien de paiement ou IBAN). Jamais d'IBAN inventé.
- Hébergement gratuit : voir la comparaison donnée à Ilan (Cloudflare Pages recommandé pour séparer la page du site principal ; GitHub Pages et Vercel Hobby non adaptés aux usages commerciaux). À vérifier sur les pages officielles avant migration.
- Compteur de clics : `SUIVI_CLICS=false` tant que `/go` et `/stats` ne sont pas déployés (déploiement Git ou CLI, variable `STATS_KEY`).
