#!/bin/bash
# bash faire.sh : génère, rend et contrôle tout l'entraînement
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); O=../OUTILS; mkdir -p rendus; python3 gen.py
un(){ f=$1; if [ "$2" = post ]; then node $O/rendu.cjs $f.html post rendus/$f; node $O/verif_visuel.cjs $f.html post /tmp/v/$f >/tmp/v/$f.txt
 else node $O/rendu.cjs $f.html $2 $3 rendus/$f pdf; node $O/verif_visuel.cjs $f.html print $2 $3 /tmp/v/$f >/tmp/v/$f.txt; fi; echo "== $f"; grep -E "Note|❌|⚠" /tmp/v/$f.txt; }
mkdir -p /tmp/v
L="01-pizzeria-flyer 154 216|02-boxe-affiche 303 426|03-menuisier-carte-recto 91 61|03-menuisier-carte-verso 91 61|04-toilettage-post post|05-piscine-dl-recto 105 216|05-piscine-dl-verso 105 216|06-ongles-fidelite-recto 91 61|06-ongles-fidelite-verso 91 61|07-garage-post post|08-bistrot-menu 216 303"
IFS='|'; for l in $L; do IFS=' ' read -r a b c <<<"$l"; [ -z "$1" ] || [[ $a == $1* ]] && un $a $b $c > /tmp/v/$a.log 2>&1 & done; wait; cat /tmp/v/*.log
