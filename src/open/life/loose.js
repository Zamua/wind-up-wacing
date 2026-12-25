// Things that stand about and give way: a car pushes them aside and never feels it. They slide along a wall, they don't go into it, and what is tall wobbles.
// new Loose(S, thing, r, { tall }): thing a Thing (tale/props.js), r its half width, tall how much it wobbles
import R3 from '@dimforge/rapier3d-compat'; import { V, clamp } from '../beast.js'; import { lsfx } from './sound.js';
const GR = (1 << 16) | 4, A = V(), D = V();
const wall = (S, p, x, z, l) => { const h = S.sess.w.w.castRayAndGetNormal(new R3.Ray(A.set(p.x, p.y + 1.6, p.z), D.set(x, 0, z)), l, true, undefined, GR); return h && Math.abs(h.normal.y) < .6 ? h : null; };
// p goes l along (x, z), as far as there is room for r, and the rest of the way along the wall
export function shove(S, p, x, z, l, r) { const h = wall(S, p, x, z, l + r), a = h ? clamp(h.timeOfImpact - r, 0, l) : l; p.x += x * a; p.z += z * a; if (!h || l - a < .01) return; let tx = -h.normal.z, tz = h.normal.x, s = tx * x + tz * z; if (Math.abs(s) < .25) s = s < 0 ? -1 : 1; const w = l - a, q = Math.sign(s); tx *= q; tz *= q; const g = wall(S, p, tx, tz, w + r), b = g ? clamp(g.timeOfImpact - r, 0, w) : w; p.x += tx * b; p.z += tz * b; }
export class Loose {
  constructor(S, t, r, o = {}) { this.S = S; this.t = t; this.m = t.m; this.p = t.m.position; this.r = r; this.tall = o.tall || 0; this.v = V(); this.a = 0; this.w = 0; this.ax = V(1, 0, 0); this.q0 = t.m.quaternion.clone(); this.snd = 0; }
  tick(dt) {
    const S = this.S, p = this.p; if (!dt) return; let hit = false; for (const o of S.sess.cars) {
      const c = o.c; if (!c.p || !o.v || !c.dims) continue; const x = p.x - c.p.x, z = p.z - c.p.z; if (x * x + z * z > (this.r + 4) ** 2 || Math.abs(c.p.y - p.y) > 4) continue; const a = x * c.f.x + z * c.f.z, b = x * c.r.x + z * c.r.z, ca = clamp(a, c.dims.tail, c.dims.nose), cb = clamp(b, -.95, .95); let na = a - ca, nb = b - cb, d = Math.hypot(na, nb); if (d >= this.r) continue; if (d < 1e-3) { na = 0; nb = b < 0 ? -1 : 1; } else { na /= d; nb /= d; } if (Math.abs(na) > .5) { nb += (b < 0 ? -1 : 1) * .5; const l = Math.hypot(na, nb); na /= l; nb /= l; }
      const nx = c.f.x * na + c.r.x * nb, nz = c.f.z * na + c.r.z * nb; shove(S, p, nx, nz, this.r - d + .02, this.r); const u = (c.v.x - this.v.x) * nx + (c.v.z - this.v.z) * nz; if (u > 0) { this.v.x += nx * u * .9; this.v.z += nz * u * .9; this.ax.set(nz, 0, -nx); this.w += clamp(u * .05, 0, .9) * this.tall; if (u > 2 && S.sess.t > this.snd) { this.snd = S.sess.t + .3; lsfx('pat', { ...S.near(p), v: clamp(u / 22, .2, .8) }); } } hit = true;
    }
    const s = Math.hypot(this.v.x, this.v.z); if (s > .05) { shove(S, p, this.v.x / s, this.v.z / s, s * dt, this.r); const k = Math.max(0, s * Math.exp(-dt * 2.2) - 9 * dt) / s; this.v.x *= k; this.v.z *= k; const y = S.ground(p.x, p.z, p.y); p.y += clamp(y - p.y, -14 * dt, 14 * dt); hit = true; } this.w += (-this.a * 90 - this.w * 5) * dt * (this.tall ? 1 : 0); this.a = clamp(this.a + this.w * dt * 6, -.3, .3); if (this.tall && (Math.abs(this.a) > .001 || hit)) this.m.quaternion.setFromAxisAngle(this.ax, this.a).multiply(this.q0); if (hit) this.t.light();
  }
}
