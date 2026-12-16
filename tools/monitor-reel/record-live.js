// Real-time recording (CDP screencast): captures the preloader and scroll animations.
// usage: VIEWPORT=1440x810 node record-live.js URL OUTDIR [scrollSeconds] [holdTopSeconds]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [url, out, secs = '16', holdTop = '2.5'] = process.argv.slice(2);
  const [vw, vh] = (process.env.VIEWPORT || '1440x810').split('x').map(Number);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const DPR = +(process.env.DPR || 1);
  const MOBILE = process.env.MOBILE === '1';
  const ctx = await b.newContext(MOBILE ? { viewport: { width: vw, height: vh }, deviceScaleFactor: DPR, isMobile: true, hasTouch: true,
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1' }
    : { viewport: { width: vw, height: vh }, deviceScaleFactor: DPR });
  // every image loads eagerly, so nothing is blank when the camera arrives
  await ctx.addInitScript(() => { const fix = () => document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
    new MutationObserver(fix).observe(document, { childList: true, subtree: true }); });
  const p = await ctx.newPage();
  // warm-up pass: load the page and scroll through it once so every lazy image / font is cached before filming
  await p.goto(url, { waitUntil: 'load', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(2500);
  await p.evaluate(async () => { const H = document.documentElement.scrollHeight;
    for (let y = 0; y < H; y += innerHeight * 0.6) { scrollTo(0, y); await new Promise(r => setTimeout(r, 250)); }
    await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 4000); })));
    scrollTo(0, 0); });
  await p.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});
  const cdp = await p.context().newCDPSession(p); const frames = [];
  cdp.on('Page.screencastFrame', f => { frames.push({ t: f.metadata.timestamp, d: f.data }); cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(()=>{}); });
  await p.goto('about:blank'); await p.evaluate(() => document.body.style.background = '#fff');
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: vw * DPR, maxHeight: vh * DPR, everyNthFrame: 1 });
  await p.waitForTimeout(300);
  const t0 = Date.now() / 1000;
  await p.goto(url, { waitUntil: 'load', timeout: 60000 }).catch(() => {});
  const cur = []; let mx = vw * 0.62, my = vh * 0.62;
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  async function moveTo(x, y, ms) {
    const n = Math.max(6, Math.round(ms / 16)), sx = mx, sy = my;
    const bx = (sx + x) / 2 + (y - sy) * 0.12, by = (sy + y) / 2 - (x - sx) * 0.12;   // slight arc, like a hand
    for (let i = 1; i <= n; i++) {
      const e = ease(i / n), a = 1 - e;
      mx = a * a * sx + 2 * a * e * bx + e * e * x; my = a * a * sy + 2 * a * e * by + e * e * y;
      await p.mouse.move(mx, my).catch(() => {}); cur.push([Date.now() / 1000 - t0, mx, my]);
      await p.waitForTimeout(14);
    }
  }
  async function pick(rnd) {
    const c = await p.evaluate(() => {
      const W = innerWidth, H = innerHeight, out = [];
      for (const el of document.querySelectorAll('a,button,[role=button],img,video,[class*=card],[class*=product],[class*=btn]')) {
        const r = el.getBoundingClientRect(); const st = getComputedStyle(el);
        if (r.width < 50 || r.height < 26 || r.width > W * 0.7 || st.visibility === 'hidden' || +st.opacity < 0.2) continue;
        const x = r.left + r.width / 2, y = r.top + r.height / 2;
        if (x < W * 0.12 || x > W * 0.88 || y < H * 0.2 || y > H * 0.85) continue;
        out.push({ x, y, s: Math.min(r.width * r.height, W * H * 0.08) * (el.matches('button,[class*=btn],[class*=card],[class*=product]') ? 1.6 : 1) });
      }
      return out;
    });
    if (!c.length) return null;
    c.sort((a, b) => b.s - a.s); const top = c.slice(0, 5);
    const far = top.filter(o => Math.hypot(o.x - mx, o.y - my) > 140); const L = far.length ? far : top;
    return L[Math.floor(rnd() * L.length)];
  }
  await p.waitForTimeout(+holdTop * 600);
  if (process.env.CURSOR !== '0' && !MOBILE) { const c = await pick(() => 0).catch(() => null); if (c) await moveTo(c.x, c.y, 700); }
  await p.waitForTimeout(Math.max(0, +holdTop * 400 - 700)); // preloader + hero intro animation
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  // stop before sections that can't render in a recording (Instagram feed embeds) or STOP_BEFORE="text"
  const cut = await p.evaluate((stopTxt) => {
    let best = Infinity; const re = stopTxt ? new RegExp(stopTxt, 'i') : /instagram/i;
    for (const el of document.querySelectorAll('h1,h2,h3,h4,section,[class*=insta],[id*=insta],iframe[src*=instagram]')) {
      const hit = el.tagName === 'IFRAME' || (/^H/.test(el.tagName) ? re.test(el.textContent) : (!stopTxt && /insta/i.test(el.className + ' ' + el.id)));
      if (hit) { const y = el.getBoundingClientRect().top + scrollY; if (y > innerHeight) best = Math.min(best, y); }
    }
    return best;
  }, process.env.STOP_BEFORE || '');
  const maxY = Math.min(H - vh, 7000, isFinite(cut) ? Math.max(vh, cut - vh * 0.92) : Infinity);
  if (isFinite(cut)) console.log('stopping before y', Math.round(cut));
  const BAR = +(process.env.BAR || 0), SEGS = +(process.env.SEGS || 0);
  const tS = Date.now() / 1000;
  let hover = Promise.resolve();
  if (BAR && SEGS && process.env.CURSOR !== '0' && !MOBILE) hover = (async () => {
    // a real cursor: during each rest between scroll moves, glide onto a button / card / image so hover animations play
    let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let k = 0; k < SEGS; k++) {
      const due = tS + k * BAR + BAR * 0.5 - Date.now() / 1000; if (due > 0) await p.waitForTimeout(due * 1000);
      const c = await pick(rnd).catch(() => null); if (c) await moveTo(c.x, c.y, BAR * 0.32 * 1000);
    }
  })();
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
  await hover;
  await p.waitForTimeout(1500);
  await cdp.send('Page.stopScreencast'); await b.close();
  // resample to constant 30 fps from the moment navigation started
  const fr = frames.filter(f => f.t >= t0 - 0.2); const end = fr[fr.length - 1].t; let j = 0, n = 0;
  for (let t = t0; t <= end; t += 1 / 30) {
    while (j + 1 < fr.length && fr[j + 1].t <= t) j++;
    fs.writeFileSync(`${out}/s${String(n++).padStart(4, '0')}.jpg`, Buffer.from(fr[j].d, 'base64'));
  }
  const MT = process.env.META || 'meta';
  if (!MOBILE) fs.writeFileSync(out + '/../cursor.json', JSON.stringify(cur));
  fs.writeFileSync(out + `/../${MT}.json`, JSON.stringify({ scrollStart: tS - t0, bar: BAR, segs: SEGS, duration: end - t0 }));
  console.log('scrollStart', (tS - t0).toFixed(2), 'captured', fr.length, 'frames ->', n, 'at 30fps,', (end - t0).toFixed(1), 's; page height', H);
})();
