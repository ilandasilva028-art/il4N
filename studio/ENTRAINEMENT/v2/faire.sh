#!/bin/bash
# bash faire.sh [NN] : rend et contrôle les pages v2 (les fonds se régénèrent avec python3 <metier>.py)
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); O=../../OUTILS; mkdir -p rendus /tmp/v2
un(){ f=$1;d=/tmp/v2/$f; if [ "$2" = post ]; then node $O/rendu.cjs $f.html post rendus/$f; node $O/verif_visuel.cjs $f.html post $d
 else node $O/rendu.cjs $f.html $2 $3 rendus/$f pdf; node $O/verif_visuel.cjs $f.html print $2 $3 $d; python3 $O/verif_print.py rendus/$f.pdf --fini $(($2-6))x$(($3-6)); fi; }
L="03-menuisier-recto-v2 91 61|03-menuisier-verso-v2 91 61|04-toilettage-v2 post|05-piscine-recto-v2 105 216|05-piscine-verso-v2 105 216|06-ongles-recto-v2 91 61|06-ongles-verso-v2 91 61|07-garage-v2 post|08-bistrot-v2 216 303|09-snack-v2 216 303|09-snack-v3 216 303|09-snack-feu 216 303|09-snack-envol 216 303|09-snack-cheddar 216 303|09-snack-vichy 216 303"
IFS='|'; for l in $L; do IFS=' ' read -r a b c <<<"$l"; [ -z "$1" ] || [[ $a == $1* ]] && un $a $b $c > /tmp/v2/$a.txt 2>&1 & done; wait
for l in /tmp/v2/*$1*.txt; do echo "== $(basename $l .txt)"; grep -E "Note|❌|⚠|CONFORME|rror" $l; done
