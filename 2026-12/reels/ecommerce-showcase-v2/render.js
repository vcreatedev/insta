// usage: node render.js <recRoot> <framesDir> [duration=25.6] [workers=3] [snapT1,t2,...]   (snap mode when 5th arg given)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const [rec,out,dur='25.6',wk='3',snaps]=process.argv.slice(2);const FPS=30;fs.mkdirSync(out,{recursive:true});
const url='file://'+path.resolve(__dirname,'index.html')+'?rec='+encodeURIComponent('file://'+path.resolve(rec));
const timing=fs.existsSync(path.resolve(__dirname,'timing.json'))?fs.readFileSync(path.resolve(__dirname,'timing.json'),'utf8'):null;
async function page(b){const p=await b.newPage({viewport:{width:1080,height:1920}});
  p.on('pageerror',e=>console.log('PAGEERR',e.message));
  await p.goto(url);if(timing)await p.evaluate(t=>Object.assign(TL,JSON.parse(t)),timing);
  await p.waitForFunction('window.__ready');return p}
(async()=>{const b=await chromium.launch();
 if(snaps){const p=await page(b);for(const t of snaps.split(',')){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${out}/s_${t}.png`})}await b.close();return}
 const N=Math.round(+dur*FPS);
 await Promise.all([...Array(+wk).keys()].map(async w=>{const p=await page(b);
  for(let i=w;i<N;i+=+wk){await p.evaluate(t=>seek(t),i/FPS);await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95})}}));
 await b.close();console.log('done',N)})();
