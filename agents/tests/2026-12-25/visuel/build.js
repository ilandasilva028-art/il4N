const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage();await p.goto('file://'+__dirname+'/flyer.html');await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:__dirname+'/flyer-chez-coco.pdf',width:'154mm',height:'216mm',printBackground:true,preferCSSPageSize:true});await b.close()})();
