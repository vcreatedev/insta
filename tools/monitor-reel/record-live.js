// Real-time recording (CDP screencast): captures the preloader and scroll animations.
// usage: VIEWPORT=1440x810 node record-live.js URL OUTDIR [scrollSeconds] [holdTopSeconds]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [url, out, secs = '16', holdTop = '2.5'] = process.argv.slice(2);
  const [vw, vh] = (process.env.VIEWPORT || '1440x810').split('x').map(Number);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const DPR = +(process.env.DPR || 1);
  const p = await b.newPage({ viewport: { width: vw, height: vh }, deviceScaleFactor: DPR });
  const cdp = await p.context().newCDPSession(p); const frames = [];
  cdp.on('Page.screencastFrame', f => { frames.push({ t: f.metadata.timestamp, d: f.data }); cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(()=>{}); });
  await p.goto('about:blank'); await p.evaluate(() => document.body.style.background = '#fff');
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: vw * DPR, maxHeight: vh * DPR, everyNthFrame: 1 });
  await p.waitForTimeout(300);
  const t0 = Date.now() / 1000;
  await p.goto(url, { waitUntil: 'load', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(+holdTop * 1000);          // preloader + hero intro animation
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  const maxY = Math.min(H - vh, 7000);
  const BAR = +(process.env.BAR || 0), SEGS = +(process.env.SEGS || 0);
  const tS = Date.now() / 1000;
  if (BAR && SEGS) {
    // beat-synced: each bar starts a punchy move (ease-out), then rests until the next bar
    await p.evaluate(({ maxY, bar, segs }) => new Promise(res => {
      const st = performance.now(); const eo = t => 1 - Math.pow(1 - t, 3);
      (function tick(now) {
        const e = (now - st) / 1000, i = Math.min(segs - 1, Math.floor(e / bar)), f = Math.min(1, (e - i * bar) / (bar * 0.55));
        window.scrollTo(0, ((i + eo(f)) / segs) * maxY);
        e < bar * segs ? requestAnimationFrame(tick) : res();
      })(st);
    }), { maxY, bar: BAR, segs: SEGS });
  } else
  // smooth scroll with gentle pauses (eased), runs in page at display rate
  await p.evaluate(({ maxY, ms }) => new Promise(res => {
    const st = performance.now(); const ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3)/2;
    // piecewise: 5 segments with short rests so section animations can play
    const segs = 5, rest = 0.35;
    (function tick(now) {
      const t = Math.min(1, (now - st) / ms), k = t * segs, i = Math.floor(Math.min(k, segs - 1e-6)), f = k - i;
      const local = f < rest ? 0 : ease((f - rest) / (1 - rest));
      window.scrollTo(0, ((i + local) / segs) * maxY);
      t < 1 ? requestAnimationFrame(tick) : res();
    })(st);
  }), { maxY, ms: +secs * 1000 });
  await p.waitForTimeout(1500);
  await cdp.send('Page.stopScreencast'); await b.close();
  // resample to constant 30 fps from the moment navigation started
  const fr = frames.filter(f => f.t >= t0 - 0.2); const end = fr[fr.length - 1].t; let j = 0, n = 0;
  for (let t = t0; t <= end; t += 1 / 30) {
    while (j + 1 < fr.length && fr[j + 1].t <= t) j++;
    fs.writeFileSync(`${out}/s${String(n++).padStart(4, '0')}.jpg`, Buffer.from(fr[j].d, 'base64'));
  }
  fs.writeFileSync(out + '/../meta.json', JSON.stringify({ scrollStart: tS - t0, bar: BAR, segs: SEGS, duration: end - t0 }));
  console.log('scrollStart', (tS - t0).toFixed(2), 'captured', fr.length, 'frames ->', n, 'at 30fps,', (end - t0).toFixed(1), 's; page height', H);
})();
