// The physical room: what you drive on, what you bump into, and the loose things that fly.
import { V, add, sub, mul, dot, len, norm, basis, rot, qmul, qconj, clamp, lerp, sat } from './math.js';
import { Track } from './track.js'; import { Car, G, SURF } from './car.js'; import { machines } from './machines.js'; import './far.js'; import './night.js'; import './street.js'; import './holiday.js'; import './town.js'; import { discs } from './fair.js';
export const DT = 1 / 120, LINE = .3;   // LINE: the middle of the car may stand this far outside the middle of the tape for nothing
export const NUDGE = { side: 2.2, yaw: .22, rest: 1.2 };   // how much sideways speed and turning a bump may give a car at once, and the seconds until it may again, once they are apart
export const PROPS = { // half sizes in units, mass, how it is drawn
  block: { box: [1.6, 1.6, 1.6], m: .16 }, domino: { box: [.22, 1.25, .62], m: .05 }, crayon: { cyl: [.44, 5.2], m: .10 }, marble: { ball: .85, m: .12 }, ball: { ball: 1.35, m: .05, r: .5 }, coin: { flat: [1.35, .11], m: .05 }, can: { cyl2: [1.9, 2.9], m: .4 }, cereal: { box: [.42, .16, .42], m: .01 }, cork: { cyl2: [.65, 1.2], m: .04 }, duck: { ball: 2.2, m: .1, r: .5 }, sock: { ball: 1.6, m: .06 },
  pin: { cyl2: [1.45, 6.1], m: .16, r: .35 }, bowl: { ball: 3.5, m: 1.6, r: .2 }, pit: { ball: 1.5, m: .02, r: .4 },
};
export class World {
  constructor(R, J, buf, opt = {}) {
    this.R = R; this.J = J; this.buf = buf; const w = this.w = new R.World(V(0, -G, 0)); w.timestep = DT; w.integrationParameters.numSolverIterations = 4; this.surf = new Map(); this.walls = []; this.moving = new Map(); this.track = opt.track || new Track(J, buf); if (J.meta.cut) this.second(J.meta.cut); this.cars = []; this.props = []; this.pieces = []; this.q = new R.EventQueue(true); this.t = 0; this.hits = [];
    if (opt.slow) this.due = J.cols; else for (const c of J.cols) this.mesh(...this.corners(c), c.s);
    for (const { bounds, off: [ox, oz], meta, one } of J.parts || [{ bounds: J.bounds, off: [0, 0], meta: J.meta, one: Math.max(J.bounds[1] - J.bounds[0], J.bounds[3] - J.bounds[2]) < 700 }]) {   // one box around a room, or around each place of a course that goes through several
      const b = meta && meta.walls || bounds;
      const h = b[4], cx = one ? 0 : (b[0] + b[1]) / 2, cz = one ? 0 : -(b[2] + b[3]) / 2, wx = one ? 330 : (b[1] - b[0]) / 2 + 11, wz = one ? 330 : (b[3] - b[2]) / 2 + 11; const o = J.meta.open, side = o ? [[-o - 165, 165], [o + 165, 165]] : [[cx, wx]]; for (const [x, z, sx, sz] of [[b[0] - 6, cz, 5, wz], [b[1] + 6, cz, 5, wz], ...side.flatMap(([x, l]) => [[x, -b[2] + 6, l, 5], [x, -b[3] - 6, l, 5]])]) this.walls.push(this.fixed(R.ColliderDesc.cuboid(sx, h * 2, sz).setTranslation(x + ox, h, z + oz), 'prop'));
      const base = meta.base || 0; this.fixed(R.ColliderDesc.cuboid(wx, 5, wz).setTranslation(cx + ox, base - 5.05 - (base ? 0 : 1.95), cz + oz), meta.baseSurf || 'wood');   // base: the lowest floor of a room on two levels
    } this.base = J.meta.base || 0; this.bases = J.parts ? J.parts.map(p => p.meta.base || 0) : null; this.drops = J.parts ? J.parts.map(p => p.drop || 0) : null;   // drops: how far below the course nobody needs to fall any further
    discs(this, opt.bare); if (!opt.bare) for (const p of J.props) this.prop(p); if (!opt.slow) w.step();   // without a first step no ray hits anything
    if (J.meta.stick) this.hugs = Float32Array.from({ length: this.track.n }, (_, i) => { const y = this.track.U[i].y, k = sat((.985 - y) / .185); return this.track.St[i] === 'loop' ? 0 : k * k * (3 - 2 * k); });   // walls that hold a car like a magnet
    this.surfOf = c => this.surf.get(c.handle) || 'prop'; this.mach = opt.bare ? null : machines(this);   // balls, sweepers, water and claws
  }
  // where the road leans, down is towards the road. c.stick: which way is up there
  hug(c, dt) {
    const T = this.track, i = c.idx, k = i >= 0 && c.p ? this.hugs[i] : 0; c.stick = null; if (!k) return; const d = sub(c.p, T.P[i]), u = T.U[i], h = dot(d, u); if (h > 9 || h < -3 || Math.abs(dot(d, T.R[i])) > T.W[i] / 2 + 9) return;
    c.stick = u; const g = G * 1.15; c.push(V(-u.x * g * k * dt, (G - u.y * g) * k * dt, -u.z * g * k * dt));
  }
  corners(c) { return [new Float32Array(this.buf.slice(c.p, c.p + c.v * 12)), new Uint32Array(this.buf.slice(c.x, c.x + c.i * 4))]; }
  mesh(v, x, s) { const F = this.R.TriMeshFlags; return this.fixed(this.R.ColliderDesc.trimesh(v, x, F ? F.FIX_INTERNAL_EDGES | F.DELETE_DEGENERATE_TRIANGLES | F.DELETE_DUPLICATE_TRIANGLES : undefined), s); }
  // opt.slow: the shapes come while somebody drives next door, a handful of whole things with each call. true: all there
  feed() { if (!this.due) return true; this.hand ||= this.hands(this.due); if (!this.hand.next().done) return false; this.due = this.hand = null; this.w.step(); return true; }
  *hands(L) {
    const MOST = 1500; for (const c of L) {
      const [v, x] = this.corners(c), n = c.v, up = new Int32Array(n); for (let i = 0; i < n; i++) up[i] = i; const top = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }; for (let i = 0; i < x.length; i += 3) { const a = top(x[i]), b = top(x[i + 1]); if (a !== b) up[b] = a; const d = top(x[i + 2]), e = top(a); if (d !== e) up[d] = e; } yield;
      const T_ = new Map(); for (let i = 0; i < x.length; i += 3) { const k = top(x[i]); let t = T_.get(k); if (!t) T_.set(k, t = []); t.push(i); } const things = [...T_.values()].sort((a, b) => v[x[a[0]] * 3] - v[x[b[0]] * 3]); yield;
      const at = new Int32Array(n).fill(-1); for (let i = 0; i < things.length;) { const T3 = []; do T3.push(...things[i++]); while (i < things.length && T3.length + things[i].length <= MOST); const V_ = [], X = new Uint32Array(T3.length * 3), was = []; let m = 0; for (const t of T3) for (let j = 0; j < 3; j++) { const k = x[t + j]; if (at[k] < 0) { at[k] = was.length; was.push(k); V_.push(v[k * 3], v[k * 3 + 1], v[k * 3 + 2]); } X[m++] = at[k]; } for (const k of was) at[k] = -1; this.mesh(new Float32Array(V_), X, c.s); yield; }
    }
  }
  fixed(d, s) { const c = this.w.createCollider(d.setFriction(.5).setRestitution(.1).setCollisionGroups((4 << 16) | 0xffff)); this.surf.set(c.handle, s); return c; }
  prop(p) {
    const R = this.R, K = PROPS[p.k]; if (!K) return; const D = R.ColliderDesc; let d, y = 0, q = { x: 0, y: Math.sin(p.r / 2), z: 0, w: Math.cos(p.r / 2) };
    if (K.box) { d = D.cuboid(...K.box); y = K.box[1]; } else if (K.ball) { d = D.ball(K.ball); y = K.ball; } else if (K.cyl) { d = D.cylinder(K.cyl[1], K.cyl[0]).setRotation({ x: 0, y: 0, z: Math.SQRT1_2, w: Math.SQRT1_2 }); y = K.cyl[0]; } else if (K.cyl2) { d = D.cylinder(K.cyl2[1], K.cyl2[0]); y = K.cyl2[1]; } else { d = D.cylinder(K.flat[1], K.flat[0]); y = K.flat[1]; }
    const b = this.w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(p.p[0], p.p[1] + y + .02, p.p[2]).setRotation(q).setLinearDamping(.25).setAngularDamping(.6)); this.w.createCollider(d.setMass(K.m).setFriction(.5).setRestitution(K.r || .2).setCollisionGroups((1 << 16) | 0xffff), b); b.sleep(); const o = { k: p.k, b, home: { p: b.translation(), q: b.rotation() }, c: p.c || 0, id: this.props.length }; this.props.push(o); return o;
  }
  tidy() { for (const o of this.props) { o.b.setTranslation(o.home.p, false); o.b.setRotation(o.home.q, false); o.b.setLinvel(V(), false); o.b.setAngvel(V(), false); o.b.sleep(); } }
  add(kind, dims, id, opt = {}) { const c = new Car(this.R, this.w, kind, dims, id, { ...opt, surfOf: this.surfOf }); c.world_ = this; c.moving = this.moving; c.idx = -1; c.s = 0; c.prog = 0; c.lat = 0; c.lost = 0; c.off = 0; c.ghost = 0; for (const k of c.cols) this.surf.set(k.handle, 'car' + id); this.cars.push(c); return c; }
  remove(c) { this.cars = this.cars.filter(o => o !== c); this.w.removeRigidBody(c.body); }
  ground(p) { const h = this.w.castRay(new this.R.Ray(p, { x: 0, y: -1, z: 0 }), 7, true, undefined, (1 << 16) | 4); return h ? h.timeOfImpact : 9; }
  // ---- a second way: a course of its own that is the same as the first up to the fork and meets it again before the line. A car on it has c.alt: which course that is, and where on it the car is.
  // Its own numbers (c.prog, c.s, c.idx) stay in terms of the first way, so that places, laps and presents go on comparing cars. on() turns them into those of the second way for as long as f runs
  second(q) { const n = q.p.length / 3, F = new Float32Array([...q.p, ...q.u, ...q.w]), b = new Uint8Array(F.length * 4 + n); b.set(new Uint8Array(F.buffer)); b.set(q.st, F.length * 4); this.alt = new Track({ name: this.J.name, track: { n, styles: q.styles, p: 0, u: n * 12, w: n * 24, st: n * 28 } }, b.buffer); this.fork = q.fork; this.join = q.join; }
  here(c) { return c.alt || { T: this.track, i: Math.max(0, c.idx), s: c.s }; }   // the course a car is on, and where on it
  on(c, f) {
    const o = c.alt, T = this.track; if (!o || T === o.T) return f(); const A = o.T, F = this.fork, k = (T.len - F) / (A.len - F), P = this.pieces, there = p => { const s = p - o.lap * T.len; return o.lap * A.len + (s > F ? F + (s - F) / k : s); }, back = p => { const s = p - o.lap * A.len; return o.lap * T.len + (s > F ? F + (s - F) * k : s); };
    this.track = A; this.pieces = P.filter(p => p.s < F); c.idx = o.i; c.s = o.s; c.prog = there(c.prog); c.safe = there(c.safe);
    try { return f(); } finally { this.track = T; this.pieces = P; o.i = c.idx; o.s = c.s; c.prog = back(c.prog); c.safe = back(c.safe); c.s = T.mod(c.prog); c.idx = T.idx(c.s); }
  }
  // where another car is, seen from this one: [how far in front along the course, how far it is to the left of this one]
  apart(c, o) {
    if (!c.alt !== !o.alt) { const d = sub(o.p, c.p); return [dot(d, c.f), -dot(d, c.r)]; } const L = this.here(c).T.len; let ds = this.here(o).s - this.here(c).s; if (ds > L / 2) ds -= L; if (ds < -L / 2) ds += L; return [ds, c.lat - o.lat];
  }
  // who has taken the other way: whoever is inside its lines and outside those of the first, and drives along it
  ways(c) {
    const A = this.alt, T = this.track, F = this.fork, o = c.alt; if (!A || !(c.idx >= 0) || c.remote || c.ride || c.roam || this.roam) return; const s = o ? o.s : c.s, inside = f => Math.abs(f.lat) < f.w / 2 && Math.abs(f.h) < 4;
    if (o && s >= this.join) { const g = T.find(c.p, -1); this.over(c, g, o.lap + (g.s < 60 ? 1 : 0)); return; } if (s < F - 30 || s > F + 50) return;
    const a = A.find(c.p, o ? o.i : A.idx(s)), g = T.find(c.p, o ? T.idx(s) : c.idx); if (o ? s < F - 24 || s > F + 12 && inside(g) && !inside(a) && dot(c.f, T.T[g.i]) > .5 : false) return this.over(c, g, o.lap);
    if (!o && (c.go || s > F + 12 && inside(a) && !inside(g) && dot(c.f, A.T[a.i]) > .5)) { c.go = false; c.alt = { T: A, i: a.i, s: a.s, lap: Math.floor(c.prog / T.len) }; c.safe = Math.min(c.safe, c.alt.lap * T.len + F); c.cut = null; c.lost = c.out = 0; c.events.push(['way']); }
  }
  over(c, g, lap) { c.alt = null; c.idx = g.i; c.s = g.s; c.prog = lap * this.track.len + g.s; c.safe = Math.min(c.prog, Math.max(c.safe, c.prog - 40)); c.cut = null; c.lost = c.out = 0; }
  gate(i) { if (!this.track.gt) { const T = this.track, G = T.gt = new Uint8Array(T.n); for (let j = 0; j < T.n; j++) { const a = T.St[j], b = T.St[(j + 1) % T.n]; if ((a === 'tape' || a === 'ttape' || a === 'lawn' || a === 'ice') && (b === 'plastic' || b === 'card' || b === 'ramp')) { let d = 0; for (let k = j; d < 26; k = (k + T.n - 1) % T.n) { G[k] = 1; d += T.S[k + 1] - T.S[k]; } for (let k = j, m = 0; m < 14; m++, k = (k + 1) % T.n) G[k] = 1; } } } return this.track.gt[i]; }   // the mouth of a ramp gathers cars in
  blocks() { if (this.track.bk) return this.track.bk; const T = this.track, R = this.R, B = T.bk = new Array(T.n).fill(null); this.w.step(); for (let i = 0; i < T.n; i += 2) { const st = T.St[i]; if (st === 'air' || st === 'loop') continue; const w = T.W[i], u = T.U[i]; let L = null; const ex = st === 'plastic' || st === 'card' ? -.6 : 1.2; for (let l = -w / 2 - ex; l <= w / 2 + ex; l += .8) { const o = add(add(T.P[i], T.R[i], l), u, 2.6), h = this.w.castRay(new R.Ray(o, mul(u, -1)), 3, true, undefined, (1 << 16) | 4); if (h && h.timeOfImpact < 2.25) (L = L || []).push(l); } if (L && L.length < 14) B[i] = B[(i + 1) % T.n] = L; } return B; }   // furniture standing on the course
  // where on the grid: two abreast, staggered behind the line (meta.grid: first place and gap, where the flat floor behind the line is short)
  grid(k) { const [g0, gd] = this.J.meta.grid || [6, 4.6], s = -g0 - k * gd, a = this.track.at(s); return { p: add(a.p, a.r, (k % 2 ? 1 : -1) * a.w * .23), t: a.t, u: a.u, s }; }
  put(c, k) { const g = this.grid(k); c.home = false; c.alt = null; c.place(g.p, g.t, g.u); c.prog = g.s; c.idx = this.track.idx(g.s); c.s = this.track.mod(g.s); c.via = null; c.lost = c.off = 0; c.stuck = 0; c.at = null; c.safe = g.s; c.out = c.offK = 0; c.cut = null; }
  // c.home: on the pillow at the end of the long way, done with roads and lines
  locate(c, dt) {
    const free = c.roam || this.roam; if (free) return free.locate(c, dt);   // nobody races: see roam.js
    const T = this.track, L = T.len; let f = T.find(c.p, c.idx); if (c.home && c.p.y > this.bases[T.G[c.idx]] - 4) { c.s = c.prog = Math.max(c.prog, f.s); c.lat = f.lat; c.w_ = f.w; c.cut = null; c.lost = c.out = c.offK = 0; return false; } if (T.open && dt > 0) { const e = T.segs[T.G[f.i]], D = T.doors[e.k]; if (D && f.i > e.i1 - 12 && D.past(c.p) > D.d && D.within(c.p, -1.5)) { this.pass(c, D, e.k); f = T.find(c.p, c.idx); } if (!c.ai && T.cuts.length && this.short(c, f, dt)) return !!c.via && c.via.why ? this.rescue(c) : false; } if (f.d < 26 && !(f.d > f.w / 2 + 9 && f.h < -5)) { let ds = f.s - c.s; if (ds > L / 2) ds -= L; if (ds < -L / 2) ds += L; if (Math.abs(ds) < 60) { c.prog += ds; c.s = f.s; c.idx = f.i; } } c.lat = f.lat; c.w_ = f.w;
    if (dt > 0 && this.mach && this.mach.mindful && this.mach.mindful(c, f, dt)) return false;   // a road with nothing under it
    if (dt > 0 && c.idx >= 0) this.hold(c, f, dt);
    const st = T.St[c.idx], air = st === 'air', under = f.h < -1.7 && (st === 'card' || st === 'plastic' || st === 'soft' || st === 'bone' || st === 'belt' || st === 'plate') && Math.abs(f.lat) < f.w / 2, low = f.h < -4.5 || under, fell = c.fell = low && c.ground > 0 ? c.fell === 2 || air ? 2 : 1 : c.fell && !(f.h > -1 && c.ground >= 3) ? c.fell : 0, wide = Math.abs(f.lat) > f.w / 2 + (st === 'ice' ? 30 : 11), bad = c.ground >= 2 && (fell || wide) || f.d > 32; c.lost = bad ? c.lost + dt : Math.max(0, c.lost - dt * 2);   // fell: under the course, until it is back up on it. Whoever dropped short of a jump cannot get there from below, so nobody has to push against the underside for long
    if (!bad && c.ground >= 3 && !air && Math.abs(f.lat) < f.w / 2 + (['tape', 'ttape'].includes(st) ? LINE : -.5) && (c.u.y > .3 || c.stick && dot(c.u, c.stick) > .5)) c.safe = c.prog; c.wrong = c.speed > 6 && dot(c.f, T.T[c.idx]) < -.3 ? (c.wrong || 0) + dt : 0;
    const look = this.hunt && Math.hypot(c.p.x - this.hunt.x, c.p.z - this.hunt.z) < 55; if (look && (bad || c.cut)) c.helped = true;   // a free run: time to look around, but no record
    if (c.wantBack) { const q = c.wantBack; c.wantBack = null; return this.rescue(c, q); } if (c.hurt > 0) { if (!this.gifts) c.hurt -= dt; c.cut = null; c.out = c.offK = 0; c.lost = Math.min(c.lost, .6); } else if (dt > 0) { const deep = this.drops && this.drops[T.G[c.idx]]; if (deep && f.h < -deep) return this.rescue(c, 'fell'); const why = this.lines(c, f, dt, st, low); if (why && !look) return this.rescue(c, why); }
    if (c.lost > (look ? 14 : fell ? fell > 1 ? .4 : .9 : 2.2) || c.flip > 1.1 || c.p.y < (this.bases ? this.bases[T.G[c.idx]] : this.base) - 4 || this.unstick(c, dt)) return this.rescue(c); return false;
  }
  // through the opening between two places: the car stays as it is, only the world around it is another
  pass(c, D, k) {
    const B = c.body, turn = v => D.turn(v); B.setTranslation(D.move(c.p), true); B.setRotation(D.spin(c.q), true); B.setLinvel(turn(c.v), true); B.setAngvel(turn(c.w || V()), true); c.read(); const T = this.track, f = T.find(c.p, T.segs[k + 1].i0 + 12, 12, 40); c.idx = f.i; c.s = c.prog = c.safe = Math.max(f.s, T.segs[k + 1].s0); c.at = null; c.stuck = 0; c.cut = null; c.via = null; c.lost = c.out = c.offK = 0; c.events.push(['place', k + 1]);
  }
  // a short way, for whoever finds it. On it there are no lines; what has been driven counts evenly from where it leaves the course to where it comes back
  short(c, f, dt) {
    const T = this.track; let v = c.via; if (!v) { if (c.hurt > 0 || Math.abs(f.lat) < f.w / 2 - .5) return false; for (const q of T.cuts) { if (q.k !== T.G[c.idx] || c.prog < q.a - 20 || c.prog > q.a + 60) continue; const n = T.beside(q, c.p); if (Math.abs(n.lat) < n.w / 2 + 1 && Math.abs(n.h) < 4 && n.s > 1 && n.s < q.len * .4) { v = c.via = { q, t: 0, far: 0 }; c.events.push(['short', q.k]); break; } } if (!v) return false; }
    const q = v.q, n = T.beside(q, c.p), on = Math.abs(n.lat) < n.w / 2 + 3 && n.h > -5 && n.h < 9; v.t = on ? 0 : v.t + dt; if (!on || n.s > q.len - 3) { const g = T.find(c.p, -1); if (T.G[g.i] === q.k && Math.abs(g.lat) < g.w / 2 + 2 && Math.abs(g.h) < 6 && g.s < q.b + 24 && (g.s > q.b - 40 || g.s < q.a + 60)) { c.via = null; c.idx = g.i; c.s = c.prog = g.s; c.cut = null; return false; } }
    c.prog = Math.max(v.far, q.a + (q.b - q.a) * n.s / q.len); c.s = c.prog; c.idx = T.idx(c.prog); c.lat = n.lat; c.w_ = n.w; if (n.h > 1.2 && c.ground < 2 && q.k === T.segs.length - 1) c.push(V(0, -60 * dt, 0)); c.cut = null; c.out = c.offK = 0; c.lost = 0; c.wrong = 0; c.way = n.t; const b = this.bases[q.k]; if (v.t > 1.4 || c.flip > 1.1 || c.p.y < b - 4 || this.unstick(c, dt)) { v.why = 1; c.safe = q.a - 2; } return true;
  }
  // what the course itself does for the cars on it
  hold(c, f, dt) {
    if (this.roam && Math.abs(f.lat) > f.w / 2 + .6) return;   // whoever drives beside it is left alone
    const T = this.track;
    if ((T.St[c.idx] === 'plastic' || T.St[c.idx] === 'loop') && f.h < 3 && f.h > -1 && Math.abs(f.lat) < f.w / 2 + 1.2) {   // moulded track holds on to its cars a little
      const U = T.U[f.i], over = Math.abs(f.lat) - (f.w / 2 - 1.9), k = c.ground >= 3 ? 9 : 24; c.push(mul(U, -k * dt)); if (over > 0) c.push(mul(T.R[f.i], -Math.sign(f.lat) * Math.min(over, 1.5) * 26 * dt)); if (c.speed > 6) { const j = (f.i + 2) % T.n, y = dot(sub(T.T[j], T.T[f.i]), T.R[f.i]) / 2 * c.speed; c.body.applyTorqueImpulse(mul(U, -(y * .5) * 2.2 * c.m * dt), true); }
    }
    {   // a little help over the gaps, and cushions along the narrow places high above the floor
      const S0 = T.St[c.idx], R_ = T.R[c.idx], lv = dot(c.v, R_); if (S0 === 'air' && c.speed > 12 && Math.abs(f.lat) < 14) c.push(mul(R_, (-f.lat * 3.2 - lv * 1.7) * dt)); else if ((S0 === 'soft' || S0 === 'ramp' || S0 === 'bone' || S0 === 'card' && T.P[c.idx].y > 9 || this.gate(c.idx)) && f.h > -1.5 && f.h < 4) { let w = f.w; for (let k = 4; k < 22; k += 4) w = Math.min(w, T.W[(c.idx + k) % T.n]); const over = Math.abs(f.lat) - (w / 2 - 1.7), sg = Math.sign(f.lat); if (over > 0 && over < 6 && !(this.roam && this.roam.beside(c, R_, sg))) c.push(mul(R_, -sg * (Math.min(over, 2.4) * 24 + Math.max(0, lv * sg) * 5) * dt)); }
    }
  }
  // the lines count. A wheel on the tape is free; past it the car slows, more the further out it is. All four wheels outside for too long, or further along the course than it has driven out there, and it goes back to where it left
  lines(c, f, dt, st, low) {
    const T = this.track, on = st === 'tape' || st === 'ttape' || st === 'soft', out = on && !low && f.h < 3 ? Math.abs(f.lat) - f.w / 2 : -9, down = c.ground >= 2; if (down || out < 0) c.out = Math.max(0, out - LINE); c.offK = down ? sat(c.out / 3.6) ** .65 : 0;
    const gone = out > LINE + .9; if (!c.cut) { if (gone && down) { c.cut = { s: c.prog, d: 0, t: 0 }; c.events.push(['off']); } return null; }
    const q = c.cut; q.d += Math.abs(c.speed) * dt; if (down && gone && !(c.firm > 0)) q.t += dt * (dot(c.v, T.R[c.idx]) * Math.sign(f.lat) < -3 ? .4 : 1); if (c.prog - q.s > q.d * 1.25 + 12) return 'cut'; if (q.t > 2.4) return 'out';
    if (!gone && (down || st === 'air')) { q.in = (q.in || 0) + dt; if (q.in > .25) c.cut = null; } else q.in = 0; return null;
  }
  // whoever has been trying for a while and is still in the same place gets a hand
  unstick(c, dt) { const I = c.input, a = c.at; if (this.held || c.limp > 0 || c.firm > 0 || !a || (a.x - c.p.x) ** 2 + (a.y - c.p.y) ** 2 + (a.z - c.p.z) ** 2 > 25) { c.at = { x: c.p.x, y: c.p.y, z: c.p.z }; c.stuck = 0; return false; } if (I.gas > .3 || I.brake > .3) c.stuck += dt; return c.stuck > 2.8; }
  // how fast a car has to be at s to fly over the gap that begins at s1, and a little more
  jump(s, s1) { const T = this.track, i = T.idx(s1); let j = i; while (j + 1 < T.n && T.St[j] === 'air') j++; const a = T.P[Math.max(0, i - 1)], b = T.P[j], t = T.T[Math.max(0, i - 2)], D = Math.hypot(b.x - a.x, b.z - a.z), k = Math.hypot(t.x, t.z) || 1, up = D * t.y / k - (b.y - a.y); return up < 1 ? 50 : clamp(Math.sqrt(G * D * D / (2 * k * k * up) + 2 * G * Math.max(0, a.y - T.at(s).p.y)) * 1.1 + 1, 33, 56); }
  rescue(c, why) { if (c.alt && this.track !== c.alt.T) { const r = this.on(c, () => this.rescue(c, why)), o = c.alt; if (o.s < this.fork) c.alt = null; return r; } if (this.roam) return this.roam.rescue(c, why); let s = c.safe - 3; const T = this.track, lo = T.open ? T.segs[T.G[Math.max(0, c.idx)]].s0 + 1 : -1e9; c.via = null; for (let i = 0; i < 40 && ['air', 'loop'].includes(T.at(s).st); i++) s -= 3; if (s < lo) { s = lo; while (T.at(s).st === 'air') s += 3; } let lat = null; for (const p of this.pieces) { let ds = (p.s - s) % T.len; if (ds < 0) ds += T.len; if (ds < 17 && p.rad > 0) { s -= 17 - ds; if (p.want) lat = p.lat; } } const [near, fast] = this.mach && this.mach.run || [14, 33]; let v0 = 13; for (let q = 0; q < Math.max(34, near); q += 2) if (['air', 'loop'].includes(T.at(s + q).st)) { const e = s + q; s = Math.max(lo, s + Math.min(0, q - near)); v0 = T.open && T.at(e).st === 'air' ? this.jump(s, e) : fast; break; }   // with a run-up, where there is something to jump or to loop. Whoever still holds the brake does not spoil it
    const a = T.at(s); if (lat === null && this.mach && this.mach.clear) lat = this.mach.clear(a);   // not into the middle of something
    c.place(add(a.p, a.r, lat ?? a.o * .5), a.t, a.u); c.body.setLinvel(mul(a.t, v0), true); c.prog = s; c.s = T.mod(s); c.idx = a.i; c.lost = 0; c.fell = 0; c.out = c.offK = 0; c.cut = null; c.stuck = 0; c.at = null; c.hurt = 0; c.wantBack = null; c.safe = s; c.ghost = 1.6; c.runup = v0 > 13 ? .5 : 0; c.events.push(['rescue', why]); return true; }
  // whoever was seen moving is picked up and put down a little way back, and stands there for a moment
  back(c, d, why) { c.safe = Math.min(c.safe, c.prog) - d; this.rescue(c, why); if (c.runup > 0) return; c.body.setLinvel(V(), true); c.limp = c.firm = .8; }
  // A bump between cars is a nudge. The solver works out an honest crash, and that turned the car that was hit and threw it off the road (a car driven from another machine even hit like a wall, for it never gives way).
  // So of what a bump does to a car, most of the turning and tipping is taken back, and the push to the side is rationed; whoever drove into the other loses the speed instead.
  pairs(dt) {
    const L = this.cars.filter(c => c.p && !c.ride), out = []; for (const c of L) { const q = c.nudge || (c.nudge = { side: NUDGE.side, yaw: NUDGE.yaw }); if (!(c.calm > 0)) { q.side = Math.min(NUDGE.side, q.side + dt * NUDGE.side / NUDGE.rest); q.yaw = Math.min(NUDGE.yaw, q.yaw + dt * NUDGE.yaw / NUDGE.rest); } c.hit_ = null; }
    for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const a = L[i], b = L[j], x = a.p.x - b.p.x, y = a.p.y - b.p.y, z = a.p.z - b.p.z; if (x * x + y * y + z * z < 36 && !(a.remote && b.remote)) out.push([a, b]); }
    for (const [a, b] of out) for (const c of [a, b]) if (!c.hit_) { c.hit_ = []; const v = c.body.linvel(); c.v0 = V(v.x, v.y - G * dt, v.z); c.w0 = c.body.angvel(); c.p0_ = c.body.translation(); c.q0_ = c.body.rotation(); } return out;
  }
  soften(near, dt) {
    const deep = [], n = V(), touch = (a, b) => { let k = 0, d = 0; for (const p of a.cols) for (const q of b.cols) this.w.contactPair(p, q, (m, flip) => { for (let i = 0; i < m.numContacts(); i++) { const x = -m.contactDist(i); if (x > -.03) k++; if (x > d) { d = x; const h = m.normal(), g = flip ? -1 : 1; n.x = h.x * g; n.y = h.y * g; n.z = h.z * g; } } }); if (d > .02) deep.push([a, b, d, V(n.x, n.y, n.z)]); return k; };
    for (const [a, b] of near) if (touch(a, b)) { a.hit_.push(b); b.hit_.push(a); }
    const back = []; for (const [a, b] of near) for (const c of [a, b]) if (c.hit_.length && !c.remote && c.soft_ !== this.t) {
      c.soft_ = this.t; c.calm = .3; const u = c.n, w1 = c.body.angvel(), dw = sub(w1, c.w0), yaw = dot(dw, u), ky = clamp(yaw * .25, -c.nudge.yaw, c.nudge.yaw), tip = sub(dw, mul(u, yaw)); c.nudge.yaw -= Math.abs(ky); c.body.setAngvel(add(add(c.w0, tip, .3), u, ky), true);
      const e = this.here(c), r = this.roam ? c.r : e.T.R[e.i], v1 = c.body.linvel(), side = dot(sub(v1, c.v0), r), was = dot(c.v0, r), free = side * was < 0 ? Math.min(Math.abs(side), Math.abs(was)) : 0, more = Math.min(Math.abs(side) - free, c.nudge.side), keep = Math.sign(side) * (free + more); c.nudge.side -= more;   // losing speed to the side is always fine, gaining it is rationed
      // the same for the little way it was turned and moved within this step
      const q1 = c.body.rotation(), d = qmul(q1, qconj(c.q0_)), sg = d.w < 0 ? -2 : 2, over = (d.x * u.x + d.y * u.y + d.z * u.z) * sg - (dot(c.w0, u) + ky) * dt, h = -over / 2; if (Math.abs(over) > 1e-6) c.body.setRotation(qmul({ x: u.x * h, y: u.y * h, z: u.z * h, w: 1 - h * h / 2 }, q1), true);
      const p1 = c.body.translation(), far = dot(sub(p1, c.p0_), r) - (was + keep) * dt, give = far * side > 0 ? clamp(far, -.05, .05) * .8 : 0; if (give) { c.body.setTranslation(add(p1, r, -give), true); for (const o of c.hit_) o.body.setTranslation(add(o.body.translation(), r, -give / c.hit_.length), true); }
      const lost = dot(sub(v1, c.v0), c.f); if (lost < 0 && !c.hit_.some(o => dot(sub(o.p, c.p), c.f) > 2.2)) c.body.setLinvel(add(v1, c.f, -lost * .75), true);   // a car beside you or behind you does not slow you down either
      if (Math.abs(side - keep) > 1e-4) { c.body.setLinvel(add(c.body.linvel(), r, keep - side), true); for (const o of c.hit_) if (!o.remote) back.push([o, r, (side - keep) * c.m / o.m / c.hit_.length]); }
    }
    for (const [o, r, k] of back) { const v = o.body.linvel(), s = dot(v, r); if (s * k < 0) o.body.setLinvel(add(v, r, Math.sign(k) * Math.min(Math.abs(k), Math.abs(s))), true); }
    // cars never stand in each other: they are set apart without a push, and the one that is driving into the other makes most of the room
    for (const [a, b, d, m] of deep) { const u = a.n, f = sub(m, mul(u, dot(m, u))), l = len(f); if (l < .5) continue; const h = mul(f, 1 / l), e = this.here(a), r = this.roam ? a.r : e.T.R[e.i], t = this.roam ? a.f : e.T.T[e.i], hr = dot(h, r), hf = dot(h, t), p = a.body.linvel(), q = b.body.linvel(), df = dot(sub(p, q), t) * hf, va = Math.max(0, dot(p, r) * hr) + (hf > 0 ? Math.max(0, df) : 0), vb = Math.max(0, -dot(q, r) * hr) + (hf < 0 ? Math.max(0, df) : 0), go = Math.min(.12, (d - .02) * .5), A = (va + .5) / (va + vb + 1); a.body.setTranslation(add(a.body.translation(), h, -go * A), true); b.body.setTranslation(add(b.body.translation(), h, go * (1 - A)), true); const c = dot(sub(p, q), h); if (c > 0) { const o = va > vb ? a : b; if (!o.remote) o.body.setLinvel(add(o.body.linvel(), h, (o === a ? -1 : 1) * Math.min(c, 6) * .3), true); } }
  }
  step() {
    const dt = DT; this.t += dt; for (const p of this.pieces) p.tick && p.tick(this, dt); if (this.mach) { for (const c of this.cars) if (c.p) c.read(); this.mach.tick(dt, this.now ?? this.t); } if (this.gifts) this.gifts.tick(dt, this.clock ?? this.t); if (this.roam) this.roam.tick(dt); for (const c of this.cars) if (c.ride && !c.remote) (c.ride.by || this.gifts).drive(c, dt); else if (!c.remote) { if (this.hugs) this.hug(c, dt); c.step(dt); this.ways(c); c.locate_ = this.on(c, () => this.locate(c, dt)); if (c.ghost > 0) { c.ghost -= dt; } } else c.follow && c.follow(dt);
    if ((this.k_ = (this.k_ | 0) + 1) % 12 === 0) for (const c of this.cars) { if (c.remote || !c.p) continue; let tow = 0; for (const o of this.cars) if (o !== c && o.p) { const d = sub(o.p, c.p), x = dot(d, c.f); if (x > 3 && x < 15 && Math.abs(dot(d, c.r)) < 1.5 && Math.abs(d.y) < 3 && c.speed > 24) tow = 1; } c.tow = clamp((c.tow || 0) + (tow ? .12 : -.2), 0, 1); }
    const near = this.pairs(dt); this.w.step(this.q); if (near.length) this.soften(near, dt); this.q.drainContactForceEvents(e => { const f = e.totalForceMagnitude(); if (f < 90) return; const a = this.surf.get(e.collider1()), b = this.surf.get(e.collider2()); this.hits.push([f * dt, a, b, e]); if (this.hits.length > 24) this.hits.shift(); });
  }
}
