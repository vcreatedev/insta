// VCreate 3D kit: reusable components for the dark studio reels.
// Every component returns a THREE.Group; animation is driven from outside by time.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './lib/RoundedBoxGeometry.js';

export const COL = { blue: '#3867FF', orange: '#FF8A3D', red: '#E5484D', green: '#22B573', ink: '#16171A', paper: '#F2F2EF', mute: '#8A8F98' };
const DISP = 'IDisp', BODY = 'ISemi';

// ------------------------------------------------------------------ canvas textures
export function tex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true;
  return t;
}
export function rr(g, x, y, w, h, r, fill) { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } }
export function txt(g, s, x, y, size, color, weight = 700, align = 'center', font = DISP) {
  g.font = `${weight} ${size}px ${font}`; g.fillStyle = color; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(s, x, y);
}

// simple vector icons drawn in a square box (x,y,s) with colour c
export function icon(g, name, x, y, s, c) {
  g.save(); g.translate(x, y); g.scale(s / 100, s / 100); g.fillStyle = c; g.strokeStyle = c; g.lineWidth = 9; g.lineCap = 'round'; g.lineJoin = 'round';
  const P = () => g.beginPath();
  switch (name) {
    case 'office': rr(g, 22, 14, 56, 76, 6, c); g.fillStyle = '#fff'; for (let r = 0; r < 4; r++) for (let k = 0; k < 2; k++) rr(g, 32 + k * 22, 24 + r * 15, 14, 9, 2, '#fff'); break;
    case 'people': for (const [cx, sc] of [[30, .8], [70, .8], [50, 1]]) { P(); g.arc(cx, 38 - (sc - .8) * 20, 12 * sc, 0, 7); g.fill(); P(); g.ellipse(cx, 80 - (sc - .8) * 10, 20 * sc, 18 * sc, 0, Math.PI, 0); g.fill(); } break;
    case 'rupee': txt(g, '₹', 50, 54, 86, c, 900); break;
    case 'gear': P(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; g.moveTo(50, 50); g.lineTo(50 + Math.cos(a) * 42, 50 + Math.sin(a) * 42); } g.lineWidth = 18; g.stroke(); P(); g.arc(50, 50, 28, 0, 7); g.fill(); P(); g.arc(50, 50, 11, 0, 7); g.fillStyle = '#fff'; g.fill(); break;
    case 'server': for (let i = 0; i < 3; i++) { rr(g, 16, 14 + i * 26, 68, 20, 5, c); P(); g.arc(28, 24 + i * 26, 4, 0, 7); g.fillStyle = '#fff'; g.fill(); g.fillStyle = c; } break;
    case 'database': for (let i = 2; i >= 0; i--) { P(); g.ellipse(50, 30 + i * 20, 34, 12, 0, 0, 7); g.fill(); rr(g, 16, 30 + i * 20, 68, 14, 0, c); } P(); g.ellipse(50, 28, 34, 12, 0, 0, 7); g.fillStyle = '#ffffff55'; g.fill(); break;
    case 'cloud': P(); g.arc(36, 56, 20, 0, 7); g.arc(58, 46, 26, 0, 7); g.arc(76, 60, 16, 0, 7); g.fill(); rr(g, 18, 56, 74, 22, 11, c); break;
    case 'clock': P(); g.arc(50, 50, 38, 0, 7); g.stroke(); P(); g.moveTo(50, 28); g.lineTo(50, 52); g.lineTo(66, 60); g.stroke(); break;
    case 'code': P(); g.moveTo(36, 28); g.lineTo(16, 50); g.lineTo(36, 72); g.moveTo(64, 28); g.lineTo(84, 50); g.lineTo(64, 72); g.stroke(); P(); g.moveTo(56, 22); g.lineTo(44, 78); g.stroke(); break;
    case 'check': P(); g.moveTo(22, 52); g.lineTo(42, 72); g.lineTo(80, 30); g.lineWidth = 14; g.stroke(); break;
    case 'heart': txt(g, '♥', 50, 54, 80, c, 900); break;
    case 'bag': rr(g, 16, 34, 68, 50, 8, c); P(); g.moveTo(36, 34); g.lineTo(36, 22); g.lineTo(64, 22); g.lineTo(64, 34); g.stroke(); break;
    case 'moon': P(); g.arc(50, 50, 34, 0, 7); g.fill(); P(); g.arc(64, 40, 30, 0, 7); g.fillStyle = '#16171A'; g.fill(); break;
    case 'sun': P(); g.arc(50, 50, 22, 0, 7); g.fill(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; P(); g.moveTo(50 + Math.cos(a) * 32, 50 + Math.sin(a) * 32); g.lineTo(50 + Math.cos(a) * 44, 50 + Math.sin(a) * 44); g.stroke(); } break;
    case 'globe': P(); g.arc(50, 50, 36, 0, 7); g.stroke(); P(); g.ellipse(50, 50, 16, 36, 0, 0, 7); g.stroke(); P(); g.moveTo(14, 50); g.lineTo(86, 50); g.stroke(); break;
  }
  g.restore();
}

// ------------------------------------------------------------------ materials
const M = {};
export function mats() {
  M.shell = new THREE.MeshStandardMaterial({ color: 0xe8e8e4, roughness: .42, metalness: 0 });
  M.dark = new THREE.MeshStandardMaterial({ color: 0x232429, roughness: .55 });
  M.desk = new THREE.MeshStandardMaterial({ color: 0x2b2c31, roughness: .6 });
  M.alu = new THREE.MeshStandardMaterial({ color: 0xb9bcc2, roughness: .38, metalness: .55 });
  return M;
}
const base = (hex) => new THREE.MeshStandardMaterial({ color: hex, roughness: .45, emissive: hex, emissiveIntensity: .12 });

function cast(o) { o.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; }

// ------------------------------------------------------------------ components
// Rounded key-cap tile: white shell on a coloured base, icon + label on top.
export function tile(label, iconName, color, sub = '') {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(1.5, .34, 1.5, 6, .14), M.shell); g.add(body);
  const top = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 1.3), new THREE.MeshStandardMaterial({ roughness: .55,
    map: tex(512, 512, (c) => { c.fillStyle = '#ecece8'; c.fillRect(0, 0, 512, 512); rr(c, 170, 70, 172, 172, 40, color); icon(c, iconName, 196, 96, 120, '#fff');
      txt(c, label, 256, 330, label.length > 9 ? 62 : 72, COL.ink, 900); if (sub) txt(c, sub, 256, 400, 40, COL.mute, 600, 'center', BODY); }) }));
  top.rotation.x = -Math.PI / 2; top.position.y = .171; g.add(top);
  const b = new THREE.Mesh(new RoundedBoxGeometry(1.56, .14, 1.56, 4, .06), base(color)); b.position.y = -.2; g.add(b);
  g.userData.h = .44; return cast(g);
}

// Upright card (quotation, pricing row, UI card). Face drawn with `draw(g,w,h)`.
export function card(w, h, draw, opts = {}) {
  const g = new THREE.Group(); const d = opts.depth ?? .06;
  const shell = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, Math.min(.08, d / 2)), opts.mat || M.shell); g.add(shell);
  const pw = 512, ph = Math.round(512 * h / w);
  const face = new THREE.Mesh(new THREE.PlaneGeometry(w * .985, h * .985), new THREE.MeshStandardMaterial({ roughness: .5, map: tex(pw * 2, ph * 2, (c, W, H) => { c.scale(2, 2); draw(c, pw, ph); }),
    emissive: 0xffffff, emissiveIntensity: opts.glow ?? .08, emissiveMap: null }));
  face.material.emissiveMap = face.material.map; face.position.z = d / 2 + .002; g.add(face);
  g.userData.face = face; return cast(g);
}

// Small stand so cards can sit on the floor at an angle
export function stand(w) { const s = new THREE.Mesh(new RoundedBoxGeometry(w, .08, .5, 3, .03), M.dark); s.position.y = .04; return cast(s); }

// Laptop with a drawn screen
export function laptop(drawScreen, w = 1.6) {
  const g = new THREE.Group(); const h = w * .62;
  const baseM = new THREE.Mesh(new RoundedBoxGeometry(w, .06, h, 4, .025), M.alu); baseM.position.y = .03; g.add(baseM);
  const kb = new THREE.Mesh(new THREE.PlaneGeometry(w * .86, h * .5), new THREE.MeshStandardMaterial({ color: 0x2a2b30, roughness: .8 })); kb.rotation.x = -Math.PI / 2; kb.position.set(0, .062, -h * .05); g.add(kb);
  const lid = new THREE.Group(); lid.position.set(0, .06, -h / 2); g.add(lid);
  const sh = new THREE.Mesh(new RoundedBoxGeometry(w, h, .05, 4, .022), M.alu); sh.position.y = h / 2; lid.add(sh);
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(w * .92, h * .88), new THREE.MeshBasicMaterial({ map: tex(640, Math.round(640 * .88 * h / (.92 * w)), drawScreen) }));
  scr.position.set(0, h / 2, .027); lid.add(scr); lid.rotation.x = -.22;
  g.userData.lid = lid; g.userData.screen = scr; return cast(g);
}

// Desk slab
export function desk(w = 2.4, d = 1.4) {
  const g = new THREE.Group();
  const top = new THREE.Mesh(new RoundedBoxGeometry(w, .1, d, 4, .04), M.desk); top.position.y = .75; g.add(top);
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const l = new THREE.Mesh(new THREE.BoxGeometry(.06, .75, .06), M.dark); l.position.set(x * (w / 2 - .12), .375, z * (d / 2 - .12)); g.add(l); }
  g.userData.top = .8; return cast(g);
}

// Glowing cable along points, with pulses (call setT(t) to move them)
export function cable(points, color, { r = .035, pulses = 3, speed = .45 } = {}) {
  const g = new THREE.Group(); const curve = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p)));
  const c = new THREE.Color(color);
  const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 80, r, 10), new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: .55, roughness: .35 }));
  tube.castShadow = true; g.add(tube);
  const ps = []; for (let i = 0; i < pulses; i++) { const p = new THREE.Mesh(new THREE.SphereGeometry(r * 2.1, 12, 12), new THREE.MeshBasicMaterial({ color: c.clone().lerp(new THREE.Color('#fff'), .55) })); g.add(p); ps.push(p); }
  g.userData.curve = curve; g.userData.tube = tube;
  g.userData.setT = (t, grow = 1) => {
    tube.geometry.setDrawRange(0, Math.floor(tube.geometry.index.count * Math.max(0, Math.min(1, grow)) / 3) * 3);
    ps.forEach((p, i) => { const u = ((t * speed + i / pulses) % 1); p.visible = grow >= 1 && pulses > 0; p.position.copy(curve.getPoint(u)); });
  };
  return g;
}

// Central project hub
export function hub(label = 'Project') {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(1.7, .4, 1.7, 6, .18), M.shell); body.position.y = .2; g.add(body);
  const top = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.4), new THREE.MeshStandardMaterial({ roughness: .5, map: tex(512, 512, (c) => { c.fillStyle = '#ecece8'; c.fillRect(0, 0, 512, 512); rr(c, 176, 80, 160, 160, 40, COL.blue); icon(c, 'code', 200, 104, 112, '#fff'); txt(c, label, 256, 330, 70, COL.ink, 900); }) }));
  top.rotation.x = -Math.PI / 2; top.position.y = .402; g.add(top);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(1.25, .035, 10, 64), new THREE.MeshBasicMaterial({ color: COL.blue, transparent: true, opacity: .9 })); ring.rotation.x = -Math.PI / 2; ring.position.y = .03; g.add(ring);
  g.userData.ring = ring; return cast(g);
}

// Faceless avatar badge on a short stem (for the friends)
export function badge(color, tag = 'Developer') {
  const g = new THREE.Group();
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .5, 10), M.dark); stem.position.y = .25; g.add(stem);
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(.42, .42, .07, 48), M.shell); disc.rotation.x = Math.PI / 2; disc.position.y = .9; g.add(disc);
  const f = new THREE.Mesh(new THREE.CircleGeometry(.39, 48), new THREE.MeshStandardMaterial({ roughness: .6, map: tex(512, 512, (c) => {
    c.fillStyle = '#2a2c33'; c.fillRect(0, 0, 512, 512); c.fillStyle = color; c.beginPath(); c.arc(256, 196, 86, 0, 7); c.fill();
    c.beginPath(); c.ellipse(256, 470, 170, 150, 0, Math.PI, 0); c.fill(); c.strokeStyle = '#ffffffcc'; c.lineWidth = 10; c.beginPath(); c.moveTo(226, 360); c.lineTo(226, 430); c.moveTo(286, 360); c.lineTo(286, 430); c.stroke(); }) }));
  f.position.set(0, .9, .037); g.add(f);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(.43, .025, 8, 48), new THREE.MeshBasicMaterial({ color })); ring.position.set(0, .9, .04); g.add(ring);
  const lab = label3d(tag, .9, .2, { size: 70, color: '#cfd3da' }); lab.position.set(0, .36, .05); g.add(lab);
  return cast(g);
}

// Flat text label (always faces +z)
export function label3d(s, w, h, { size = 80, color = '#fff', weight = 700, bg = null, font = DISP } = {}) {
  const pw = 1024, ph = Math.round(1024 * h / w);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false,
    map: tex(pw, ph, (c) => { if (bg) rr(c, 0, 0, pw, ph, ph / 2, bg); txt(c, s, pw / 2, ph / 2 + 4, size, color, weight, 'center', font); }) }));
  return m;
}

// Soft glow sprite / spotlight pool
let GLOW;
export function glowTex() { return GLOW ||= tex(256, 256, (c) => { const r = c.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.35, 'rgba(255,255,255,.35)'); r.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = r; c.fillRect(0, 0, 256, 256); }); }
export function pool(radius, color = '#fff2dc', opacity = .16) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(radius * 2, radius * 2), new THREE.MeshBasicMaterial({ map: glowTex(), color, transparent: true, opacity, depthWrite: false, blending: THREE.AdditiveBlending }));
  m.rotation.x = -Math.PI / 2; m.position.y = .004; return m;
}
export function halo(size, color, opacity = .6) {
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(), color, transparent: true, opacity, depthWrite: false, blending: THREE.AdditiveBlending }));
  s.scale.set(size, size, 1); return s;
}

// V cut-out (official PNG on a plane) with a contact shadow. feetAtBottom => plane base at y=0
export function vcut(texture, hgt = 3, aspect = 1024 / 1536) {
  const g = new THREE.Group();
  const p = new THREE.Mesh(new THREE.PlaneGeometry(hgt * aspect, hgt), new THREE.MeshBasicMaterial({ map: texture, transparent: true, alphaTest: .04 }));
  p.position.y = hgt / 2; g.add(p);
  const sh = new THREE.Mesh(new THREE.CircleGeometry(.62, 32), new THREE.MeshBasicMaterial({ color: 0, transparent: true, opacity: .45, depthWrite: false }));
  sh.rotation.x = -Math.PI / 2; sh.scale.set(1, .32, 1); sh.position.set(0, .006, .05); g.add(sh);
  g.userData.plane = p; return g;
}
