#!/usr/bin/env bash
# IL4N · refuse un commit qui contient un token ou un mot de passe.
# Usage : scan_secrets.sh [fichier...]   (sans argument : fichiers indexés par git)
if [ "$#" -gt 0 ]; then FILES=("$@"); else mapfile -t FILES < <(git diff --cached --name-only --diff-filter=ACM); fi
PAT='(nfp_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|gho_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{30,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY-----|[Pp]assword *[:=] *["'"'"'][^"'"'"' ]{6,})'
bad=0
for f in "${FILES[@]}"; do
  [ -f "$f" ] || continue
  case "$f" in *.png|*.jpg|*.jpeg|*.webp|*.mp4|*.wav|*.mp3|*.woff2|*.pdf|*.zip) continue;; esac
  if grep -InE "$PAT" "$f" >/dev/null 2>&1; then echo "SECRET possible dans $f :"; grep -InE "$PAT" "$f" | cut -c1-120 | sed 's/^/   /'; bad=1; fi
done
[ $bad -eq 1 ] && { echo "→ Retire le secret (ou utilise le formulaire sécurisé) avant de commiter."; exit 1; }
echo "scan secrets : OK"
