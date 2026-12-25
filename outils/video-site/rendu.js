const {chromium}=require('playwright'),fs=require('fs');const a=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const pg=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));if(fs.existsSync('tps.json'))await p.addInitScript('window.TPS='+fs.readFileSync('tps.json','utf8'));await p.goto('file://'+process.cwd()+'/film.html');await p.evaluate(()=>document.fonts.load('800 50px Archivo'));return p};
if(a[0]=='at'){const p=await pg();for(const t of a.slice(1)){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`s/${t}.jpg`,type:'jpeg',quality:85})}}
else{const N=+a[0],[i0,i1]=[+(a[1]||0),+(a[2]||N)];fs.mkdirSync('v',{recursive:true});let n=i0;await Promise.all([0,1,2,3].map(async()=>{const p=await pg();while(n<i1){const i=n++;await p.evaluate(t=>seek(t),i/60);await p.screenshot({path:`v/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95})}}))}
await b.close()})()
