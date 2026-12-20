# Prospection

Usage : node fiches_appel.mjs contacts.csv [fiches.md]

Le CSV (séparateur ;) doit avoir les colonnes : nom;ville;telephone;site;note.
Le script garde les entreprises sans site et avec un numéro, puis écrit une fiche par entreprise avec le script d'appel.

Les numéros viennent de toi (export d'un annuaire que tu peux utiliser). Le fichier exemple_contacts.csv ne contient que de fausses données.

## Messages personnalisés pour Clermont-Ferrand

1. Copie `mon-profil.exemple.json` en `mon-profil.json` et mets tes vraies informations (prénom, téléphone, SIRET, liens des deux maquettes, prix).
2. Lance : `node generer_messages.mjs mon-profil.json ../../reports/suivi-clermont.csv messages-clermont.md`
3. Le fichier contient, pour chaque entreprise : le premier message, 2 relances et le canal conseillé. Le premier message ne cite que des faits du registre officiel (nom, adresse, mois d'ouverture), donc rien à vérifier avant de l'envoyer. Le script refuse de tourner tant que le profil est incomplet ou contient encore les liens d'exemple.
