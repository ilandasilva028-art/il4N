# Reprise du site du terrassier sur mon Netlify — checklist
Décision d'Ilan (11/12/2026) : plan Netlify payant pour héberger son site IL4N + les sites clients, avec le domaine du client.
Rien n'est touché chez le client avant son accord écrit (devis signé).

## 0. Avant de payer
☐ Vérifier sur netlify.com/pricing le plan (Personal ≈ 9 $/mois, Pro ≈ 20 $/mois selon la recherche du 11/12 : à confirmer à l'écran) et ce qui est inclus (crédits/mois, nombre de sites, formulaires).
☐ Compter mes sites : il4nstudio + terrassier + les prochains. Les crédits sont partagés sur le compte.
☐ Noter le coût dans `comptabilite/` (privé).

## 1. Au RDV (demander, ne rien promettre)
☐ Qui a créé le site ? Compte Netlify à lui ou à son créateur ?
☐ Fichiers du site (dossier complet) ou invitation sur le compte Netlify.
☐ Domaine : chez quel registraire ? Qui a l'identifiant ? Date d'expiration ?
☐ A-t-il des mails sur ce domaine (adresse @leterrassierduventoux…) ? Si oui, **ne pas toucher aux enregistrements MX**.
☐ Accord écrit sur le devis : reprise + option Tranquillité.

## 2. Mise en place (après accord)
☐ Créer le projet client sur mon compte, déposer le dossier COMPLET (le glisser-déposer remplace tout).
☐ Vérifier le rendu mobile + ordinateur sur l'adresse Netlify provisoire.
☐ **Tester le formulaire** (l'audit n'a pas vu l'attribut `data-netlify`) : demande de test avec photo, vérifier qu'elle arrive.
☐ Ajouter le domaine dans Netlify. Les enregistrements DNS exacts à saisir sont ceux **que Netlify affiche à l'écran** (ne pas les copier de mémoire).
☐ Garder l'ancien site en ligne jusqu'à ce que le nouveau réponde sur le domaine ; changer le DNS en dehors des heures d'appel.
☐ Vérifier le HTTPS (certificat) sur le domaine : à constater à l'écran.
☐ Redéclarer le site dans Search Console, envoyer le sitemap.

## 3. Après
☐ Fiche Google Business + bouton avis (réels, sans incitation) · vraies photos · e-mail affiché.
☐ Noter dans `reports/suivi-prospection.md` : date, accès reçus, échéance du domaine.
☐ Rappel agenda : renouvellement du domaine J-30.

## Points qui ne sont pas vérifiés
Prix et quotas Netlify (source web du 11/12) · propriétaire du compte et du domaine · mails existants · comportement du formulaire.
