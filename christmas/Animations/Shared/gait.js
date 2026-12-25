/* Walk and run cycles driven by the real ground speed, so the feet do not slide. */
import { foot } from '../../Characters/Shared/rig.js';
export function step(a, dt, stride, duty) {
  const v = a.speed, o = a.phase; a.phase += dt * v * duty / stride;
  for (const [h, s] of [[0, 'L'], [.5, 'R']]) if (Math.floor(a.phase + h) > Math.floor(o + h)) a.on('step', s);
  return a.phase;
}
export function legs(p, ph, o) {
  for (const [h, s] of [[0, 'L'], [o.off === undefined ? .5 : o.off, 'R']]) {
    const f = foot(ph + h, o.duty);
    p['lz' + s] = f.z * o.stride + (o.z || 0); p['ly' + s] = f.l * o.lift; p['lx' + s] = (o.x || 0);
    p['lp' + s] = f.g ? (f.s > .62 ? ((f.s - .62) / .38) ** 2 * o.heel : -(o.toe || 0) * Math.max(0, 1 - f.s * 6)) : o.heel * (1 - f.s) ** 1.2 * 1.15 - (o.toe || 0) * f.s ** 3 + (o.fold || 0) * Math.sin(Math.PI * f.s);
    p['tc' + s] = f.g ? 0 : .5 * Math.sin(Math.PI * f.s);
  }
}
