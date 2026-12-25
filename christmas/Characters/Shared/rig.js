/* Rig: one pose format for both characters, foot and hand IK, soft blending between clips, look-at and hanging bits.
   A pose is a flat object of numbers. Angles in radians, lengths in metres, all relative to the rest pose of the model
   (y up, z forward, L = the character's left = +x). Arm and hand values are written for the left side; the right side is mirrored here. */
const T = window.THREE;
const V = () => new T.Vector3(), Q = () => new T.Quaternion();
export const KEYS = ['x', 'y', 'z', 'rx', 'ry', 'rz', 'sx', 'sy', 'sz', 'cx', 'cy', 'cz', 'nx', 'ny', 'nz', 'hx', 'hy', 'hz', 'jaw'];
/* a = upper arm x,y,z, e = elbow bend, ft = forearm twist, w = wrist x,z, g = grip, th = thumb; hand IK: ix,iy,iz place, iw weight, ip hand pitch
   l = ball of the foot x,y,z from rest, lp = heel lift, lr = foot turn, k = knee outwards, tc = toes */
for (const s of 'LR') for (const k of ['ax', 'ay', 'az', 'e', 'ft', 'wx', 'wz', 'g', 'th', 'ix', 'iy', 'iz', 'iw', 'ip', 'lx', 'ly', 'lz', 'lp', 'lr', 'k', 'tc']) KEYS.push(k + s);
export const zero = () => { const p = {}; for (const k of KEYS) p[k] = 0; return p; };
export const copy = (a, b) => { for (const k of KEYS) a[k] = b[k]; return a; };
export const mix = (out, a, b, t) => { for (const k of KEYS) out[k] = a[k] + (b[k] - a[k]) * t; return out; };
export const clamp = (x, a, b) => x < a ? a : x > b ? b : x;
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
export const noise = (t, s = 0) => Math.sin(t * 1.3 + s) * .5 + Math.sin(t * 2.17 + s * 2.3) * .3 + Math.sin(t * 3.71 + s * 4.1) * .2;
const EASE = { s: x => x * x * (3 - 2 * x), i: x => x * x * x, o: x => 1 - (1 - x) ** 3, l: x => x, b: x => { const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; }, snap: x => x < .5 ? 4 * x * x * x * x * .5 * 4 : 1 - (2 - 2 * x) ** 4 / 2 };

/* Clip from key poses. A key holds only what changes: what it leaves out stays as in the key before. base:1 returns to the base pose. */
export function keyed(dur, keys, o = {}) {
  const base = o.base || {}, full = []; let last = { ...zero(), ...base };
  for (const k of keys) { const f = k.base ? { ...zero(), ...base, ...k } : { ...last, ...k }; full.push(f); last = f; }
  return { dur, loop: !!o.loop, ev: o.ev || [], blend: o.blend === undefined ? .18 : o.blend, hold: !!o.hold, look: o.look === undefined ? .4 : o.look, root: o.root, name: o.name, fn(p, t, a) {
    let i = 0; while (i < full.length - 1 && full[i + 1].t <= t) i++;
    const A = full[i], B = full[Math.min(i + 1, full.length - 1)], u = B.t > A.t ? (EASE[B.e || 's'])(clamp((t - A.t) / (B.t - A.t), 0, 1)) : 1;
    for (const k of KEYS) p[k] = A[k] + (B[k] - A[k]) * u;
    if (o.add) o.add(p, t, a);
  } };
}

const _a = V(), _b = V(), _c = V(), _d = V(), _e = V(), _q = Q(), _q2 = Q(), _q3 = Q(), _m = new T.Matrix4(), UP = new T.Vector3(0, 1, 0);
const eul = new T.Euler();
const frame = (dir, pole, q) => { _c.copy(dir).normalize(); _d.crossVectors(pole, _c).normalize(); _e.crossVectors(_d, _c); _m.makeBasis(_d, _c, _e); return q.setFromRotationMatrix(_m); };

export class Rig {
  constructor(sk, o = {}) {
    this.B = sk.by; this.bones = sk.bones; this.sk = sk; this.o = o; const R = n => sk.by[n].userData.restW;
    this.L = {};
    for (const s of ['L', 'R']) {
      const g = { hip: R('thigh' + s).clone(), knee: R('shin' + s).clone(), ank: R('meta' + s).clone(), ball: R('toe' + s).clone(), sh: R('arm' + s).clone(), el: R('fore' + s).clone(), wr: R('hand' + s).clone() };
      g.th = g.hip.distanceTo(g.knee); g.sn = g.knee.distanceTo(g.ank); g.ua = g.sh.distanceTo(g.el); g.fa = g.el.distanceTo(g.wr); g.off = g.ank.clone().sub(g.ball);
      g.d1 = g.knee.clone().sub(g.hip).normalize(); g.d2 = g.ank.clone().sub(g.knee).normalize(); g.a1 = g.el.clone().sub(g.sh).normalize(); g.a2 = g.wr.clone().sub(g.el).normalize();
      const f = new T.Vector3(0, 0, 1), b = new T.Vector3(0, 0, -1);
      g.q1 = frame(g.d1, f, Q()).invert(); g.q2 = frame(g.d2, f, Q()).invert(); g.p1 = frame(g.a1, b, Q()).invert(); g.p2 = frame(g.a2, b, Q()).invert(); this.L[s] = g;
    }
    this.wq = {}; for (const n in this.B) this.wq[n] = Q();
    this.hang = (o.hang || []).map(h => ({ ...h, q: Q(), v: V(), a: V() }));
  }
  set(n, x, y, z) { const b = this.B[n]; if (b) b.rotation.set(x, y, z, 'YXZ'); }
  /* applies a pose; the model stands at the origin of its own group, heading +z */
  apply(p, dt = 0) {
    const B = this.B, r = B.pelvis.userData.rest;
    B.pelvis.position.set(r.x + p.x, r.y + p.y, r.z + p.z); this.set('pelvis', p.rx, p.ry, p.rz);
    this.set('spine', p.sx, p.sy, p.sz); this.set('chest', p.cx, p.cy, p.cz); this.set('neck', p.nx, p.ny, p.nz); this.set('head', p.hx, p.hy, p.hz); this.set('jaw', p.jaw, 0, 0);
    for (const s of ['L', 'R']) {
      const m = s === 'L' ? 1 : -1;
      this.set('arm' + s, p['ax' + s], m * p['ay' + s], m * p['az' + s]); this.set('fore' + s, -p['e' + s], m * p['ft' + s], 0); this.set('hand' + s, p['wx' + s], 0, m * p['wz' + s]);
      const g = p['g' + s]; this.set('finA' + s, 0, 0, -m * g); this.set('finB' + s, 0, 0, -m * g * 1.05); this.set('thumb' + s, -p['th' + s] * .3, 0, -m * p['th' + s]);
    }
    B.pelvis.updateMatrixWorld(true);
    /* everything below in the space of the model group */
    const par = B.pelvis.parent; this.inv = this.inv || new T.Matrix4(); this.inv.copy(par.matrixWorld).invert(); this.pq = this.pq || Q(); par.getWorldQuaternion(this.pq); const ip = _q3.copy(this.pq).invert().clone();
    const gq = (b, q) => b.getWorldQuaternion(q).premultiply(ip), gp = (b, v) => v.setFromMatrixPosition(b.matrixWorld).applyMatrix4(this.inv);
    const P = this.P = this.P || { a: V(), b: V(), h: V(), k: V(), pole: V(), d: V(), w: V(), q: Q(), q1: Q(), q2: Q(), pp: Q() };
    for (const s of ['L', 'R']) {
      const g = this.L[s], m = s === 'L' ? 1 : -1;
      /* leg: ball of the foot is given, the ankle follows from the heel lift, then knee */
      eul.set(p['lp' + s], m * p['lr' + s], 0, 'YXZ'); P.q.setFromEuler(eul);
      const ball = P.b.set(g.ball.x + m * p['lx' + s], g.ball.y + p['ly' + s], g.ball.z + p['lz' + s]), ank = P.a.copy(g.off).applyQuaternion(P.q).add(ball);
      gp(B['thigh' + s], P.h); P.pole.set(m * (.12 + p['k' + s]), 0, 1); this.two(P.h, ank, g.th, g.sn, P.pole, P.k, P.w);
      gq(B.pelvis, P.pp).invert(); P.d.subVectors(P.k, P.h); frame(P.d, P.pole, P.q1).multiply(g.q1); B['thigh' + s].quaternion.copy(P.pp).multiply(P.q1);
      P.d.subVectors(P.w, P.k); frame(P.d, P.pole, P.q2).multiply(g.q2); B['shin' + s].quaternion.copy(P.q1).invert().multiply(P.q2);
      B['meta' + s].quaternion.copy(P.q2).invert().multiply(P.q);
      eul.set(-p['lp' + s] * (p['ly' + s] > .03 ? .35 : 1) + p['tc' + s], 0, 0); B['toe' + s].quaternion.setFromEuler(eul);
      /* hand on the ground, on a wall or on an enemy */
      const w = p['iw' + s];
      if (w > .002) {
        gp(B['arm' + s], P.h); gp(B['hand' + s], P.a); P.b.set(m * p['ix' + s], p['iy' + s], p['iz' + s]); P.a.lerp(P.b, w);
        P.pole.set(m * .55, -.15, -1); this.two(P.h, P.a, g.ua, g.fa, P.pole, P.k, P.w); gq(B.chest, P.pp).invert();
        P.d.subVectors(P.k, P.h); frame(P.d, P.pole, P.q1).multiply(g.p1); const qa = P.q.copy(P.pp).multiply(P.q1); B['arm' + s].quaternion.slerp(qa, w);
        B['arm' + s].updateMatrixWorld(true); gq(B['arm' + s], P.q1); P.d.subVectors(P.w, P.k); frame(P.d, P.pole, P.q2).multiply(g.p2); P.q.copy(P.q1).invert().multiply(P.q2); B['fore' + s].quaternion.slerp(P.q, w);
        B['fore' + s].updateMatrixWorld(true); gq(B['fore' + s], P.q1).invert(); eul.set(p['ip' + s], 0, m * .0, 'YXZ'); P.q.setFromEuler(eul); P.q2.copy(P.q1).multiply(P.q); B['hand' + s].quaternion.slerp(P.q2, w);
      }
    }
    B.pelvis.updateMatrixWorld(true);
    if (this.hang.length) this.swing(dt, ip);
  }
  /* two joints: a -> target t, lengths l1,l2, knee towards pole. k = joint, w = reached end */
  two(a, t, l1, l2, pole, k, w) {
    _a.subVectors(t, a); let d = _a.length(); const mx = (l1 + l2) * .9985, mn = Math.abs(l1 - l2) + .03; const D = clamp(d, mn, mx); _a.multiplyScalar(1 / (d || 1)); w.copy(a).addScaledVector(_a, D);
    const x = (l1 * l1 - l2 * l2 + D * D) / (2 * D), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)); _b.copy(pole).addScaledVector(_a, -pole.dot(_a)).normalize(); k.copy(a).addScaledVector(_a, x).addScaledVector(_b, h);
  }
  /* beard and hat tail: hang down and lag behind */
  swing(dt, ip) {
    if (dt > .05) dt = .05;
    for (const h of this.hang) {
      const b = this.B[h.bone], par = b.parent; par.getWorldQuaternion(_q); _q2.copy(_q).invert(); _a.set(0, -1, 0).applyQuaternion(_q2); /* down as the parent sees it */
      const tx = clamp(Math.atan2(-_a.z, -_a.y) * h.k, h.lo, h.hi), tz = clamp(Math.atan2(_a.x, -_a.y) * h.k, -.5, .5);
      b.getWorldPosition(_b); if (!h.last) { h.last = _b.clone(); h.lv = V(); }
      if (dt > 0) { _c.subVectors(_b, h.last).multiplyScalar(1 / dt); if (_c.length() > 14) _c.set(0, 0, 0); _d.subVectors(_c, h.lv); h.lv.copy(_c); h.last.copy(_b); _d.applyQuaternion(_q2); const f = h.f || 46, dm = h.d || 7;
        h.v.x += (-f * (h.a.x - tx) - dm * h.v.x) * dt + clamp(_d.z, -3, 3) * (h.m || .5); h.v.z += (-f * (h.a.z - tz) - dm * h.v.z) * dt - clamp(_d.x, -3, 3) * (h.m || .5); h.a.x = clamp(h.a.x + h.v.x * dt, h.lo - .15, h.hi + .15); h.a.z = clamp(h.a.z + h.v.z * dt, -.7, .7); }
      else { h.a.set(tx, 0, tz); h.v.set(0, 0, 0); }
      b.rotation.set(h.a.x, 0, h.a.z); b.updateMatrixWorld(true);
    }
  }
}

/* Plays clips on a rig: every change of clip starts from the pose shown now, so nothing jumps. */
export class Animator {
  constructor(rig, clips, base, first) {
    this.rig = rig; this.clips = clips; this.out = zero(); this.cur = zero(); this.from = zero(); this.base = { ...zero(), ...base }; this.name = first; this.t = 0; this.k = 1; this.bl = .2; this.rate = 1; this.on = () => {}; this.phase = 0; this.speed = 0; this.turn = 0;
    this.look = null; this.ly = 0; this.lx = 0; this.lw = 1; this.kick = V(); this.kv = V(); this.time = Math.random() * 20; this.tired = 0; copy(this.out, this.base); copy(this.from, this.base); this.done = false;
  }
  get clip() { return this.clips[this.name]; }
  play(n, o = {}) {
    if (!this.clips[n]) throw new Error('clip ' + n);
    if (this.name === n && !o.restart && this.clip.loop) { if (o.rate) this.rate = o.rate; return; }
    copy(this.from, this.out); this.name = n; this.n = (this.n || 0) + 1; this.t = o.at || 0; this.k = 0; this.bl = o.blend === undefined ? this.clip.blend : o.blend; this.rate = o.rate || 1; this.done = false;
  }
  hit(x, z, f = 1) { this.kv.x += z * 5 * f; this.kv.z -= x * 5 * f; }   /* a blow from outside shakes the upper body, whatever clip runs */
  update(dt) {
    const c = this.clip, t0 = this.t; this.time += dt; this.t += dt * this.rate;
    if (c.loop) { while (c.dur && this.t >= c.dur) this.t -= c.dur; } else if (this.t >= c.dur) { this.t = c.dur; if (!this.done) { this.done = true; } }
    if (!c.phase) for (const [at, e, v] of c.ev || []) if ((t0 <= at && this.t > at) || (c.loop && this.t < t0 && (at >= t0 || at < this.t))) this.on(e, v);
    copy(this.cur, this.base); c.fn(this.cur, this.t, this, dt);
    this.k = this.bl > 0 ? Math.min(1, this.k + dt / this.bl) : 1; const w = this.k * this.k * (3 - 2 * this.k);
    mix(this.out, this.from, this.cur, w);
    const p = this.pose = this.pose || zero(); copy(p, this.out);
    /* blow */
    for (const a of ['x', 'z']) { this.kv[a] += (-70 * this.kick[a] - 9 * this.kv[a]) * dt; this.kick[a] += this.kv[a] * dt; }
    p.cx += this.kick.x * .45; p.sx += this.kick.x * .3; p.nx += this.kick.x * .5; p.cz += this.kick.z * .45; p.sz += this.kick.z * .3; p.hz += this.kick.z * .5;
    /* look at a point given in the space of the model */
    let ty = 0, tx = 0; const lk = c.look === undefined ? 1 : c.look;
    if (this.look) { const L = this.rig.o; ty = clamp(Math.atan2(this.look.x, Math.max(.05, this.look.z)), -1.25, 1.25) * lk; if (this.look.z < 0) ty = Math.sign(this.look.x) * 1.2 * lk; tx = clamp(-Math.atan2(this.look.y - L.eye, Math.hypot(this.look.x, this.look.z)), -.6, .75) * lk; }
    const q = 1 - Math.exp(-dt * (this.rig.o.lookSpeed || 6)); this.ly += (ty - this.ly) * q; this.lx += (tx - this.lx) * q;
    p.ny += this.ly * .4; p.hy += this.ly * .45; p.cy += this.ly * .12; p.nx += this.lx * .4; p.hx += this.lx * .5;
    this.rig.apply(p, dt);
  }
}

/* One foot of a walk: ph 0..1, on the ground for the first part (duty), then swings forward. Returns z -.5..+.5 of the stride and lift 0..1 */
export function foot(ph, duty) { ph -= Math.floor(ph); if (ph < duty) return { z: .5 - ph / duty, l: 0, s: ph / duty, g: 1 }; const u = (ph - duty) / (1 - duty); return { z: -.5 + (u * u * (3 - 2 * u)), l: Math.sin(Math.PI * u ** .85), s: u, g: 0 }; }
