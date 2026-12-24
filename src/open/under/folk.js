// The small ones of the drain: a sock, a chess knight, a rubber duck, and the rat in its pipe.
import { Soft, V, lerp, clamp, PI, turn, T } from '../soft.js';
const E = new T.Euler(), Q = new T.Quaternion(), HOP = { hy: [3, .6], hp: [3, .5], hr: [2.6, .4], sq: [4, .24], fall: [2.4, .4], up: [2, .5], jaw: [5, .6], bob: [3, .3] };
// one that gets about in hops. A chess knight only knows one way: two ahead and one aside
class Hopper extends Soft {
  constructor(core, rv, shape, w, at, o) { super(core, rv, shape, w, at, HOP, { hy: 0, hp: 0, hr: 0, sq: 0, fall: 0, up: 0, jaw: 0, bob: 0 }, o); this.hopT = 0; }
  hop(b, h = 2.2, d = .34) { this.air = { a: this.p.clone(), b: V(b.x, b.y ?? this.p.y, b.z), t: 0, d, h }; return this; }
  jump(h = 2, d = .36) { return this.hop(this.p, h, d); }
  hops(dt, L, V_) { const A = this.air; if (A) { A.t += dt; const k = Math.min(1, A.t / A.d); this.p.lerpVectors(A.a, A.b, k); this.p.y += Math.sin(k * PI) * A.h; if (k >= 1) { this.p.copy(A.b); this.air = null; this.a.hit({ sq: 9 }); this.land && this.land(this); } } else if (this.todo.length) { const g = this.todo[0], dx = g.x - this.p.x, dz = g.z - this.p.z, d = Math.hypot(dx, dz); if (d < .8) this.todo.shift(); else { const l = Math.min(d, L), a = Math.atan2(-dz, dx); this.want = a; if (Math.abs(turn(a - this.dir)) < .9) this.hop({ x: this.p.x + dx / d * l, y: g.y, z: this.p.z + dz / d * l }, 1 + l * .2, l / (this.max || V_)); } } const s = turn(this.want - this.dir); this.dir += s * (1 - Math.exp(-dt * 9)); }
  rise() { return this.air ? this.p.y - lerp(this.air.a.y, this.air.b.y, this.air.t / this.air.d) : 0; }
}
export class Knight extends Hopper {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, w, at, { lift: 2, dark: .8 }); this.act(0); }
  // the way to a place, as a knight goes
  to(p) { const L = [], a = { x: this.p.x, z: this.p.z }; let g = 0, s = 1; while (Math.hypot(p.x - a.x, p.z - a.z) > 3.4 && g++ < 30) { const y = Math.atan2(-(p.z - a.z), p.x - a.x), ax = Math.abs(Math.cos(y)) > Math.abs(Math.sin(y)), dx = Math.sign(p.x - a.x) || 1, dz = Math.sign(p.z - a.z) || 1; s = -s; if (ax) { L.push({ x: a.x + dx * 3, z: a.z }); a.x += dx * 3; a.z += (Math.abs(p.z - a.z) > 1.5 ? dz : s) * 1.5; } else { L.push({ x: a.x, z: a.z + dz * 3 }); a.z += dz * 3; a.x += (Math.abs(p.x - a.x) > 1.5 ? dx : s) * 1.5; } L.push({ ...a }); } this.go(L, 11); return this; }
  act(dt) { this.t += dt; this.hops(dt, 3.2, 11); const v = this.a.tick(dt), B = this.b.body, q = v.sq * .03; B.s.set(1 + q, 1 - q * 1.6, 1 + q); B.q.setFromEuler(E.set(v.fall * PI / 2 + v.hr, v.hy * .5, v.hp * .3, 'YZX')); B.p.set(0, lerp(1.6, 1.15, Math.abs(v.fall)), 0); this.put(this.p.x, this.p.y, this.p.z, this.dir, [1.7, 1.7, 0, 0], this.rise()); }
}
export class Duck extends Hopper {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, w, at, { lift: 2, dark: .75 }); this.act(0); }
  act(dt) { this.t += dt; this.hops(dt, 4, 9); const v = this.a.tick(dt), B = this.b.body, q = v.sq * .04; B.s.set(1 + q, 1 - q * 1.5, 1 + q); B.q.setFromEuler(E.set(v.fall * 1.75 + v.hr * .6 + Math.sin(this.t * 1.7) * .02, 0, v.hp * .25, 'YZX')); B.p.set(0, lerp(1.4, 1.3, Math.abs(v.fall)), 0); this.hang('head', 'body', clamp(v.hy, -1.2, 1.2), v.hp * .7, v.hr * .5); this.b.head.s.copy(B.s); this.put(this.p.x, this.p.y, this.p.z, this.dir, [2.3, 1.8, 0, 0], this.rise()); }
}
// a sock with two buttons for eyes. up: it stands like a snake that wants to see something
export class Sock extends Soft {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, w, at, HOP, { hy: 0, hp: 0, hr: 0, sq: 0, fall: 0, up: 1, jaw: 0, bob: 0 }, { lift: 2.5, dark: .65 }); this.ph = 0; this.act(0); }
  act(dt) {
    this.t += dt; this.walk(dt, .8, 6); const v = this.a.tick(dt), b = this.b, go = clamp(this.v / 6, 0, 1), up = clamp(v.up * (1 - go) * (1 - v.fall), 0, 1.2); this.ph += dt * this.v * .9; const w = (.5 + .5 * Math.sin(this.ph)) * go, sw = Math.sin(this.t * 1.3) * .05 * up, S0 = b.s0; S0.p.set(-5.6 + w * 1.3 + up * 1.6, 1.0, 0); S0.q.setFromEuler(E.set(v.fall * .5, 0, w * .75 + up * .05, 'YZX')); this.hang('s1', 's0', 0, up * .55 - w * .55, sw); this.hang('s2', 's1', v.hy * .25, up * .75 - w * .85, sw); this.hang('s3', 's2', v.hy * .75, -up * 1.18 + w * .62 + v.hp * .8 - v.fall * .1, v.hr); this.hang('jaw', 's3', 0, -clamp(v.jaw, 0, 1.4) * .7); if (v.fall > .3) for (const n of ['s1', 's2', 's3']) b[n].p.y = Math.max(.9, b[n].p.y);
    this.put(this.p.x, this.p.y, this.p.z, this.dir, [lerp(6.4, 4.2, up), 1.9, up * -1.2, 0]);
  }
}
const RP = { hy: [4, .6], hp: [4, .6], hr: [3, .5], sit: [3, .6], tw: [2, .3], jaw: [9, .7], ear: [6, .4], ax: [5, .6], ay: [5, .6], sq: [4, .3] };
export class Rat extends Soft {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, w, at, RP, { hy: 0, hp: 0, hr: 0, sit: 1, tw: 0, jaw: 0, ear: 0, ax: 0, ay: 0, sq: 0 }, { lift: 4, dark: .75 }); this.ph = 0; this.nib = 0; this.act(0); }
  get paws() { return this.at('foreR', V(1.9, .2, -.6)).add(this.at('foreL', V(1.9, .2, .6))).multiplyScalar(.5); }
  act(dt) {
    this.t += dt; this.walk(dt, 1, 7); const v = this.a.tick(dt), b = this.b, go = clamp(this.v / 10, 0, 1), sit = clamp(v.sit * (1 - go), 0, 1); this.ph += dt * this.v * .75; const n = this.nib ? Math.sin(this.t * 26) : 0, br = Math.sin(this.t * 5) * .012, h = b.hip; h.p.set(h.r.x, h.r.y + Math.abs(Math.sin(this.ph)) * .3 * go, 0); h.q.setFromEuler(E.set(Math.sin(this.ph) * .06 * go, 0, 0, 'YZX')); h.s.setScalar(1 + br); const c = this.hang('chest', 'hip', 0, lerp(-.62, .12, sit), 0); c.s.setScalar(1 + br); this.hang('head', 'chest', clamp(v.hy, -1.2, 1.2), v.hp + lerp(.45, -.05, sit) + n * .02, v.hr); this.hang('jaw', 'head', 0, -v.jaw * .3 - (this.nib ? .12 + .12 * n : 0));
    for (const [k, s] of [['R', 1], ['L', -1]]) { this.hang('ear' + k, 'head', 0, -v.ear * .5, 0); const sw = Math.sin(this.ph + (s > 0 ? 0 : PI)) * go; this.hang('arm' + k, 'chest', 0, sw * .8 - (1 - sit) * .5 + v.ay * .5 + n * .05, 0); this.hang('fore' + k, 'arm' + k, 0, sw * .3 - (1 - sit) * .5 + v.ay * .6, 0); this.hang('foot' + k, 'hip', 0, -sw * .5, 0); }
    let o = 'hip'; for (let i = 0; i < 4; i++) { this.hang('t' + i, o, Math.sin(this.t * 1.6 - i * .8) * .07 + v.tw * .2, 0); if (i) this.b['t' + i].p.y = this.b['t' + i].r.y; o = 't' + i; } this.put(this.p.x, this.p.y, this.p.z, this.dir, [4.6, 3.2, -.3, 0]);
  }
}
