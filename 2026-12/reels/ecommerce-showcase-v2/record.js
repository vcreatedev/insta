// Records a smooth scroll-through of a website as a numbered JPEG frame sequence (30 fps).
// usage: node record.js <url> <outDir> <desktop|mobile> [seconds=4.4] [maxScreens=4.5]
const {chromium}=require('playwright');const fs=require('fs');
const [url,out,mode,secs='4.4',maxScreens='4.5']=process.argv.slice(2);
const FPS=30,N=Math.round(+secs*FPS),HOLD=Math.round(0.5*FPS);
const cfg=mode==='mobile'
 ?{viewport:{width:390,height:844},deviceScaleFactor:1.5,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'}
 :{viewport:{width:1440,height:900},deviceScaleFactor:1};
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
(async()=>{
  fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch();const c=await b.newContext(cfg);const p=await c.newPage();
  await p.goto(url,{waitUntil:'networkidle',timeout:45000}).catch(()=>{});
  await p.waitForTimeout(5500);                                   // let intro / preloader finish
  // best-effort: close cookie / popup / modal overlays
  await p.evaluate(()=>{for(const el of document.querySelectorAll('[class*=cookie i] button,[id*=cookie i] button,[class*=popup i] [class*=close i],[class*=modal i] [class*=close i],button[aria-label*=close i]')){try{el.click()}catch{}}});
  // pre-pass: scroll through once so lazy images and reveal animations load, then return to top
  const H=await p.evaluate(()=>document.documentElement.scrollHeight),vh=cfg.viewport.height;
  for(let y=0;y<H;y+=vh*0.7){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(250)}
  await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(1500);
  const end=Math.max(0,Math.min(H-vh,vh*(+maxScreens)));
  for(let i=0;i<N;i++){
    const t=Math.max(0,(i-HOLD)/(N-1-HOLD));
    await p.evaluate(y=>window.scrollTo(0,y),end*ease(t));
    await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});
  }
  console.log('done',url,mode,N,'frames, scrollH',H,'end',Math.round(end));
  await b.close();
})();
