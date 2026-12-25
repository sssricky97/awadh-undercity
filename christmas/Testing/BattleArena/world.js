/* The neutral test ground: grey floor, a few plain blocks. Offers the characters the only four things they need from a map. */
import { coverMaterial } from '../../Effects/Snowfall/snow.js';
const T = window.THREE;
export const SIZE = 26;
/* x, z, width, depth, height */
const BLOCKS = [[-11, -9, 5, 4, 3.6], [10.5, -11, 4, 4, 2.4], [12.5, 6, 3, 5, 3.6], [-13, 8, 4, 3, 2.4], [-4.5, -14.5, 1, 1, 4.6], [3.5, -15.5, 1, 1, 4.6], [0, 13.5, 4.5, 1, 1.1], [-6.5, 14, 1.4, 1.4, 1.1]];
export const SPAWN = { krampus: [0, -8.5, 0], santa: [1.6, 3.2, Math.PI], player: [-2.4, 6.6, Math.PI], people: [[4.6, 11.2, Math.PI], [-3.4, 11.6, Math.PI]] };
export function makeWorld(scene) {
  const tex = (f, rep) => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'); f(x); const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(rep, rep); t.encoding = T.sRGBEncoding; t.anisotropy = 8; return t; };
  const grit = (x, a, b, n) => { x.fillStyle = a; x.fillRect(0, 0, 512, 512); for (let i = 0; i < n; i++) { x.fillStyle = `rgba(${b},${Math.random() * .10})`; const r = Math.random() ** 3 * 26 + .6; x.beginPath(); x.arc(Math.random() * 512, Math.random() * 512, r, 0, 7); x.fill(); } };
  const ft = tex(x => { grit(x, '#5a5c60', '44,46,50', 700); x.strokeStyle = 'rgba(32,34,38,.55)'; x.lineWidth = 3; x.strokeRect(0, 0, 512, 512); x.strokeStyle = 'rgba(32,34,38,.22)'; x.lineWidth = 1.5; x.beginPath(); x.moveTo(256, 0); x.lineTo(256, 512); x.moveTo(0, 256); x.lineTo(512, 256); x.stroke(); }, SIZE), bt = tex(x => grit(x, '#73757a', '60,62,66', 500), 2);
  const fm = coverMaterial(new T.MeshStandardMaterial({ map: ft, roughness: .93 })), bm = coverMaterial(new T.MeshStandardMaterial({ map: bt, roughness: .9 }));
  const fl = new T.Mesh(new T.PlaneGeometry(SIZE * 2, SIZE * 2), fm); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; scene.add(fl);
  const out = new T.Mesh(new T.RingGeometry(SIZE, 160, 48, 1), coverMaterial(new T.MeshStandardMaterial({ color: 0x2b2d31, roughness: 1 }), { amount: .7 })); out.rotation.x = -Math.PI / 2; out.position.y = -.06; scene.add(out);
  for (const [x, z, w, d, h] of BLOCKS) { const m = new T.Mesh(new T.BoxGeometry(w, h, d), bm); m.position.set(x, h / 2, z); m.castShadow = m.receiveShadow = true; scene.add(m); }
  const e = SIZE - .3, rail = new T.InstancedMesh(new T.BoxGeometry(.3, .7, .3), bm, 72); const M = new T.Matrix4(); for (let i = 0; i < 72; i++) { const s = i % 4, u = ((i >> 2) / 17 - .5) * 2 * e; M.setPosition(s < 2 ? u : (s === 2 ? -e : e), .35, s < 2 ? (s ? -e : e) : u); rail.setMatrixAt(i, M); } rail.castShadow = true; scene.add(rail);
  const mark = (p, c) => { const m = new T.Mesh(new T.RingGeometry(.9, 1.02, 48), new T.MeshBasicMaterial({ color: c, transparent: true, opacity: .5, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.set(p[0], .015, p[1]); scene.add(m); return m; }; const marks = [mark(SPAWN.krampus, 0xb02018), mark(SPAWN.santa, 0xd8a040), mark(SPAWN.player, 0x4098d0)];
  const W = { marks, floor: fl,
    ground(x, z, y) { let g = 0; for (const [a, b, w, d, h] of BLOCKS) if (Math.abs(x - a) < w / 2 && Math.abs(z - b) < d / 2 && h <= y + .7 && h > g) g = h; return g; },
    push(p, r, y) { let hit = null; for (const [a, b, w, d, h] of BLOCKS) { if (y > h - .5) continue; const dx = p.x - a, dz = p.z - b, ox = w / 2 + r - Math.abs(dx), oz = d / 2 + r - Math.abs(dz); if (ox > 0 && oz > 0) { if (ox < oz) { p.x += Math.sign(dx || 1) * ox; hit = [Math.sign(dx || 1), 0]; } else { p.z += Math.sign(dz || 1) * oz; hit = [0, Math.sign(dz || 1)]; } } } const L = SIZE - .6 - r; if (Math.abs(p.x) > L) { p.x = Math.sign(p.x) * L; hit = [-Math.sign(p.x), 0]; } if (Math.abs(p.z) > L) { p.z = Math.sign(p.z) * L; hit = [0, -Math.sign(p.z)]; } return hit; },
    free(x, z, r) { if (Math.abs(x) > SIZE - 1.6 || Math.abs(z) > SIZE - 1.6) return false; return !BLOCKS.some(([a, b, w, d]) => Math.abs(x - a) < w / 2 + r && Math.abs(z - b) < d / 2 + r); },
    clear(a, b) { const d = b.clone().sub(a), l = d.length(), n = Math.ceil(l / .3); for (let i = 1; i <= n; i++) { const p = a.clone().addScaledVector(d, i / n); for (const [x, z, w, e, h] of BLOCKS) if (p.y < h + .2 && Math.abs(p.x - x) < w / 2 + .25 && Math.abs(p.z - z) < e / 2 + .25) return (i - 1) / n; } return 1; },
    perches: BLOCKS.slice(0, 4).map(([x, z, w, d, h]) => { const sx = Math.abs(x) > Math.abs(z), s = -Math.sign(sx ? x : z), fx = sx ? x + s * (w / 2 + .46) : x, fz = sx ? z : z + s * (d / 2 + .46); return { x: sx ? x + s * (w / 2 - .75) : x, z: sx ? z : z + s * (d / 2 - .75), y: h, face: [fx, fz, Math.atan2(sx ? -s : 0, sx ? 0 : -s)] }; }) };
  return W;
}
