// usage: node snap.js outdir t1 t2 t3 ...
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{
  const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
  p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
  await p.goto('file://'+path.resolve('index.html'));await p.waitForFunction('window.__ready');
  for(const t of process.argv.slice(3)){await p.evaluate(t=>seek(t),parseFloat(t));await p.screenshot({path:`${out}/f_${t}.png`});}
  await b.close();
})();
