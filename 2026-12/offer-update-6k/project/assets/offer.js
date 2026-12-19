// VCreate ₹6,000 offer update reel: 3D scenes driven by time. Text-heavy UI lives in the DOM overlay.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './lib/RoundedBoxGeometry.js';
import { COL, mats, tile, card, cable, label3d, pool, halo, vcut, rr, txt, icon } from './kit.js';

const cl = (x) => Math.min(1, Math.max(0, x));
const eo = (x) => 1 - Math.pow(1 - x, 3);
const eio = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const bo = (x) => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const k = (t, a, d) => cl((t - a) / d);
const ZX = { A: 0, B: 50, C: 100 };
export const SLOT = { first: 5.73, booked: [8.77, 8.92, 9.07, 9.22, 9.37, 9.52], four: 10.45 };

export async function build(canvas) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  r.setSize(1080, 1920, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = THREE.SRGBColorSpace;
  const S = new THREE.Scene(); S.background = new THREE.Color(0x15161a); S.fog = new THREE.Fog(0x15161a, 17, 36);
  const cam = new THREE.PerspectiveCamera(50, 1080 / 1920, .1, 80);
  mats();
  const hemi = new THREE.HemisphereLight(0x9aa6c0, 0x101012, .55); S.add(hemi);
  const key = new THREE.DirectionalLight(0xfff0dc, 2.3); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 1, far: 30 }); key.shadow.radius = 5; key.shadow.bias = -.0004;
  S.add(key); S.add(key.target);
  const rim = new THREE.DirectionalLight(0x5b7cff, 1.1); S.add(rim); S.add(rim.target);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 80), new THREE.MeshStandardMaterial({ color: 0x1c1d21, roughness: .92 }));
  floor.rotation.x = -Math.PI / 2; floor.position.x = 50; floor.receiveShadow = true; S.add(floor);
  const grid = new THREE.GridHelper(300, 300, 0x2b2d33, 0x24262b); grid.position.set(50, .002, 0); grid.scale.z = 80 / 300; S.add(grid);
  for (const x of Object.values(ZX)) { const p = pool(7); p.position.x = x; S.add(p); }

  const put = (o, x, y, z, ry = 0, sc = 1) => { o.scale.setScalar(sc); o.position.set(x, y, z); o.rotation.y = ry; o.userData.home = o.position.clone(); o.userData.hs = o.scale.clone(); o.visible = false; S.add(o); return o; };
  function show(o, t, a, b = 1e9, st = 'pop', dur = .2) {
    const on = t >= a && t < b + .16; o.visible = on; if (!on) return 0;
    const i = k(t, a, dur), x = 1 - eio(k(t, b, .16)); const h = o.userData.home, hs = o.userData.hs;
    let s = 1, dy = 0;
    if (st === 'pop') s = Math.max(.001, bo(i));
    else if (st === 'drop') { dy = (1 - eo(i)) * 1.4; s = .75 + .25 * eo(i); }
    else if (st === 'rise') { dy = -(1 - eo(i)) * .8; s = .85 + .15 * eo(i); }
    o.position.set(h.x, h.y + dy, h.z); o.scale.copy(hs).multiplyScalar(Math.max(.001, s * x)); return i;
  }
  const site = (c, w, h) => {
    c.fillStyle = '#101114'; c.fillRect(0, 0, w, h); rr(c, 0, 0, w, 46, 0, '#24262c');
    ['#ff5f57', '#febc2e', '#28c840'].forEach((cc, i) => { c.beginPath(); c.arc(26 + i * 24, 23, 8, 0, 7); c.fillStyle = cc; c.fill(); });
    rr(c, 110, 11, w - 160, 24, 12, '#34363d');
    rr(c, 24, 70, w - 48, h * .36, 14, '#1d2a52'); txt(c, 'Your Business', 52, 70 + h * .12, 44, '#fff', 900, 'left'); txt(c, 'Premium website', 52, 70 + h * .21, 26, '#aab4d6', 600, 'left', 'ISemi');
    rr(c, 52, 70 + h * .27, 150, 34, 17, COL.blue);
    for (let i = 0; i < 3; i++) rr(c, 24 + i * ((w - 48) / 3), 90 + h * .38, (w - 48) / 3 - 12, h * .22, 10, '#22242a');
    for (let i = 0; i < 3; i++) rr(c, 24, h * .78 + i * 22, (w - 48) * (.9 - i * .2), 10, 5, '#2c2e35');
  };

  // ===== A: offer + website assembling + enquiry pulses
  const A = ZX.A;
  const frameA = put(card(2.5, 3.3, (c, w, h) => { c.fillStyle = '#101114'; c.fillRect(0, 0, w, h); rr(c, 0, 0, w, 40, 0, '#24262c'); rr(c, 90, 9, w - 130, 22, 11, '#34363d'); ['#ff5f57', '#febc2e', '#28c840'].forEach((cc, i) => { c.beginPath(); c.arc(22 + i * 20, 20, 7, 0, 7); c.fillStyle = cc; c.fill(); }); }, { depth: .06 }), A, 1.95, -.6);
  const secs = [['Header', .26, '#2a2d35'], ['Hero', .78, '#1d2a52'], ['Services', .5, '#24262c'], ['Gallery', .5, '#24262c'], ['Contact', .34, '#24262c'], ['Footer', .22, '#2a2d35']];
  let yy = 3.43; const secA = secs.map(([n, h, col]) => { yy -= h / 2 + .03; const o = card(2.25, h, (c, w, ph) => { c.fillStyle = col; c.fillRect(0, 0, w, ph); txt(c, n, w / 2, ph / 2 + 2, Math.min(56, ph * .5), '#e8eaf0', 800); }, { depth: .05, glow: .4 }); const q = put(o, A, yy, -.52); yy -= h / 2; return q; });
  const offerT = put(card(2.3, 1.25, (c, w, h) => { rr(c, 0, 0, w, h, 0, COL.blue); txt(c, '₹6,000', w / 2, h * .44, 128, '#fff', 900); txt(c, 'WEBSITE OFFER', w / 2, h * .8, 46, '#dbe4ff', 800); }, { depth: .22, glow: .3, mat: new THREE.MeshStandardMaterial({ color: COL.blue, roughness: .4, emissive: COL.blue, emissiveIntensity: .2 }) }), A + .2, .95, 1.1, -.12);
  offerT.userData.face.position.z = .112;
  const glowA = put(halo(4, COL.blue, .5), A + .35, .95, .8);
  const pulsesA = [[[A - 3.6, .05, 2.6], [A - 2.0, .05, 1.2], [A - .9, .06, -.2]], [[A + 3.6, .05, 2.4], [A + 2.2, .05, 1.0], [A + 1.0, .06, -.2]], [[A - 3.0, .05, -3.0], [A - 1.6, .05, -1.6], [A - .6, .06, -.7]], [[A + 3.2, .05, -2.8], [A + 1.8, .05, -1.5], [A + .7, .06, -.7]]]
    .map(p => put(cable(p, COL.orange, { r: .03, pulses: 3, speed: 1.1 }), 0, 0, 0));
  const ringA = put(halo(5.5, COL.orange, .35), A, .1, -.4);

  // ===== B: ten slots (2 rows of 5)
  const B = ZX.B; const SC = .78;
  const slotPos = [...Array(10)].map((_, i) => [B + (i % 5 - 2) * 1.42, .27 * SC, (Math.floor(i / 5) - .5) * 1.62]);
  const blueT = slotPos.map((p, i) => put(tile(`Slot ${i + 1}`, 'globe', COL.blue, 'Open'), ...p, 0, SC));
  const greenT = slotPos.map((p, i) => i < 6 ? put(tile(`Slot ${i + 1}`, 'check', COL.green, 'Booked'), ...p, 0, SC) : null);
  const orangeR = slotPos.map((p, i) => { if (i < 6) return null; const m = new THREE.Mesh(new THREE.TorusGeometry(.86, .04, 8, 4), new THREE.MeshBasicMaterial({ color: COL.orange })); m.rotation.x = -Math.PI / 2; m.rotation.z = Math.PI / 4; const g = new THREE.Group(); g.add(m); m.scale.set(1.12, 1.12, 1); return put(g, p[0], .03, p[2]); });
  const orangeH = slotPos.map((p, i) => i < 6 ? null : put(halo(2.2, COL.orange, .45), p[0], .4, p[2]));
  const greenH = slotPos.map((p, i) => i < 6 ? put(halo(1.9, COL.green, .4), p[0], .4, p[2]) : null);

  // ===== C: premium website preview + V pointing up at the number card
  const C = ZX.C;
  const prevC = put(card(2.6, 1.85, site, { depth: .06 }), C, 1.55, 0, 0);
  const tagC = put(card(1.7, .5, (c, w, h) => { rr(c, 0, 0, w, h, 0, COL.blue); txt(c, '₹6,000', w / 2, h / 2 + 3, 104, '#fff', 900); }, { depth: .08, glow: .3 }), C + .6, .5, .75, -.15);
  const glowC = put(halo(4.2, COL.blue, .35), C, 1.5, -.4);
  const vt = await new THREE.TextureLoader().loadAsync('assets/v-pose-phone.png'); vt.colorSpace = THREE.SRGBColorSpace;
  const vUp = put(vcut(vt, 3.0, 1024 / 1536), C - .45, 0, 1.6);
  const tagC2 = put(card(1.5, .46, (c, w, h) => { rr(c, 0, 0, w, h, 0, COL.blue); txt(c, '₹6,000', w / 2, h / 2 + 3, 100, '#fff', 900); }, { depth: .08, glow: .3 }), C + .78, 1.0, 1.5, -.25);

  // ===== camera shots [t, pos, look, transition, scale]
  const SH = [
    [0, [A, 2.2, 6.2], [A, 1.75, 0], 0, 1.25],
    [1.65, [A + .2, 1.2, 4.6], [A + .2, .55, 1.1], .2, 1.7],
    [3.0, [A, 1.6, 5.4], [A, .8, .3], .2, 1.75],
    [3.68, [A, 4.6, 8.6], [A, .5, 0], .25, 1.3],
    [5.5, [B, 7.4, 5.4], [B, 0, .25], 0, 1.62],
    [7.0, [B, 8.0, 4.4], [B, 0, .35], .25, 1.62],
    [8.7, [B - 1.4, 5.2, 3.6], [B - 1.4, 0, .1], .2, 1.35],
    [9.9, [B + 2.0, 5.2, 3.6], [B + 2.0, 0, .1], .2, 1.35],
    [11.0, [B, 8.0, 4.4], [B, 0, .35], .22, 1.62],
    [12.5, [C, 1.85, 4.8], [C, 1.5, 0], 0, 1.2],
    [14.5, [C + .45, 1.6, 3.6], [C + .45, 1.2, 0], .2, 1.5],
    [16.15, [C, 2.2, 7.4], [C, 2.85, 0], .22, 1.1],
    [19.0, [B, 9.5, 6.8], [B, .4, .3], 0, 1.35],
  ];
  const vA = new THREE.Vector3(), vB = new THREE.Vector3(), lA = new THREE.Vector3(), lB = new THREE.Vector3();
  const place = (i, v, l, t) => { const [t0, p, lk, , sc = 1.3] = SH[i]; v.set(...p); l.set(...lk); v.sub(l).multiplyScalar(sc).add(l); const still = t0 >= 16 && t0 < 19; if (!still) { const d = l.clone().sub(v).normalize(); v.addScaledVector(d, Math.min(1.6, t - t0) * .12); } };
  function camAt(t) {
    let i = 0; while (i + 1 < SH.length && SH[i + 1][0] <= t) i++;
    place(i, vB, lB, t); const [t0, , , tr = .2] = SH[i];
    if (i > 0 && tr > 0 && t - t0 < tr) { place(i - 1, vA, lA, t0); const u = eio((t - t0) / tr); vB.lerpVectors(vA, vB, u); lB.lerpVectors(lA, lB, u); }
    cam.position.copy(vB); cam.lookAt(lB); return lB.x;
  }
  const zoneOf = (x) => Object.values(ZX).reduce((a, b) => Math.abs(b - x) < Math.abs(a - x) ? b : a, 0);

  function renderAt(t) {
    const zx = zoneOf(camAt(t));
    key.position.set(zx + 4, 10, 7); key.target.position.set(zx, 0, 0); rim.position.set(zx - 7, 5, -6); rim.target.position.set(zx, 1, 0);
    // A
    show(frameA, t, 0, 5.45, 'pop'); secA.forEach((o, i) => show(o, t, .85 + i * .14, 5.45, 'drop', .18));
    show(offerT, t, 1.7, 5.45, 'pop', .24); show(glowA, t, 1.7, 5.45, 'pop'); glowA.material.opacity = .4 + .12 * Math.sin(t * 7);
    pulsesA.forEach((c, i) => { const a = 3.7 + i * .12; show(c, t, a, 5.45, 'none'); c.userData.setT(t, k(t, a, .3)); });
    show(ringA, t, 3.7, 5.45, 'pop'); ringA.material.opacity = .25 + .15 * Math.sin(t * 8);
    // B (also the backdrop for the thank-you close)
    blueT.forEach((o, i) => { const g = i < 6 ? SLOT.booked[i] : 1e9; show(o, t, SLOT.first + i * .085, Math.min(g, 12.45), 'drop', .2); if (t >= 19) show(o, t, 19, 1e9, i < 6 ? 'none' : 'none'); if (t >= 19 && i < 6) o.visible = false; });
    greenT.forEach((o, i) => { if (!o) return; show(o, t, SLOT.booked[i], 12.45, 'pop', .2); if (t >= 19) { o.visible = true; o.position.copy(o.userData.home); o.scale.copy(o.userData.hs); } });
    greenH.forEach((o, i) => { if (!o) return; show(o, t, SLOT.booked[i], 12.45, 'pop'); if (t >= 19) { o.visible = true; o.scale.copy(o.userData.hs); } });
    orangeR.forEach((o) => { if (!o) return; show(o, t, SLOT.four, 12.45, 'pop'); if (t >= 19) { o.visible = true; o.scale.copy(o.userData.hs); } });
    orangeH.forEach((o) => { if (!o) return; show(o, t, SLOT.four, 12.45, 'pop'); if (t >= 19) { o.visible = true; o.scale.copy(o.userData.hs); } o.material.opacity = .35 + .1 * Math.sin(t * 6); });
    // C
    show(prevC, t, 12.5, 16.15, 'pop'); show(tagC, t, 14.75, 16.15, 'pop'); show(tagC2, t, 16.35, 18.95, 'pop', .2); show(glowC, t, 12.5, 18.95, 'pop'); show(vUp, t, 16.15, 18.95, 'rise', .18);
    r.render(S, cam);
  }
  await r.compileAsync(S, cam); renderAt(0);
  const px = new Uint8Array(4); const gl = r.getContext(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
  return renderAt;
}
