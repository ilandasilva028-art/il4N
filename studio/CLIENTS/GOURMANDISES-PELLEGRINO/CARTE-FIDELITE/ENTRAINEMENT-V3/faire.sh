#!/bin/bash
# images (sauf "texte") -> pages -> rendus + PDF + contrôles
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); O=../../../../OUTILS
if [ "$1" != texte ]; then python3 creme.py & python3 tablette.py & wait; fi
python3 pages.py
for p in creme-recto creme-verso tablette-recto tablette-verso; do
 (node $O/rendu.cjs $p.html 91 61 rendus/$p pdf >/dev/null; node $O/verif_visuel.cjs $p.html print 91 61 /tmp/v-$p > /tmp/v-$p.txt 2>&1; echo "== $p"; grep -E "Note|❌|⚠|erreur" /tmp/v-$p.txt) &
done; wait
node pres.cjs
for p in creme tablette; do (python3 $O/assembler.py rendus/$p.pdf rendus/$p-recto.pdf rendus/$p-verso.pdf >/dev/null; python3 $O/verif_print.py rendus/$p.pdf --fini 85x55 --fond-perdu 3 | grep RÉSULTAT) & done; wait
