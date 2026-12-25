// Fireflies: every one blinks in its own time. A loud noise puts all of them out at once, and then one dares again, and then the next. To somebody who stands still among them they come.
// new Fires(S, { beds: [[x, y, z, how far], ...], n }), places as in bake/
import { V, T } from '../beast.js'; import { Glows } from '../../gfx/fx.js';
const R = Math.random, P = V();
export class Fires {
  constructor(S, o) { this.S = S; const n = o.n || 24; this.beds = o.beds.map(([x, y, z, r]) => ({ p: V(x, z, -y), r })); this.L = Array.from({ length: n }, (_, i) => { const d = this.beds[i % this.beds.length], a = R() * 6.28, r = Math.sqrt(R()) * d.r; return { d, p: V(d.p.x + Math.cos(a) * r, d.p.y + 1.5 + R() * 9, d.p.z + Math.sin(a) * r), v: V(), a: R() * 6.28, ph: R() * 6.28, f: 1.1 + R() * .8, off: 0 }; }); this.gl = new Glows(S.core, this.L.map(f => ({ p: [f.p.x, f.p.y, f.p.z], s: .5, c: '#c8ff4a', e: 0, k: 'bulb' })), { SOFT: 1 }); for (const k of ['iP', 'iC']) this.gl.geo.attributes[k].setUsage(T.DynamicDrawUsage); this.still = 0; }
  honk(p) { const N = this.L.filter(f => f.p.distanceTo(p) < 170); N.forEach((f, i) => { f.off = 2.2 + i * .35 + R() * .6; }); this.still = 0; }
  tick(dt) {
    if (!dt) return; const S = this.S, C = S.core.cam.position, me = S.sess.me, m = me.v.mid, v = Math.abs(me.c.speed); const near = this.beds.some(b => Math.hypot(b.p.x - C.x, b.p.z - C.z) < 420 + b.r); this.gl.m.visible = near; if (!near) return; this.still = S.mode === 'roam' && v < 2 ? this.still + dt : 0; const A = this.gl.geo.attributes, t = S.sess.t;
    this.L.forEach((f, i) => { f.a += (R() - .5) * dt * 7; const come = this.still > 2 && f.p.distanceTo(m) < 60, h = come ? P.set(m.x + Math.cos(i * 2.4 + t * .4) * (4 + i % 4), m.y + 1.6 + (i % 5) * .8, m.z + Math.sin(i * 2.4 + t * .4) * (4 + i % 4)) : f.d.p, x = h.x - f.p.x, z = h.z - f.p.z, y = (come ? h.y : f.d.p.y + 5 + 3 * Math.sin(t * .5 + i)) - f.p.y, l = Math.hypot(x, z), out = come || l > f.d.r ? 5 / (l || 1) : 0; f.v.x += (Math.cos(f.a) * 3.4 + x * out * .9 - f.v.x) * dt * 2; f.v.z += (Math.sin(f.a) * 3.4 + z * out * .9 - f.v.z) * dt * 2; f.v.y += (y * .5 - f.v.y) * dt * 2; f.p.addScaledVector(f.v, dt); f.off = Math.max(0, f.off - dt); const k = f.off ? 0 : Math.pow(Math.max(0, Math.sin(t * f.f + f.ph)), 3); A.iP.setXYZW(i, f.p.x, f.p.y, f.p.z, 3 * Math.min(1, Math.max(.2, f.p.distanceTo(C) / 45))); A.iC.setW(i, k * 1.4); });
    A.iP.needsUpdate = A.iC.needsUpdate = true;
  }
  dispose() { this.gl.dispose(); }
}
