#!/usr/bin/env bash
# IL4N · lance tous les contrôles sur les maquettes de site données (ou modifiées).
# Usage : verifier_sites.sh [index.html ...]   (sans argument : maquettes indexées dans git)
cd "$(git rev-parse --show-toplevel)" || exit 2
if [ "$#" -gt 0 ]; then SITES=("$@"); else mapfile -t SITES < <(git diff --cached --name-only --diff-filter=ACM | grep -E '^studio/CLIENTS/[^/]+/SITE/.*index\.html$'); fi
[ ${#SITES[@]} -eq 0 ] && { echo "aucune maquette de site à contrôler"; exit 0; }
export NODE_PATH="$(npm root -g)"; rc=0
for s in "${SITES[@]}"; do
  echo "=== $s"
  python3 studio/OUTILS/verif_faits.py "$s" || rc=1
  out=$(node studio/OUTILS/verif_site.cjs "$s" 2>&1); code=$?
  echo "$out" | grep -E "ERREUR|Note|note" | head -12
  [ $code -ne 0 ] && { echo "verif_site : ERREUR(S)"; rc=1; }
done
exit $rc
