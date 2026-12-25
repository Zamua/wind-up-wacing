// The power of the town. Everything that shines here was baked as a second light (bake/town.py, lm_ and hl); this turns it up, from the big bulb outwards, not without a stutter.
import { clamp } from '../../tale/stage.js'; import { wsfx } from './sound.js';
export class Power {
  constructor(S, on) {
    const J = S.sess.J, rv = S.sess.rv, set = new Set(J.meta.hallm); this.S = S; this.M = J.meshes.map((m, i) => [m, rv.mine[i]]).filter(q => set.has(q[0].m)).map(([m, u]) => ({ u: u.uniforms.uEmit, e: u.uniforms.uEmit.value, own: m.m === 'beacon' }));
    const g = S.sess.glows, B = J.meta.beacon; this.g = g; this.L = J.glows.map((q, i) => ({ e: q.e * (q.s > 10 ? .5 : 1), d: Math.hypot(q.p[0] - B[0], q.p[2] - B[2]), i })); this.far = Math.max(...this.L.map(q => q.d)); this.k = on ? 1 : 0; this.r = on ? 1e4 : -1; this.t = 99; this.on = on; this.big = on ? 1 : 0; this.put();
  }
  // v: how fast it goes out over the roofs
  start(v = 95) { if (this.on) return; this.on = true; this.t = 0; this.v = v; this.r = 0; this.n = 0; }
  snap(on = true) { this.on = on; this.t = 99; this.k = on ? 1 : 0; this.r = on ? 1e4 : -1; this.big = on ? 1 : 0; this.put(); }
  // how bright the baked light is just now. It never stands quite still, there is somebody on a treadmill behind it
  get glow() { const t = this.S.sess.t || 0; return this.k * (1 + .012 * Math.sin(t * 7.1) + .010 * Math.sin(t * 11.3)); }
  put() { for (const q of this.M) q.u.value = q.e * (q.own ? this.big : this.k > .02 ? .15 + .85 * this.k : 0); if (!this.g) return; const C = this.g.geo.attributes.iC; for (const q of this.L) C.array[q.i * 4 + 3] = q.e * clamp((this.r - q.d) / 14 + 1, 0, 1) * (this.r < 0 ? 0 : 1); C.needsUpdate = true; this.g.m.visible = this.r >= 0; }
  tick(dt) {
    if (!this.on || this.t > 12 || !dt) return; this.t += dt; const t = this.t; this.big = t < .2 ? .5 : t < .35 ? .05 : t < .6 ? .8 : t < .72 ? .2 : 1; this.r = Math.max(0, t - .8) * this.v; const f = clamp(this.r / this.far, 0, 1); this.k = clamp(f * f * (3 - 2 * f) * (t < 1.5 && Math.sin(t * 60) > .3 ? .6 : 1), 0, 1); const n = Math.floor(this.r / 40); if (n > this.n && n < 12) { this.n = n; wsfx('lamp', { v: .6 }); } if (t > 11) { this.k = 1; this.big = 1; this.r = 1e4; } this.put();
  }
}
