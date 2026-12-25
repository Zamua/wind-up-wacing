// The moving parts of the four places in town: the classroom, the library, the bakery and the swimming pool. Like the others they follow the race clock and nothing else.
import { V, add, sub, mul, dot, len, norm, cross, clamp, sat, lerp } from './math.js'; import { Machine, KINDS, UNSEEN, knock, hash } from './machines.js';
const G_ = 26, TAU = Math.PI * 2, mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const spot = (T, p, r = 4) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - p[0], T.P[i].z - p[2]) + Math.abs(T.P[i].y - p[1]) * 2; if (d < bd) { bd = d; b = i; } } return bd < r * 3 ? T.S[b] : null; };   // how far along the course a place is
const ahead = (T, a, b) => { let d = (b - a) % T.len; if (d > T.len / 2) d -= T.len; if (d < -T.len / 2) d += T.len; return d; };
const SOLID = (4 << 16) | 0xffff;      // wheels stand on it, and it takes them along
const ride = (w, k, surf) => { const h = k.b.collider(0).handle; w.surf.set(h, surf); w.moving.set(h, { w: 0, v: () => k.v }); return k; };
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
// ---- the bakery: dough that breathes on the bench, a rolling pin that rolls to and fro, a trough of dough that lifts whoever drives over it, and an oven with two belts that take turns being the quick one
const swell = (r, a, h) => r >= a ? 0 : h * .5 * (1 + Math.cos(Math.PI * r / a));      // the shape of a lump of dough: no edge anywhere
class Bakery extends Machine {
  constructor(w, M) {
    super(w, M); const R = this.R, T = w.track;
    const lump = (nx, nz, f) => { const P = [], I = []; for (let i = 0; i <= nx; i++) for (let j = 0; j <= nz; j++) P.push(...f(i / nx, j / nz)); for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) { const a = i * (nz + 1) + j, b = a + nz + 1; I.push(a, a + 1, b, b, a + 1, b + 1); } return R.ColliderDesc.trimesh(new Float32Array(P), new Uint32Array(I)); };
    this.dome = M.domes.map(([, , a, h]) => ride(w, this.body(lump(9, 22, (u, v) => { const r = u * a, q = v * TAU; return [Math.cos(q) * r, swell(r, a, h), -Math.sin(q) * r]; }), { f: .9, r: 0, g: SOLID }), 'cloth'));
    const [, , l, wd, h] = M.trough; this.tr = ride(w, this.body(lump(20, 4, (u, v) => [(u - .5) * l, swell(Math.abs(u - .5) * l, l / 2, h), (v - .5) * wd]), { f: .9, r: 0, g: SOLID }), 'cloth');
    const p = M.pin; this.pn = this.body(R.ColliderDesc.capsule(p.l / 2 - p.r, p.r).setRotation({ x: 0, y: 0, z: Math.SQRT1_2, w: Math.SQRT1_2 }), { g: UNSEEN | 2, f: .2, r: .2 });
    this.sp = spot(T, [p.x, p.y, p.z], 12); this.so = spot(T, [M.belt.x1, M.belt.y, M.belt.z], 12); this.st = spot(T, [M.trough[0], M.dy, M.trough[1]], 9);
  }
  // how far a lump has risen at t, 0 to 1: slowly up, quickly down again, one after the other along the way
  up(k, t) { const u = mod(t / this.M.dper - k * .27, 1); return u < .62 ? ss(0, .62, u) : 1 - ss(.70, .98, u); }
  rise(t) { const u = mod(t / this.M.tper, 1); return u < .55 ? ss(0, .55, u) : 1 - ss(.66, .97, u); }
  pin(t) { const p = this.M.pin, a = t * TAU / p.per; return { p: V(p.x, p.y + p.r + .06, p.z + Math.sin(a) * p.a), v: V(0, 0, Math.cos(a) * p.a * TAU / p.per), roll: Math.sin(a) * p.a / p.r }; }
  // the two belts, k 0 on the left as one drives in: v how fast, d how far they have run
  belt(k, t) { const b = this.M.belt, w = TAU / b.per, m = (b.hi + b.lo) / 2, a = (b.hi - b.lo) / 2 * (k ? -1 : 1); return { v: m + a * Math.sin(w * t), d: m * t - a / w * Math.cos(w * t) }; }
  tick(dt, t) {
    const M = this.M; this.bt = t; M.domes.forEach(([x, z, , h], k) => this.move(this.dome[k], V(x, M.dy + .05 - (h + .3) * (1 - this.up(k, t)), z), null, dt)); this.move(this.tr, V(M.trough[0], M.dy + .05 - (M.trough[4] + .3) * (1 - this.rise(t)), M.trough[1]), null, dt);
    const q = this.pin(t), p = M.pin, b = M.belt, v = [this.belt(0, t).v, this.belt(1, t).v]; this.move(this.pn, q.p, null, dt);
    this.cars(c => {
      const on = c.p.x > b.x0 && c.p.x < b.x1 && Math.abs(c.p.z - b.z) < 9 && c.p.y > b.y - .5 && c.p.y < b.y + 3 && c.ground > 0; c.belt = on ? V(-v[c.p.z > b.z ? 0 : 1], 0, 0) : null;
      if (Math.abs(c.p.x - p.x) < p.l / 2 + 2 && Math.abs(c.p.z - q.p.z) < p.r + 3.2 && c.p.y < p.y + 7 && c.p.y > p.y - 1) { const e = p.l / 2 - p.r; if (knock(c, V(clamp(c.p.x, p.x - e, p.x + e), q.p.y, q.p.z), q.v, p.r, dt, { max: 20, e: .6 }) > 4) this.say('pin', q.p, .8); }
      const [tx, tz, l, w_, h] = M.trough, over = Math.abs(c.p.x - tx) < l / 2 && Math.abs(c.p.z - tz) < w_ / 2 && c.p.y < M.dy + h + 3, u = this.rise(t); if (over && !c.dough && u > .3) this.say('dough', c.p, .7); c.dough = over;
      M.domes.forEach(([x, z, a], k) => { const i = Math.hypot(c.p.x - x, c.p.z - z) < a * .7 && c.p.y < M.dy + 5; if (i && c.lump !== k && this.up(k, t) > .35) { c.lump = k; this.say('dough', c.p, .6); } else if (!i && c.lump === k) c.lump = undefined; });
      steady(c, t, dt);
    });
  }
  busy(p) { const M = this.M; return p.y > M.dy - 2 && p.y < M.dy + 12 && (Math.abs(p.x - M.pin.x) < M.pin.l / 2 + 4 && Math.abs(p.z - M.pin.z) < 14 || Math.abs(p.x - M.trough[0]) < M.trough[2] / 2 + 2 && Math.abs(p.z - M.trough[1]) < 12 || M.domes.some(([x, z, a]) => Math.hypot(p.x - x, p.z - z) < a)); }
  hums() { const b = this.M.belt, t = this.bt || 0, q = this.pin(t); return [['oven', V((b.x0 + b.x1) / 2, b.y + 4, b.z), .7, .9], ['pin', q.p, sat(Math.abs(q.v.z) / 7), .9]]; }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, M = this.M, v = Math.max(12, c.speed), d = ahead(T, c.s, this.sp), n = M.pin.l / 2;
    if (d > -n - 3 && d < n + 44) { const q = this.pin(t + Math.max(0, d - n * .5) / v), i = T.idx(this.sp); return { lat: dot(sub(q.p, T.P[i]), T.R[i]), r: 5.4 }; }
    const o = ahead(T, c.s, this.so), L = M.belt.x1 - M.belt.x0; if (o > 0 && o < 30) { const e = t + (o + L * .4) / v, k = this.belt(0, e).v > this.belt(1, e).v ? 0 : 1, i = T.idx(this.so); return { aim: (k ? -4.1 : 4.1) * (T.R[i].z > 0 ? 1 : -1) }; }
    if (o <= 0 && o > -L) { const i = T.idx(this.so), side = c.p.z > M.belt.z ? 1 : -1; return { aim: side * 4.1 * (T.R[i].z > 0 ? 1 : -1) }; }
    return null;
  }
}
KINDS.bakery = Bakery;
// ---- the swimming pool: under water a car weighs little and everything takes its time; a mat rides on the waves; a jet by the wall pushes across; the diving board throws
class Pool extends Machine {
  constructor(w, M) {
    super(w, M); const m = M.mat, T = w.track; this.L = (m.x1 - m.x0) / m.n; this.seg = Array.from({ length: m.n }, () => ride(w, this.body(this.R.ColliderDesc.cuboid(this.L / 2 + .12, .8, m.w / 2), { f: .9, r: 0, g: SOLID }), 'cloth'));
    this.sj = spot(T, [M.jet.x, 0, 52], 12);
  }
  // the wave under the mat: it runs the way the race does, and both ends lie still
  wave(x, t) { const m = this.M.mat, u = sat((x - m.x0) / (m.x1 - m.x0)); return m.a * Math.sin(Math.PI * u) ** .7 * Math.sin(TAU * (x / m.len + t / m.per)); }
  piece(k, t) { const m = this.M.mat, a = m.x0 + k * this.L, b = a + this.L, ha = this.wave(a, t), hb = this.wave(b, t), r = Math.atan2(hb - ha, this.L); return { p: V((a + b) / 2 + Math.sin(r) * .8, m.y + (ha + hb) / 2 - Math.cos(r) * .8, m.z), r, q: { x: 0, y: 0, z: Math.sin(r / 2), w: Math.cos(r / 2) } }; }
  blow(t) { const u = mod(t / this.M.jet.per, 1); return ss(.0, .10, u) - ss(.42, .56, u); }
  wet(p) { const [a, b, c, d] = this.M.box; return p.y < this.M.wl && p.x > a && p.x < b && p.z > c && p.z < d; }
  tick(dt, t) {
    const M = this.M, B = M.board, J = M.jet; this.bt = t; for (let k = 0; k < this.seg.length; k++) { const q = this.piece(k, t); this.move(this.seg[k], q.p, q.q, dt); } const j = this.blow(t); if (j > .5) this.once('jet', Math.floor(t / J.per), () => this.say('jet', V(J.x, J.y, J.z - 8), .8));
    for (const c of this.w.cars) {
      if (!c.p) continue; const wet = this.wet(c.p), was = c.sunk; c.sunk = wet; if (wet !== !!was && was !== undefined) { this.say(wet ? 'plunge' : 'splash', c.p, clamp(Math.abs(c.v.y) / 24 + .25, .3, 1)); (this.rings ||= []).push({ t, x: c.p.x, z: c.p.z, k: clamp(Math.abs(c.v.y) / 20, .3, 1) }); if (wet) c.events.push(['wet']); }
      if (c.remote || c.ride) continue;
      if (wet) {
        const d = sat((M.wl - c.p.y) / 3), v = c.v; c.push(V(-v.x * .30 * d * dt, (G_ * .60 - v.y * (v.y < 0 ? 1.5 : .5)) * d * dt, -v.z * .30 * d * dt)); const w = c.body.angvel(); c.body.setAngvel(V(w.x * (1 - 1.4 * dt), w.y * (1 - .3 * dt), w.z * (1 - 1.4 * dt)), true);
        if (j > 0 && Math.abs(c.p.x - J.x) < 6 && c.p.y < 14 && c.p.z > J.z - J.l) { c.push(V(0, 0, -34 * j * (1 - Math.abs(c.p.x - J.x) / 7) * dt)); if (!(c.blown > t - 1.5 && c.blown <= t)) { c.blown = t; this.say('bubbles', c.p, .7); } }
      }
      if (c.ground > 0 && Math.abs(c.p.z - B.z) < B.w && c.p.x > B.x0 && c.p.x < B.x0 + 9 && c.p.y > B.y - 1 && c.speed > 10 && !(c.sprung > t - 2 && c.sprung <= t)) { c.sprung = t; this.flex = t; c.push(V(0, 4.2, 0)); c.events.push(['boing']); this.say('board', c.p, .9); }
    }
  }
  busy(p) { const m = this.M.mat, B = this.M.board; return p.y > 26 && (p.x > m.x0 - 6 && p.x < m.x1 + 6 && Math.abs(p.z - m.z) < 10 || p.x < 128 && p.x > 40 && Math.abs(p.z - B.z) < 14); }
  hums(e) { const b = this.M.box, x = clamp(e.x, b[0], b[1]), z = clamp(e.z, b[2], b[3]); return [['pool', V(x, this.M.wl, z), .8, 1]]; }
  mind(c, b) { const T = this.w.track, t = this.bt || 0, d = ahead(T, c.s, this.sj), v = Math.max(9, c.speed); if (d < -7 || d > 30) return null; const i = T.idx(this.sj); return { aim: this.blow(t + Math.max(0, d) / v) > .2 ? -4 * Math.sign(-T.R[i].z) : 0 }; }
}
KINDS.pool = Pool;
