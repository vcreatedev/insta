// usage: node render.js framesDir [duration=21] [fps=30] [workers=4]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const out=process.argv[2],dur=+(process.argv[3]||21),fps=+(process.argv[4]||30),WK=+(process.argv[5]||4);
fs.mkdirSync(out,{recursive:true});
const N=Math.round(dur*fps);
(async()=>{
  const b=await chromium.launch();
  await Promise.all([...Array(WK).keys()].map(async w=>{
    const p=await b.newPage({viewport:{width:1080,height:1920}});
    await p.goto('file://'+path.resolve('index.html'));await p.waitForFunction('window.__ready');
    for(let i=w;i<N;i+=WK){
      await p.evaluate(t=>seek(t),i/fps);
      await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95});
    }
  }));
  await b.close();console.log('done',N);
})();
