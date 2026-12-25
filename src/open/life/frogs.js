// Frogs on the bank of a pond. They let you come quite near, then they are gone with a plop, look out of the water for a while and climb back on land when it is quiet. Shape: bake/frog.py.
// new Frogs(S, [{ at: [x, y, yaw], to: [x, y] in the water }, ...]), places as in bake/
import { Body, V, clamp, turn, T } from '../beast.js'; import { lsfx, far } from './sound.js';
const R = Math.random;
class Frog extends Body {
  constructor(S, o, i) { super(S.core, S.sess.rv, S.shapes.frog, { lift: 2, dark: .5 }); this.S = S; this.i = i; this.K = 1.02 + (i * .37 % 1) * .3; this.g.scale.setScalar(this.K); this.land = V(o.at[0], 0, -o.at[1]); this.land.y = S.ground(this.land.x, this.land.z); this.dir = o.at[2] || 0; this.pool = V(o.to[0], 0, -o.to[1]); this.p = this.land.clone(); this.st = 'sit'; this.t = R() * 5; this.puff = 0; this.tilt = 0; this.show(); }
  show() { const a = this.st === 'leap'; this.b.sit.s.setScalar(a ? .001 : 1); this.b.throat.s.setScalar(a ? .001 : 1 + this.puff * .75); this.b.leap.s.setScalar(a ? 1 : .001); this.b.leap.q.setFromAxisAngle(V(0, 0, 1), this.tilt); const w = this.st === 'swim'; this.put(this.p.x, this.p.y, this.p.z, this.dir, w ? [.01, .01, 0, 0] : [3.0, 2.6, -.2, 0], a ? 2 : 0); }
}
export class Frogs {
  static bodies = ['park_frog'];
  constructor(S, L) { this.S = S; this.wl = S.turf && S.turf.land.wl; this.L = L.map((o, i) => new Frog(S, o, i)); }
  jump(f, to, then) { f.st = 'leap'; f.jp = { a: f.p.clone(), b: to, t: 0, d: .42 + f.p.distanceTo(to) / 90, h: 4 + f.p.distanceTo(to) * .22, then }; f.dir = Math.atan2(-(to.z - f.p.z), to.x - f.p.x); lsfx('pat', { ...this.S.near(f.p), v: .3 }); }
  dive(f) { const w = V(f.pool.x + (R() - .5) * 5, this.wl - 1.2, f.pool.z + (R() - .5) * 5); this.jump(f, w, () => { const S = this.S, D = S.sess.dust, L = S.sess.rv.light(w, 0, this.six ||= Array.from({ length: 6 }, () => V()))[2]; if (S.water && S.water.ring) S.water.ring(w.x, w.z, 1); lsfx('plop', { ...S.near(w), v: .8, k: 1.2 - f.i * .12 }); for (let i = 0; i < 12; i++) { const a = R() * 6.28, q = D.add(w.x, this.wl + .1, w.z, Math.cos(a) * 5, 7 + R() * 7, Math.sin(a) * 5, .06, .6, [.1 + L.x * .5, .1 + L.y * .55, .12 + L.z * .6], .8, 1); q.floor = this.wl; } f.st = 'swim'; f.t = 9 + R() * 8; f.p.y = this.wl - 4; f.dive = 1.6; }); }
  honk(p) { this.L.forEach(f => { if (f.st === 'sit' && f.p.distanceTo(p) < 70) f.hurry = .1 + R() * .5; }); }
  tick(dt) {
    if (!dt || this.wl === undefined) return; const S = this.S, me = S.sess.me, m = me.v.mid, v = Math.abs(me.c.speed); for (const f of this.L) {
      const see = S.far(f.p); f.on = see < 2; if (see === 2 && f.st !== 'leap') continue; const d = f.p.distanceTo(m); f.t -= dt; f.puff = Math.max(0, f.puff - dt * 5); if (f.hurry !== undefined && (f.hurry -= dt) < 0) { f.hurry = undefined; if (f.st === 'sit') this.dive(f); }
      if (f.st === 'sit') { if (d < 12 || d < 26 && v > 14) { this.dive(f); this.L.forEach(q => { if (q !== f && q.st === 'sit' && q.p.distanceTo(f.p) < 40) q.hurry ??= .25 + R() * .8; }); } else if (f.t < 0) { f.t = 2.5 + R() * 6; f.puff = 1; if (d < 170) lsfx('croak', { ...far(S, f.p, 190, .4), k: 1.15 - f.i * .13 }); } }
      else if (f.st === 'leap') { const j = f.jp; j.t += dt; const u = clamp(j.t / j.d, 0, 1); f.p.lerpVectors(j.a, j.b, u); f.p.y += 4 * j.h * u * (1 - u); f.tilt = Math.atan2(j.h * 4 * (1 - 2 * u), Math.hypot(j.b.x - j.a.x, j.b.z - j.a.z)) * .7; if (u >= 1) { f.st = 'sit'; j.then(); } }
      else { if (f.dive > 0) f.dive -= dt; const y = this.wl - (f.dive > 0 ? 4 : 1.86 * f.K) + Math.sin(S.sess.t * 1.7 + f.i) * .08; f.p.y += (y - f.p.y) * Math.min(1, dt * 3); f.dir += turn(Math.atan2(-(m.z - f.p.z), m.x - f.p.x) - f.dir) * Math.min(1, dt); if (f.t < 0) { if (d > 34 && f.land.distanceTo(m) > 40) this.jump(f, f.land.clone(), () => { f.t = 2; lsfx('pat', { ...S.near(f.p), v: .4 }); }); else f.t = 2; } } f.show();
    }
  }
  dispose() { for (const f of this.L) f.dispose(); }
}
