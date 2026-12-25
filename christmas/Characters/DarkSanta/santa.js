/* Dark Santa: old giant, on the side of the people. Strong for one blow, then he needs air, and somebody who covers him. */
import { Fighter, wrap } from '../Shared/fighter.js';
import { CLIPS, BASE } from '../../Animations/DarkSanta/clips.js';
import { clamp } from '../Shared/rig.js';
const T = window.THREE, R = (a, b) => a + Math.random() * (b - a);
const PARTS = [['head', 'head', .24, 1.5, [0, .08, .06]], ['neck', 'chest', .33, 1], ['chest', 'spine', .44, 1], ['spine', 'pelvis', .45, 1], ['armL', 'foreL', .19, .6], ['foreL', 'handL', .17, .5], ['armR', 'foreR', .19, .6], ['foreR', 'handR', .17, .5], ['thighL', 'shinL', .25, .8], ['shinL', 'metaL', .20, .5], ['thighR', 'shinR', .25, .8], ['shinR', 'metaR', .20, .5]];
export const HANG = [{ bone: 'beard', k: .55, lo: -.3, hi: .9 }, { bone: 'hatA', k: .6, lo: -.4, hi: .6, f: 34, d: 5 }, { bone: 'hatB', k: .4, lo: -.5, hi: .5, f: 26, d: 4, m: .8 }];

export class DarkSanta extends Fighter {
  constructor(o = {}) { super({ name: 'Dark Santa', hp: 320, r: .72, turnRate: 1.15, accel: 3.2, parts: PARTS, poise: 58, role: 'guardian', metal: true, light: .28, ...o }); this.state = 'guard'; this.st = 0; this.breath = 1; this.free = true; this.falls = 0; this.help = 0; this.people = []; this.foe = null; this.maxFalls = 3; }
  static async make(o, tier) {
    const s = new DarkSanta(o); await s.build(new URL('./santa.glb', import.meta.url).href, CLIPS, BASE, 'idle', { eye: 2.96, lookSpeed: 2.2, hang: HANG }, tier);
    /* glow round the eyes */
    const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,236,190,.95)'); g.addColorStop(.25, 'rgba(255,190,96,.42)'); g.addColorStop(1, 'rgba(255,130,30,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); const t = new T.CanvasTexture(c); s.glow = [1, -1].map(q => { const m = new T.Sprite(new T.SpriteMaterial({ map: t, blending: T.AdditiveBlending, depthWrite: false, transparent: true, opacity: .8, fog: false })); m.scale.setScalar(.20); const h = s.K.by.head, r = h.userData.restW; m.position.set(q * .0625 - r.x, 2.96 - r.y, .07 + .158 - r.z); h.add(m); return m; }); return s;
  }
  to(s) { this.state = s; this.st = 0; }
  play(n, o) { this.an.play(n, o); }
  spend(k) { this.breath = Math.max(0, this.breath - k); }
  begin(m) { this.stop(); this.to('attack'); this.play(m, { restart: 1 }); this.spend(m === 'slam' ? .52 : .34); this.fire('attack', m); if (this.foe && this.foe.threatened) setTimeout(() => this.foe.threatened(this), 420); }
  /* arms up in time: the blow loses most of its force */
  guard(n, dir, s, from) { if (this.state === 'block' && from && this.facing(from) < 1.1) { this.spend(.10); this.play('blockhit', { restart: 1 }); this.hp = Math.max(1, this.hp - n * .12); this.held = .55; return 0; } if (this.down) n *= .55; return n; }
  onHurt(n) { if (this.down || this.state === 'kneel' || this.state === 'rise') return; if (this.shock > this.poise) { this.shock = 0; this.stop(); this.strikes = []; this.to('totter'); this.play('totter', { restart: 1 }); } else if (this.state !== 'attack' && this.state !== 'totter') { this.stop(); this.to('hurt'); this.play(n > 14 || Math.random() < .3 ? 'pain' : 'hurt', { restart: 1 }); } }
  die() { this.strikes = []; this.stop(); this.lookAt(null); this.falls++; this.down = true; this.help = 0; this.to('down'); this.play('fall', { restart: 1 }); this.hp = 0; if (this.falls >= this.maxFalls) { this.alive = false; this.an.dead = true; this.fire('dead'); } else { this.hp = 1; this.fire('down'); } }
  /* somebody stands by him */
  aid(dt, near) { if (!this.down || !this.alive) return; this.help = clamp(this.help + (near ? dt / 3.6 : -dt / 9), 0, 1); if (this.help >= 1) { this.down = false; this.hp = this.max * .38; this.breath = .55; this.to('rise'); this.play('rise', { restart: 1, blend: .8 }); this.fire('up'); } }
  threatened(by, m) { if (!this.free || this.down || !['guard', 'walk', 'pant'].includes(this.state) || this.dist(by) > 4.2 || this.facing(by) > 1) return; if (this.breath > .15 && Math.random() < .42) { this.stop(); this.to('block'); this.held = 1.1; this.play('block'); } }
  /* where he wants to stand: between Krampus and whoever is most in danger */
  post(k) { let w = null, b = 1e9; for (const p of this.people) if (p.alive) { const d = Math.hypot(p.pos.x - k.pos.x, p.pos.z - k.pos.z) + (p.role === 'person' ? -1 : 0); if (d < b) { b = d; w = p; } } if (!w) return null; const v = new T.Vector3(k.pos.x - w.pos.x, 0, k.pos.z - w.pos.z), l = v.length() || 1; return v.multiplyScalar(Math.min(.5, 2.6 / l)).add(w.pos); }
  think(dt, world) {
    this.st += dt; const an = this.an, k = this.foe, worn = 1 - this.hp / this.max; an.tired += (clamp(worn * .62 + (1 - this.breath) * .5, 0, 1) - an.tired) * Math.min(1, dt * 1.5); const g = .55 + .35 * Math.sin(this.t * 1.7) * (this.down ? 1 : .25) - an.tired * .22; if (this.glow) for (const m of this.glow) m.material.opacity = this.alive ? clamp(this.down ? g * .6 : g + .25, .06, 1) : Math.max(0, m.material.opacity - dt * .3); if (this.meshes && this.meshes.santa_eyes) this.meshes.santa_eyes.material.color.setRGB(1, .9, .7).multiplyScalar(this.alive ? (this.down ? .45 : 1 - an.tired * .3) : clamp(this.glow[0].material.opacity, .03, 1));
    if (this.down) { if (an.done && an.name === 'fall') this.play('lying'); return; } if (!this.free) return;
    this.breath = Math.min(1, this.breath + dt * (this.state === 'guard' ? .075 : this.state === 'pant' ? .15 : .03) * (1 - worn * .45));
    const seen = k && k.alive && k.gone < .5, d = seen ? this.dist(k) : 99; if (seen) { this.lookAt(k); this.lost = 0; } else { this.lookAt(null); this.lost = (this.lost || 0) + dt; }
    const settle = () => { if (this.breath < .16) { this.to('kneel'); this.play('kneel', { restart: 1 }); } else if (this.breath < .42 && Math.random() < .6) { this.to('pant'); this.play('pain', { restart: 1 }); } else this.to('guard'); };
    switch (this.state) {
      case 'guard': case 'walk': {
        if (!k || !k.alive) { this.stop(); this.play('idle'); break; }
        if (!seen) { this.stop(); this.wantYaw = null; this.turning = 0; this.play('look'); break; }
        const f = this.facing(k); this.face(k);
        if (d < 3.15 && k.y < 1.2) { this.stop(); if (f < .42 && this.breath > .30 && this.st > .25) { const around = d < 2.1; this.begin(around && this.breath > .6 && Math.random() < .5 ? 'slam' : wrap(this.yawTo(k) - this.yaw) > 0 ? 'punchR' : 'punchL'); break; } if (this.breath <= .30) { settle(); break; } this.play(f > .42 ? 'turn' : 'idle'); break; }
        /* walks after him, or to the one he must shield */
        const p = d > 7.5 ? this.post(k) : null, tx = p ? p.x : k.pos.x, tz = p ? p.z : k.pos.z, dx = tx - this.pos.x, dz = tz - this.pos.z, q = Math.hypot(dx, dz);
        if (q > (p ? .9 : 2.6)) { const a = Math.atan2(dx, dz); this.wantYaw = a; const o = Math.abs(wrap(a - this.yaw)); if (o > .9) { this.stop(); this.play('turn'); } else { this.go(this.fwd(new T.Vector3()), (1.12 - an.tired * .42) * clamp(1.25 - o, .3, 1)); this.play('walk'); } } else { this.stop(); this.play(f > .5 ? 'turn' : 'idle'); }
        if (d > 9 && this.st > 9 && this.breath > .8 && Math.random() < dt * .12) { this.stop(); this.to('roar'); this.play(Math.random() < .6 ? 'roar' : 'raise', { restart: 1 }); } break; }
      case 'attack': { if (an.t < .8 && seen) this.face(k); else this.wantYaw = null; if (an.name !== 'slam' && an.t > .86 && an.t < 1.1) this.go(this.fwd(new T.Vector3()), 1.5); else this.stop(); if (an.done) settle(); break; }
      case 'block': { this.stop(); if (seen) this.face(k); this.held -= dt; if (an.name === 'blockhit' && an.done) this.play('block'); if (this.held < 0) { if (seen && d < 3 && this.breath > .4 && Math.random() < .6) this.begin(Math.random() < .5 ? 'punchR' : 'punchL'); else this.to('guard'); } break; }
      case 'pant': case 'hurt': case 'roar': { this.stop(); if (an.done) this.state === 'hurt' ? settle() : this.to('guard'); break; }
      case 'totter': { this.stop(); if (this.st > 2.6) { if (this.breath < .5 || Math.random() < .4) { this.to('kneel'); this.play('kneel', { restart: 1 }); } else this.to('guard'); } break; }
      case 'kneel': { this.stop(); this.wantYaw = null; if (an.done && an.name === 'kneel') this.play('kneeling'); this.breath = Math.min(1, this.breath + dt * .10); if (this.st > 3.2 && this.breath > .5) { this.to('rise'); this.play('rise', { restart: 1 }); } break; }
      case 'rise': { this.stop(); if (an.done) this.to('guard'); break; }
    }
  }
}
