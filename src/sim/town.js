// The moving parts of the four places in town: the classroom, the library, the bakery and the swimming pool. Like the others they follow the race clock and nothing else.
import { V, add, sub, mul, dot, len, norm, cross, clamp, sat, lerp } from './math.js'; import { Machine, KINDS, UNSEEN, knock, hash } from './machines.js';
const G_ = 26, TAU = Math.PI * 2, mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const spot = (T, p, r = 4) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - p[0], T.P[i].z - p[2]) + Math.abs(T.P[i].y - p[1]) * 2; if (d < bd) { bd = d; b = i; } } return bd < r * 3 ? T.S[b] : null; };   // how far along the course a place is
const ahead = (T, a, b) => { let d = (b - a) % T.len; if (d > T.len / 2) d -= T.len; if (d < -T.len / 2) d += T.len; return d; };
// c.lug: when a car last touched something heavy that moves. That costs speed, not the direction (as in far.js)
const steady = (c, t, dt) => {
  if (!(c.lug <= t && c.lug > t - .2)) { c.lugv = len(c.v); return; } const w = c.body.angvel(), y = dot(w, c.u), k = clamp(y, -1.7, 1.7) - y; if (k) c.body.setAngvel(add(w, c.u, k), true);
  c.lugv = Math.max(c.lugv || 0, 24) + 50 * dt; const v = len(c.v), up = Math.min(c.v.y, 7); if (v > c.lugv || up < c.v.y) { const e = Math.min(1, c.lugv / v); c.body.setLinvel(V(c.v.x * e, Math.min(up, c.v.y * e), c.v.z * e), true); }
};
// ---- the classroom: its walls hold a car (world.hug); over the blackboard goes a sponge
class School extends Machine {
  constructor(w, M) {
    super(w, M); const T = w.track, e = M.erase; this.er = this.body(this.R.ColliderDesc.roundCuboid(M.box[0] / 2 - .4, M.box[2] / 2 - .4, M.box[1] / 2 - .4, .4), { g: UNSEEN | 2 }); this.se = spot(T, [e.x, e.y, e.z], 20);
  }
  sponge(t) { const e = this.M.erase, a = t * TAU / e.per; return { p: V(e.x, e.y + Math.sin(a) * e.a, e.z + this.M.box[1] / 2), v: V(0, Math.cos(a) * e.a * TAU / e.per, 0) }; }
  tick(dt, t) {
    this.bt = t; const q = this.sponge(t); this.move(this.er, q.p, null, dt);
    this.cars(c => {
      if (Math.abs(c.p.z - q.p.z) < 5 && Math.abs(c.p.x - q.p.x) < 7 && Math.abs(c.p.y - q.p.y) < 6 && knock(c, V(q.p.x, q.p.y, c.p.z), q.v, 3.0, dt, { max: 24, e: .5 }) > 4) this.say('puff', q.p, .8);
    });
  }
  busy(p) { const e = this.M.erase; return Math.abs(p.x - e.x) < 12 && Math.abs(p.z - e.z) < 9 && p.y > 40; }
  hums() { return []; }
  mind(c, b) { const T = this.w.track, d = ahead(T, c.s, this.se), v = Math.max(9, c.speed); if (d < -3 || d > 42) return null; const q = this.sponge((this.bt || 0) + Math.max(0, d) / v), i = T.idx(this.se); return { lat: dot(sub(q.p, T.P[i]), T.R[i]), r: 4.2 }; }
}
KINDS.school = School;
// ---- the library: two archive shelves roll to and fro in the aisle, so that three ways through get wider and narrower in turn, and the page of a big picture book turns over the road
class Library extends Machine {
  constructor(w, M) {
    super(w, M); const T = w.track, a = M.arch; this.sh = [0, 1].map(() => this.body(this.R.ColliderDesc.cuboid(a.t / 2, a.h / 2, a.l / 2), { g: UNSEEN | 2, f: .15, r: .1 })); this.s0 = spot(T, [a.x, 0, a.z], 9); this.sb = spot(T, [M.book.x, M.book.y, M.book.z], 9); this.slap = -9;
  }
  // how wide the three ways are at t, from the left (small x) to the right. Together always the same, and none too narrow for a car
  ways(t) { const a = this.M.arch, m = (a.w - 2 * a.t) / 3, p = t * TAU / a.per; return [0, 1, 2].map(k => m + a.a * Math.sin(p + k * TAU / 3)); }
  shelf(k, t) { const a = this.M.arch, w = this.ways(t); return a.x - a.w / 2 + w[0] + a.t / 2 + (k ? w[1] + a.t : 0); }
  // the page: 0 it lies on one side, 1 on the other. It rests, then it turns within a second and a half
  page(t) { const p = this.M.book.per, n = Math.floor(t / p), u = mod(t, p) / p, k = ss(.74, 1, u); return { n, a: (n % 2 ? 1 - k : k), up: Math.sin(Math.PI * k), k, dir: n % 2 ? -1 : 1 }; }
  tick(dt, t) {
    const M = this.M, a = M.arch, b = M.book; this.bt = t; for (const k of [0, 1]) this.move(this.sh[k], V(this.shelf(k, t), a.h / 2 + .3, a.z), null, dt);
    this.cars(c => {      // squeezed: pushed out along the way and no harm done
      if (c.p.y > 6 || Math.abs(c.p.z - a.z) > a.l / 2 + 3) return; for (const k of [0, 1]) if (Math.abs(c.p.x - this.sh[k].p.x) < a.t / 2 + 2.3) c.lug = t;
    });
    // the page comes down on whoever is under it: a slap, and a hop out of it
    const q = this.page(t); if (q.k > .5 && this.sl !== q.n) { this.sl = q.n; this.say('page', V(b.x, 5, b.z), 1); }
    if (q.k > .55 && q.k < .97) this.cars(c => { const x = c.p.x - b.x, z = (c.p.z - b.z) * q.dir; if (Math.abs(x) > b.l / 2 || c.p.y > b.y + 6 || z < 0 || z > b.w || c.slapped === q.n) return; const h = Math.sin(Math.PI * q.k) * z / Math.max(.2, -Math.cos(Math.PI * q.k)); if (h > 2.2) return; c.slapped = q.n; c.push(V(0, 5.5, q.dir * 7)); c.body.applyTorqueImpulse(V(0, -q.dir * 1.2 * c.m, 0), true); c.hurt = Math.max(c.hurt || 0, .8); c.events.push(['hit', 6]); this.say('slap', c.p, 1); });
    this.cars(o => steady(o, t, dt));
  }
  busy(p) { const a = this.M.arch, b = this.M.book; return p.y < 8 && (Math.abs(p.x - a.x) < a.w / 2 + 2 && Math.abs(p.z - a.z) < a.l / 2 + 12 || Math.abs(p.x - b.x) < b.l / 2 + 4 && Math.abs(p.z - b.z) < b.w + 2); }
  clear(a) { const A = this.M.arch; if (Math.abs(a.p.x - A.x) > A.w / 2 || Math.abs(a.p.z - A.z) > A.l / 2 + 4 || a.p.y > 4) return null; return this.lane(this.bt || 0, 1.5); }
  lane(t, e) { const a = this.M.arch, w = this.ways(t + e); let k = 0; for (const j of [1, 2]) if (w[j] > w[k]) k = j; const n = this.ways(t), x = [n[0] / 2, n[0] + a.t + n[1] / 2, n[0] + 2 * a.t + n[1] + n[2] / 2]; return x[k] - a.w / 2; }
  hums() { const a = this.M.arch, t = this.bt || 0, v = Math.abs(this.shelf(0, t + .1) - this.shelf(0, t)) * 10; return [['shelf', V(this.shelf(0, t), 2, a.z), sat(v / 2.5), .9]]; }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, a = this.M.arch, d = ahead(T, c.s, this.s0), v = Math.max(12, c.speed), n = a.l / 2;
    if (d > -n - 2 && d < n + 1) { const w = this.ways(t), x = c.p.x - a.x + a.w / 2, e0 = w[0] + a.t / 2, e1 = w[0] + a.t * 1.5 + w[1], k = x < e0 ? 0 : x < e1 ? 1 : 2; return { aim: [w[0] / 2, w[0] + a.t + w[1] / 2, w[0] + 2 * a.t + w[1] + w[2] / 2][k] - a.w / 2 }; }
    if (d >= n + 1 && d < n + 48) return { aim: this.lane(t + (d - n) / v, .8) };
    const e = ahead(T, c.s, this.sb); if (e > -4 && e < 40) { const q = this.page(t + Math.max(0, e) / v); return { aim: -q.dir * (q.k > .02 ? 3.6 : 0) * this.side() }; } return null;
  }
  side() { const T = this.w.track; return this.sd ??= Math.sign(T.R[T.idx(this.sb)].z) || 1; }
}
KINDS.library = Library;
