// Vee Create working model reel: scene layout + time-driven render.
import * as THREE from 'three';
import { COL, mats, tile, card, stand, laptop, desk, cable, hub, badge, label3d, pool, halo, vcut, rr, txt, icon } from './kit.js';

const END = window.REEL_END;
const cl = (x) => Math.min(1, Math.max(0, x));
const eo = (x) => 1 - Math.pow(1 - x, 3);
const eio = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const bo = (x) => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const k = (t, a, d) => cl((t - a) / d);
const ZX = { A: 0, B: 50, C: 100, D: 150, E: 200, F: 250, G: 300, H: 350 };

export async function build(canvas) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  r.setSize(1080, 1920, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = THREE.SRGBColorSpace;
  const S = new THREE.Scene(); S.background = new THREE.Color(0x15161a); S.fog = new THREE.Fog(0x15161a, 17, 36);
  const cam = new THREE.PerspectiveCamera(50, 1080 / 1920, .1, 80);
  mats();

  // ---------------- light
  const hemi = new THREE.HemisphereLight(0x9aa6c0, 0x101012, .55); S.add(hemi);
  const key = new THREE.DirectionalLight(0xfff0dc, 2.3); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 30 }); key.shadow.radius = 5; key.shadow.bias = -.0004;
  S.add(key); S.add(key.target);
  const rim = new THREE.DirectionalLight(0x5b7cff, .9); S.add(rim); S.add(rim.target);
  const lamps = [0, 1, 2].map(() => { const p = new THREE.PointLight(0xffc88a, 0, 5, 1.6); S.add(p); return p; });

  // ---------------- floor
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(800, 80), new THREE.MeshStandardMaterial({ color: 0x1c1d21, roughness: .92 }));
  floor.rotation.x = -Math.PI / 2; floor.position.x = 175; floor.receiveShadow = true; S.add(floor);
  const grid = new THREE.GridHelper(800, 800, 0x2b2d33, 0x24262b); grid.position.set(175, .002, 0); grid.scale.z = 80 / 800; S.add(grid);
  for (const x of Object.values(ZX)) { const p = pool(6.5); p.position.x = x; S.add(p); }

  // ---------------- helpers
  const all = [];
  const put = (o, x, y, z, ry = 0) => { o.position.set(x, y, z); o.rotation.y = ry; o.userData.home = o.position.clone(); o.userData.hs = o.scale.clone(); o.visible = false; S.add(o); all.push(o); return o; };
  // show obj between a and b with a reveal style
  function show(o, t, a, b = 1e9, st = 'pop', dur = .22) {
    const on = t >= a && t < b + .18; o.visible = on; if (!on) return 0;
    const i = k(t, a, dur), x = 1 - eio(k(t, b, .18)); const h = o.userData.home, hs = o.userData.hs;
    let s = 1, dy = 0, dx = 0;
    if (st === 'pop') s = Math.max(.001, bo(i));
    else if (st === 'drop') { dy = (1 - eo(i)) * 1.6; s = .7 + .3 * eo(i); }
    else if (st === 'rise') { dy = -(1 - eo(i)) * .8; s = .85 + .15 * eo(i); }
    else if (st === 'slideL') { dx = -(1 - eo(i)) * 1.5; }
    else if (st === 'flip') { s = 1; o.rotation.x = (1 - eo(i)) * -Math.PI / 2; }
    o.position.set(h.x + dx, h.y + dy, h.z); o.scale.copy(hs).multiplyScalar(Math.max(.001, s * x)); return i;
  }
  const loader = new THREE.TextureLoader();
  const vt = {}; for (const n of ['v-pose-waving', 'v-pose-presenting', 'v-pose-arms-crossed', 'v-pose-laptop', 'v-pose-shrug', 'v-pose-thumbs-up', 'v-pose-welcome']) { vt[n] = await loader.loadAsync(`assets/${n}.png`); vt[n].colorSpace = THREE.SRGBColorSpace; }
  const V = (n, h = 3) => vcut(vt[n], h);

  // drawing helpers for cards
  const quote = (amount, red, tag) => (c, w, h) => {
    c.fillStyle = '#f6f6f3'; c.fillRect(0, 0, w, h);
    txt(c, 'QUOTATION', 40, 58, 30, COL.mute, 700, 'left', 'ISemi'); txt(c, tag, w - 40, 58, 28, COL.mute, 600, 'right', 'ISemi');
    txt(c, 'Website project', 40, 116, 40, COL.ink, 900, 'left');
    for (let i = 0; i < 4; i++) { rr(c, 40, 170 + i * 50, 250 - i * 30, 18, 9, '#dcdcd6'); rr(c, w - 130, 170 + i * 50, 90, 18, 9, '#dcdcd6'); }
    c.fillStyle = '#e4e4de'; c.fillRect(40, 392, w - 80, 3);
    txt(c, 'Total', 40, 450, 34, COL.mute, 700, 'left', 'ISemi');
    txt(c, amount, w / 2, 540, amount.length > 9 ? 84 : 96, red ? COL.red : COL.ink, 900);
  };
  const site = (c, w, h, done) => {
    c.fillStyle = '#101114'; c.fillRect(0, 0, w, h); rr(c, 0, 0, w, 46, 0, '#24262c');
    for (const [i, cc] of [['#ff5f57'], ['#febc2e'], ['#28c840']].entries()) { c.beginPath(); c.arc(26 + i * 24, 23, 8, 0, 7); c.fillStyle = cc[0]; c.fill(); }
    rr(c, 110, 11, w - 160, 24, 12, '#34363d');
    rr(c, 24, 70, w - 48, h * .36, 14, '#1d2a52'); txt(c, 'Your Business', 52, 70 + h * .12, 44, '#fff', 900, 'left'); txt(c, 'Premium website', 52, 70 + h * .21, 26, '#aab4d6', 600, 'left', 'ISemi');
    rr(c, 52, 70 + h * .27, 150, 34, 17, COL.blue);
    for (let i = 0; i < 3; i++) rr(c, 24 + i * ((w - 48) / 3), 90 + h * .38, (w - 48) / 3 - 12, h * .22, 10, '#22242a');
    for (let i = 0; i < 3; i++) rr(c, 24, h * .78 + i * 22, (w - 48) * (.9 - i * .2), 10, 5, '#2c2e35');
    if (done) { c.beginPath(); c.arc(w - 60, h - 60, 40, 0, 7); c.fillStyle = COL.green; c.fill(); icon(c, 'check', w - 92, h - 92, 64, '#fff'); }
  };
  const codeScreen = (c, w, h) => { c.fillStyle = '#0f1115'; c.fillRect(0, 0, w, h); const cols = ['#5b8cff', '#ff8a3d', '#22b573', '#c7cbd4', '#9a7bff'];
    for (let i = 0; i < 14; i++) { const x = 30 + (i % 3) * 30; rr(c, x, 26 + i * 26, 60 + ((i * 53) % 220), 12, 6, cols[i % 5]); rr(c, x + 80 + ((i * 53) % 220), 26 + i * 26, 40 + ((i * 31) % 90), 12, 6, '#3a3d46'); } };
  const pill = (s, color, w = 2.2) => label3d(s, w, .42, { size: 66, color: '#fff', bg: color });

  // ================= ZONE A: greeting + question
  const A = ZX.A;
  const vWave = put(V('v-pose-waving'), A - .95, 0, 0);
  const brA = put(card(2.3, 1.6, (c, w, h) => site(c, w, h, false), { depth: .05 }), A + 1.25, 1.75, .2, -.28);
  const qA = put(card(1.25, 1.65, quote('₹ ? ? ?', true, 'Company'), { depth: .04 }), A + 1.65, .95, 1.2, -.38);

  // ================= ZONE B: approach + example quotes
  const B = ZX.B;
  const compB = put(tile('Company', 'office', COL.mute), B + 1.05, .27, .4);
  const lapB = put(laptop(codeScreen, 1.2), B - 1.15, 0, .9, .35);
  const cabB = put(cable([[B - 1.0, .06, .6], [B - .2, .05, 1.3], [B + .4, .06, .9], [B + .7, .1, .4]], COL.orange, { pulses: 2, speed: .8 }), 0, 0, 0);
  const reqB = put(card(1.5, .6, (c, w, h) => { c.fillStyle = '#f6f6f3'; c.fillRect(0, 0, w, h); txt(c, 'Website quote?', w / 2, h / 2, 54, COL.ink, 900); }, { depth: .04 }), B + 1.05, 1.3, .4, -.1);
  const qx = [-2.15, 0, 2.15], amounts = ['₹50,000', '₹1,00,000', '₹1,00,000+'];
  const qB = qx.map((x, i) => put(card(1.7, 2.2, quote(amounts[i], i === 2, ['A', 'B', 'C'][i]), { depth: .05 }), B + x, 1.25, -3));
  qx.forEach((x) => { const s = stand(1.6); s.position.set(B + x, 0, -3.05); S.add(s); all.push(s); s.userData.home = s.position.clone(); s.userData.hs = s.scale.clone(); });
  const stB = all.slice(-3);
  const exB = put(label3d('Example quotes', 2.4, .34, { size: 64, color: '#9aa0aa', weight: 600, font: 'ISemi' }), B, 2.7, -3);
  const glowB = put(halo(3.2, COL.red, .55), B + 2.15, 1.25, -3.2);

  // ================= ZONE C: same website, how so reasonable?
  const C = ZX.C;
  const vPres = put(V('v-pose-presenting'), C - 1.35, 0, 0);
  const brC = put(card(2.4, 1.7, (c, w, h) => site(c, w, h, false), { depth: .05 }), C + 1.15, 1.6, .1, -.2);
  const tagC = put(card(1.1, .62, (c, w, h) => { rr(c, 0, 0, w, h, 0, COL.blue); txt(c, '₹  ?', w / 2, h / 2 + 4, 120, '#fff', 900); }, { depth: .05, glow: .25 }), C + 1.7, .62, 1.05, -.25);
  const qC = put(label3d('?', 1.2, 1.4, { size: 900, color: COL.blue, weight: 900 }), C + 1.7, 1.75, 1.3);
  const glowC = put(halo(2.2, COL.blue, .45), C + 1.7, .62, .9);

  // ================= ZONE D: company expenses (miniature office)
  const D = ZX.D;
  const plat = put(new THREE.Mesh(new (await import('./lib/RoundedBoxGeometry.js')).RoundedBoxGeometry(5.6, .16, 3.4, 4, .06), new THREE.MeshStandardMaterial({ color: 0x26272c, roughness: .7 })), D - .4, .08, -.1);
  plat.receiveShadow = true;
  const offItems = [['Office', 'office', -2.3, -.6], ['Employees', 'people', -.75, -.6], ['Salaries', 'rupee', -2.3, .75], ['Maintenance', 'gear', -.75, .75]];
  const offT = offItems.map(([l, ic, x, z]) => put(tile(l, ic, COL.orange), D + x, .38, z));
  const tokens = [-.35, 0, .35].map((dx, i) => { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.CapsuleGeometry(.11, .22, 4, 12), new THREE.MeshStandardMaterial({ color: 0xd9d9d4, roughness: .5 })); b.position.y = .22; g.add(b); const hd = new THREE.Mesh(new THREE.SphereGeometry(.1, 16, 16), b.material); hd.position.y = .5; g.add(hd); g.traverse(m => m.castShadow = true); return put(g, D - .75 + dx, .6, -1.25); });
  const stackMat = new THREE.MeshStandardMaterial({ color: COL.orange, roughness: .45, emissive: COL.orange, emissiveIntensity: .15 });
  const slabs = offItems.map(([l], i) => { const g = card(1.9, .3, (c, w, h) => { c.fillStyle = '#fff3e8'; c.fillRect(0, 0, w, h); txt(c, l, w / 2, h / 2 + 2, 52, '#7a3a10', 900); }, { depth: 1.1, mat: stackMat }); g.userData.face.position.z = .552; return put(g, D + 1.55, .31 + i * .32, .1); });
  const overD = put(pill('Overheads', COL.red, 2.0), D + 1.55, 1.95, .2);
  const glowD = put(halo(3.4, COL.red, .5), D + 1.55, .9, -.2);
  const deskD = put(desk(1.8, 1.1), D - .3, 0, 2.55); const lapD = put(laptop(codeScreen, 1.0), D - .3, .8, 2.55);

  // ================= ZONE E: our setup (three developers + hub)
  const E = ZX.E;
  const dL = put(desk(2.0, 1.2), E - 2.6, 0, .4), dR = put(desk(2.0, 1.2), E + 2.6, 0, .4);
  const lL = put(laptop(codeScreen, 1.0), E - 2.6, .8, .55), lR = put(laptop(codeScreen, 1.0), E + 2.6, .8, .55, 0);
  const bL = put(badge('#4a7bff', 'Friend'), E - 2.6, .8, -.2), bR = put(badge('#22b573', 'Friend'), E + 2.6, .8, -.2);
  const vCross = put(V('v-pose-arms-crossed'), E, 0, -.1), vLap = put(V('v-pose-laptop'), E, 0, -.1);
  const hubE = put(hub('Project'), E, 0, 2.5);
  const cabE = [[[E - 2.6, .05, 1.0], [E - 1.8, .05, 2.4], [E - .9, .05, 2.5]], [[E + 2.6, .05, 1.0], [E + 1.8, .05, 2.4], [E + .9, .05, 2.5]], [[E, .05, .3], [E, .05, 1.2], [E, .05, 1.6]]]
    .map((p) => put(cable(p, COL.blue, { pulses: 0 }), 0, 0, 0));
  const cabE2 = [[[E - .9, .07, 2.55], [E - 1.8, .07, 2.45], [E - 2.6, .07, 1.05]], [[E + .9, .07, 2.55], [E + 1.8, .07, 2.45], [E + 2.6, .07, 1.05]]].map(p => put(cable(p, COL.orange, { r: .02, pulses: 3, speed: .9 }), 0, 0, 0));
  const dayTag = (ic, s, col) => card(1.8, .7, (c, w, h) => { c.fillStyle = '#f6f6f3'; c.fillRect(0, 0, w, h); icon(c, ic, 22, 18, h - 36, col); txt(c, s, w / 2 + 40, h / 2 + 2, 60, COL.ink, 900); }, { depth: .04 });
  const tagsDay = [-2.6, 0, 2.6].map(x => put(dayTag('bag', 'Day job', '#8a8f98'), E + x, 2.3 + (x === 0 ? 1.1 : 0), .1));
  const tagsEve = [-2.6, 0, 2.6].map(x => put(dayTag('moon', 'Evening', '#ffc14d'), E + x, 2.3 + (x === 0 ? 1.1 : 0), .1));
  const projE = put(card(1.9, .62, (c, w, h) => { c.fillStyle = '#f6f6f3'; c.fillRect(0, 0, w, h); rr(c, 18, 16, h - 32, h - 32, 14, COL.orange); icon(c, 'code', 26, 24, h - 48, '#fff'); txt(c, 'Your project', w / 2 + 44, h / 2 + 2, 60, COL.ink, 900); }, { depth: .04 }), E, 1.25, 2.5);
  const noOff = put(pill('No big office', '#2f3138', 3.6), E, .55, 3.9); noOff.scale.setScalar(1.5); noOff.userData.hs = noOff.scale.clone();
  const lampB = [-2.6, 0, 2.6].map((x, i) => { const s = halo(1.4, '#ffc88a', .0); return put(s, E + x + (i === 1 ? .7 : .6), 1.6, -.1); });

  // ================= ZONE F: website + infrastructure
  const F = ZX.F;
  const frameF = put(card(2.3, 3.6, (c, w, h) => { c.fillStyle = '#101114'; c.fillRect(0, 0, w, h); rr(c, 0, 0, w, 40, 0, '#24262c'); rr(c, 90, 9, w - 130, 22, 11, '#34363d'); }, { depth: .06 }), F - 1.3, 1.95, -.05);
  const secs = [['Header', .28, '#2a2d35'], ['Hero', .8, '#1d2a52'], ['Services', .5, '#24262c'], ['Gallery', .5, '#24262c'], ['Reviews', .36, '#24262c'], ['Contact', .36, '#24262c'], ['Footer', .24, '#2a2d35']];
  let yy = 3.55; const secF = secs.map(([n, h, col]) => { yy -= h / 2 + .03; const o = card(2.05, h, (c, w, ph) => { c.fillStyle = col; c.fillRect(0, 0, w, ph); txt(c, n, w / 2, ph / 2 + 2, Math.min(56, ph * .5), '#e8eaf0', 800); }, { depth: .05, glow: .4 }); const r = put(o, F - 1.3, yy, .04); yy -= h / 2; return r; });
  const infra = [['Server', 'server', 1.15, 1.35], ['Database', 'database', 2.55, .25], ['Hosting', 'cloud', 1.35, -.95]].map(([l, ic, x, z]) => put(tile(l, ic, COL.orange), F + x, .27, z));
  const cabF = [[[F + .4, .06, 1.35], [F - .4, .05, 1.1], [F - 1.0, .06, .3]], [[F + 1.8, .06, .25], [F + .5, .05, .1], [F - .2, .06, .25]], [[F + .6, .06, -.95], [F - .2, .05, -.5], [F - .6, .06, .1]]].map(p => put(cable(p, COL.orange, { pulses: 3, speed: .7 }), 0, 0, 0));
  const expF = put(pill('Project expenses', COL.orange, 2.9), F + 1.7, 1.55, .3);
  const urlF = put(halo(1.2, COL.blue, .6), F - 1.3, 3.75, .1);

  // ================= ZONE G: fair pricing board
  const G = ZX.G;
  const board = put(card(3.1, 3.4, (c, w, h) => { c.fillStyle = '#f4f4f1'; c.fillRect(0, 0, w, h); txt(c, 'Our pricing', 40, 70, 64, COL.ink, 900, 'left'); txt(c, 'what you pay for', 40, 128, 34, COL.mute, 600, 'left', 'ISemi'); c.fillStyle = '#e2e2dc'; c.fillRect(40, 166, w - 80, 3); }, { depth: .07 }), G, 2.0, 0);
  const rowDef = [['Effort', 'code', COL.blue], ['Time', 'clock', COL.blue], ['Project expenses', 'server', COL.orange], ['Reasonable profit', 'rupee', COL.blue]];
  const rows = rowDef.map(([s, ic, col], i) => put(card(2.7, .5, (c, w, h) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h); rr(c, 14, 10, h - 20, h - 20, 12, col); icon(c, ic, 20, 16, h - 32, '#fff'); txt(c, s, h + 6, h / 2 + 2, 44, COL.ink, 800, 'left'); icon(c, 'check', w - h + 14, 20, h - 40, COL.green); }, { depth: .05 }), G, 2.85 - i * .66, .07));
  const overG = [['Office', 'office', -.9], ['Salaries', 'rupee', .4], ['Maintenance', 'gear', 1.7]].map(([l, ic, z], i) => put(tile(l, ic, COL.red), G - 2.6 - (i % 2) * .4, .27, z - .2));
  const overLab = put(pill('Office overheads', COL.red, 2.8), G - 2.75, 1.25, .5);
  const vShrug = put(V('v-pose-shrug', 2.7), G - 2.35, 0, .9);

  // ================= ZONE H: mutual value + close
  const H = ZX.H;
  const pedL = put(new THREE.Mesh(new (await import('./lib/RoundedBoxGeometry.js')).RoundedBoxGeometry(1.9, .5, 1.3, 4, .08), new THREE.MeshStandardMaterial({ color: 0x2a2b31, roughness: .6 })), H - 1.55, .25, 0);
  const pedR = put(pedL.clone(), H + 1.55, .25, 0); pedR.userData.home = new THREE.Vector3(H + 1.55, .25, 0);
  const siteH = put(card(1.85, 1.3, (c, w, h) => site(c, w, h, true), { depth: .05 }), H - 1.55, 1.25, .05, .12);
  const payH = put(card(1.6, 1.1, (c, w, h) => { c.fillStyle = '#f6f6f3'; c.fillRect(0, 0, w, h); rr(c, w / 2 - 70, 60, 140, 140, 34, COL.blue); icon(c, 'rupee', w / 2 - 56, 74, 112, '#fff'); txt(c, 'Reasonable', w / 2, 260, 56, COL.ink, 900); txt(c, 'payment', w / 2, 316, 56, COL.ink, 900); c.beginPath(); c.arc(w - 60, h - 56, 36, 0, 7); c.fillStyle = COL.green; c.fill(); icon(c, 'check', w - 88, h - 84, 56, '#fff'); }, { depth: .05 }), H + 1.55, 1.1, .05, -.12);
  const labL = put(pill('Customer', '#2f3138', 1.7), H - 1.55, .25, .72), labR = put(pill('Developers', '#2f3138', 1.9), H + 1.55, .25, .72);
  const vThumb = put(V('v-pose-thumbs-up', 2.5), H, 0, -.6), vWel = put(V('v-pose-welcome', 2.5), H, 0, -.6);
  const tickL = put(halo(1.6, COL.green, .55), H - 1.55, 1.25, .2), tickR = put(halo(1.6, COL.green, .55), H + 1.55, 1.1, .2);
  const beam = put(cable([[H - .6, 1.0, 0], [H, 1.15, 0], [H + .6, 1.0, 0]], COL.blue, { pulses: 2, speed: .8, r: .025 }), 0, 0, 0);

  // ================= camera shots [t, pos, look, transition]
  const SH = [
    [0, [A - .2, 1.75, 6.6], [A - .2, 1.55, 0], 0, 1.0],
    [1.2, [A + .8, 1.85, 4.9], [A + 1.0, 1.5, .3]],
    [2.6, [A + 1.4, 1.35, 3.7], [A + 1.55, 1.0, 1.1]],
    [3.6, [A + .3, 1.7, 5.8], [A + .3, 1.35, .4]],
    [5.3, [B, 2.6, 5.0], [B, .8, .6], 0, 1.45],
    [6.7, [B + .6, 1.9, 3.6], [B + .8, .9, .4]],
    [8.0, [B - 2.15, 1.3, .1], [B - 2.15, 1.2, -3], 0],
    [9.6, [B, 1.3, .1], [B, 1.2, -3], 0],
    [10.35, [B + 2.15, 1.3, .1], [B + 2.15, 1.2, -3], 0],
    [11.2, [B, 1.55, 3.2], [B, 1.35, -3], .22, 1.75],
    [12.25, [B + 1.08, 1.25, -2.6], [B + 1.08, 1.25, -9], .25],
    [12.5, [C - .1, 1.75, 5.6], [C - .1, 1.35, 0], 0],
    [13.75, [C + 1.5, 1.25, 3.3], [C + 1.65, .85, .8]],
    [15.4, [C + .9, 1.6, 4.2], [C + 1.3, 1.25, .6]],
    [16.65, [D - .4, 3.9, 6.4], [D - .3, .3, 0], 0],
    [17.45, [D - 2.3, 1.75, 2.3], [D - 2.3, .35, -.6], 0],
    [18.65, [D - .75, 1.75, 2.2], [D - .75, .5, -.8]],
    [19.6, [D - 2.3, 1.6, 2.8], [D - 2.3, .35, .75]],
    [20.6, [D - .75, 1.6, 2.8], [D - .75, .35, .75]],
    [21.8, [D + 1.4, 1.9, 4.4], [D + 1.55, .8, .1]],
    [22.3, [D + 1.4, 2.5, 4.2], [D + 1.55, 1.6, .1]],
    [23.7, [D - .3, 1.36, 3.95], [D - .3, 1.07, 2.45], .2, 1.7],
    [24.1, [E - 2.6, 1.36, 1.95], [E - 2.6, 1.07, .45], 0, 1.7],
    [24.58, [E, 1.8, 4.7], [E, 1.4, 0]],
    [25.95, [E, 3.6, 8.6], [E, 1.2, .7], .22, 1.25],
    [28.0, [E - 1.3, 2.6, 6.4], [E - 1.3, 1.6, .3], .22, 1.35],
    [29.4, [E + 1.3, 2.6, 6.4], [E + 1.3, 1.6, .3], .22, 1.35],
    [30.3, [E, 2.1, 5.4], [E, .7, 2.3]],
    [31.05, [E - 2.6, 1.5, 2.3], [E - 2.6, 1.1, .45], 0],
    [31.6, [E + 2.6, 1.5, 2.3], [E + 2.6, 1.1, .45], 0],
    [32.1, [E, 1.9, 3.8], [E, 1.5, 0], 0],
    [32.85, [E, 4.6, 10.8], [E, 1.3, .5], .3, .85],
    [33.75, [F - 1.3, 2.1, 5.5], [F - 1.3, 1.9, 0], 0],
    [35.3, [F - .8, 2.5, 6.9], [F - .8, 1.7, 0], .22, 1.2],
    [36.9, [F + 1.15, 1.55, 3.7], [F + 1.15, .3, 1.35], 0, 1.9],
    [37.3, [F + 2.55, 1.55, 2.6], [F + 2.55, .3, .25], 0, 1.9],
    [38.08, [F + 1.35, 1.55, 1.45], [F + 1.35, .3, -.95], 0, 1.9],
    [38.7, [F + .3, 3.0, 7.2], [F + .3, 1.4, 0], .22, 1.05],
    [40.0, [G, 2.15, 6.4], [G, 2.0, 0], 0],
    [41.85, [G, 2.25, 5.6], [G, 2.1, 0]],
    [44.95, [G, .9, 7.0], [G, 2.5, 0], 0],
    [48.45, [G - 1.7, 2.2, 7.6], [G - 1.4, 1.5, 0], 0, 1.5],
    [51.5, [G - 1.0, 1.9, 7.0], [G - .9, 1.6, 0]],
    [51.95, [H - 1.55, 1.75, 4.0], [H - 1.55, 1.2, 0], 0],
    [53.2, [H + 1.55, 1.75, 4.0], [H + 1.55, 1.1, 0], 0],
    [54.35, [H, 2.0, 7.2], [H, 1.25, 0]],
    [55.35, [H, 1.75, 5.2], [H, 1.35, 0], .22, 1.0],
    [56.0, [H, 1.9, 6.4], [H, 1.3, 0], .22, .85],
  ];
  const SC = SH.map(s => s[4] ?? 1.3);
  const vA = new THREE.Vector3(), vB = new THREE.Vector3(), lA = new THREE.Vector3(), lB = new THREE.Vector3();
  function camAt(t) {
    let i = 0; while (i + 1 < SH.length && SH[i + 1][0] <= t) i++;
    const [t0, p, l, tr = .22] = SH[i];
    const drift = Math.min(1.4, t - t0) * .07; // slow push, settles
    vB.set(...p); lB.set(...l); vB.sub(lB).multiplyScalar(SC[i]).add(lB); const dir = lB.clone().sub(vB).normalize(); vB.addScaledVector(dir, drift);
    if (i > 0 && tr > 0 && t - t0 < tr) {
      const [tp, pp, lp] = SH[i - 1]; vA.set(...pp); lA.set(...lp); vA.sub(lA).multiplyScalar(SC[i - 1]).add(lA); const dA = lA.clone().sub(vA).normalize(); vA.addScaledVector(dA, Math.min(1.4, t0 - tp) * .07);
      const u = eio((t - t0) / tr); vB.lerpVectors(vA, vB, u); lB.lerpVectors(lA, lB, u);
    }
    cam.position.copy(vB); cam.lookAt(lB); return lB.x;
  }
  const zoneOf = (x) => Object.values(ZX).reduce((a, b) => Math.abs(b - x) < Math.abs(a - x) ? b : a, 0);

  // ================= render(t)
  function renderAt(t) {
    const lx = camAt(t), zx = zoneOf(lx);
    key.position.set(zx + 4, 9, 7); key.target.position.set(zx, 0, 0); rim.position.set(zx - 7, 5, -6); rim.target.position.set(zx, 1, 0);
    // evening in zone E
    const eve = zx === ZX.E ? eio(k(t, 29.43, .5)) : 0;
    hemi.intensity = .55 - .3 * eve; key.intensity = 2.3 - 1.4 * eve; key.color.setRGB(1, .94 - .1 * eve, .86 + .1 * eve);
    lamps.forEach((p, i) => { p.position.set(ZX.E + [-2.6, 0, 2.6][i], 1.6, .3); p.intensity = 7 * eve; });
    lampB.forEach((s, i) => { show(s, t, 29.43, 33.75, 'pop'); s.material.opacity = .55 * eve; });

    // A
    show(vWave, t, 0, 4.25, 'rise', .18); show(brA, t, 1.24, 5.3, 'pop'); show(qA, t, 2.6, 5.3, 'pop');
    // B
    show(compB, t, 5.33, 8.0, 'drop'); show(lapB, t, 5.33, 8.0, 'pop'); const gb = k(t, 6.73, .5); show(cabB, t, 6.73, 8.0, 'none'); cabB.userData.setT(t, gb);
    show(reqB, t, 7.14, 8.0, 'pop');
    qB.forEach((q, i) => show(q, t, [8.56, 9.65, 10.84][i], 12.45, 'flip', .25)); stB.forEach(s => show(s, t, 8.0, 12.45, 'none'));
    show(exB, t, 11.2, 12.45, 'pop'); show(glowB, t, 10.84, 12.45, 'pop'); glowB.material.opacity = .45 + .15 * Math.sin(t * 9);
    // C
    show(vPres, t, 12.5, 16.6, 'rise', .18); show(brC, t, 12.6, 16.6, 'pop'); show(tagC, t, 13.77, 16.6, 'pop'); show(glowC, t, 13.77, 16.6, 'pop');
    show(qC, t, 15.97, 16.6, 'pop'); qC.rotation.y = Math.sin(t * 5) * .12;
    // D
    show(plat, t, 16.6, 24.05, 'none');
    offT.forEach((o, i) => show(o, t, [17.5, 18.7, 19.66, 20.65][i], 24.05, 'drop'));
    tokens.forEach((o, i) => show(o, t, 18.8 + i * .08, 24.05, 'pop'));
    slabs.forEach((o, i) => show(o, t, [17.9, 19.1, 20.05, 21.05][i], 24.05, 'drop'));
    const red = eio(k(t, 22.28, .4)); stackMat.color.set(COL.orange).lerp(new THREE.Color(COL.red), red); stackMat.emissive.copy(stackMat.color);
    show(overD, t, 22.6, 24.05, 'pop'); show(glowD, t, 22.28, 24.05, 'pop'); show(deskD, t, 16.6, 24.1, 'none'); show(lapD, t, 16.6, 24.1, 'none');
    // E
    [dL, dR, lL, lR].forEach(o => show(o, t, 24.05, 33.7, 'none'));
    show(bL, t, 26.0, 33.7, 'pop'); show(bR, t, 26.29, 33.7, 'pop');
    show(vCross, t, 24.6, 25.54, 'rise', .18); show(vLap, t, 25.54, 33.7, 'pop', .18);
    show(hubE, t, 26.7, 33.7, 'pop'); hubE.userData.ring.material.opacity = .5 + .4 * Math.sin(t * 6);
    cabE.forEach((c, i) => { show(c, t, 27.0 + i * .12, 33.7, 'none'); c.userData.setT(t, k(t, 27.0 + i * .12, .45)); });
    cabE2.forEach((c, i) => { show(c, t, 30.38, 33.7, 'none'); c.userData.setT(t, k(t, 30.38, .35)); });
    tagsDay.forEach((o, i) => show(o, t, 28.26 + i * .06, 29.43, 'pop')); tagsEve.forEach((o, i) => show(o, t, 29.5 + i * .06, 31.0, 'pop'));
    show(projE, t, 30.38, 32.0, 'pop'); show(noOff, t, 31.3, 33.7, 'pop');
    // F
    show(frameF, t, 33.7, 40.0, 'none'); secF.forEach((o, i) => show(o, t, 33.79 + i * .19, 40.0, 'drop', .2));
    show(urlF, t, 35.33, 40.0, 'pop');
    infra.forEach((o, i) => show(o, t, [36.97, 37.34, 38.12][i], 40.0, 'drop'));
    cabF.forEach((c, i) => { const a = [37.1, 37.5, 38.3][i]; show(c, t, a, 40.0, 'none'); c.userData.setT(t, k(t, a, .35)); });
    show(expF, t, 39.3, 40.0, 'pop');
    // G
    show(board, t, 40.04, 51.95, 'rise');
    rows.forEach((o, i) => show(o, t, [41.88, 42.5, 43.25, 45.8][i], 51.95, 'slideL', .2));
    overG.forEach((o, i) => { const on = show(o, t, 48.49 + i * .1, 49.6 + i * .1, 'drop'); }); show(overLab, t, 48.75, 49.6, 'pop');
    // overheads slide out to the left as they exit
    overG.forEach((o, i) => { const x = eio(k(t, 49.6 + i * .1, .35)); if (o.visible) o.position.x = o.userData.home.x - x * 4; });
    show(vShrug, t, 51.55, 51.95, 'rise', .15);
    // H
    show(pedL, t, 51.95, 56.1, 'none'); show(pedR, t, 51.95, 56.1, 'none');
    show(siteH, t, 52.0, 56.1, 'pop'); show(payH, t, 53.25, 56.1, 'pop'); show(labL, t, 52.2, 56.1, 'pop'); show(labR, t, 53.45, 56.1, 'pop');
    show(tickL, t, 52.79, 56.1, 'pop'); show(tickR, t, 54.88, 56.1, 'pop'); show(beam, t, 54.35, 56.1, 'none'); beam.userData.setT(t, k(t, 54.35, .3));
    show(vThumb, t, 54.35, 55.37, 'rise', .15); show(vWel, t, 55.37, 56.25, 'pop', .15);

    cabB.userData.setT(t, gb);
    r.render(S, cam);
  }
  await r.compileAsync(S, cam); renderAt(0);
  const px = new Uint8Array(4); const gl = r.getContext(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
  return renderAt;
}
