#!/bin/sh
# Reconstruit et contrôle tous les visuels : sh controle.sh
cd "$(dirname "$0")" || exit 1
export NODE_PATH="$(npm root -g)"
rm -rf pages ../../LIVRAISON/FINAL-PROMO-KITS/2-RESEAUX/*.jpg
python3 objets.py && python3 composer.py && node rendre.cjs || exit 1
for f in pages/*.html; do n=$(basename "$f" .html); case $n in story*) s=--story;; *) s=;; esac
  echo "$n $(node ../../../../OUTILS/verif_visuel.cjs "$f" post "${TMPDIR:-/tmp}/verif-kits/$n" $s | grep Note)"; done
