// Usage: node render.js <post.html> <out.png> [bg] [card] [line] [accent]
// Re-renders any post in posts/ with custom colours (CSS variables in posts/base.css). Logo stays the proper white file.
const { chromium } = require('playwright');
const [,, file, out, bg='#0A0A0A', card='#0F0F0F', line='#26262A', accent='#FF6A3D'] = process.argv;
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
  await p.goto('file://'+require('path').resolve(file),{waitUntil:'networkidle'});
  await p.addStyleTag({content:`:root{--ink:${bg};--card:${card};--line:${line};--orange:${accent}} html,body{background:${bg}}`});
  await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({path:out}); await b.close();
})();
