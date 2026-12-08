// Usage : node rendu.cjs <fichier.html> <largeur_mm> <hauteur_mm> <sortie_sans_ext> [pdf] [fond_perdu_mm=3]
// (largeur/hauteur = format AVEC fond perdu ; en mode pdf, la TrimBox est écrite automatiquement)
// ou      node rendu.cjs <fichier.html> post <sortie_sans_ext>   (1080×1350 px)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const a=process.argv.slice(2);const b=await chromium.launch();
const url='file://'+path.resolve(a[0]);
if(a[1]==='post'){const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});await p.goto(url);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:a[2]+'.png'});}
else{const w=+a[1],h=+a[2],px=mm=>Math.round(mm/25.4*96);
 const p=await b.newPage({viewport:{width:px(w),height:px(h)},deviceScaleFactor:300/96});await p.goto(url);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 await p.screenshot({path:a[3]+'.png'});
 if(a[4]==='pdf'){await p.pdf({path:a[3]+'.pdf',width:w+'mm',height:h+'mm',printBackground:true,pageRanges:'1'});
  // TrimBox/BleedBox (fond perdu, 3 mm par défaut) pour l'imprimeur
  try{require('child_process').execFileSync('python3',[path.join(__dirname,'verif_print.py'),a[3]+'.pdf','--fini',(w-2*(+a[5]||3))+'x'+(h-2*(+a[5]||3)),'--fond-perdu',String(+a[5]||3),'--fixer',a[3]+'.pdf'],{stdio:'ignore'})}catch(e){}}}
await b.close();})();
