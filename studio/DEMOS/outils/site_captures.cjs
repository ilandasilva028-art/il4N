// captures du site fictif : ordi 1440×900 (écran + page), mobile 390 (écran + page) à 2x
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const url='file://'+path.resolve(__dirname,'../scenes/site/index.html');const o=path.resolve(__dirname,'../rendus');
for(const [n,w,h] of [['ordi',1440,900],['mobile',390,844]]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});await p.goto(url);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 console.log(n,'débordement',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
 await p.screenshot({path:`${o}/site_${n}_ecran.png`});await p.screenshot({path:`${o}/site_${n}_page.png`,fullPage:true});await p.close();}
await b.close()})();
