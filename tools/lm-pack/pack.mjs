// Packs each landmark model (data/lm_<name>.json) into data/lm_<name>.mbin, about half the
// download: the same quantized arrays, meshopt-encoded (lossless), then gzipped.
//   cd tools/lm-pack && npm install && node pack.mjs
// File: gzip( "LMB1", u32 header length, header JSON, vertex streams..., index stream ).
// The game decodes it in its loader worker (data/meshopt_decoder.js) and falls back to the
// .json file if anything is missing (old browsers without DecompressionStream).
import { MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
import fs from 'fs'; import path from 'path'; import zlib from 'zlib'; import { fileURLToPath } from 'url';

const DATA = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', '..', 'data');
// [key in the json, bytes per vertex there, stride in the .mbin (meshopt wants a multiple of 4)]
const STREAMS = [['p', 6, 8], ['N', 3, 4], ['u', 4, 4], ['c', 4, 4], ['l', 1, 4]];
await MeshoptEncoder.ready; await MeshoptSimplifier.ready; MeshoptSimplifier.useExperimentalFeatures = true;
const b64 = s => { const b = Buffer.from(s, 'base64'); return new Uint8Array(b.buffer, b.byteOffset, b.length) };
// Lighter versions for far away: only another triangle list over the same points (a few kB).
// Points of one texture layer and facing that share a cell become one, then flat areas are thinned.
const LODS = [.6, 1.6];   // cell in metres: mid distance, far
export function lighter(P, N, L, I, cell) {
  const n = L.length, key = new Map(), cid = new Int32Array(n), sum = [];
  const face = v => { const x = N[v * 3], y = N[v * 3 + 1], z = N[v * 3 + 2], a = Math.abs(x), b = Math.abs(y), c = Math.abs(z); return b > a && b > c ? (y > 0 ? 0 : 1) : a > c ? (x > 0 ? 2 : 3) : (z > 0 ? 4 : 5) };
  for (let v = 0; v < n; v++) {
    const k = [0, 1, 2].map(j => Math.floor(P[v * 3 + j] / cell)).join() + ',' + L[v] + ',' + face(v);
    let c = key.get(k); if (c === undefined) { c = sum.length; key.set(k, c); sum.push([0, 0, 0, 0, -1, 1e9]) }
    cid[v] = c; const s = sum[c]; for (let j = 0; j < 3; j++) s[j] += P[v * 3 + j]; s[3]++;
  }
  for (let v = 0; v < n; v++) { const s = sum[cid[v]]; let d = 0; for (let j = 0; j < 3; j++) d += (P[v * 3 + j] - s[j] / s[3]) ** 2; if (d < s[5]) { s[5] = d; s[4] = v } }
  const out = [], seen = new Set();
  for (let i = 0; i < I.length; i += 3) {
    const [a, b, c] = [0, 1, 2].map(j => sum[cid[I[i + j]]][4]); if (a === b || b === c || a === c) continue;
    const m = Math.min(a, b, c), k = m === a ? a + ',' + b + ',' + c : m === b ? b + ',' + c + ',' + a : c + ',' + a + ',' + b;
    if (!seen.has(k)) { seen.add(k); out.push(a, b, c) }
  }
  return MeshoptSimplifier.simplify(Uint32Array.from(out), P, 3, 0, cell * .4 / MeshoptSimplifier.getScale(P, 3), ['Prune'])[0];
}
let before = 0, after = 0;
for (const f of fs.readdirSync(DATA).filter(f => /^lm_.*\.json$/.test(f)).sort()) {
  const e = JSON.parse(fs.readFileSync(path.join(DATA, f)));
  if (e.w) { console.log('skip (skinned)', f); continue }
  const n = e.n, ib = b64(e.i);
  const I = Uint32Array.from(n > 65535 ? new Uint32Array(ib.buffer, ib.byteOffset, ib.length / 4) : new Uint16Array(ib.buffer, ib.byteOffset, ib.length / 2));
  const [remap, m] = MeshoptEncoder.reorderMesh(I, true, true);   // vertex order that encodes well; I is rewritten
  const parts = [], s = [];
  for (const [k, from, to] of STREAMS) {
    const src = b64(e[k]), out = new Uint8Array(m * to);
    for (let v = 0; v < n; v++) if (remap[v] !== 0xffffffff) out.set(src.subarray(v * from, v * from + from), remap[v] * to);
    const enc = MeshoptEncoder.encodeVertexBuffer(out, m, to);
    parts.push(enc); s.push([k, to, enc.length]);
  }
  const encI = MeshoptEncoder.encodeIndexBuffer(new Uint8Array(I.buffer), I.length, 4);
  const at = (k, C, w, st) => { const src = b64(e[k]), t = new C(src.buffer.slice(src.byteOffset, src.byteOffset + src.length)), o = new C(m * w); for (let v = 0; v < n; v++) if (remap[v] !== 0xffffffff) for (let j = 0; j < w; j++) o[remap[v] * w + j] = t[v * w + j]; return o };
  const P = Float32Array.from(at('p', Int16Array, 3), v => v / (e.q || 50)), N = at('N', Int8Array, 3), L = at('l', Uint8Array, 1), lod = [], encL = [];
  if (I.length > 3000 * 3) for (const c of LODS) { const l = lighter(P, N, L, I, c), x = MeshoptEncoder.encodeIndexBuffer(new Uint8Array(l.buffer, l.byteOffset, l.byteLength), l.length, 4); lod.push([l.length, x.length]); encL.push(Buffer.from(x)) }
  const head = Buffer.from(JSON.stringify({ n: m, ni: I.length, il: encI.length, lod, s, sol: e.sol, lg: e.lg, mat: e.mat, q: e.q || 50, uq: e.uq || 64, x: e.x, z: e.z, h: e.h }));
  const pre = Buffer.alloc(8); pre.write('LMB1', 0, 'latin1'); pre.writeUInt32LE(head.length, 4);
  const gz = zlib.gzipSync(Buffer.concat([pre, head, ...parts.map(p => Buffer.from(p)), Buffer.from(encI), ...encL]), { level: 9 });
  const out = path.join(DATA, f.replace(/\.json$/, '.mbin'));
  fs.writeFileSync(out, gz);
  const was = zlib.gzipSync(fs.readFileSync(path.join(DATA, f)), { level: 9 }).length;
  before += was; after += gz.length;
  console.log(f.padEnd(20), `${(was / 1e3).toFixed(0)} kB gzipped json -> ${(gz.length / 1e3).toFixed(0)} kB`, `triangles ${I.length / 3}` + lod.map(l => ' / ' + l[0] / 3).join(''));
}
console.log(`all: ${(before / 1e6).toFixed(1)} MB -> ${(after / 1e6).toFixed(1)} MB`);

// The detailed rider's body is 32k triangles; phones get a quarter of that (same points, field "il" in the json).
{
  const f = path.join(DATA, 'rider_hero.json'), e = JSON.parse(fs.readFileSync(f)), src = b64(e.p), ib = b64(e.i), n = e.n;
  const P = Float32Array.from(new Int16Array(src.buffer.slice(src.byteOffset, src.byteOffset + src.length))), raw = ib.buffer.slice(ib.byteOffset, ib.byteOffset + ib.length);
  const I = Uint32Array.from(n > 65535 ? new Uint32Array(raw) : new Uint16Array(raw)), l = MeshoptSimplifier.simplify(I, P, 3, Math.floor(I.length / 12) * 3, 1, ['Prune'])[0];
  e.il = Buffer.from((n > 65535 ? l : Uint16Array.from(l)).buffer.slice(0)).toString('base64'); fs.writeFileSync(f, JSON.stringify(e));
  console.log('rider_hero', I.length / 3, '->', l.length / 3, 'triangles');
}
