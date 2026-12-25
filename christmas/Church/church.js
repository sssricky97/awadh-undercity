/* Christmas at Noor Cathedral: the yard with gate, stalls, crib, grotto and bike stand, thousands of small lamps,
   the hall inside for the film, and the people. Local metres: x right, z from the church towards the road. */
import { BOX, BAYS, CANDLES, HALL } from './places.js';
import { makeStand } from './stand.js';

export const OX = 1262, OZ = 300, FH = Math.atan2(-.515, .857), FS = Math.sin(FH), FC = Math.cos(FH);
export const W = (x, z) => [OX + x * FC + z * FS, OZ - x * FS + z * FC];
export const L = (X, Z) => { const a = X - OX, b = Z - OZ; return [a * FC - b * FS, a * FS + b * FC]; };
const Y0 = 5.8, F = 10.9, HW = 14.6, top = x => Y0 + 10.3 + 5.3 * (.72 * (Math.abs(x) / HW) ** 2 + .28 * (Math.abs(x) / HW) ** 4.5);
/* how high the floor is: the big stairs and the terrace */
export const floor = (x, z) => z > 16.2 && z < 32.3 && Math.abs(x) < 5 + 3.2 * (z - 16.2) / 16.1 ? Y0 * (1 - (z - 16.2) / 16.1) : z <= 16.2 && z > F - 14 && Math.abs(x) < 19.6 ? Y0 : .04;

export async function make(A) {
  const { T, scene, cam, ren, P, TN, U, coarse, rnd, rr, clamp, lerp, damp, wrap } = A, low = coarse && A.gfx() === 'low', url = p => new URL(p, import.meta.url).href;
  const [yd, hj, by, sg, tk] = await Promise.all([A.lmLoad('xyard'), A.getJ('data/xhall.json'), A.lmLoad('xbay'), A.lmLoad('xsign'), A.lmLoad('xtick')]);
  const G = new T.Group(); G.position.set(OX, 0, OZ); G.rotation.y = FH; G.visible = false; scene.add(G); G.updateMatrixWorld();
  const yard = new T.Mesh(yd.g, A.MATL), lods = [yd.g, ...(yd.lo || [])]; yard.castShadow = !coarse; yard.receiveShadow = true; yard.renderOrder = -1; /* first, so the street under it is not painted for nothing */ G.add(yard);

  /* ---- the hall: light is already in its colours, a little life comes from the candles */
  const b64 = (s, C) => { const u = Uint8Array.from(atob(s), c => c.charCodeAt(0)); return new C(u.buffer); };
  const hg = new T.BufferGeometry(); { const p = b64(hj.p, Int16Array), v = new Float32Array(p.length); for (let i = 0; i < p.length; i++) v[i] = p[i] / hj.q; hg.setAttribute('position', new T.BufferAttribute(v, 3)); hg.setAttribute('c', new T.BufferAttribute(b64(hj.c, Uint8Array), 3, true)); hg.setIndex(new T.BufferAttribute(b64(hj.i, Uint32Array), 1)); }
  const hm = new T.ShaderMaterial({ uniforms: { t: { value: 0 }, k: { value: 1 } }, vertexShader: 'attribute vec3 c;varying vec3 v,p;void main(){v=c*c*4.;p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform float t,k;varying vec3 v,p;float h(vec2 q){return fract(sin(dot(q,vec2(12.9,78.2)))*43758.5);}void main(){float f=.94+.06*sin(t*7.+p.z*.4)*sin(t*3.1+p.x*.5);vec3 c=v*f*k;c*=.94+.12*h(floor(p.xz*26.)+floor(p.y*31.));gl_FragColor=vec4(c,1.);\n#include <encodings_fragment>\n}' });
  const hall = new T.Mesh(hg, hm); hall.visible = false; hall.frustumCulled = false; G.add(hall);

  /* ---- lamps: every string of the church, the trees, the stalls and the yard in one draw */
  const S = [], bulb = (x, y, z, c, s, k = 0) => S.push(x, y, z, c[0], c[1], c[2], s, k + rnd() * .98), q = low ? 1.9 : coarse ? 1.45 : 1;
  const GOLD = [1, .58, .20], WH = [.95, .97, 1], RED = [1, .10, .06], BL = [.14, .24, 1], GR = [.08, 1, .32], PK = [1, .2, .6], AM = [1, .42, .08], MIX = [RED, GOLD, BL, GR, PK, AM];
  const wire = (a, b, sag, step, f) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]), n = Math.max(2, Math.round(l / (step * q))); for (let i = 0; i <= n; i++) { const t = i / n; f(lerp(a[0], b[0], t), lerp(a[1], b[1], t) - sag * 4 * t * (1 - t), lerp(a[2], b[2], t), i); } };
  for (let x = -HW + .25; x < HW; x += .37 * q) { const y1 = top(x) - .12, y0 = Math.abs(x) < 6.9 ? Y0 + 4.1 : Y0 + 1.1, j = rnd(); for (let y = y1; y > y0; y -= .27 * q) bulb(x, y, F + .2, [x / HW, (y - Y0) / 16, j], .06, 1); }
  wire([-HW, 0, F + .16], [HW, 0, F + .16], 0, .24, (x, y, z) => bulb(x, top(x) + .06, z, WH, .10));
  for (const s of [-1, 1]) for (const [e, y] of [[HW, 0], [9.4, 0], [4.6, 0]]) wire([s * .9, Y0 + 22.6, F - 8.4], [s * e, top(e) + .1, F], 2.2, .55, (x, y_, z) => bulb(x, y_, z, WH, .16));
  for (const s of [-1, 1]) wire([s * 1.35, Y0 + 9, F - 7.4], [s * 1.3, Y0 + 22.8, F - 8.4], 0, .4, (x, y, z) => bulb(x, y, z, PK, .12));
  for (let i = 0; i < 12; i++) bulb(Math.sin(i * .524) * .6, Y0 + 28.2 + Math.cos(i * .524) * .6, F - 9.5, WH, .22);
  for (const s of [-1, 1]) for (let i = 0; i < 8; i++) { const a = s * (5.4 + i * 1.78), b = s * (5.4 + (i + 1) * 1.78); wire([a, Y0 + 1.0, 16.32], [b, Y0 + 1.0, 16.32], .55, .16, (x, y, z, k) => bulb(x, y, z, MIX[(i + (k >> 3)) % 6], .08)); wire([a, 0, 0], [b, 0, 0], 0, .14, (x, y, z, k) => { const u = (x - a) / (b - a); bulb(x, Y0 + 1.05 + .85 * Math.sin(Math.PI * u), 16.2, i % 2 ? PK : GOLD, .09); }); }
  for (const s of [-1, 1]) wire([s * 5.3, Y0 + 1.35, 16.2], [s * 8.5, 1.35, 32.3], .1, .15, (x, y, z, k) => bulb(x, y, z, k % 7 < 4 ? GR : WH, .09));
  for (const [x, z, h] of [[-13, 21, 7.5], [13, 21, 7.5], [-9, 72, 5], [5.9, 71, 5]]) for (let i = 0, n = Math.round(h * 62 / q); i < n; i++) { const u = i / n, r = h * .225 * (1 - u) + .06, a = i * 2.39996; bulb(x + Math.sin(a) * r, .45 + u * h * .97, z + Math.cos(a) * r, i % 9 ? [.05, 1, .42] : WH, .085, 2); }
  for (let z = 3; z < 61.5; z += .62 * q) { const n = 6 + (z * 7 | 0) % 7; for (let k = 0; k < n; k++) bulb(-40.1, 8.3 - k * .33 * Math.min(q, 1.3), z, k % 5 === 4 ? [.5, .6, 1] : WH, .06); } wire([-40.0, 8.4, 2], [-40.0, 8.4, 62], 0, .3, (x, y, z) => bulb(x, y, z, WH, .10));
  { const c = Math.cos(.185), s = Math.sin(.185), g = (u, y, d) => [u * c - d * s, y + .1, 80.2 + u * s + d * c]; for (const d of [.86, -.86]) for (const [a, b] of [[[-6.9, 5.95], [6.9, 5.95]], [[-6.9, 7.95], [6.9, 7.95]], [[-6.75, .8], [-6.75, 6.4]], [[6.75, .8], [6.75, 6.4]], [[-5.05, .8], [-5.05, 5.9]], [[5.05, .8], [5.05, 5.9]]]) wire([a[0], a[1], 0], [b[0], b[1], 0], 0, .22, (u, y, z, k) => bulb(...g(u, y + (y > 7 ? .7 * (1 - (u / 6.9) ** 2) : 0), d), k % 2 ? GOLD : WH, .10, 3)); }
  /* wires with coloured lamps across the yard */
  for (let i = 0; i < 6; i++) { const z = 27 + i * 8.6; wire([-39.8, 8.0, z], [0, 7.4, z + 3], 1.6, .8, (x, y, z_, k) => bulb(x, y, z_, MIX[k % 6], .2)); wire([0, 7.4, z + 3], [i > 2 ? 21.9 : 33, i > 2 ? 5.2 : 3.6, i > 2 ? 53 + (i - 3) * 8.6 : z], 1.2, .8, (x, y, z_, k) => bulb(x, y, z_, MIX[k % 6], .2)); }
  for (const b of BOX) if (b[3] === 2.7 && b[4] === 1.5) { const a = b[2] * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); for (let k = 0; k < 26 / q; k++) { const u = (k * q / 26 - .5) * 5.6; bulb(b[0] + u * c + 1.45 * s, 2.64 + .06 * Math.sin(k), b[1] - u * s + 1.45 * c, MIX[k % 6], .10, 3); } }
  for (let i = 0; i < 200 / q; i++) { const a = rnd() * 2 - 1, x = -29 + a * 4.4, h = 5.6 * Math.sqrt(1 - a * a * .93), y = .5 + rnd() * h; if (Math.abs(a * 4.4) < 1.7 && y < 4.7) continue; bulb(x, y, 12.1 + 1.1 * (1 - y / 6.5), MIX[i % 6], .09); }
  /* on the church: along every roof edge, down the podium, across the stairs, round the wreaths */
  for (const s of [-1, 1]) { const E = [[13.6, 9.2, 13.9], [14.6, -6, 13.2], [12.6, -20, 12.6], [7.5, -31, 12.1], [3, -36, 11.9]]; for (let i = 0; i < 4; i++) { wire([s * E[i][0], E[i][2] + .15, E[i][1]], [s * E[i + 1][0], E[i + 1][2] + .15, E[i + 1][1]], 0, .35, (x, y, z) => bulb(x + s * .2, y, z, GOLD, .10)); wire([s * E[i][0], 0, E[i][1]], [s * E[i + 1][0], 0, E[i + 1][1]], 0, 1.2, (x, y, z) => { for (let k = 0; k < 14 / q; k++) bulb(x + s * .25, E[i][2] - .3 - k * .5 * q, z, k % 6 ? GOLD : RED, .07); }); }
    for (let x = 5.6; x < 19.4; x += .42 * q) { const n = 4 + (x * 13 | 0) % 6; for (let k = 0; k < n; k++) bulb(s * x, 4.65 - k * .24 * Math.min(q, 1.4), 16.25, k === n - 1 ? [.5, .6, 1] : WH, .065); }
    for (let i = 0; i < 40 / q; i++) { const a = i * q / 40 * 6.283; bulb(s * 8.6 + Math.sin(a) * 1.95, 12.4 + Math.cos(a) * 1.95, 11.6, i % 2 ? GOLD : WH, .11, 3); }
    wire([s * 14.45, 5.9, 11.1], [s * 14.45, 21.2, 11.1], 0, .3, (x, y, z, k) => bulb(x, y, z, k % 8 < 4 ? RED : GOLD, .10, 3)); }
  for (let i = 3; i < 36; i += 4) { const t = i / 36, w = 5 + 3.2 * t - .3; wire([-w, 0, 0], [w, 0, 0], 0, .4, (x, y, z, k) => bulb(x, 5.8 * (1 - t) + .06, 16.24 + 16.1 * t, k % 2 ? GOLD : [1, .3, .1], .055)); }
  for (const [a, b] of [[[41, 2], [41, 51]], [[41, 51], [22, 51]], [[22, 51], [22, 80.6]], [[22, 80.6], [7.4, 80.2]], [[-7.3, 78], [-45, 71]], [[20.2, 2], [41, 2]], [[-40.4, 2], [-20.2, 2]]]) { const l = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.round(l / 3.1); for (let i = 0; i < n; i++) { const p = [lerp(a[0], b[0], i / n), 2.0, lerp(a[1], b[1], i / n)], o = [lerp(a[0], b[0], (i + 1) / n), 2.0, lerp(a[1], b[1], (i + 1) / n)]; wire(p, o, .5, .26, (x, y, z, k) => bulb(x, y, z, MIX[(i + (k >> 2)) % 6], .075)); } }
  const flame = []; for (const c of CANDLES) { flame.push(S.length / 8); bulb(c[0], c[1], c[2], [1, .5, .14], .16, 4); }
  const N = S.length / 8, yardN = N, hp = [];
  for (const c of HALL.candles) bulb(c[0], c[1], c[2], [1, .52, .16], .26, 4); for (const c of HALL.lamps) bulb(c[0], c[1], c[2], [1, .72, .36], .42, 0);
  const lg = new T.BufferGeometry(), M = S.length / 8, pa = new Float32Array(M * 3), ca = new Float32Array(M * 3), ka = new Float32Array(M * 2); for (let i = 0; i < M; i++) { pa.set(S.slice(i * 8, i * 8 + 3), i * 3); ca.set(S.slice(i * 8 + 3, i * 8 + 6), i * 3); ka.set(S.slice(i * 8 + 6, i * 8 + 8), i * 2); } S.length = 0;
  lg.setAttribute('position', new T.BufferAttribute(pa, 3)); lg.setAttribute('c', new T.BufferAttribute(ca, 3)); lg.setAttribute('k', new T.BufferAttribute(ka, 2));
  const LU = { t: { value: 0 }, on: { value: 1 }, red: { value: 0 }, h: { value: 700 }, bz: { value: q } };
  const LM = new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: LU,
    vertexShader: `attribute vec3 c;attribute vec2 k;uniform float t,on,red,h,bz;varying vec3 v;varying float b;
vec3 hue(float x){return clamp(abs(fract(x+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
void main(){vec4 p=modelViewMatrix*vec4(position,1.);float ty=floor(k.y+.001),r=fract(k.y),tw=.62+.38*sin(t*(1.2+r*3.)+r*40.);vec3 C=c;
 if(ty==1.){ /* the great curtain: gold with blue and red bands, then slow waves of colour, and light running down the strings */
  float x=c.x,y=c.y,s=fract(x*4.5+.5),w=smoothstep(.35,.65,.5+.5*sin(t*.21));vec3 A=s<.17?vec3(.10,.14,1.):s>.62&&s<.72?vec3(1.,.10,.04):vec3(1.,.56,.18);
  vec3 B=hue(.62+x*.22-y*.06+t*.035)*.9+.06;C=mix(A,B,w);tw=.55+.45*sin(t*2.6+y*26.+c.z*6.28);tw*=.75+.5*step(.93,fract(r+t*.4));}
 else if(ty==2.)tw=.55+.45*sin(t*3.+position.y*3.);else if(ty==3.)tw=.35+.75*step(.5,fract(t*1.4+floor(r*2.)*.5));else if(ty==4.)tw=.8+.2*sin(t*11.+r*50.)*sin(t*6.3+r*90.);
 float dead=ty==4.?1.:clamp(on*1.6-r*.6,0.,1.);C=mix(C,vec3(1.,.03,.01)*(.6+dot(C,vec3(.3))),red*(ty==4.?0.:1.));
 float d=max(-p.z,.5),z=k.x*(1.6+.5*bz)*h/d,m=max(z,1.7);v=C*tw*dead*min(1.,z*z/(m*m)*1.25+.18)*3.1*exp(-d*.0022);b=m;gl_PointSize=min(m*2.4,46.);gl_Position=projectionMatrix*p;}`,
    fragmentShader: 'varying vec3 v;varying float b;void main(){float r=length(gl_PointCoord-.5)*2.;if(r>1.)discard;float a=exp(-r*r*18.)*1.7+exp(-r*r*4.2)*.32;gl_FragColor=vec4(v*a,1.);\n#include <encodings_fragment>\n}' });
  const lamps = new T.Points(lg, LM); lamps.frustumCulled = false; lamps.renderOrder = 4; G.add(lamps);

  /* ---- people */
  const KIND = coarse ? [0, 8, 4, 10, 7, 12, 2, 14] : [0, 8, 1, 9, 2, 10, 4, 11, 6, 12, 7, 13, 14, 15], QN = KIND.length, CAP = coarse ? 13 : 22, H = [], C = { mode: 'calm', hall: false }; let ready = 0;
  function figures() { if (ready || !A.PO.q0) return !!ready; for (let i = 0; i < QN; i++) { const j = KIND[i]; A.MD['xq' + i] = A.MD['q' + j].clone(); A.PO['xq' + i] = A.wpool('xq' + i, CAP, !coarse && A.gfx() === 'ultra', A.MATWP); } ready = 1; return true; }
  const inside = (x, z, m) => { for (const b of BOX) { if (b[5] > 2) continue; const a = b[2] * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), dx = x - b[0], dz = z - b[1]; if (Math.abs(dx * c - dz * s) < b[3] + m && Math.abs(dx * s + dz * c) < b[4] + m) return true; } return Math.abs(x) < 19.8 && z < 16.6 || Math.abs(x) < 9.4 && z > 14 && z < 32.8 && Math.abs(x) > 5 + 3.2 * (z - 16.2) / 16.1 - .4 || Math.abs(x - -10.3) < 1.6 && Math.abs(z - 35) < 1; };
  const spot = () => { for (let i = 0; i < 20; i++) { const k = rnd(), x = k < .3 ? rr(-31, -16) : k < .55 ? rr(17, 31) : rr(-15, 15), z = rr(k < .3 ? 20 : k < .55 ? 24 : 34, k < .3 ? 62 : k < .55 ? 50 : 76); if (!inside(x, z, .5) && !(x > 20.5 && z > 49.5)) return [x, z]; } return [0, 50]; };
  /* the ones who stand and look: at the crib, the grotto, the stalls, the church */
  const LOOK = [[28, 17, 23.6, 22.6, 4], [-29, 14, -29, 18.6, 4.2], [0, 12, 0, 40, 9], [0, 12, 3, 24, 4.5], [-10.3, 35, -10.6, 38.4, 1.6], [0, 12, 13, 66, 4.5], [0, 12, 11, 46, 4], ...BOX.filter(b => b[3] === 2.7 && b[4] === 1.5).map(b => { const a = b[2] * Math.PI / 180; return [b[0], b[1], b[0] + Math.sin(a) * 2.6, b[1] + Math.cos(a) * 2.6, 2.1]; })];
  function people() { H.length = 0; const n = low ? 58 : coarse ? 84 : 165; for (let i = 0; i < n; i++) { const p = { q: 'xq' + i % QN, ph: rnd() * 9, sp: rr(.7, 1.25), h: rnd() * 6, w: 0, f: 0 }; if (i % 5 < 3) { const k = LOOK[i % LOOK.length], a = rnd() * 6.28, r = Math.sqrt(rnd()) * k[4]; p.x = k[2] + Math.sin(a) * r; p.z = k[3] + Math.cos(a) * r * .6; for (let t = 0; t < 6 && inside(p.x, p.z, .3); t++) { p.x = k[2] + rr(-1, 1) * k[4]; p.z = k[3] + rr(-.6, 1.4) * k[4] * .6; } p.id = 1; p.h = Math.atan2(k[0] - p.x, k[1] - p.z) + rr(-.35, .35); } else { [p.x, p.z] = spot(); [p.tx, p.tz] = spot(); } p.x0 = p.x; p.z0 = p.z; H.push(p); } }
  /* everybody runs for the gate, then out along the road */
  /* some run out into the road, the others look for shelter by the church and the stalls */
  const REF = () => { const k = rnd(), s = rnd() < .5 ? -1 : 1; return k < .5 ? [s * rr(9.5, 18), rr(17.6, 20.5)] : k < .8 ? [-31, rr(22, 60)] : [rr(-4, 4), rr(17, 25)]; };
  C.scare = () => { if (C.mode === 'flee') return; C.mode = 'flee'; for (const p of H) { p.id = 0; p.w = 0; if (rnd() < .55) { p.f = 3; [p.rx, p.rz] = REF(); p.dl = rr(0, .9); p.v = 0; p.top = rr(3.6, 5.2); continue; } p.f = 1; p.dl = rr(0, 1.1) + (p.z < 34 ? .3 : 0); p.gx = rr(-3.6, 3.6); p.e = rnd() < .5 ? -1 : 1; p.v = 0; p.top = rr(4.2, 6.1); } };
  C.calm = () => { C.mode = 'calm'; stand.reset(); people(); };
  function step(dt) {
    for (const p of H) {
      if (p.gone) { /* and come back a little later, it is Christmas */ if (C.mode === 'flee' && (p.bk = (p.bk || rr(14, 40)) - dt) < 0) { p.bk = 0; p.gone = 0; p.f = 0; p.id = 0; p.w = 0; p.x = rr(-3.5, 3.5); p.z = 84; [p.tx, p.tz] = [rr(-14, 12), rr(56, 74)]; } continue; }
      if (p.f === 3) { p.dl -= dt; if (p.dl > 0) { p.h = wrap(p.h + clamp(wrap(FH0(p) - p.h), -dt * 3, dt * 3)); continue; } p.v = damp(p.v, p.top, 3, dt); const dx = p.rx - p.x, dz = p.rz - p.z, d = Math.hypot(dx, dz); p.tm = (p.tm || 0) + dt; if (d < .8 || p.tm > 14 || p.tm > 1.5 && inside(p.x + dx / d, p.z + dz / d, .1)) { p.f = 0; p.id = 1; p.v = 0; p.tm = 0; p.h = Math.atan2(-p.x * .2, 40 - p.z) + rr(-.5, .5); continue; } p.x += dx / d * p.v * dt; p.z += dz / d * p.v * dt; p.h += wrap(Math.atan2(dx, dz) - p.h) * Math.min(1, dt * 8); p.ph += dt * p.v * 2.5; continue; }
      if (p.f) { p.dl -= dt; if (p.dl > 0) { p.h = wrap(p.h + clamp(wrap(FH0(p) - p.h), -dt * 3, dt * 3)); continue; } p.v = damp(p.v, p.top, 3, dt); let gx = p.gx, gz = 79; if (p.f === 1) { /* round the stairs and the stalls */ if (p.z < 33.5 && Math.abs(p.x) < 9.5) { gx = p.x * .6; gz = 36; } else if (p.x > 22.6 && p.z > 51) { p.f = 2; } else if (p.x > 5.2 && p.z < 78) { gx = 2.5; gz = Math.min(p.z + 5, 48); } if (p.z > 78) p.f = 2; } if (p.f === 2) { /* first past the bike stand, then along the road */ if (p.z < 91 && Math.abs(p.x) < 9.4) { gx = p.gx; gz = 93; } else { gx = p.e * 90 + p.gx; gz = 93.5 + p.e * 90 * .165 + p.gx * .5; } if (Math.abs(p.x) > 75) { p.gone = 1; continue; } }
        const dx = gx - p.x, dz = gz - p.z, d = Math.hypot(dx, dz) || 1, nx = dx / d, nz = dz / d; let ox = 0, oz = 0; for (const b of BOX) { if (b[5] > 2) continue; const ex = p.x - b[0], ez = p.z - b[1], R = Math.max(b[3], b[4]) + 1.2; if (Math.abs(ex) < R && Math.abs(ez) < R && inside(p.x + nx * .8, p.z + nz * .8, .3)) { ox += -nz * Math.sign(ex * -nz + ez * nx || 1); oz += nx * Math.sign(ex * -nz + ez * nx || 1); break; } }
        const l = Math.hypot(nx + ox * 1.6, nz + oz * 1.6) || 1; p.x += (nx + ox * 1.6) / l * p.v * dt; p.z += (nz + oz * 1.6) / l * p.v * dt; p.h += wrap(Math.atan2(nx + ox, nz + oz) - p.h) * Math.min(1, dt * 8); p.ph += dt * p.v * 2.5; continue; }
      if (p.id) continue; if (p.w > 0) { p.w -= dt; continue; } const dx = p.tx - p.x, dz = p.tz - p.z, d = Math.hypot(dx, dz); if (d < .6 || inside(p.x + dx / d * .7, p.z + dz / d * .7, .25)) { [p.tx, p.tz] = spot(); p.w = rnd() < .4 ? rr(1.5, 6) : 0; } else { p.x += dx / d * p.sp * dt; p.z += dz / d * p.sp * dt; p.h += wrap(Math.atan2(dx, dz) - p.h) * Math.min(1, dt * 5); p.ph += dt * p.sp * 5.4; }
    }
  }
  const FH0 = p => C.look ? Math.atan2(C.look[0] - p.x, C.look[1] - p.z) : p.h;
  function drawPeople() {
    const far = coarse ? 120 : 220, cx = cam.position.x, cz = cam.position.z; for (const p of H) { if (p.gone) continue; const [x, z] = W(p.x, p.z); if (Math.hypot(x - cx, z - cz) < (A.G.mode === 'menu' ? 9 : 1.8)) continue; if (A.unseen(x, z, 4) || Math.abs(x - cx) + Math.abs(z - cz) > far) continue; const run = p.f && p.v > .5, st = !run && (p.id || p.w > 0 || p.f); A.wput(A.PO[p.q], x, floor(p.x, p.z) + (run ? Math.abs(Math.cos(p.ph)) * .05 : 0), z, FH + p.h, 1, st ? A.clock() * .9 + p.ph : p.ph, st ? .07 : run ? 1.45 : 1); }
  }
  function drawHall() { const L_ = HALL.people, k = coarse ? 2 : 1; for (let i = 0; i < L_.length; i += k) { const a = L_[i], [x, z] = W(a[0], a[1]); if (A.unseen(x, z, 2)) continue; A.wput(A.PO['xq' + (i / k * 7 + (i >> 4)) % QN], x, Y0 + .02, z, FH + Math.PI + .12 * Math.sin(i * 9.1), 1, A.clock() * .9 + i, .05); } }

  /* ---- walls for the flying hero and the giants */
  { const S_ = 1.5; let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const q_ of BOX) { const [x, z] = W(q_[0], q_[1]), r = Math.hypot(q_[3], q_[4]) + 2; a = Math.min(a, x - r); b = Math.min(b, z - r); c = Math.max(c, x + r); d = Math.max(d, z + r); } const w = Math.ceil((c - a) / S_), h = Math.ceil((d - b) / S_), hi = new Uint8Array(w * h), lo = new Uint8Array(w * h);
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const [x, z] = L(a + (i + .5) * S_, b + (j + .5) * S_); for (const q_ of BOX) { const t = q_[2] * Math.PI / 180, e = Math.cos(t), s = Math.sin(t), dx = x - q_[0], dz = z - q_[1]; if (Math.abs(dx * e - dz * s) < q_[3] + .3 && Math.abs(dx * s + dz * e) < q_[4] + .3) { const v = Math.min(255, Math.round(q_[6] / .15)); if (v > hi[j * w + i]) { hi[j * w + i] = v; lo[j * w + i] = Math.round(q_[5] / .15); } } } }
    /* a roof of the bike stand that has flown away is no wall any more; -1: all are back */
    const all = hi.slice(), cut = (n, back) => { if (back) { hi.set(all); return; } const [u, v] = BAYS[n]; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { if (!hi[j * w + i]) continue; const X = a + (i + .5) * S_ - OX, Z = b + (j + .5) * S_ - OZ, x = X * FC - Z * FS, z = X * FS + Z * FC; if (Math.abs(x - u) < 3.7 && Math.abs(z - v) < 3.5) hi[j * w + i] = 0; } };
    C.top = { k: 'xyard', on: 0, S: S_, a, b, w, h, hi, lo, cut }; }
  Object.assign(C, { W, OX, OZ, FH }); const stand = makeStand(A, C, { bay: by.g, sign: sg.g, tick: tk.g }, low);

  Object.assign(C, { G, stand, L, FH, floor, LU, hallMesh: hall, H, count: M, crowd: () => H.filter(p => !p.gone).length,
    show(on) { G.visible = !!on; C.top.on = on ? 1 : 0; stand.show(on); if (on) { figures(); if (!H.length) people(); } LU.on.value = 1; LU.red.value = 0; },
    inHall(on) { C.hall = !!on; hall.visible = !!on; yard.visible = !on; stand.show(!on && G.visible); },
    step(dt) { if (G.visible && !C.hall) { step(dt); stand.step(dt); } },
    /* one of them comes down near people: those run to another place */
    near(X, Z, R) { if (!G.visible) return; stand.land(X, Z, R * .5); const [x, z] = L(X, Z); for (const p of H) if (!p.gone && !p.f && Math.hypot(p.x - x, p.z - z) < R) { p.f = 3; p.id = 0; p.w = 0; p.dl = rr(0, .3); p.v = 0; p.tm = 0; p.top = rr(4, 5.6); [p.rx, p.rz] = REF(); if (Math.hypot(p.rx - x, p.rz - z) < R) p.rx *= -1; } },
    draw(dt) { if (!G.visible) return; LU.t.value = (LU.t.value + dt) % 3000; hm.uniforms.t.value = LU.t.value; LU.h.value = ren.domElement.height * .5 / Math.tan(cam.fov * Math.PI / 360); if (!ready) figures(); stand.park(); const d = Math.hypot(cam.position.x - OX, cam.position.z - OZ), g = lods[d > 420 ? 2 : d > (coarse ? 64 : 170) ? 1 : 0] || lods[0]; if (yard.geometry !== g) yard.geometry = g; lg.setDrawRange(C.hall ? yardN : 0, C.hall ? M - yardN : yardN); if (ready && d < 260) (C.hall ? drawHall : drawPeople)(); },
    /* soft pools of light on the snow and on the people */
    light(dot, x, z, n, B) { if (!G.visible || Math.hypot(x - OX, z - OZ) > 260) return n; const o = LU.on.value, r = LU.red.value > .5, D = (u, v, b, R, a) => { const q_ = W(u, v); dot(b, q_[0], q_[1], R, a * o); }; if (C.hall) { for (let v = 6; v > -34; v -= 8) for (const u of [-6, 6]) dot(B.w, ...W(u, v), 11, 1); return n; }
      D(0, 26, r ? B.r : B.w, 25, r ? .26 : .5); for (const u of [-24, 0, 22]) for (const v of [30, 46, 62]) D(u, v, r ? B.r : B.w, 16, r ? .3 : .58); D(-31, 16, B.p, 12, .7); D(26, 20, B.s, 10, .6); for (const b of BAYS) D(b[0], b[1], B.w, 7, .75); D(34.4, 89, B.w, 9, .6); D(0, 78, B.w, 12, .6); for (const b of BOX) if (b[3] === 2.7 && b[4] === 1.5) D(b[0] + Math.sin(b[2] * Math.PI / 180) * 2, b[1] + Math.cos(b[2] * Math.PI / 180) * 2, B.w, 6, .6); return n; }
  });
  return C;
}
