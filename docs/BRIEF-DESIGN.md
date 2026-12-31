# Brief design des agents (sites + visuels)
> **Ancienne version, gardée pour mémoire.** À lire à la place : `docs/GOUT-ILAN.md` et le skill `il4n-unique`.
Principe : l'IA code bien mais n'a pas de goût. Elle a besoin d'un brief précis : références, règles, direction visuelle. Les agents `sites` et `visuel` lisent ce fichier avant de créer.

## Sources étudiées (12/12/2026)
- Lues : Emil Kowalski « emil-design-eng » (règles d'animation et de finition), README de Taste Skill (ce qu'il impose à un site), README de UI Skills (registre de skills, non détaillé ici).
- Non lues : outclass.design et uizze.com (hôtes bloqués dans cet environnement). À consulter par Ilan ; il peut coller ce qu'il en retient ici.
- Rien n'est installé : on garde nos propres règles, inspirées de ces sources. Ne pas lancer `npx` d'un skill tiers sans l'accord d'Ilan.

## Règles retenues
**Direction** (Taste Skill) : un seul système de design par site, une section par écran, marges gauche/droite égales, textes simples, vraies photos du client (jamais d'images génériques sans le dire), vraies icônes de marque, une entrée animée du hero.
**Animation** (Emil) :
1. Se demander d'abord : l'utilisateur la verra-t-il 100 fois ? Alors pas d'animation. Une animation doit avoir une raison (retour d'action, état, continuité), pas « ça fait joli ».
2. Entrée = `ease-out`, jamais `ease-in` (sensation de lenteur). Courbe forte par défaut : `cubic-bezier(.23,1,.32,1)` (`--ease-out` dans le générateur). Mouvement continu (bandeau défilant) = `linear`.
3. Durées : appui bouton 100-160 ms, petits éléments 125-250 ms, modales 200-500 ms, une animation d'interface reste sous 300 ms. Les révélations d'accueil peuvent durer plus.
4. Bouton : `:active { transform: scale(.97) }`. Jamais partir de `scale(0)` : partir de `.9` + opacité.
5. Ne jamais `transition: all` : lister les propriétés (`transform`, `opacity`). Animer seulement `transform` et `opacity`.
6. Effets décoratifs (lumière qui suit la souris) : adoucis, désactivés au tactile et avec `prefers-reduced-motion`.
**Vérification** : essayer de casser l'interface (nom très long, liste vide, mobile 360 px), contrôler les décalages de mise en page, Lighthouse ≥ 95.

## Direction visuelle par client (à écrire AVANT de coder)
3 lignes : (1) ambiance en 3 mots tirés du métier et de la clientèle, (2) 2-3 références vues (sites/marques du même secteur, liens), (3) ce que le design ne doit PAS faire (ex. cliché, couleur interdite). Si le client n'a rien dit, proposer 2 directions à Ilan avant de générer.

## Déjà appliqué au générateur (12/12)
Courbe `--ease-out`, appui de bouton `scale(.97)`, révélations et entrée du titre en `ease-out`.
