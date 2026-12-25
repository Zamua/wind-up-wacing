// The big parked cars are toys too, only in their size. Honk at one and it gives back what you said, in its own deep voice and in your rhythm, and then the next one down the street has heard it. Whoever runs into one sets it off. The one with the big cone on its roof doesn't honk, it plays.
// new Parked(S, [[kind, x, y, yaw, height], ...]), places as in bake/
import { V, clamp, T } from '../beast.js'; import { Glows } from '../../gfx/fx.js'; import { lsfx, far, HOOT } from './sound.js';
const K = 58, AMBER = '#ff8a1e', TUNE = [[[0, 0], [1, 4], [2, 7], [3, 4], [4, 9], [6, 7]], [[0, 5], [1, 9], [2, 12], [3, 9], [4, 7], [6, 4]], [[0, 2], [1, 5], [2, 9], [3, 7], [4, 5], [5, 4], [6, 2]], [[0, 4], [1, 7], [2, 12], [3, 11], [4, 12], [5.5, 7], [6.5, 12]]];
export class Parked {
  constructor(S, L) {
    this.S = S; this.t = 0; this.q = []; this.beat = []; this.v0 = 0; const G = []; this.L = L.map(([kind, x, y, yaw, h = 0], i) => { const c = Math.cos(yaw), n = Math.sin(yaw), at = (a, u, r) => [x + (a * c + r * n) * K, h + u * K, -(y + (a * n - r * c) * K)]; for (const [a, u] of [[1.93, .70], [-1.93, .72]]) for (const r of [-.64, .64]) G.push({ p: at(a, u, r), s: 2.6, c: AMBER, e: 0, k: 'bulb' }); return { i, kind, x, z: -y, c, n: -n, h, on: 0, k: 0 }; });
    this.gl = new Glows(S.core, G); this.gl.geo.attributes.iC.setUsage(T.DynamicDrawUsage);
  }
  // how far it is from the bodywork, seen from above
  dist(o, p) { const x = p.x - o.x, z = p.z - o.z, a = Math.abs(x * o.c + z * o.n), b = Math.abs(z * o.c - x * o.n); return Math.hypot(Math.max(0, a - 2.05 * K), Math.max(0, b - .86 * K)); }
  lit(o, v) { const A = this.gl.geo.attributes.iC; for (let i = 0; i < 4; i++) A.setW(o.i * 4 + i, v); A.needsUpdate = true; }
  after(s, f) { this.q.push([this.t + s, f]); }
  one(o, d = .2, k = 1) { const p = V(o.x + o.c * K * 1.6, o.h + 30, o.z + o.n * K * 1.6), q = far(this.S, p, 900, .7); lsfx('hoot', { ...q, k: HOOT[o.kind] * k, d }); this.lit(o, .6); o.off = this.t + d + .05; }
  play(o) { const T_ = TUNE[o.k++ % TUNE.length], b = .17, p = V(o.x, o.h + 90, o.z); this.busy = this.t + 7.2 * b + .3; for (const [t, n] of T_) this.after(t * b, () => { lsfx('bell', { ...far(this.S, p, 500, .6), k: 523 * 2 ** (n / 12) }); this.lit(o, n % 2 ? .25 : .6); o.off = this.t + .1; }); }
  honk(p) { if (this.busy > this.t) return; if (!this.beat.length && !this.L.some(o => this.dist(o, p) < 95)) return; if (this.alarm) { this.alarm = null; return; } this.beat.push(this.t); this.from = p.clone(); }
  // what was said goes from one to the next
  answer() {
    const B = this.beat.slice(0, 7).map(t => t - this.beat[0]), done = new Set(); this.beat = []; let at = 0, p = this.from, o = this.L.filter(q => this.dist(q, p) < 95).sort((a, b) => this.dist(a, p) - this.dist(b, p))[0]; while (o && done.size < 5) { const q = o; done.add(o); if (o.kind === 'sundae') { this.after(at, () => this.play(q)); at += 1.5; } else { for (const [i, t] of B.entries()) this.after(at + t, () => this.one(q, i === B.length - 1 ? .26 : .14)); at += B.at(-1) + .55; } const c = V(o.x, 0, o.z); o = this.L.filter(q => !done.has(q) && Math.hypot(q.x - c.x, q.z - c.z) < 560).sort((a, b) => Math.hypot(a.x - c.x, a.z - c.z) - Math.hypot(b.x - c.x, b.z - c.z))[0]; } this.busy = this.t + at;
  }
  tick(dt) {
    if (!dt) return; const t = this.t += dt, S = this.S; if (this.beat.length && t - this.beat.at(-1) > .62) this.answer(); if (this.q.length) { const D = this.q.filter(q => q[0] <= t); if (D.length) { this.q = this.q.filter(q => q[0] > t); for (const [, f] of D) f(); } } for (const o of this.L) if (o.off && o.off < t) { o.off = 0; this.lit(o, 0); } if (S.mode !== 'roam') { this.alarm = null; return; }
    const me = S.sess.me, v = me.c.p ? Math.hypot(me.c.v.x, me.c.v.z) : 0; if (this.v0 - v > 9 && !this.alarm && !(this.calm > t)) { const o = this.L.find(q => this.dist(q, me.v.mid) < 3.4 && me.v.mid.y < q.h + 60); if (o) { this.alarm = { o, n: 0, t: t + .1 }; this.q = []; } } this.v0 = v;
    const a = this.alarm; if (a && t > a.t) { a.t = t + .34; if (a.o.kind === 'sundae') { if (!(a.n % 4)) this.play(a.o); } else this.one(a.o, .2, a.n % 2 ? 1.33 : 1.6); if (++a.n > 11) { this.alarm = null; this.calm = t + 5; } }
  }
  dispose() { this.gl.dispose(); }
}
