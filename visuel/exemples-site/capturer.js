// Capture chaque scène de exemples.html en PNG dans le dossier donné (défaut : ./sortie)
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const out=process.argv[2]||path.join(__dirname,'sortie');fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2000,height:1300}});await p.goto('file://'+path.join(__dirname,'exemples.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(const s of await p.$$('section'))await s.screenshot({path:path.join(out,await s.getAttribute('id')+'.png')});await b.close()})();
