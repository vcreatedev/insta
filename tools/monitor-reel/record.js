// usage: node record.js URL OUTDIR SECONDS
const { chromium } = require('playwright');
(async () => {
  const [url, out, secs='18'] = process.argv.slice(2);
  const fs = require('fs'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const [vw,vh]=(process.env.VIEWPORT||'1440x810').split('x').map(Number);
  const p = await b.newPage({ viewport: { width: vw, height: vh } });
  await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(()=>{});
  await p.waitForTimeout(3000);
  // pre-scroll to trigger lazy images, then back to top
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < H; y += 400) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(120); }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(1500);
  const maxY = Math.min(H - vh, 6000);
  const N = Math.round(+secs * 30), hold = 45;
  const ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3)/2;
  for (let i = 0; i < N; i++) {
    const t = Math.max(0, Math.min(1, (i - hold) / (N - 2*hold)));
    await p.evaluate(v => window.scrollTo(0, v), Math.round(ease(t) * maxY));
    await p.screenshot({ path: `${out}/s${String(i).padStart(4,'0')}.jpg`, type: 'jpeg', quality: 90 });
  }
  console.log('H', H, 'frames', N); await b.close();
})();
