/* Krampus: the villain. Model, hit volumes and mind. */
import { Fighter, wrap } from '../Shared/fighter.js';
import { CLIPS, BASE } from '../../Animations/Krampus/clips.js';
import { clamp } from '../Shared/rig.js';
const T = window.THREE, R = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a), pick = o => { let s = 0; for (const k in o) s += o[k]; let r = Math.random() * s; for (const k in o) if ((r -= o[k]) <= 0) return k; return Object.keys(o)[0]; };
/* [bone, bone, radius, damage factor] */
const PARTS = [['head', 'head', .20, 1.7, [0, -.03, .10]], ['neck', 'chest', .20, 1.1], ['chest', 'spine', .29, 1], ['spine', 'pelvis', .25, 1], ['armL', 'foreL', .12, .7], ['foreL', 'handL', .09, .6], ['armR', 'foreR', .12, .7], ['foreR', 'handR', .09, .6], ['thighL', 'shinL', .16, .8], ['shinL', 'metaL', .10, .6], ['metaL', 'toeL', .10, .5], ['thighR', 'shinR', .16, .8], ['shinR', 'metaR', .10, .6], ['metaR', 'toeR', .10, .5]];

export class Krampus extends Fighter {
  constructor(o = {}) { super({ name: 'Krampus', hp: 600, r: .55, turnRate: 7, accel: 9, parts: PARTS, poise: 64, team: 1, light: .6, ...o }); this.state = 'watch'; this.st = 0; this.T = 2; this.foes = []; this.free = true; this.anger = {}; }
  static async make(o, tier) { const k = new Krampus(o); await k.build(new URL('./krampus.glb', import.meta.url).href, CLIPS, BASE, 'idle', { eye: 2.4, lookSpeed: 9 }, tier); return k; }
  to(s, d) { this.state = s; this.st = 0; this.T = d === undefined ? 99 : d; this.sub = 0; }
  play(n, o) { this.an.play(n, o); }
  /* whom he goes for: Santa most, whoever hurt him lately, the helpless when nobody guards them */
  choose() {
    const w = {}, f = this.foes.filter(x => x.alive); if (!f.length) return null;
    f.forEach((x, i) => { const d = this.dist(x); let k = 1 / (1 + d * .06); if (x.role === 'guardian') k *= x.down ? 1.5 : 1.35; if (x.role === 'person') k *= .28; k *= 1 + (this.anger[x.id] || 0) * .02; w[i] = k; }); return this.target = f[pick(w)];
  }
  next(world) {
    this.choose(); const t = this.target; if (!t) { this.to('watch', 3); return; }
    const d = this.dist(t), hurt = 1 - this.hp / this.max, last = this.lastMove, w = { stalk: 20, crawl: 14, charge: d < 16 ? 32 : 14, ghost: 22 + hurt * 14, leap: d > 4 && d < 11 ? 20 : 0, perch: world.perches && world.perches.length && this.y < .5 ? 13 : 0, roar: 6, freeze: 9 }; if (last && w[last]) w[last] *= .3;
    const m = this.lastMove = pick(w);
    if (m === 'stalk' || m === 'crawl') { this.gait = m === 'crawl' ? 'crawl' : 'creep'; this.arc = R(-1, 1) < 0 ? -1 : 1; this.to('stalk', R(2.2, 4.5)); this.flip = R(.5, 1.6); }
    else if (m === 'charge') { this.to('charge', 5); if (Math.random() < .45) this.fire('snarl'); }
    else if (m === 'ghost') this.vanish('behind');
    else if (m === 'leap') { this.to('leap'); this.play('leap'); this.after = 'pounce'; }
    else if (m === 'perch') this.climb(world);
    else if (m === 'roar') { this.to('roar'); this.play('roar', { restart: 1 }); }
    else this.to('watch', R(1.2, 3));
  }
  vanish(where) { this.stop(); this.to('vanish'); this.where = where; this.play('vanish', { restart: 1 }); }
  climb(world) {
    const p = world.perches.slice().sort((a, b) => (Math.hypot(a.x - this.pos.x, a.z - this.pos.z) + R(6)) - (Math.hypot(b.x - this.pos.x, b.z - this.pos.z) + R(6)))[0]; this.perch = p; const d = Math.hypot(p.x - this.pos.x, p.z - this.pos.z);
    if (p.face && Math.random() < .55) { this.to('towall', 7); } else if (d < 13) { this.to('leap'); this.after = 'perch'; this.play('leap'); } else { this.vanish('perch'); }
  }
  /* a place out of a foe's sight, clear of walls */
  spot(world, t, dist, ang) { for (let i = 0; i < 14; i++) { const a = t.yaw + Math.PI + ang + (i ? R(-1.2, 1.2) * (1 + i * .15) : 0), x = t.pos.x + Math.sin(a) * dist, z = t.pos.z + Math.cos(a) * dist; if (world.free(x, z, .7)) return [x, z]; } return [t.pos.x * .3, t.pos.z * .3]; }
  attack(m) { this.stop(); this.to('attack'); this.combo = m === 'heavy' ? 0 : Math.floor(R(0, 2.7)); this.play(m, { restart: 1 }); this.fire('attack', m); }
  onHurt(n, dir, s, from) { if (from) this.anger[from.id] = (this.anger[from.id] || 0) + n; if (this.state === 'dead' || this.state === 'vanish' || this.fly) return; if (this.shock > this.poise) { this.shock = 0; this.stop(); this.to('stagger'); this.play('stagger', { restart: 1 }); this.strikes = []; } else if ((n > 14 || Math.random() < .3) && this.t - (this.lastHurt || -9) > 2.5 && this.state !== 'attack' && this.state !== 'stagger' && this.state !== 'appear' && this.y < .5) { this.lastHurt = this.t; this.stop(); this.to('hurt'); this.play('hurt', { restart: 1 }); } }
  /* a foe begins a blow near him: he slips away, if he is quick enough */
  threatened(by) { if (!this.free || !this.alive || this.fly || !['watch', 'stalk', 'charge', 'retreat', 'hurt'].includes(this.state) || this.dist(by) > 4) return; if (Math.random() < .5) { if (Math.random() < .55) this.vanish('behind'); else this.hopBack(); } }
  hopBack() { this.to('leap'); this.after = 'back'; this.play('leap', { restart: 1, at: .12 }); }
  die() { super.die(); this.strikes = []; this.stop(); this.to('dead'); this.fixed = false; this.play('death', { restart: 1 }); this.lookAt(null); this.fire('dead'); }
  landed() { if (!this.alive) return; const f = this.after; this.after = null; if (f === 'pounce') { this.play('land', { restart: 1, blend: .05 }); this.to('land'); this.chain = Math.random() < .6; } else if (f === 'perch') { this.play('perch', { blend: .12 }); this.to('watch', R(2.5, 5.5)); this.fire('land'); } else { this.play('land', { restart: 1, blend: .05 }); this.to('land'); this.chain = false; } }
  think(dt, world) {
    this.st += dt; const an = this.an, t = this.target; for (const k in this.anger) this.anger[k] *= 1 - dt * .12;
    if (!this.alive) { if (an.t > 5) this.fade(clamp((an.t - 5) / 1.15, 0, 1)); if (this.gone >= 1 && !this.over) { this.over = true; this.fire('over'); } return; }
    if (!this.free) return;
    if (!t || !t.alive) this.choose(); if (t && this.gone < .5) this.lookAt(t); const d = t ? this.dist(t) : 99; this.slip = undefined;
    switch (this.state) {
      case 'watch': {
        this.stop(); const high = this.y > .8; if (high) this.play('perch'); else if (this.st < .05 || an.name !== 'headcreep') this.play(d > 7 && Math.random() < .5 && this.st < .1 ? 'headcreep' : an.name === 'headcreep' ? 'headcreep' : (this.low ? 'perch' : 'idle')); if (t) this.face(t);
        if (!high && d < 3.2) { if (Math.random() < .5) this.attack(pick({ clawR: 1, clawL: 1, heavy: .6 })); else if (Math.random() < .5) this.vanish('behind'); else this.hopBack(); }
        else if (this.st > this.T) { this.low = Math.random() < .45; if (high) { if (Math.random() < .5 && d < 13) { this.to('leap'); this.after = 'pounce'; this.play('leap', { restart: 1 }); } else this.vanish('behind'); } else this.next(world); } break; }
      case 'stalk': {
        this.flip -= dt; if (this.flip < 0) { this.flip = R(.45, 1.7); const q = Math.random(); if (q < .35) this.arc *= -1; this.pause = q > .62 ? R(.35, 1.1) : 0; if (q > .92) { this.vanish('side'); break; } }
        this.pause = Math.max(0, (this.pause || 0) - dt); const a = this.yawTo(t) + this.arc * (d > 7 ? .55 : d > 4.5 ? 1.15 : 1.7), v = this.pause ? 0 : this.gait === 'crawl' ? 2.1 : 1.35; this.go(new T.Vector3(Math.sin(a), 0, Math.cos(a)), v); this.wantYaw = this.pause ? this.yawTo(t) : a - this.arc * .35; this.play(this.pause && this.gait === 'creep' ? 'idle' : this.gait);
        if (d < 2.7 && this.facing(t) < .7) this.attack(pick({ clawR: 1, clawL: 1, heavy: .5 })); else if (this.st > this.T) { if (Math.random() < .6) this.to('charge', 4); else this.next(world); } break; }
      case 'charge': {
        this.face(t); const v = 7.4; this.go(this.fwd(new T.Vector3()), d > 1.9 ? v : 0); this.play('run'); if (this.wall && d > 3) { this.wantYaw = this.yaw + 1.1 * (this.arc || 1); }
        if (d < 5.2 && d > 3.4 && this.facing(t) < .35 && Math.random() < dt * 2.4) { this.attack('pounce'); this.vel.multiplyScalar(1.05); this.want.copy(this.fwd(new T.Vector3())).multiplyScalar(6); this.lunge = .42; } else if (d < 2.6) this.attack(pick({ clawR: 1.2, clawL: 1.2, heavy: .7 })); else if (this.st > this.T) this.next(world); break; }
      case 'attack': {
        if (an.name === 'pounce') { if (an.t > this.lunge) this.stop(); } else { if (an.t < .3 && t) this.face(t); this.stop(); if (an.name !== 'heavy' && an.t > .22 && an.t < .42 && d > 1.7) this.go(this.fwd(new T.Vector3()), 3.4); }
        if (an.done) { if (this.combo-- > 0 && d < 3.1) this.play(an.name === 'clawR' ? 'clawL' : 'clawR', { restart: 1 }); else { const m = pick({ back: 1.1, vanish: 1, hop: .8, again: .5, stare: .5 }); if (m === 'back') this.to('retreat', R(.9, 1.8)); else if (m === 'vanish') this.vanish(Math.random() < .5 ? 'far' : 'behind'); else if (m === 'hop') this.hopBack(); else if (m === 'again') this.next(world); else this.to('watch', R(.6, 1.3)); } } break; }
      case 'retreat': { this.face(t); const f = this.fwd(new T.Vector3()).multiplyScalar(-1); this.go(f, 2.3); this.play('back'); if (this.st > this.T || this.wall) this.next(world); break; }
      case 'leap': { this.stop(); if (!this.fly && !this.went) { if (t && this.after !== 'back') this.wantYaw = this.after === 'perch' ? Math.atan2(this.perch.x - this.pos.x, this.perch.z - this.pos.z) : this.yawTo(t); if (an.done || an.name === 'air') { this.went = 1; this.play('air');
          if (this.after === 'perch') this.leapTo(this.perch.x, this.perch.y, this.perch.z, .85); else if (this.after === 'pounce' && t) { const q = Math.max(0, d - 1.6) / (d || 1); let x = this.pos.x + (t.pos.x - this.pos.x) * q, z = this.pos.z + (t.pos.z - this.pos.z) * q; this.leapTo(x, world.ground(x, z, 0), z, clamp(.45 + d * .045, .5, .95)); } else { const a = this.yaw + Math.PI + R(-.7, .7), s = this.spot(world, { pos: this.pos, yaw: a + Math.PI }, R(3.5, 5.5), 0); this.leapTo(s[0], 0, s[1], .6); } } } else this.play('air'); if (!this.fly && this.went) this.went = 0; break; }
      case 'land': { this.stop(); if (this.chain && an.t > .16 && d < 3.4) { this.chain = false; this.attack(pick({ clawR: 1, clawL: 1, heavy: .8 })); } else if (an.done) this.next(world); break; }
      case 'towall': { const p = this.perch, x = p.face[0], z = p.face[1], dx = x - this.pos.x, dz = z - this.pos.z, q = Math.hypot(dx, dz); if (q > .35) { this.wantYaw = Math.atan2(dx, dz); this.go(new T.Vector3(dx, 0, dz), Math.min(6.5, q * 5)); this.play('run'); if (this.st > this.T) this.vanish('perch'); } else { this.stop(); this.pos.set(x, 0, z); this.wantYaw = p.face[2]; if (Math.abs(wrap(p.face[2] - this.yaw)) < .1) { this.fixed = true; this.to('climb'); } } break; }
      case 'climb': { this.wantYaw = this.perch.face[2]; this.fixed = true; this.play('climb'); this.slip = 2.3; this.y += 2.3 * dt; if (this.y > this.perch.y - 1.5) { this.fixed = false; this.after = 'perch'; this.play('air'); this.to('leap'); this.went = 1; this.leapTo(this.perch.x, this.perch.y, this.perch.z, .42); this.fly.h = .8; } break; }
      case 'vanish': { this.stop(); this.fade(clamp((this.st - .16) / .42, 0, 1)); if (this.st > .66 + (this.where === 'far' ? .9 : .35)) { this.fixed = false; let s, y = 0; this.choose(); const g = this.target; if (this.where === 'perch' && this.perch) { s = [this.perch.x, this.perch.z]; y = this.perch.y; } else if (!g) s = [0, 0]; else s = this.where === 'far' ? this.spot(world, g, R(8, 12), R(-2, 2)) : this.where === 'side' ? this.spot(world, g, R(3.5, 6), R(1, 2) * (Math.random() < .5 ? -1 : 1)) : this.spot(world, g, R(2.1, 2.8), 0); this.place(s[0], s[1], g ? Math.atan2(g.pos.x - s[0], g.pos.z - s[1]) : 0, y); this.rig.hang.forEach(h => { h.last = null; }); this.play('appear', { restart: 1 }); this.to('appear'); this.fire('appeared'); } break; }
      case 'appear': { this.fade(clamp(1 - this.st / .4, 0, 1)); if (t) this.face(t); if (an.done || (this.st > .72 && d < 3 && Math.random() < dt * 5)) { this.fade(0); if (this.y > .8) this.to('watch', R(2, 5)); else if (d < 3.3 && Math.random() < .72) this.attack(pick({ clawR: 1, clawL: 1, heavy: .7 })); else { this.play('headcreep'); this.to('watch', R(.8, 2)); } } break; }
      case 'hurt': case 'roar': { this.stop(); if (an.done) { if (this.state === 'hurt' && d < 3) { this.attack(pick({ clawR: 1, clawL: 1 })); } else if (Math.random() < .35 && this.state === 'hurt') this.vanish('side'); else this.next(world); } break; }
      case 'stagger': { this.stop(); if (this.st > 1.75) { if (Math.random() < .6) this.vanish('far'); else { this.to('roar'); this.play('roar', { restart: 1 }); } } break; }
    }
  }
}
