#!/bin/bash
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g)
[ "$1" = texte ] || python3 prana.py; python3 gen.py
node -e "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const[n,h]of[['post',1350],['story',1920]]){const p=await b.newPage({viewport:{width:1080,height:h}});await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'../EXPORTS/PRANA_st-valentin_'+n+'_1080x'+h+'.png'})}await b.close()})()"
