const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const src=path.join(__dirname,'pages'),out=path.join(__dirname,'../../LIVRAISON/FINAL-PROMO-KITS/2-RESEAUX');fs.mkdirSync(out,{recursive:true});
for(const f of fs.readdirSync(src).filter(f=>f.endsWith('.html')).sort()){const H=f.startsWith('story')?1920:1350;const p=await b.newPage({viewport:{width:1080,height:H}});
await p.goto('file://'+path.join(src,f));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
const bad=await p.evaluate(()=>[...document.querySelectorAll('.a,.cta,.ex')].filter(e=>{const r=e.getBoundingClientRect();return r.right>1052||r.left<28||e.scrollWidth>e.clientWidth+2}).map(e=>e.textContent.slice(0,30)));
if(bad.length)console.log('DÉBORDE',f,bad);
await p.screenshot({path:path.join(out,'il4n_kits_'+f.replace('.html','.jpg')),type:'jpeg',quality:93});await p.close()}
await b.close()})();
