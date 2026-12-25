/* The Christmas stage with friends. The host's phone runs Krampus, Santa and the Colossus; the others get, ten times a second, where each one is and which
   clip he plays, and draw him with their own rig. What hurts is worked out on every phone for its own hero only, so what you see is what hits you. */
export function makeNet(c) {
  const { A, X, XM, HOLD, born, GE, shade, boomAt, mark, SP, flakes } = c, { T, TN, MP, clamp, damp, wrap, tnKill, tnSnd } = A;
  const r1 = v => Math.round(v * 10) / 10, r2 = v => Math.round(v * 100) / 100, who = id => A.mpWho(id) || TN.me, now = () => performance.now();
  const N = { ev: [], in: null, w8: 0, X: null, lx: 0,
    /* something that happened once: the others show it too */
    say(...e) { if (A.mpHost() && N.ev.length < 26) N.ev.push(e); },
    reset() { N.ev.length = 0; N.in = null; N.X = null; N.w8 = 0; },
    clip: an => [an.name, r2(an.t), r2(an.rate), an.n | 0],
    play(o, an, a) { const [n, t, rate, cnt] = a; if (!an.clips[n]) return; if (o.nc !== cnt || an.name !== n) { o.nc = cnt; an.play(n, { restart: 1, rate, at: Math.max(0, t - .04) }); } else { an.rate = rate; if (!an.clip.loop && Math.abs(an.t - t) > .45) an.t = t; } },
    out() {
      const K = [], F = XM.film.F0.on ? 1 : GE.film.on ? 3 : 0;
      for (const g of TN.L) { if (!g.kx || g.off || g.fin) continue; if (!g.uid) g.uid = ++MP.gu; const k = g.kx, q = k.tng; K.push([g.uid, r2(k.s), r1(g.x), r1(g.y), r1(g.z), r2(g.h), r1(g.v), Math.round(g.hp), g.max, k.state, N.clip(k.an), r2(k.gone || 0), k.host ? HOLD.indexOf(k.hold) : -1, q && q.p && q.k > 0 ? [r2(q.k), q.on ? 1 : 0, r1(q.p.x), r1(q.p.y), r1(q.p.z)] : 0, r1(g.stun), r1(g.blind), g.kn[0], g.kn[1], g.arm[0], g.arm[1], g.die ? 1 : 0, g.killer || 0, A.mpTid(k.t && k.t !== X ? k.t : null), g.boss ? 1 : 0, k.lie || 0]); }
      const o = { K, F, fin: XM.fin, q: XM.left(), lx: TN.lostX ? 1 : 0, E: N.ev.splice(0),
        S: X.on ? [r1(X.x), r1(X.y), r1(X.z), r2(X.h), r1(X.v), r2(X.s), Math.round(X.hp), X.max, N.clip(X.an), X.down, r2(X.aid), X.lift, r1(X.lt), r2(X.rage), X.grip ? 1 : 0, r2(X.an.tired), X.film ? 1 : 0] : 0 };
      if (GE.on === 1 && !GE.cine) { const g = GE.g; if (!g.uid) g.uid = ++MP.gu; o.C = GE.netOut(N, r1, r2); } return o; },
    /* ---- on a friend's phone */
    apply(D) {
      if (D.lx && !TN.won) { XM.lost(); return; }
      XM.fin = D.fin; const f = XM.film; if (!D.F && f.on && f.t > 1.2) f.skip();
      if ((D.F === 3 || D.C) && !GE.on && !N.w8) { N.w8 = 1; const film = D.F === 3; GE.ready().then(ok => { N.w8 = 0; if (!ok || !TN.on || !TN.xm || !A.mpCli() || GE.on) return; if (f.on) f.skip(); if (film) GE.film.start(); else { GE.born(X.x, 22, X.z, 0); GE.film.bar(); } }); }
      if (f.on) return; const seen = new Set();
      for (const e of D.K) {
        const [uid, s, x, y, z, h, v, hp, max, st, clip, gone, hold, tng, stun, blind, k0, k1, a0, a1, die, killer, tid, boss, lie] = e; seen.add(uid); let g = TN.L.find(o => o.uid === uid && !o.off);
        if (!g) { if (die) continue; g = born(s, x, z, { y }); g.uid = uid; g.kx.nc = -1; g.kx.net = null; g.boss = !!boss; }
        const k = g.kx, o = k.net, t = now(), q = k.net = { x, y, z, h, v, at: t, vx: 0, vy: 0, vz: 0, gone, hold }; if (o) { const d = Math.max(.05, (t - o.at) / 1000); if (Math.hypot(x - o.x, z - o.z) < 60 * d + 4) { q.vx = (x - o.x) / d; q.vy = (y - o.y) / d; q.vz = (z - o.z) / d; } }
        g.hp = hp; g.max = max; if (g.die) continue; g.stun = stun; g.blind = blind; g.kn[0] = k0; g.kn[1] = k1; g.arm[0] = a0; g.arm[1] = a1; if (a0 <= 0) g.u.cut.value[4] = 1; if (a1 <= 0) g.u.cut.value[6] = 1; k.lie = lie || null;
        const t_ = who(tid); if (st !== 'dead' && k.state !== st) { if (tid === MP.id && /claw|pounce|tongue|breath|ghost|dive|spear/.test(st) && !/claw|pounce/.test(k.state)) { TN.warn = 1; tnSnd('warn', .8); } k.state = st; k.st = 0; } k.t = t_; g.tgt = t_; if (st !== 'dead') N.play(k, k.an, clip);
        if (tng) { const p = k.tng && k.tng.p || new T.Vector3(tng[2], tng[3], tng[4]); k.tng = { p, k: tng[0], on: tng[1], s: 1, to: [tng[2], tng[3], tng[4]] }; } else k.tng = null;
        if (die) { g.hp = 0; tnKill(g, A.mpWho(killer) || { n: 'Dost', p: g.mid.clone() }); }
      }
      for (const g of TN.L) if (g.kx && !g.fin && !g.off && !g.die && !seen.has(g.uid)) { g.off = 1; g.kx.m.visible = false; }
      if (D.S) { N.X = D.S; N.X.at = now(); } if (D.C) GE.netIn(N, D.C, who); for (const e of D.E) N.event(e); },
    event(e) { const k = e[0]; if (k === 'b') boomAt(e[1], e[2], e[3], e[4], e[5], e[6]); else if (k === 'm') mark(e[1], e[2], e[3], e[4], e[5]); else if (k === 's') { const g = TN.L.find(o => o.uid === e[8]) || { h: 0 }; if (SP.length > 22) SP.shift(); SP.push({ p: new T.Vector3(e[1], e[2], e[3]), v: new T.Vector3(e[4], e[5], e[6]), g, u: who(e[7]), t: e[9] }); } else if (k === 'g') GE.netEv(e, who); },
    /* one Krampus between two messages */
    krampus(k, dt) {
      const g = k.g, q = k.net; k.st += dt; if (g.die) { k.dying(dt); return; } g.stun = Math.max(0, g.stun - dt); g.blind = Math.max(0, g.blind - dt); if (!q) return; const a = Math.min(.25, (now() - q.at) / 1000), x = q.x + q.vx * a, y = q.y + q.vy * a, z = q.z + q.vz * a, e = 1 - Math.exp(-13 * dt);
      if (Math.hypot(x - g.x, y - g.y, z - g.z) > 26) { g.x = q.x; g.y = q.y; g.z = q.z; g.h = q.h; } else { g.x += (x - g.x) * e; g.y += (y - g.y) * e; g.z += (z - g.z) * e; g.h = wrap(g.h + wrap(q.h - g.h) * e); } g.v = q.v; k.slip = undefined;
      if (q.hold >= 0 && X.on) { k.host = X; k.hold = HOLD[q.hold]; k.hq = k.hq || new T.Quaternion(); k.hang(); } else k.host = null;
      const f0 = k.gone || 0, f1 = Math.abs(q.gone - f0) < .02 ? q.gone : damp(f0, q.gone, 14, dt); if (f1 !== f0) { if (f0 < .3 && f1 >= .3 || f0 > .7 && f1 <= .7) shade(g.mid, k.s, 16); k.fade(f1); }
      k.sees = k.t && k.t.p; if (k.state === 'fall' || k.state === 'dive' && q.vy < -20) k.trail(dt); if (k.an.name === 'breath' && k.an.t > .95 && k.an.t < 2.6) k.blowIce(dt); const t = k.tng; if (t) { t.p.x = damp(t.p.x, t.to[0], 16, dt); t.p.y = damp(t.p.y, t.to[1], 16, dt); t.p.z = damp(t.p.z, t.to[2], 16, dt); } },
    santa(dt) {
      const e = N.X; if (!e) return; const [x, y, z, h, v, , hp, max, clip, down, aid, lift, lt, rage, grip, tired] = e, a = Math.min(.25, (now() - e.at) / 1000), k = 1 - Math.exp(-9 * dt), tx = x + Math.sin(h) * v * a, tz = z + Math.cos(h) * v * a; if (Math.hypot(tx - X.x, tz - X.z) > 30 || Math.abs(y - X.y) > 25) { X.x = x; X.y = y; X.z = z; X.h = h; } else { X.x += (tx - X.x) * k; X.y += (y - X.y) * k; X.z += (tz - X.z) * k; X.h = wrap(X.h + wrap(h - X.h) * k); }
      X.v = v; X.hp = hp; X.max = max; X.aid = aid; X.lt = lt; X.rage = rage; X.an.tired = tired; X.grip = grip; X.by.p.set(X.x, X.y + X.s, X.z); if (!!lift !== !!X.lift) XM.sos(!lift); X.lift = lift; X.down = down; X.foe = null; N.play(X, X.an, clip); },
    /* the host has left and this phone takes over: the puppets get their own will back */
    takeover() { const D = N.in; for (const g of TN.L) if (g.kx && !g.fin && !g.die) { const k = g.kx; k.fly = null; k.tng = null; k.t = null; k.hp0 = g.hp; k.fade(0); k.vy = 0; g.cd = 1.5; if (k.host) { k.host = null; k.to('drop'); k.play('air'); } else k.to('prowl'); } XM.refill(D ? D.q : 0); X.state = 'guard'; X.st = 0; X.cd = 1; if (X.lift && !X.grip) X.lt = 0; GE.takeover(); TN.nx = 4; N.ev.length = 0; }
  };
  return N;
}
