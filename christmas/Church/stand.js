/* The motorbike stand on the road in front of the church: along the kerb on both sides of the gate, nothing of it in the yard. Every roof, every bike, the board and the ticket table is a piece of its own: what a Krampus
   steps on, lands on or strikes flies off, falls and stays lying in the snow until the next game. Metres as in church.js. */
import { BAYS, BIKES } from './places.js';

const HW = 3.35, HD = 2.65, TURN = -Math.atan(.165) /* the way of the kerb */, AX0 = -46, AX1 = 41, AZ0 = 72, AZ1 = 94;

export function makeStand(A, C, geo, low) {
  const { T, scene, coarse, rnd, rr, clamp } = A, FH = C.FH, G = [], nB = low ? 40 : coarse ? 56 : 999, list = BIKES.filter((b, i) => i < nB);
  const M = new T.Matrix4(), S1 = new T.Vector3(1, 1, 1), v = new T.Vector3(), q = new T.Quaternion(), e = new T.Euler(0, 0, 0, 'YXZ'), col = new T.Color();
  const PAINT = [0xffffff, 0xffb8b0, 0xb8ccff, 0xffffff, 0xd8d8d8, 0xffd9a0, 0xc0ffd8, 0xffffff], BK = ['moto2', 'moto1', 'scoot2', 'scoot1'];
  /* one piece: where it stood, how it lies later; pv = height of its middle, k = 0 roof, 1 bike, 2 board, 3 table */
  const L = [], piece = (k, m, i, x, z, yaw, lean, pv, hw, hd) => { const w = C.W(x, z), o = { k, m, i, lx: x, lz: z, x0: w[0], z0: w[1], y0: (k === 1 ? .1 : .04), yaw: FH + yaw, lean, pv, hw, hd, s: 0, p: new T.Vector3(), q: new T.Quaternion(), v: new T.Vector3(), a: new T.Vector3(), w: 0, end: new T.Quaternion(), ey: 0, t: 0 }; L.push(o); home(o); return o; };
  const put = o => { v.set(0, -o.pv, 0).applyQuaternion(o.q).add(o.p); M.compose(v, o.q, S1); o.m.setMatrixAt(o.i, M); o.m.instanceMatrix.needsUpdate = true; };
  function home(o) { o.s = 0; o.p.set(o.x0, o.y0 + o.pv, o.z0); o.q.setFromEuler(e.set(0, o.yaw, o.lean)); put(o); }
  const inst = (g, n) => { const m = new T.InstancedMesh(g, A.MATL, n); m.castShadow = !coarse; m.receiveShadow = true; m.frustumCulled = false; m.visible = false; scene.add(m); G.push(m); return m; };
  const mb = inst(geo.bay, BAYS.length); BAYS.forEach((b, i) => piece(0, mb, i, b[0], b[1], TURN, 0, 2, HW, HD));
  piece(2, inst(geo.sign, 1), 0, 35.2, 87.9, TURN, 0, 3, 4.8, .5); piece(3, inst(geo.tick, 1), 0, 31.6, 88.6, TURN, 0, .6, .9, .6);
  let on = false, bikes = 0, act = 0, snd = 0;
  function park() { if (bikes || !A.PO.moto2_B) return; bikes = 1; BK.forEach((k, j) => { const Q = list.filter(b => b[3] === j); if (!Q.length) return; const m = A.pool(A.PO[k + '_B'].geometry, Q.length, !coarse, A.MATIP); m.count = Q.length; m.visible = on; m.frustumCulled = false; G.push(m); Q.forEach((b, i) => { piece(1, m, i, b[0], b[1], b[2], .11, .5, .4, .9); m.setColorAt(i, col.set(PAINT[b[4]]).multiplyScalar(A.tod() === 'raat' ? 4.5 : 1)); }); m.instanceColor.needsUpdate = true; }); }

  /* off it goes: dx, dz is the way of the blow (world), f its strength */
  function fling(o, dx, dz, f) {
    if (o.s === 1) return; const l = Math.hypot(dx, dz) || 1, big = o.k !== 1 && o.k !== 3; f *= big ? .75 : 1; o.s = 1; o.t = 0; act = 1;
    o.v.set(dx / l * f * rr(.7, 1.1) + rr(-2, 2), f * (big ? rr(.6, .85) : rr(.55, 1)), dz / l * f * rr(.7, 1.1) + rr(-2, 2)); o.a.set(dz / l, rr(-.5, .5), -dx / l).normalize(); o.w = big ? rr(1.6, 3) : rr(4, 9);
    const y = o.yaw + rr(-1.2, 1.2), r = rnd(); if (o.k === 1) { o.end.setFromEuler(e.set(rr(-.06, .06), y, rnd() < .5 ? 1.38 : -1.38)); o.ey = .34; } else if (o.k === 3) { o.end.setFromEuler(e.set(1.5, y, 0)); o.ey = .4; } else if (o.k === 2) { o.end.setFromEuler(e.set(r < .5 ? 1.52 : -1.52, y, 0)); o.ey = .35; }
    else if (r < .5) { o.end.setFromEuler(e.set(.08, y, Math.PI - .05)); o.ey = 1.85; } else if (r < .92) { o.end.setFromEuler(e.set(.42, y, .12)); o.ey = 1.0; } else { o.end.setFromEuler(e.set(1.52, y, .1)); o.ey = 4.1; }
    if (o.k === 0) C.top.cut && C.top.cut(o.i, 0);
  }
  /* a blow at x, z (local) with radius r: roofs whose edge it reaches, bikes inside it */
  function blow(x, z, r, f, wx, wz, gx = 0, gz = 0) {
    if (x < AX0 - r || x > AX1 + r || z < AZ0 - r || z > AZ1 + r) return 0; let n = 0, roof = 0;
    for (const o of L) { if (o.s === 1) continue; if (o.s === 2 && (o.k !== 1 || f < 11)) continue; const lie = o.s === 2, dx = lie ? o.p.x - wx : 0, dz = lie ? o.p.z - wz : 0, d = lie ? Math.hypot(dx, dz) : Math.hypot(Math.max(0, Math.abs(x - o.lx) - o.hw), Math.max(0, Math.abs(z - o.lz) - o.hd)); if (d > (o.k === 0 ? r * .5 : r)) continue; let ax = o.p.x - wx, az = o.p.z - wz; const l = Math.hypot(ax, az) || 1; ax = ax / l + gx * 1.4; az = az / l + gz * 1.4; fling(o, ax, az, f * clamp(1.15 - d / r * .5, .5, 1.1)); n++; if (o.k !== 1) roof++; }
    if (n) { const k = clamp(1.25 - Math.hypot(wx - A.cam.position.x, wz - A.cam.position.z) / 150, .1, 1); if (snd <= 0) { snd = .22; A.devSnd('crash', (roof ? 1 : .55) * k, rr(.8, 1.2), 2600, 0); if (roof) A.devSnd('boom', .5 * k, .9, 1200, .05); A.quake((roof ? .5 : .2) * k); } A.tnDust(wx, .2, wz, 5, coarse ? 4 : 9); }
    return n;
  }
  const hand = (g, h, s) => { if (h.y < 4.6) { const a = h.x - 0, b = h.z - 0; blow(LX(a, b), LZ(a, b), .5 + s * .09, 12 + s, a, b, Math.sin(g.h) * .5, Math.cos(g.h) * .5); } };
  const FS = Math.sin(FH), FC = Math.cos(FH), LX = (X, Z) => (X - C.OX) * FC - (Z - C.OZ) * FS, LZ = (X, Z) => (X - C.OX) * FS + (Z - C.OZ) * FC;
  /* a giant that walks, stands or reaches through the stand */
  function giant(g, s, foot) { if (g.y > 3.4) { if (g.y > 9) return; } const x = LX(g.x, g.z), z = LZ(g.x, g.z); if (x < AX0 - 9 || x > AX1 + 9 || z < AZ0 - 9 || z > AZ1 + 9) return; if (g.y < 3.4) blow(x, z, foot, 8 + s * .9, g.x, g.z, Math.sin(g.h) * .7, Math.cos(g.h) * .7); if (g.fL) { hand(g, g.fL, s); hand(g, g.fR, s); } }

  function step(dt) {
    if (!on) return; if (snd > 0) snd -= dt; if (!A.TN.xm) return;
    for (const g of A.TN.L) if (g.kx && !g.off && !g.kx.host && g.kx.state !== 'menu') giant(g, g.kx.s, .8 + g.kx.s * .24);
    if (!act) return; act = 0;
    for (const o of L) { if (o.s !== 1) continue; act = 1; o.t += dt; o.v.y -= 24 * dt; if (o.k === 0) { /* nothing lands on the way through the gate */ const u = LX(o.p.x, o.p.z), n = o.v.x * FC - o.v.z * FS; if (Math.abs(u) < 12.8 && n * u < 0) { o.v.x -= n * FC; o.v.z += n * FS; } } o.p.addScaledVector(o.v, dt); if (o.w > .01 && !o.g) { q.setFromAxisAngle(o.a, o.w * dt); o.q.premultiply(q); }
      if (o.p.y <= o.ey + (o.g ? 0 : .5) && o.v.y < 0) { if (!o.g) { o.g = 1; if (o.k !== 1 && snd <= 0) { snd = .2; const k = clamp(1.2 - Math.hypot(o.p.x - A.cam.position.x, o.p.z - A.cam.position.z) / 120, 0, 1); if (k) A.devSnd('crash', .7 * k, .7, 1800, 0); } A.puff(o.p.x, .4, o.p.z, 0, 1, 0, .8, o.k === 1 ? 1 : 3, o.k === 1 ? 2 : 5, 1.2, .5); } o.p.y = Math.max(o.p.y, o.ey); o.v.y = o.v.y < -5 ? -o.v.y * .22 : 0; }
      if (o.g) { o.v.x *= Math.exp(-3.4 * dt); o.v.z *= Math.exp(-3.4 * dt); o.q.slerp(o.end, 1 - Math.exp(-9 * dt)); o.p.y += (o.ey - o.p.y) * Math.min(1, dt * 6) * (o.v.y ? 0 : 1); o.r = (o.r || 0) + dt; if (o.r > 1.3) { o.s = 2; o.g = 0; o.r = 0; o.p.y = o.ey; o.q.copy(o.end); } }
      put(o); }
  }
  return { L, step, blow, giant,
    show(k) { on = !!k; for (const m of G) m.visible = on; if (on) park(); }, park,
    reset() { act = 0; for (const o of L) { o.g = 0; o.r = 0; if (o.s) home(o); } C.top.cut && C.top.cut(-1, 1); },
    /* one of them came down here */
    land(X, Z, r) { return on ? blow(LX(X, Z), LZ(X, Z), r, 17, X, Z) : 0; },
    count: () => L.filter(o => o.s).length };
}
