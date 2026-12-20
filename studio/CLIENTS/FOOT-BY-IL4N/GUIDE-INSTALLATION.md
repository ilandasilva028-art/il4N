# Foot By Il4n · installer threads-auto-poster + créer l'accès API Threads

> **Option avancée, pas nécessaire pour démarrer.** La voie la plus simple : programmer les posts directement dans Threads avec `SEMAINE-TEST-A-COPIER.html` (0 €, aucun outil connecté). Ce guide sert si tu veux ensuite automatiser avec threads-auto-poster.

Rédigé le 2026-12-19. Sources : README / SETUP.md / GETTING_STARTED.md du dépôt `yanstd888/threads-auto-poster` (lus par Claude) et documentation officielle Meta (developers.facebook.com/documentation/threads).
**Ce que Claude n'a PAS lu** : le planificateur, le tableau de bord, la base de données du dépôt. Les noms de boutons ci-dessous viennent de la doc du dépôt, ils peuvent différer à l'écran.

---

## 0. À savoir avant de commencer (honnêteté)

1. **Tu fais toutes les étapes de connexion toi-même** (compte Meta développeur, autorisation Threads). Claude ne se connecte jamais, ne voit jamais ton mot de passe ni ton jeton.
2. **« Sans moi » = presque.** L'outil publie seul aux heures prévues, mais **tu valides chaque post** (mode « brouillon / approbation » par défaut). Compte ~10 min le dimanche pour approuver la semaine. Pas de validation = pas de publication.
3. **Il faut une machine allumée** aux heures de publication. PC = gratuit mais doit rester allumé. VPS = toujours allumé, mais payant (prix à vérifier chez l'hébergeur ; ton budget est 0 €, donc commence sur PC).
4. **Ton propre compte suffit, sans « App Review » Meta** : tant que l'app n'a pas l'accès avancé à `threads_content_publish`, elle peut publier pour les comptes « testeurs » de ton app. Ton compte @il4nfc sera testeur de ta propre app. (Doc Meta, « get started » + « create posts ».)
5. **Limites Meta** : 250 posts API / 24 h par profil (on en fera 2 à 3 par jour). Jeton d'accès valable 60 jours, à rafraîchir.
6. **Outil récent, un seul mainteneur** (62 étoiles, dernier commit 5 nov. 2026, licence Apache-2.0). Pas de code malveillant vu dans les fichiers lus, mais lis la section 8 avant de tout brancher.
7. **Point à vérifier chez toi** : la doc du dépôt ne dit pas comment saisir un post écrit à la main (elle décrit surtout des brouillons générés par l'IA « Hermes »). Voir étape 6. Plan B si ça manque : voir section 10.

---

## 1. Choisir : PC ou VPS

| | PC (recommandé pour démarrer) | VPS |
|---|---|---|
| Coût | 0 € | payant |
| Doit rester allumé | oui, aux heures de publication | non |
| Difficulté | simple | moyenne (Linux, pare-feu, HTTPS) |
| Quand | semaine de test | quand le test a convaincu |

Les deux fonctionnent avec les mêmes étapes. Sur PC, les posts prévus à 12 h 30 et 19 h ne partent que si l'ordinateur est allumé et l'outil lancé.

---

## 2. Préparer le PC

À installer (gratuit) :
- **Node.js 22 ou plus récent** (nodejs.org, version LTS la plus récente ≥ 22)
- **Git** (git-scm.com)
- Option : **Docker Desktop** si tu préfères la version Docker (section 4 bis)
- **Cloudflare Tunnel** (`cloudflared`, gratuit) : sert à avoir une adresse **HTTPS** publique vers ton PC, car le guide du dépôt exige HTTPS avant de connecter Threads et Meta demande une adresse de retour (callback) précise. Le dépôt contient un script `scripts/setup-cloudflare-tunnel.sh` pour ça.

Vérifier dans un terminal :
```
node -v      # doit afficher v22 ou plus
git --version
```

---

## 3. Créer ton accès à l'API Threads (Meta) · tu le fais toi-même

### 3.1 Compte développeur
1. Va sur **developers.facebook.com** et connecte-toi avec ton compte Facebook/Meta. (Meta peut demander un numéro de téléphone ou une vérification : c'est normal.)
2. Clique **Commencer / Get started** et accepte les conditions développeur.

### 3.2 Créer l'application
1. **Mes apps → Créer une app**.
2. Nom : par exemple « Foot By Il4n Poster ». Ton e-mail de contact.
3. Choisis le cas d'usage **« Accéder à l'API Threads » (Access the Threads API)**.
4. Termine la création.

### 3.3 Permissions
Dans le cas d'usage Threads → **Personnaliser / Customize**, ajoute :
- `threads_basic` (obligatoire)
- `threads_content_publish` (publier)
- `threads_manage_insights` (statistiques, utile)
- `threads_manage_replies` : **à ajouter aussi** : le code de l'outil la demande à chaque connexion, même si le guide du dépôt ne la liste pas. Si elle manque, la connexion peut échouer.

### 3.4 Adresse de retour (callback)
Dans les paramètres du cas d'usage Threads, ajoute **exactement** l'adresse :
```
https://TON-ADRESSE-HTTPS/api/auth/threads/callback
```
(schéma, nom de domaine, chemin et `/` final identiques à ce que tu mettras dans `.env.local`, sinon Meta refuse.) `TON-ADRESSE-HTTPS` = l'adresse donnée par ton tunnel Cloudflare (section 5). Le dépôt ne dit pas si Meta accepte `http://localhost` : ne compte pas dessus.

### 3.5 Te déclarer « testeur Threads »
1. Dans le tableau de bord de l'app : **Rôles de l'app → Rôles → Ajouter des personnes → Testeur Threads**, saisis **@il4nfc**.
2. **Accepte l'invitation depuis l'app Threads** (Paramètres → Compte → Autorisations du site web → Invitations ; chemin exact à vérifier, Meta le déplace parfois) ou depuis threads.net.

### 3.6 Récupérer les identifiants
Dans **Paramètres de l'app → Général (Basic)** :
- **Threads App ID** → `THREADS_APP_ID`
- **Threads App secret** (bouton « Afficher ») → `THREADS_APP_SECRET`

⚠️ Utilise bien les identifiants **Threads** (pas ceux de l'app Facebook, qui sont différents). Le secret est comme un mot de passe : ne le colle **jamais** dans une conversation, ni dans Git, ni dans un message. Il va seulement dans `.env.local` sur ta machine.

---

## 4. Installer l'outil

```
git clone https://github.com/yanstd888/threads-auto-poster.git
cd threads-auto-poster
cp .env.example .env.local        # Windows : copy .env.example .env.local
npm ci
```

### 4 bis. Variante Docker
```
cp .env.example .env
docker compose -f compose.yaml up -d --build
# arrêt : docker compose -f compose.yaml down
```

---

## 5. Remplir `.env.local`

Génère deux secrets aléatoires (Git Bash / Mac / Linux) :
```
openssl rand -hex 32     # à lancer 2 fois : un pour JWT_SECRET, un pour TOKEN_ENCRYPTION_KEY
```

| Variable | Valeur |
|---|---|
| `JWT_SECRET` | secret aléatoire n° 1 |
| `TOKEN_ENCRYPTION_KEY` | secret aléatoire n° 2 (différent) |
| `ADMIN_PASSWORD` | **un mot de passe que tu inventes** pour le tableau de bord local, 16 caractères minimum. **Ce n'est PAS ton mot de passe Threads/Instagram.** |
| `THREADS_APP_ID` | étape 3.6 |
| `THREADS_APP_SECRET` | étape 3.6 |
| `APP_PUBLIC_URL`, `NEXTAUTH_URL` | ton adresse HTTPS (tunnel) |
| `THREADS_OAUTH_REDIRECT_URI` | `https://TON-ADRESSE-HTTPS/api/auth/threads/callback` (identique à 3.4) |
| `MAX_POSTS_PER_DAY` | **`3`** (la valeur par défaut est 288 : beaucoup trop) |
| `HERMES_PROVIDER`, `HERMES_MODEL`, `HERMES_BIN` | **laisser vide / ne pas installer Hermes** (voir section 8) |

Ne **jamais** committer `.env.local` (le dépôt le demande aussi).

Lancer :
```
npm run build
npm run start        # puis ouvrir http://localhost:4000
```
(Pour tester sans compiler : `npm run dev`.)

Tunnel HTTPS (gratuit) : `cloudflared tunnel --url http://localhost:4000` affiche une adresse en `https://…trycloudflare.com`. Cette adresse **change à chaque relance** avec la version rapide : pour une adresse stable, il faut un tunnel nommé (compte Cloudflare gratuit + nom de domaine, souvent payant) ou le script du dépôt `scripts/setup-cloudflare-tunnel.sh`. À décider avec Claude à l'étape de test.

---

## 6. Connecter ton compte · tu cliques toi-même

1. Ouvre le tableau de bord, connecte-toi avec `ADMIN_PASSWORD`.
2. Page **Credentials** (nommée « Kredensial » dans la version indonésienne de l'interface) → bouton **Connect Threads**.
3. **Meta ouvre sa page** : tu te connectes **toi-même** à Threads/Instagram sur le site de Meta et tu cliques **Autoriser**. Ni l'outil ni Claude ne voient ton mot de passe : l'outil reçoit seulement un jeton.
4. Retour sur le tableau de bord : vérifie que le nom affiché est **@il4nfc** et note la **date d'expiration** du jeton.
5. **Posting mode = « Draft (approval required) »** : vérifie qu'il est bien sélectionné. **Kill Switch activé** pendant toute la configuration.
6. Page **Konten** (« Content ») : c'est là que vivent les brouillons à relire. Cherche s'il existe un bouton pour **créer un brouillon manuellement** (coller du texte). Si oui : tu y colles les posts de `SEMAINE-TEST.md`. Si non : section 10.

### Jeton (60 jours)
Le jeton long dure 60 jours. L'outil contient la fonction de rafraîchissement, mais **Claude n'a pas pu confirmer qu'elle se lance toute seule**. Mets un rappel **tous les 45 jours** : ouvre Credentials et vérifie la date d'expiration. Si elle approche, reconnecte-toi (3 clics, comme à l'étape 3).

---

## 7. Premier test (important : un post API est publié en vrai)

Via l'API, il n'y a pas de « brouillon privé » côté Threads : ce qui est publié est **public tout de suite**. Donc :
1. Écris un post sans risque (ex. : « Test technique, je supprime dans 1 minute »).
2. Approuve-le **toi-même**, publie, vérifie dans l'app Threads.
3. Supprime-le dans l'app.
4. Seulement après, charge la semaine de test.

---

## 8. Sécurité : à faire avant de tout brancher

- ✅ Aucune variable « mot de passe Threads/Instagram » dans l'outil : la connexion passe par OAuth Meta.
- ⚠️ **Hermes (agent IA optionnel) : ne l'installe pas au début.** Son installation se fait avec `curl … | bash` depuis un domaine tiers, et il peut lancer des outils avec les droits de ton utilisateur. Les posts, c'est Claude qui les rédige (section style). Active-le plus tard seulement si tu comprends ce qu'il fait.
- ⚠️ **Reply Agent (réponses automatiques) : laisser désactivé.** Une réponse automatique qui dérape sous ton nom est le risque n° 1.
- ⚠️ Mode **auto-post** : ne pas l'activer. Garde « approbation ».
- Le code met le secret de l'app dans l'adresse de certains appels vers Meta : évite d'activer des journaux détaillés de requêtes et ne partage pas tes logs.
- Avant le premier lancement, fais (dans le dossier de l'outil) : `npm audit --omit=dev` et lis la liste des dépendances (`package.json`) : normal et courant dans les fichiers lus.
- Sauvegarde : `THREADS_DATA_DIR=./data BACKUP_DIR=./backups bash scripts/backup.sh` (hors Git).
- Dashboard jamais exposé sans mot de passe fort. Sur VPS : pare-feu + HTTPS, et idéalement accès par tunnel/SSH.

---

## 9. La routine « sans moi » (10 min par semaine)

| Quand | Qui | Quoi |
|---|---|---|
| Dimanche | Claude | rédige la semaine (style + SEMAINE-TEST), faits à vérifier signalés |
| Dimanche | Toi | relis, approuves dans Konten (ou valides les modèles « à compléter ») |
| Chaque jour | l'outil | publie ce que tu as approuvé, aux heures prévues |
| Tous les 45 j | Toi | vérifie / renouvelle le jeton |
| Chaque semaine | Toi + Claude | regardent les stats (vues, réponses) et ajustent |

Les posts « actu » (scores, transferts) ne s'écrivent **que le jour même**, avec la source, parce qu'une actu foot se périme vite et qu'une info fausse sous ton nom nuit au compte. Voir `STYLE-POSTS.md`.

---

## 10. Si ça bloque

- **Meta refuse l'adresse de retour** : elle doit être identique au caractère près (voir 3.4 / 5).
- **« Permission manquante » à la connexion** : ajoute `threads_manage_replies` (3.3), relance.
- **Impossible d'ajouter un post à la main dans Konten** : Plan B 0 € : on garde Meta + Buffer ou un autre planificateur compatible Threads pour la semaine de test (à vérifier ensemble : limites du plan gratuit non vérifiées par Claude), ou on écrit un petit script de publication (une centaine de lignes : créer le conteneur puis `threads_publish`, avec ton accord et ton jeton gardé chez toi).
- **Le post ne part pas** : PC éteint, tunnel coupé, jeton expiré, ou Kill Switch activé.
- **Doute sur l'outil** : arrête-toi à l'étape 7 ; rien n'est publié tant que tu n'as pas approuvé.

---

## Liens officiels (Meta)
- Démarrer avec l'API Threads : https://developers.facebook.com/documentation/threads/get-started
- Jetons longue durée : https://developers.facebook.com/documentation/threads/get-started/long-lived-tokens
- Créer des posts : https://developers.facebook.com/documentation/threads/create-posts
