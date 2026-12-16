// Directed recording from a shot list: scroll to named sections, hold, one interaction.
// usage: node record-shots.js SHOTS.json desktop|mobile OUTDIR
// SHOTS.json: { url, length, desktop:{viewport, actions:[...]}, mobile:{viewport, actions:[...]} }
//   action {t, scroll:"Heading text", frame:"section"|"heading", offset:px, dur:s}   smooth scroll, then hold
//   action {t, hover:"Menu text", hold:s}                                           cursor glides in, hovers, leaves
// Video time 0 = page fully loaded and settled (images, fonts). Frames are written at 30 fps for `length` seconds.
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [shotsPath, dev, out] = process.argv.slice(2);
  const S = JSON.parse(fs.readFileSync(shotsPath, 'utf8')); const D = S[dev]; const MOBILE = dev === 'mobile';
  const [vw, vh] = (D.viewport || (MOBILE ? '390x844' : '1440x700')).split('x').map(Number);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext(MOBILE ? { viewport: { width: vw, height: vh }, deviceScaleFactor: 1, isMobile: true, hasTouch: true,
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1' }
    : { viewport: { width: vw, height: vh }, deviceScaleFactor: 1 });
  await ctx.addInitScript(() => { const fix = () => document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
    new MutationObserver(fix).observe(document, { childList: true, subtree: true }); });
  const p = await ctx.newPage();
  const settle = async () => {
    await p.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 5000); })));
    }).catch(() => {});
  };
  // warm-up: visit the page and every section so images/fonts are cached
  await p.goto(S.url, { waitUntil: 'load', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(2000);
  await p.evaluate(async () => { const H = document.documentElement.scrollHeight;
    for (let y = 0; y < H; y += innerHeight * 0.5) { scrollTo(0, y); await new Promise(r => setTimeout(r, 200)); } scrollTo(0, 0); });
  await settle();
  // the hover menu's images too
  for (const a of D.actions.filter(a => a.hover)) { await p.getByText(a.hover, { exact: false }).first().hover().catch(() => {}); await p.waitForTimeout(800); await settle(); }
  await p.mouse.move(vw / 2, vh - 5); await p.waitForTimeout(600);

  const cdp = await ctx.newCDPSession(p); const frames = [];
  cdp.on('Page.screencastFrame', f => { frames.push({ t: f.metadata.timestamp, d: f.data }); cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {}); });
  await p.goto(S.url, { waitUntil: 'load', timeout: 60000 }).catch(() => {});
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 94, maxWidth: vw, maxHeight: vh, everyNthFrame: 1 });
  await settle(); await p.waitForTimeout((S.settle || 2.0) * 1000);   // hero entrance finishes, everything loaded
  const T0 = Date.now() / 1000; const now = () => Date.now() / 1000 - T0;
  const cur = []; let mx = vw * 0.8, my = vh * 0.95; const win = [];
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  async function glide(x, y, ms) {
    // time-based, so it stays on the beat however slow each mouse event is
    const sx = mx, sy = my, bx = (sx + x) / 2 + (y - sy) * 0.1, by = (sy + y) / 2 - (x - sx) * 0.1, st = Date.now();
    for (;;) { const u = Math.min(1, (Date.now() - st) / ms), e = ease(u), a = 1 - e;
      mx = a * a * sx + 2 * a * e * bx + e * e * x; my = a * a * sy + 2 * a * e * by + e * e * y;
      await p.mouse.move(mx, my).catch(() => {}); cur.push([now(), mx, my]); if (u >= 1) break; await p.waitForTimeout(10); }
  }
  const log = [];
  for (const a of D.actions) {
    const wait = a.t - now(); if (wait > 0) await p.waitForTimeout(wait * 1000);
    if (a.flow) {
      // continuous showcase scroll: never stops; monotone-cubic speed curve through section anchors
      const r = await p.evaluate(({ flow, T0ms }) => new Promise(res => {
        const maxY = document.documentElement.scrollHeight - innerHeight;
        const yOf = (txt, off) => {
          if (txt === '@top') return off; if (txt === '@footer') return maxY + off;
          const low = txt.toLowerCase();
          let h = [...document.querySelectorAll('h1,h2,h3')].find(e => e.textContent.trim().toLowerCase().includes(low));
          if (!h) h = [...document.querySelectorAll('body *')].filter(e => e.children.length === 0 && e.textContent.trim().toLowerCase().includes(low)
                        && e.getBoundingClientRect().height > 0).sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top).pop();
          if (!h) return null; const el = h.closest('section') || h; return el.getBoundingClientRect().top + scrollY + off;
        };
        const T = [], Y = []; const miss = [];
        for (const [t, txt, off] of flow) { const y = yOf(txt, off || 0); if (y == null) { miss.push(txt); continue; } T.push(t); Y.push(Math.max(0, Math.min(maxY, y))); }
        for (let i = 1; i < Y.length; i++) if (Y[i] <= Y[i - 1]) Y[i] = Y[i - 1] + 1;   // strictly forward
        // monotone cubic (Fritsch-Butland slopes)
        const n = T.length, d = [], m = new Array(n).fill(0);
        for (let i = 0; i < n - 1; i++) d.push((Y[i + 1] - Y[i]) / (T[i + 1] - T[i]));
        m[0] = d[0]; m[n - 1] = d[n - 2];
        for (let i = 1; i < n - 1; i++) m[i] = (d[i - 1] * d[i] <= 0) ? 0 : 2 / (1 / d[i - 1] + 1 / d[i]);   // harmonic mean keeps it monotone
        const pos = t => {
          if (t <= T[0]) return Y[0]; if (t >= T[n - 1]) return Y[n - 1];
          let i = 0; while (t > T[i + 1]) i++; const h = T[i + 1] - T[i], u = (t - T[i]) / h;
          const h00 = 2 * u ** 3 - 3 * u ** 2 + 1, h10 = u ** 3 - 2 * u ** 2 + u, h01 = -2 * u ** 3 + 3 * u ** 2, h11 = u ** 3 - u ** 2;
          return h00 * Y[i] + h10 * h * m[i] + h01 * Y[i + 1] + h11 * h * m[i + 1];
        };
        const base = performance.now() - (Date.now() - T0ms);   // performance-clock time of video t=0
        (function tick(now) { const t = (now - base) / 1000; scrollTo(0, pos(t)); t < T[n - 1] ? requestAnimationFrame(tick) : res({ Y: Y.map(Math.round), miss }); })(performance.now());
      }), { flow: a.flow, T0ms: T0 * 1000 });
      log.push('flow ' + JSON.stringify(r));
    } else if (a.scroll) {
      const r = await p.evaluate(({ txt, frame, offset, ms }) => new Promise(res => {
        const maxY = document.documentElement.scrollHeight - innerHeight; let top;
        if (txt === '@footer') top = maxY + offset;                         // end of the landing page
        else {
          const low = txt.toLowerCase();
          let h = [...document.querySelectorAll('h1,h2,h3')].find(e => e.textContent.trim().toLowerCase().includes(low));
          if (!h) h = [...document.querySelectorAll('body *')].filter(e => e.children.length === 0 && e.textContent.trim().toLowerCase().includes(low)
                        && e.getBoundingClientRect().height > 0).sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top)[0];
          if (!h) return res('not found: ' + txt);
          const el = frame === 'section' ? (h.closest('section') || h) : h;
          top = el.getBoundingClientRect().top + scrollY - offset;
        }
        const y0 = scrollY, y1 = Math.max(0, Math.min(top, maxY));
        const st = performance.now(); const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
        (function tick(n) { const t = Math.min(1, (n - st) / ms); scrollTo(0, y0 + (y1 - y0) * ease(t)); t < 1 ? requestAnimationFrame(tick) : res(Math.round(y1)); })(st);
      }), { txt: a.scroll, frame: a.frame || 'section', offset: a.offset ?? 0, ms: (a.dur || 1.3) * 1000 });
      log.push(`${a.t}s scroll "${a.scroll}" -> ${r}`);
    } else if (a.hover) {
      const box = await p.getByText(a.hover, { exact: false }).first().boundingBox();
      if (!box) { log.push('hover target not found: ' + a.hover); continue; }
      const late = now() - a.t; if (late > 0.1) log.push(`(hover started ${late.toFixed(2)}s late)`);
      win.push(now());
      mx = box.x + box.width * 0.5 + 260; my = box.y + 230; cur.push([now(), mx, my]);
      await glide(box.x + box.width * 0.55, box.y + box.height * 0.6, 650);
      const hold = (a.hold || 1.8) * 1000; const t1 = Date.now();
      while (Date.now() - t1 < hold) { cur.push([now(), mx, my]); await p.waitForTimeout(40); }
      await glide(mx + 380, vh - 10, 700);                       // leave the menu, out of the content
      await p.mouse.move(vw - 2, vh - 2).catch(() => {}); cur.push([now(), mx, my]);
      win.push(now() + 0.15);
      log.push(`${a.t}s hover "${a.hover}" ${a.hold || 1.8}s`);
    }
  }
  const left = S.length - now(); if (left > 0) await p.waitForTimeout(left * 1000 + 300);
  await cdp.send('Page.stopScreencast'); await b.close();
  const fr = frames; let j = 0, n = 0;
  for (let t = T0; t <= T0 + S.length; t += 1 / 30) {
    while (j + 1 < fr.length && fr[j + 1].t <= t) j++;
    fs.writeFileSync(`${out}/s${String(n++).padStart(4, '0')}.jpg`, Buffer.from(fr[j].d, 'base64'));
  }
  const pairs = []; for (let i = 0; i + 1 < win.length; i += 2) pairs.push([win[i], win[i + 1]]);
  fs.writeFileSync(`${out}/cursor.json`, JSON.stringify({ path: cur, windows: pairs }));
  console.log(dev, n, 'frames;', log.join(' | '));
})();
