// Usage: node render.js <post.html> <out.png> <preset>      (or: <bg> <card> <line> <accent> [text muted dim light])
// Presets are curated, premium palettes inspired by how Apple, Netflix and Google market. The logo stays the proper file
// (white on dark, black on light). No third-party logos or brand marks are used.
const { chromium } = require('playwright'); const path=require('path');
const PRESETS = {
  'apple-dark':  {bg:'#000000',card:'#1D1D1F',line:'#2C2C2E',accent:'#2997FF',text:'#F5F5F7',muted:'#86868B',dim:'#6E6E73',light:false},
  'apple-light': {bg:'#F5F5F7',card:'#FFFFFF',line:'#D2D2D7',accent:'#0071E3',text:'#1D1D1F',muted:'#6E6E73',dim:'#86868B',light:true},
  'netflix':     {bg:'#141414',card:'#1F1F1F',line:'#2F2F2F',accent:'#E50914',text:'#FFFFFF',muted:'#B3B3B3',dim:'#808080',light:false},
  'google-light':{bg:'#FFFFFF',card:'#F8F9FA',line:'#DADCE0',accent:'#1A73E8',text:'#202124',muted:'#5F6368',dim:'#80868B',light:true},
};
const [,, file, out, a3, ...rest] = process.argv;
const P = PRESETS[a3] || {bg:a3,card:rest[0],line:rest[1],accent:rest[2],text:rest[3]||'#F3F1EB',muted:rest[4]||'#9A9A95',dim:rest[5]||'#61615F',light:rest[6]==='light'};
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
  await p.goto('file://'+path.resolve(file),{waitUntil:'networkidle'});
  let css=`:root{--ink:${P.bg};--card:${P.card};--line:${P.line};--orange:${P.accent};--cream:${P.text};--muted:${P.muted};--dim:${P.dim}} html,body{background:${P.bg}}`;
  if(P.light) css+=`.glow{opacity:.12!important}.g p{color:${P.muted}!important}.g b{color:${P.accent}!important}.f,.av{background:${P.bg}!important}.card{box-shadow:0 1px 2px rgba(0,0,0,.06)}`;
  await p.addStyleTag({content:css});
  const preset=a3; await p.evaluate((n)=>document.querySelectorAll('img').forEach(i=>{ if(i.src.includes('icons-orange')) i.src=i.src.replace('icons-orange','icons-'+n); }),preset);
  if(P.light) await p.evaluate(()=>document.querySelectorAll('img.logo').forEach(i=>i.src=i.src.replace('logo-white','logo-black')));
  await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({path:out}); await b.close();
})();
