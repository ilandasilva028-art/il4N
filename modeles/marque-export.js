// Export de l'identité de marque : PNG des logos (fond transparent) + charte.pdf (A4).
// Usage : node modeles/marque-export.js dossier-marque   (appelé automatiquement par generer.py)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const dir=process.argv[2];const b=await chromium.launch();const p=await b.newPage();const faits=[];
 for(const f of fs.readdirSync(dir).filter(x=>x.endsWith('.svg'))){
  const svg=fs.readFileSync(path.join(dir,f),'utf8');const m=svg.match(/viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"/);const w=m?+m[1]:1000,h=m?+m[2]:1000;
  const W=f.startsWith('monogramme')?1024:1600;const H=Math.round(W*h/w);
  await p.setViewportSize({width:W,height:H});
  await p.setContent(`<html><body style="margin:0;background:transparent">${svg.replace(/<svg /,`<svg width="${W}" height="${H}" `)}</body></html>`);
  await p.locator('svg').screenshot({path:path.join(dir,f.replace('.svg','.png')),omitBackground:true});faits.push(f.replace('.svg','.png'));}
 await p.goto('file://'+path.join(dir,'charte.html'));await p.waitForTimeout(400);
 await p.pdf({path:path.join(dir,'charte.pdf'),format:'A4',printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
 await b.close();console.log('Export marque : '+faits.length+' PNG + charte.pdf');})().catch(e=>{console.error(e.message);process.exit(1)});
