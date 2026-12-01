const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.resolve('index.html'));await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>{}))]));
for(let i=1;i<=7;i++){await (await p.$('#s'+i)).screenshot({path:`slides/slide-${i}.png`});}
await b.close()})();
