// The party games: their rules, the hard bumps, and the map of a playing field that the computer drivers read. No three.js in here, so it also runs in node (dev/versus.mjs).
// Online every machine drives its own car and says what that car did; whoever is host decides the rest: who holds the timer, when it rings, how much paint counts, who has won.
import { V, add, clamp, sat, rng } from './math.js'; import { DT } from './world.js';
export const VS = {   // c: the middle of the field, h: half its size, pace: how fast cars get, hit: how hard a bump sends you off, time: the longest a round lasts
  sumo: { room: 'ptable', name: 'Last car on the table', say: 'Shove the others off the table. The last one up there wins.', c: [-31, 39.1, 18], h: [47, 28], pace: .60, hit: .62, time: 100, late: [32, 70, 2.6] },
  potato: { room: 'ptown', name: 'Hot potato', say: 'Whoever has the egg timer when it rings is out. Touch another car to pass it on.', c: [8, .1, 24], h: [68, 49.4], pace: .66, hit: .22, time: 1e9, fuse: [11, 18] },
  paint: { room: 'ppaint', name: 'Paint the paper', say: 'Your wheels are full of paint. Most of the paper in your color wins.', c: [8, .1, 24], h: [62, 44], pace: .70, hit: .5, time: 60 },
  bowl: { room: 'pbowl', name: 'Car bowling', say: 'Push your ball, let it go, and race it down the lane. Most pins after three throws wins.', c: [0, 0, 0], h: [60, 60], pace: .97, hit: .2, time: 1e9, throws: 3 },   // its rules are in bowl.js
};
export const PAINTS = ['#d8281f', '#1f7fd0', '#f2b21c', '#1fa05a', '#8a4bd0', '#ee6a1f', '#e8559a', '#17a2a8'];
const WHO = { captain: 0, midnight: 1, dozer: 2, picnic: 3, nickel: 4, zip: 5, sundae: 6, biscuit: 7 };
export function tints(kinds) { const used = new Set(), L = kinds.map(k => { const i = WHO[k]; if (i === undefined || used.has(i)) return -1; used.add(i); return i; }); return L.map(i => { if (i < 0) for (i = 0; used.has(i); i++); used.add(i); return i; }); }   // every car its own paint, also when two friends drive the same toy
// What a rain of rays finds on the field: 0 free, 1 something in the way, 2 nothing underneath; and how far every spot is from either.
export class Field {
  constructor(w, g, cell = 1) {
    const [cx, y, cz] = g.c, [hx, hz] = g.h, R = w.R; Object.assign(this, { cell, x0: cx - hx - 4, z0: cz - hz - 4, nx: Math.ceil((hx * 2 + 8) / cell), nz: Math.ceil((hz * 2 + 8) / cell), y }); const K = this.k = new Uint8Array(this.nx * this.nz), box = new R.Cuboid(cell / 2, .5, cell / 2);
    for (let j = 0; j < this.nz; j++) for (let i = 0; i < this.nx; i++) { const h = w.w.castRay(new R.Ray({ x: this.x0 + (i + .5) * cell, y: y + 15, z: this.z0 + (j + .5) * cell }, { x: 0, y: -1, z: 0 }), 60, true, undefined, (1 << 16) | 4), d = h ? 15 - h.timeOfImpact : -99; K[j * this.nx + i] = d < -1.5 ? 2 : d > .95 || w.w.intersectionWithShape({ x: this.x0 + (i + .5) * cell, y: y + 1.5, z: this.z0 + (j + .5) * cell }, { x: 0, y: 0, z: 0, w: 1 }, box, undefined, (1 << 16) | 4) ? 1 : 0; }   // the ray misses a lamp post, the box does not
    this.wall = this.far(1); this.drop = this.far(2); this.dirs = Array.from({ length: 32 }, (_, i) => [Math.cos(i / 16 * Math.PI), Math.sin(i / 16 * Math.PI)]);
  }
  far(k) {   // two sweeps over the grid give the distance of every spot to the nearest one of that kind
    const { nx, nz, cell: s } = this, q = s * 1.41, D = new Float32Array(nx * nz).fill(1e3); for (let i = 0; i < D.length; i++) if (this.k[i] === k) D[i] = 0;
    const go = (i, j, L) => { let v = D[j * nx + i]; for (const [a, b, c] of L) { const x = i + a, y = j + b; if (x >= 0 && y >= 0 && x < nx && y < nz) v = Math.min(v, D[y * nx + x] + c); } D[j * nx + i] = v; };
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) go(i, j, [[-1, 0, s], [0, -1, s], [-1, -1, q], [1, -1, q]]); for (let j = nz - 1; j >= 0; j--) for (let i = nx - 1; i >= 0; i--) go(i, j, [[1, 0, s], [0, 1, s], [1, 1, q], [-1, 1, q]]); return D;
  }
  i(x, z) { const a = clamp(Math.floor((x - this.x0) / this.cell), 0, this.nx - 1), b = clamp(Math.floor((z - this.z0) / this.cell), 0, this.nz - 1); return b * this.nx + a; }
  w(x, z) { return this.wall[this.i(x, z)]; } d(x, z) { return this.drop[this.i(x, z)]; } c(x, z) { const i = this.i(x, z); return Math.min(this.wall[i], this.drop[i]); }
  out(x, z) { const e = 2.5, a = this.d(x + e, z) - this.d(x - e, z), b = this.d(x, z + e) - this.d(x, z - e), l = Math.hypot(a, b) || 1; return { x: -a / l, z: -b / l }; }   // which way the nearest edge is
  march(x, z, ax, az, far, room = 1.6) { for (let t = 1; t < far; t += 1) { const i = this.i(x + ax * t, z + az * t); if (this.wall[i] < room) return { t, k: 1 }; if (this.drop[i] < room) return { t, k: 2 }; } return { t: far, k: 0 }; }
  see(a, b, room = 1.6) { const dx = b.x - a.x, dz = b.z - a.z, l = Math.hypot(dx, dz) || 1; return this.march(a.x, a.z, dx / l, dz / l, l, room).k === 0; }
  spot(r, room = 4) { for (let q = 0; q < 200; q++) { const x = this.x0 + r() * this.nx * this.cell, z = this.z0 + r() * this.nz * this.cell; if (this.c(x, z) > room - q * .01) return { x, z }; } return this.near(this.x0 + this.nx * this.cell / 2, this.z0 + this.nz * this.cell / 2); }
  near(x, z, room = 3) { let b = null, bd = 1e9; for (let j = 0; j < this.nz; j++) for (let i = 0; i < this.nx; i++) { const q = j * this.nx + i; if (Math.min(this.wall[q], this.drop[q]) < room) continue; const X = this.x0 + (i + .5) * this.cell, Z = this.z0 + (j + .5) * this.cell, d = (X - x) ** 2 + (Z - z) ** 2; if (d < bd) { bd = d; b = { x: X, z: Z }; } } return b || { x, z }; }
  // round the houses: the furthest point that can be seen on the shortest way from a to b
  way(a, b) {
    if (this.see(a, b)) return b; const S = 2 * this.cell, nx = Math.ceil(this.nx / 2), nz = Math.ceil(this.nz / 2), n = nx * nz, P = q => ({ x: this.x0 + (q % nx + .5) * S, z: this.z0 + (Math.floor(q / nx) + .5) * S }), C = this.cc || (this.cc = Uint8Array.from({ length: n }, (_, q) => { const p = P(q); return this.c(p.x, p.z) > 1.7 ? 1 : 0; })), id = p => clamp(Math.floor((p.z - this.z0) / S), 0, nz - 1) * nx + clamp(Math.floor((p.x - this.x0) / S), 0, nx - 1);
    const s = id(a), t = id(b), D = new Float32Array(n).fill(1e9), from = new Int32Array(n).fill(-1); let Q = [t]; D[t] = 0; for (let g = 0; Q.length && g < 200; g++) { const N = []; for (const q of Q) { const x = q % nx, z = (q / nx) | 0; for (let k = 0; k < 8; k++) { const X = x + [1, -1, 0, 0, 1, 1, -1, -1][k], Z = z + [0, 0, 1, -1, 1, -1, 1, -1][k]; if (X < 0 || Z < 0 || X >= nx || Z >= nz) continue; const e = Z * nx + X; if (!C[e] && e !== s) continue; const d = D[q] + (k < 4 ? 1 : 1.42); if (d < D[e] - 1e-3) { D[e] = d; from[e] = q; N.push(e); } } } Q = N; if (D[s] < 1e8 && Q.length && Math.min(...Q.map(q => D[q])) > D[s]) break; }
    if (from[s] < 0) return b; let q = s, best = P(from[s]); for (let k = 0; k < 14 && from[q] >= 0; k++) { q = from[q]; const p = P(q); if (this.see(a, p)) best = p; } return best;
  }
}
const unit = (x, z) => { const l = Math.hypot(x, z) || 1; return { x: x / l, z: z / l }; };
export class Versus {
  constructor(w, kind, cars, o = {}) {   // o: seed, auth: am I the one who decides, tell: say it to the others, idle: only computer drivers are left. cars in the order of their id, 0 to 7
    this.w = w; this.kind = kind; this.g = { ...VS[kind], ...(o.g || {}) }; this.cars = cars; this.auth = o.auth || (() => true); this.tell = o.tell || (() => { }); this.idle = o.idle || (() => false); this.r = rng((o.seed || 1) * 7919 + 5); this.t = 0; this.on = false; this.over = null; this.ev = []; this.cool = new Map(); this.timers = []; this.stat = { bumps: 0, self: 0, pushed: 0, out: [], passes: 0, stuck: 0, flips: 0, leads: 0 }; this.f = this.field();
    for (const c of cars) { c.v_ = { out: 0, by: null, byT: -9, score: 0, down: 0, stuck: 0, at: null, last: null, n: 0 }; c.pace = this.g.pace; c.lat = c.offK = c.s = c.idx = c.prog = 0; c.kick = V(); }
    if (kind === 'paint') { this.q = .5; this.nx = Math.round(this.g.h[0] * 2 / this.q); this.nz = Math.round(this.g.h[1] * 2 / this.q); this.cell = new Uint8Array(this.nx * this.nz); this.area = new Int32Array(9); this.strokes = []; this.pct = cars.map(() => 0); }
    this.home = this.starts(); w.versus = this; w.locate = (c, dt) => this.locate(c, dt); w.pairs = () => []; w.rescue = c => { if (c.v_.out || kind === 'sumo' && c.ground < 2 && c.flip < .5) return false; this.fix(c); return true; }; const step = w.step.bind(w); w.step = () => { this.before(); step(); this.after(); };
  }
  field() { return new Field(this.w, this.g); }
  get alive() { return this.cars.filter(c => !c.v_.out); } car(i) { return this.cars[i]; }
  starts() { const [cx, , cz] = this.g.c, [hx, hz] = this.g.h, n = this.cars.length, off = this.r() * 6.28, H = new Map(); this.cars.forEach((c, i) => { const a = off + i / n * Math.PI * 2, p = this.f.near(cx + Math.cos(a) * hx * .73, cz + Math.sin(a) * hz * .73, 4); H.set(c, { ...p, a: this.open_(p, Math.atan2(cz - p.z, cx - p.x)) }); }); return H; }   // everybody in a ring, looking at the middle
  open_(p, a) { let b = a, bs = -1; for (let i = -6; i <= 6; i++) { const d = a + i * .22, s = Math.min(26, this.f.march(p.x, p.z, Math.cos(d), Math.sin(d), 26, 1.9).t) - Math.abs(i) * 1.6; if (s > bs) { bs = s; b = d; } } return b; }   // or a little past what stands in front of the nose
  put(c, h) { c.place(V(h.x, this.g.c[1], h.z), V(Math.cos(h.a), 0, Math.sin(h.a)), V(0, 1, 0)); c.air = 0; c.flip = 0; c.kick = V(); }
  line() { for (const c of this.cars) this.put(c, this.home.get(c)); }
  fix(c) { const p = this.f.near(c.p.x, c.p.z, 3.2), g = this.g.c; this.put(c, { ...p, a: this.open_(p, Math.atan2(g[2] - p.z, g[0] - p.x)) }); c.ghost = 1.2; }
  start() { this.on = true; }
  say(e) { this.heard(e); this.tell(e); }
  // ---- what happened, on this machine or on another
  heard(e) {
    const [k, a, b, c, d, f] = e;
    if (k === 'ram') { const A = this.car(a), B = this.car(b); if (A && B && this.fresh(A, B)) this.knock(A, B, c, d, f); }
    if (k === 'shove') { const B = this.car(b), A = this.car(a); if (A && B && !B.remote) { B.body.setLinvel(add(B.body.linvel(), V(d * c, 0, f * c)), true); B.v_.by = A; B.v_.byT = this.t; } }
    if (k === 'fell') { const o = this.car(a), by = b >= 0 ? this.car(b) : null; if (!o || o.v_.out) return; this.out(o); if (by) { by.v_.score++; this.stat.pushed++; } else this.stat.self++; this.ev.push(['fell', o, by]); }
    if (k === 'timer') { const o = this.car(a); if (o) { this.timers.push({ c: o, t: b, end: this.t + b, cool: 1.4, from: null, hop: 1 }); this.ev.push(['timer', o]); } }
    if (k === 'pass') { const q = this.timers.find(q => q.c.id === a), o = this.car(b); if (q && o) { q.from = q.c; q.c = o; q.cool = 1.15; q.hop = 0; q.t = c; q.end = this.t + c; this.stat.passes++; this.ev.push(['pass', q.from, o]); } }
    if (k === 'ring') { const i = this.timers.findIndex(q => q.c.id === a), o = this.car(a); if (i >= 0) this.timers.splice(i, 1); if (!o || o.v_.out) return; this.out(o); if (!o.remote) { o.body.setLinvel(add(o.body.linvel(), V(0, 13, 0)), true); o.body.setAngvel(V(this.r() * 6 - 3, this.r() * 6 - 3, 5), true); } this.rest = .8; this.ev.push(['ring', o]); }
    if (k === 'area') this.pct = a; if (k === 'over' && !this.over) { this.over = { t: this.t, win: a, L: b }; this.on = false; this.timers.length = 0; this.ev.push(['over', a.map(i => this.car(i)).filter(Boolean)]); }
  }
  // a guest's word for something only the host decides
  asked(e) { if (e[0] === 'touch' && this.on && this.auth()) this.pass(this.car(e[1]), this.car(e[2])); }
  out(c) { c.v_.out = Math.max(this.t, .01); c.limp = 1e9; c.boost = 0; c.wind = c.level = 0; c.drift = 0; this.stat.out.push(+this.t.toFixed(1)); }
  // ---- where a car stands, instead of the lines of a track
  locate(c, dt) {
    c.lat = c.offK = c.s = c.idx = c.lost = 0; c.w_ = 1e3; c.cut = null; if (dt <= 0) return false; const y = this.g.c[1], P = c.v_; if (P.out) { c.limp = Math.max(c.limp, 9); if (c.ground > 1) { const v = c.body.linvel(), k = 1 - dt * 2.5; c.body.setLinvel(V(v.x * k, v.y, v.z * k), true); } return false; } const g = c.p;   // a car that is out rolls to a stop and stays there
    if (this.over && c.ground > 1) { const v = c.body.linvel(), k = 1 - dt * 1.6; c.body.setLinvel(V(v.x * k, v.y, v.z * k), true); }
    if (this.kind === 'sumo') { if (g.y < y - 3) { if (this.on) this.say(['fell', c.id, P.by && this.t - P.byT < 2.4 ? P.by.id : -1]); else if (this.over) this.fix(c); return false; } } else if (g.y > y + 5 && c.ground >= 3 || g.y < y - 2) { P.down += dt; if (P.down > 1) { P.down = 0; this.fix(c); } } else P.down = 0;
    if (c.flip > .9) { const a = Math.atan2(c.f.z, c.f.x); c.flip = 0; this.stat.flips++; if (this.f.c(g.x, g.z) > 1) this.put(c, { x: g.x, z: g.z, a }); else this.fix(c); c.ghost = .8; }
    if (this.on && (c.input.gas > .3 || c.input.brake > .3)) { const a = P.at; if (!a || (a.x - g.x) ** 2 + (a.z - g.z) ** 2 > 9) { P.at = { x: g.x, z: g.z }; P.stuck = 0; } else P.stuck += dt; if (P.stuck > 3.6) { P.stuck = 0; this.stat.stuck++; this.fix(c); } } return false;
  }
  before() { if (this.on) this.t = this.w.clock ?? this.t + DT; for (const c of this.cars) { const v = c.remote && c.nv || c.body.linvel(); c.vb = V(v.x, v.y, v.z); c.v_.still = v.x * v.x + v.z * v.z < 16 ? (c.v_.still || 0) + DT : 0; if (c.drift && Math.abs(c.slipA) > .12 && c.ground >= 2) c.wind += DT * .55; } }   // on so little room the spring winds faster
  after() {
    const L = this.cars; for (const c of L) if (c.remote && c.kick && (Math.abs(c.kick.x) > .3 || Math.abs(c.kick.z) > .3)) { c.body.setTranslation(add(c.body.translation(), c.kick, DT), true); const k = 1 - DT * 5; c.kick = V(c.kick.x * k, 0, c.kick.z * k); }
    for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const a = L[i], b = L[j]; if (a.remote && b.remote || !a.p || !b.p) continue; const x = b.p.x - a.p.x, y = b.p.y - a.p.y, z = b.p.z - a.p.z; if (x * x + y * y + z * z > 30) continue; const n = this.touch(a, b); if (n) this.bump(a, b, n); }
    if (this.kind === 'potato') this.potato(); if (this.kind === 'paint') this.paint(); if (this.on && this.auth()) this.judge();
  }
  touch(a, b) { let n = null, d = -.04; for (const p of a.cols) for (const q of b.cols) this.w.w.contactPair(p, q, (m, flip) => { for (let i = 0; i < m.numContacts(); i++) { const x = -m.contactDist(i); if (x > d) { d = x; const h = m.normal(), s = flip ? -1 : 1; n = { x: h.x * s, z: h.z * s }; } } }); if (!n) return null; const c = unit(b.p.x - a.p.x, b.p.z - a.p.z), x = n.x + c.x * .6, z = n.z + c.z * .6; return Math.hypot(x, z) < .2 ? c : unit(x, z); }
  fresh(a, b) { const id = a.id * 20 + b.id; if ((this.cool.get(id) || 0) > this.w.t) return false; this.cool.set(id, this.w.t + .4); return true; }
  // Whoever drives into you sends you off, more so with the spring let go; the one who rams stays behind, like a ball in billiards.
  bump(a, b, n) {
    if (this.kind === 'potato' && this.on) for (const q of this.timers) if (q.cool <= 0 && (q.c === a || q.c === b)) { const o = q.c === a ? b : a; if (this.auth()) this.pass(q.c, o); else if (!(q.askT > this.w.t)) { q.askT = this.w.t + .25; this.tell(['touch', q.c.id, o.id]); } }
    const A = a.vb.x * n.x + a.vb.z * n.z, B = -(b.vb.x * n.x + b.vb.z * n.z), hit = (c, o, v, x, z) => { if (v < 3 || !this.fresh(c, o)) return; const k = Math.min(26, v * (c.boost > 0 ? 1.55 : 1)) * Math.pow(c.m / o.m, .5) * this.g.hit * this.late(); this.knock(c, o, k, x, z); this.tell(['ram', c.id, o.id, +k.toFixed(1), +x.toFixed(2), +z.toFixed(2)]); };
    if (A + B > 3) { if (A > B) { hit(a, b, A, n.x, n.z); if (B > 6) hit(b, a, B * .6, -n.x, -n.z); } else { hit(b, a, B, -n.x, -n.z); if (A > 6) hit(a, b, A * .6, n.x, n.z); } }
    // leaning on a car that is driven from another machine: it can't feel that by itself
    for (const [c, o, s] of [[a, b, 1], [b, a, -1]]) if (o.remote && !c.remote && c.input.gas > .3 && (c.f.x * n.x + c.f.z * n.z) * s > .6 && !(c.v_.leanT > this.w.t)) { c.v_.leanT = this.w.t + .22; this.tell(['shove', c.id, o.id, 3.4, +(n.x * s).toFixed(2), +(n.z * s).toFixed(2)]); }
  }
  late() { const l = this.g.late; return l ? this.idle() ? l[2] : 1 + sat((this.t - l[0]) / (l[1] - l[0])) * (l[2] - 1) : 1; }   // nobody can hide for ever: the longer it takes, the harder the bumps
  knock(c, o, k, x, z) {
    this.stat.bumps++; if (!o.remote) { o.body.setLinvel(add(o.body.linvel(), V(x * k, Math.min(3.2, k * .13), z * k)), true); if (k > 5) { o.slick = Math.min(.75, .18 + k * .024); o.slip = .30; } } else if (o.kick) o.kick = V(x * k, 0, z * k); o.v_.by = c; o.v_.byT = this.t;
    if (!c.remote && this.kind === 'sumo') { const w = c.body.linvel(), d = w.x * x + w.z * z; if (d > 0) c.body.setLinvel(add(w, V(x, 0, z), -d * .55), true); } if (this.kind === 'paint' && this.on && k > 7) this.splat(c, (c.p.x + o.p.x) / 2, (c.p.z + o.p.z) / 2, 3 + Math.min(4, k * .22)); this.ev.push(['ram', c, o, k]);
  }
  // ---- who is out, who has won. Only the host asks
  judge() {
    const L = this.alive, end = (win, L) => this.say(['over', win.map(c => c.id), L]); if (this.over) return; if (this.kind === 'paint') { if (this.t >= this.g.time) { this.count(); end(this.rank().slice(0, 1), this.pct); } return; }
    if (L.length <= 1) { this.tail = (this.tail || 0) + DT; if (this.tail > .25) end(L.length ? L : this.rank().slice(0, 1)); return; } if (this.kind === 'sumo' && this.t > this.g.time) end(L.sort((a, b) => b.v_.score - a.v_.score).slice(0, 1));   // a quarter of a second, for a word from another machine that is still on its way
  }
  rank() { const s = c => this.kind === 'paint' ? this.pct[c.id] || 0 : (c.v_.out ? c.v_.out : 1e4) + c.v_.score * .001; return [...this.cars].sort((a, b) => s(b) - s(a)); }
  // ---- hot potato: an egg timer on a magnet, two of them while there are more than three cars
  pass(from, to) { const q = this.timers.find(q => q.c === from); if (!q || !to || q.cool > 0 || to.v_.out || from === to || this.timers.some(p => p.c === to)) return; this.say(['pass', from.id, to.id, +q.t.toFixed(2)]); }
  potato() {
    if (!this.on) return; for (const c of this.cars) c.pace = this.g.pace; for (const q of [...this.timers]) { q.cool -= DT; q.hop += DT * 5; q.t = Math.max(0, q.end - this.t); q.c.pace = this.g.pace * 1.10; if (q.t <= 0 && this.auth()) this.say(['ring', q.c.id]); }
    this.rest = (this.rest ?? .6) - DT; if (this.rest > 0 || !this.auth() || this.over) return; const L = this.alive, n = L.length > 3 ? 2 : L.length > 1 ? 1 : 0, free = L.filter(c => !this.timers.some(q => q.c === c)), [a, b] = this.idle() ? [3, 5] : this.g.fuse; while (this.timers.length < n && free.length) this.say(['timer', free.splice(Math.floor(this.r() * free.length), 1)[0].id, +(a + this.r() * (b - a)).toFixed(2)]);
  }
  // ---- paint: a car leaves a line, and one that has let its spring go leaves a broad one
  paint() {
    for (const c of this.cars) { const P = c.v_; if (!this.on || c.ground < 2 || !c.p) { P.last = null; continue; } if (++P.n % 4) continue; const w = c.boost > 0 ? 4.6 : c.drift ? 2.9 : 2.1, x = c.p.x - c.f.x * 1.2, z = c.p.z - c.f.z * 1.2, a = P.last || { x, z }, d = Math.hypot(x - a.x, z - a.z); if (d < .25 && P.last) continue; P.last = { x, z }; if (d > 6) continue; this.dab(c.id + 1, a.x, a.z, x, z, w); this.strokes.push([c.id, a.x, a.z, x, z, w, 0]); }
    this.n = (this.n | 0) + 1; if (this.on && this.n % 60 === 0) { if (this.auth()) { this.count(); this.tell(['area', this.pct]); } const l = this.rank()[0]; if (l !== this.lead) { if (this.lead) this.stat.leads++; this.lead = l; } }
  }
  count() { const n = this.nx * this.nz; this.pct = this.cars.map((c, i) => Math.round(this.area[i + 1] / n * 1e3) / 10); }
  splat(c, x, z, R) { this.dab(c.id + 1, x, z, x, z, R * 1.9); this.strokes.push([c.id, x, z, x, z, R * 2, 1]); }
  dab(k, ax, az, bx, bz, w) {
    const [cx, , cz] = this.g.c, [hx, hz] = this.g.h, q = this.q, r = w / 2 / q, a = (ax - cx + hx) / q, b = (az - cz + hz) / q, c = (bx - cx + hx) / q, d = (bz - cz + hz) / q, L = (c - a) ** 2 + (d - b) ** 2 || 1e-6;
    for (let j = Math.max(0, Math.floor(Math.min(b, d) - r)); j <= Math.min(this.nz - 1, Math.max(b, d) + r); j++) for (let i = Math.max(0, Math.floor(Math.min(a, c) - r)); i <= Math.min(this.nx - 1, Math.max(a, c) + r); i++) { const x = i + .5, z = j + .5, t = sat(((x - a) * (c - a) + (z - b) * (d - b)) / L); if ((x - a - (c - a) * t) ** 2 + (z - b - (d - b) * t) ** 2 > r * r) continue; const o = j * this.nx + i, was = this.cell[o]; if (was !== k) { this.area[was]--; this.area[k]++; this.cell[o] = k; } }
  }
  // ---- for somebody who comes in halfway, or whose page was asleep
  snap() { const o = { t: this.t, out: this.cars.filter(c => c.v_.out).map(c => [c.id, c.v_.out]), sc: this.cars.map(c => c.v_.score), tm: this.timers.map(q => [q.c.id, q.t]), over: this.over }; if (this.cell) { const S = 4; let m = ''; for (let j = 0; j < this.nz; j += S) for (let i = 0; i < this.nx; i += S) m += this.cell[(j + 2) * this.nx + i + 2]; o.map = m; o.pct = this.pct; } return o; }
  load(o) {
    this.on = !o.over; this.t = o.t; for (const [i, t] of o.out) { const c = this.car(i); if (c && !c.v_.out) { this.out(c); c.v_.out = t; } } o.sc.forEach((s, i) => { if (this.cars[i]) this.cars[i].v_.score = s; }); this.timers = o.tm.map(([i, t]) => ({ c: this.car(i), t, end: (o.t || 0) + t, cool: 1, from: null, hop: 1 })).filter(q => q.c); this.over = o.over;
    if (o.map && this.cell) { this.pct = o.pct; const S = 4, W = Math.ceil(this.nx / S), [cx, , cz] = this.g.c, [hx, hz] = this.g.h; for (let k = 0; k < o.map.length; k++) { const v = +o.map[k]; if (!v || !this.cars[v - 1]) continue; const x = cx - hx + (k % W + .5) * S * this.q, z = cz - hz + (Math.floor(k / W) + .5) * S * this.q; this.dab(v, x, z, x, z, 2.6); this.strokes.push([this.cars[v - 1].id, x - .5, z, x + .5, z, 2.4, 0]); } }
  }
}
