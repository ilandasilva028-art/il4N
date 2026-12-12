const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const d=process.cwd();
for(const [n,w,h] of [['flyer-a5','154mm','216mm'],['carte-85x55','91mm','61mm']]){
 const p=await b.newPage();await p.goto('file://'+d+'/'+n+'.html');
 await p.pdf({path:n+'-print.pdf',width:w,height:h,printBackground:true,pageRanges:'1'});}
const p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+d+'/reseaux-1080x1350.html');
await p.screenshot({path:'reseaux-1080x1350.png'});await b.close();})();
