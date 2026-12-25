#!/bin/bash
# bash faire.sh : génère les 10 images du carrousel + la story, et les contrôle
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g);O=../../../../../OUTILS; python3 gen.py; mkdir -p ../carrousel /tmp/promo
for f in 0*.html 10*.html; do n=${f%.html}; (node $O/rendu.cjs $f post ../carrousel/$n; node $O/verif_visuel.cjs $f post /tmp/promo/$n >/tmp/promo/$n.txt) & done
(node -e "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://$PWD/story.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:'../story_1080x1920.png'});await b.close()})()"; node $O/verif_visuel.cjs story.html post /tmp/promo/story --story >/tmp/promo/story.txt) & wait
for l in /tmp/promo/*.txt; do echo "$(basename $l .txt) $(grep -E 'Note|❌|⚠' $l)"; done
