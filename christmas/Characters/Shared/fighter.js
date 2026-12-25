/* A fighter: model, rig, movement on the ground, health, hit volumes and strikes. The map is only known through `world`:
   world.ground(x, z, y)  height of the floor under a point that is at height y
   world.push(pos, r, y)  moves pos out of walls, returns the wall normal or null
   so the same characters can stand in the test arena now and in any map later. */
import { readGLB, makeSkeleton } from './glb.js';
import { skinMaterial, hairMaterial, fadeAll, hurtAll, frostAll } from './materials.js';
import { Rig, Animator, clamp, copy } from './rig.js';
const T = window.THREE, V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
const store = {};
export const load = url => store[url] || (store[url] = readGLB(url));
export const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
const _1 = V(), _2 = V(), _3 = V(), _4 = V();
/* distance from point p to the line piece a-b */
export function segDist(p, a, b, out) { _3.subVectors(b, a); const u = clamp(_4.subVectors(p, a).dot(_3) / (_3.lengthSq() || 1), 0, 1); _4.copy(a).addScaledVector(_3, u); if (out) out.copy(_4); return _4.distanceTo(p); }

export class Fighter {
  constructor(o) {
    Object.assign(this, { name: '', hp: 100, r: .5, turnRate: 4, accel: 10, parts: [], poise: 30, team: 0 }, o); this.max = this.hp; this.group = new T.Group(); this.group.name = o.name; this.pos = V(); this.vel = V(); this.want = V(); this.yaw = 0; this.wantYaw = null; this.vy = 0; this.y = 0; this.fly = null; this.alive = true; this.gone = 0; this.shock = 0; this.red = 0; this.strikes = []; this.cb = {}; this.mats = []; this.t = 0; this.shake = 0;
  }
  async build(url, clips, base, first, rigOpt, tier) {
    const D = await load(url), K = makeSkeleton(D); this.K = K; this.group.add(K.bones[0]); this.meshes = {};
    for (const k in D.geos) {
      const q = D.geos[k], hair = /fur|hair/.test(k), eyes = /eyes/.test(k), m = eyes ? new T.MeshBasicMaterial({ color: 0xffe9b8, toneMapped: false, fog: false }) : hair ? hairMaterial(D.tex, q.mat, { msaa: tier.msaa }) : skinMaterial(D.tex, q.mat, { metal: this.metal, plain: tier.plain });
      const s = new T.SkinnedMesh(q.geo, m); s.name = k; s.bind(K.skeleton, new T.Matrix4()); s.frustumCulled = false; s.castShadow = !eyes && (!hair || tier.furShadow); s.receiveShadow = !eyes; this.group.add(s); this.meshes[k] = s; if (!eyes) this.mats.push(m);
      if (hair) { s.geometry = q.geo.clone(); s.geometry.setIndex(q.geo.index); s.geometry.attributes = q.geo.attributes; this.fur = s; this.furN = q.geo.index.count; }
    }
    this.detail(tier.fur); this.finish(K, clips, base, first, rigOpt); return this;
  }
  finish(K, clips, base, first, rigOpt) { this.rig = new Rig(K, rigOpt); this.an = new Animator(this.rig, clips, base, first); this.an.on = (e, v) => this.event(e, v); this.eye = rigOpt.eye; this.sphere = this.parts.map(() => [V(), V()]); }
  /* share of the hair cards that is drawn; thinner coats get no bald spots because the cards are stored in random order */
  detail(k) { if (this.fur) this.fur.geometry.setDrawRange(0, Math.floor(this.furN * k / 6) * 6); }
  on(e, f) { (this.cb[e] = this.cb[e] || []).push(f); return this; }
  fire(e, v) { for (const f of this.cb[e] || []) f(v, this); for (const f of this.cb['*'] || []) f(e, v, this); }
  event(e, v) { if (e === 'hit') this.strikes.push({ ...v, t: .10, seen: new Set() }); this.fire(e, v); }
  place(x, z, yaw = this.yaw, y) { this.pos.set(x, 0, z); this.yaw = yaw; this.y = y === undefined ? 0 : y; this.vel.set(0, 0, 0); this.want.set(0, 0, 0); this.vy = 0; this.fly = null; this.sync(); return this; }
  sync() { this.group.position.set(this.pos.x, this.y, this.pos.z); this.group.rotation.y = this.yaw; }
  fwd(out = _1) { return out.set(Math.sin(this.yaw), 0, Math.cos(this.yaw)); }
  dist(o) { return Math.hypot(o.pos.x - this.pos.x, o.pos.z - this.pos.z); }
  yawTo(o) { return Math.atan2(o.pos.x - this.pos.x, o.pos.z - this.pos.z); }
  facing(o) { return Math.abs(wrap(this.yawTo(o) - this.yaw)); }
  face(o) { this.wantYaw = this.yawTo(o); }
  go(dir, v) { this.want.copy(dir).setY(0); const l = this.want.length(); if (l > 0) this.want.multiplyScalar(v / l); }
  stop() { this.want.set(0, 0, 0); }
  /* flight from here to a place, over in d seconds */
  leapTo(x, y, z, d) { this.fly = { a: V(this.pos.x, this.y, this.pos.z), b: V(x, y, z), t: 0, d, h: Math.max(1.1, Math.max(0, y - this.y) * .45 + 1.2) }; }
  bone(n, out = V()) { return out.setFromMatrixPosition(this.K.by[n].matrixWorld); }
  hand(h) { return h === 'G' ? [this.fwd(V()).multiplyScalar(1.3).add(this.pos).setY(this.y + .3)] : (h === 'B' ? ['L', 'R'] : [h]).map(s => { const a = this.bone('hand' + s), f = this.K.by['finB' + s] ? this.bone('finB' + s) : a; return a.lerp(f, .8); }); }
  /* where the target is, as the model sees it */
  lookAt(o) { if (!o) { this.an.look = null; return; } const p = o.isVector3 ? _2.copy(o) : _2.set(o.pos.x, o.y + (o.eye || 1.6) * .92, o.pos.z); p.sub(this.group.position); const c = Math.cos(-this.yaw), s = Math.sin(-this.yaw); this.an.look = (this.an.look || V()).set(p.x * c + p.z * s, p.y, -p.x * s + p.z * c); }
  volumes() { this.parts.forEach((p, i) => { const [a, b] = this.sphere[i]; this.bone(p[0], a); if (p[1]) this.bone(p[1], b); else b.copy(a); if (p[4]) { this.K.by[p[1] || p[0]].getWorldQuaternion(this._q || (this._q = new T.Quaternion())); b.add(_2.set(...p[4]).applyQuaternion(this._q)); } }); return this.sphere; }
  /* returns the struck part or null */
  touched(p, r) { this.volumes(); let best = null, bd = 1e9; this.parts.forEach((q, i) => { const d = segDist(p, this.sphere[i][0], this.sphere[i][1], _1) - q[2] - r; if (d < 0 && d < bd) { bd = d; best = { part: q, at: _1.clone() }; } }); return best; }
  /* strikes of this fighter against a list of others */
  strike(dt, foes) {
    for (const s of this.strikes) { s.t -= dt; const hs = this.hand(s.hand);
      for (const f of foes) { if (s.seen.has(f) || !f.alive || f.gone > .5 || f === this) continue; for (const h of hs) { let k = null; if (s.ground) { const d = Math.hypot(f.pos.x - h.x, f.pos.z - h.z); if (d < s.r && f.y < this.y + .7) k = { part: ['ground', '', 0, 1 - .6 * d / s.r], at: V(f.pos.x, f.y + .3, f.pos.z) }; } else k = f.touched(h, s.r); if (k) { s.seen.add(f); const n = V(f.pos.x - this.pos.x, 0, f.pos.z - this.pos.z).normalize(); f.damage(s.dmg * (k.part[3] || 1) * (this.power || 1), n, s, this, k.at); break; } } } }
    this.strikes = this.strikes.filter(s => s.t > 0);
  }
  damage(n, dir, s, from, at) {
    if (!this.alive) return 0; if (this.guard) n = this.guard(n, dir, s, from); if (n <= 0) { this.fire('blocked', { from, at, s }); return 0; }
    this.hp = Math.max(0, this.hp - n); this.red = 1; this.shock += n * (s && s.heavy ? 1.6 : 1); const c = Math.cos(-this.yaw), q = Math.sin(-this.yaw); this.an.hit(dir.x * c + dir.z * q, -dir.x * q + dir.z * c, clamp(n / 12, .3, 1.6)); if (s && s.push) { this.vel.x += dir.x * s.push * (this.light || 1); this.vel.z += dir.z * s.push * (this.light || 1); }
    this.fire('damage', { n, from, at, dir, s }); if (this.hp <= 0) this.die(from); else if (this.onHurt) this.onHurt(n, dir, s, from); return n;
  }
  die() { this.alive = false; }
  update(dt, world) {
    this.t += dt; if (this.think) this.think(dt, world); const an = this.an;
    if (this.wantYaw !== null) { const d = wrap(this.wantYaw - this.yaw), m = this.turnRate * dt; this.turning = d; this.yaw = wrap(this.yaw + clamp(d * Math.min(1, dt * 9), -m, m)); }
    if (this.fly) { const f = this.fly; f.t += dt; const u = Math.min(1, f.t / f.d), ox = this.pos.x, oz = this.pos.z; this.pos.set(f.a.x + (f.b.x - f.a.x) * u, 0, f.a.z + (f.b.z - f.a.z) * u); this.y = f.a.y + (f.b.y - f.a.y) * u + f.h * 4 * u * (1 - u); if (u >= 1) { this.fly = null; this.y = f.b.y; this.vel.set((this.pos.x - ox) / dt, 0, (this.pos.z - oz) / dt).multiplyScalar(.12); this.vy = 0; this.fire('touchdown'); if (this.landed) this.landed(); } }
    else if (!this.fixed) {
      const k = 1 - Math.exp(-dt * this.accel); this.vel.x += (this.want.x - this.vel.x) * k; this.vel.z += (this.want.z - this.vel.z) * k; this.pos.x += this.vel.x * dt; this.pos.z += this.vel.z * dt; this.wall = world.push(this.pos, this.r, this.y);
      const g = world.ground(this.pos.x, this.pos.z, this.y); if (this.y > g + .02) { this.vy -= 17 * dt; this.y = Math.max(g, this.y + this.vy * dt); if (this.y <= g) { if (this.vy < -5) { this.fire('touchdown'); if (this.landed) this.landed(); } this.vy = 0; } } else { this.y += (g - this.y) * Math.min(1, dt * 14); this.vy = 0; }
    }
    this.sync(); an.speed = this.slip !== undefined ? this.slip : Math.hypot(this.vel.x, this.vel.z); an.turn = this.turning || 0; an.update(dt);
    if (an.done && an.clip.root && !an.rooted) { an.rooted = an.name; const d = an.clip.root; this.pos.addScaledVector(this.fwd(), -d); for (const p of [an.out, an.from]) { p.z += d; p.lzL += d; p.lzR += d; } this.sync(); this.rig.hang.forEach(h => { h.last = null; }); an.play(this.rest || 'idle', { blend: .45 }); } else if (!an.done) an.rooted = null;
    this.shock = Math.max(0, this.shock - dt * this.poise * .35); if (this.red > 0) { this.red = Math.max(0, this.red - dt * 3.2); hurtAll(this.mats, this.red); }
  }
  fade(k) { this.gone = k; fadeAll(this.mats, k); this.group.visible = k < .995; for (const n in this.meshes || {}) this.meshes[n].castShadow = k < .5 && this.meshes[n].material.isMeshStandardMaterial && (this.meshes[n] !== this.fur || this.furSh !== false); }
  frost(k) { frostAll(this.mats, k); }
  show(on) { if (on && !this.hb) { this.hb = new T.Group(); const mt = new T.MeshBasicMaterial({ color: this.team ? 0xff5040 : 0x50d0ff, wireframe: true, transparent: true, opacity: .55, depthTest: false }); this.hbm = this.parts.map(p => { const m = new T.Mesh(new T.CapsuleGeometry(1, 1, 3, 10), mt); m.userData.r = p[2]; m.renderOrder = 9; this.hb.add(m); return m; }); this.group.parent.add(this.hb); } if (this.hb) this.hb.visible = on; this.hbOn = on; }
  drawVolumes() { if (!this.hbOn) return; this.volumes(); this.hbm.forEach((m, i) => { const [a, b] = this.sphere[i], r = this.parts[i][2], l = a.distanceTo(b); m.position.addVectors(a, b).multiplyScalar(.5); m.scale.set(r, l > .02 ? (l + 2 * r) / 3 : r / 1.5, r); if (l > .02) m.quaternion.setFromUnitVectors(_1.set(0, 1, 0), _2.subVectors(b, a).normalize()); }); this.hb.visible = this.gone < .5; }
}
