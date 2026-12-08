// node scenes.cjs [filtre] → rend chaque scène : complet (avec titre), sans-titre, fond, objets (transparent)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const dir=path.resolve(__dirname,'../scenes'),out=path.resolve(__dirname,process.env.SORTIE||'../rendus');fs.mkdirSync(out,{recursive:true});
const filtre=process.argv[2]||'';const modes=(process.argv[3]||'complet,sans-titre,fond,objets-seuls').split(',');const scale=+(process.argv[4]||1);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:scale});
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.html')&&f.includes(filtre)).sort()){
 for(const m of modes){await p.goto('file://'+dir+'/'+f+'#'+(m==='complet'?'':m));await p.evaluate(m=>{document.body.className=(m==='complet'?'':m)},m);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth-1080);if(ov>0)console.log('DÉBORDEMENT',f,ov);
  await p.screenshot({path:`${out}/${f.replace('.html','')}__${m}.png`,omitBackground:m==='objets-seuls'||m==='titre-seul'});}
 console.log('ok',f);}
await b.close();})();
