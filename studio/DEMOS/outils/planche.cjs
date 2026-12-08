// planche contact du film à des instants donnés
const {chromium}=require('playwright');const path=require('path');
const ts=process.argv[2].split(',').map(Number),out=process.argv[3];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'../film/index.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(let i=0;i<ts.length;i++){await p.evaluate(t=>setTime(t),ts[i]);await p.screenshot({path:`${out}_${i}.png`,type:'jpeg',quality:80});}
await b.close()})();
