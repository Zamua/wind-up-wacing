// The moving parts of the four places of "At the Fair". Like all the others they follow the race clock and nothing else.
import { V, add, sub, mul, dot, len, norm, basis, clamp, sat } from './math.js'; import { Machine, KINDS, UNSEEN, knock, hash } from './machines.js';
const TAU = Math.PI * 2, mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const spot = (T, p, r = 4) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - p[0], T.P[i].z - p[2]) + Math.abs(T.P[i].y - p[1]) * 2; if (d < bd) { bd = d; b = i; } } return bd < r * 3 ? T.S[b] : null; };   // how far along the course a place is
const ahead = (T, a, b) => { let d = (b - a) % T.len; if (d > T.len / 2) d -= T.len; if (d < -T.len / 2) d += T.len; return d; };
const latOf = (T, p, i) => dot(sub(p, T.P[i]), T.R[i]);
// round floors that turn: solid in every world, also where nothing else moves (meta.discs: [x, z, radius, height of the top, how thick, how fast])
export function discs(w, still) { for (const [x, z, r, y, h, vw] of w.J.meta.discs || []) { const c = w.fixed(w.R.ColliderDesc.cylinder(h / 2, r).setTranslation(x, y - h / 2, z), 'wood'); if (!still) w.moving.set(c.handle, { w: vw, v: p => V(vw * (p.z - z), 0, -vw * (p.x - x)) }); } }
// something thin stands in the way: whoever runs into it is thrown past it to the side and loses speed, but never hangs on it
const past = (o, x, z, side, t) => { const d = sub(V(x, o.p.y, z), o.p), f = dot(d, o.f), l = dot(d, o.r); if (f < -.5 || f > o.half + 2.4 + o.speed * .05 || Math.abs(l) > 2.9 || o.peg > t - .5 && o.peg <= t) return false; o.peg = t; o.push(add(mul(o.r, (Math.abs(l) > .3 ? -Math.sign(l) : side) * (9 + Math.abs(o.speed) * .22)), mul(o.f, -o.speed * .3))); return true; };
// ---- the carousel: a wheel of fortune that lies on its back and turns, with golden pieces that give you a push; the platform, which takes along whoever is on it, under twelve galloping horses; the cards of the organ's music, which run into its side
const TUNE = [67, 0, 72, 0, 76, 0, 79, 0, 0, 76, 0, 0, 77, 0, 74, 0, 71, 0, 74, 0, 0, 67, 0, 0, 65, 0, 71, 0, 74, 0, 77, 0, 0, 74, 0, 0, 76, 0, 72, 0, 67, 0, 72, 0, 0, 0, 0, 0, 67, 0, 72, 0, 76, 0, 81, 0, 0, 77, 0, 0, 79, 0, 76, 0, 72, 0, 74, 0, 0, 69, 0, 0, 71, 0, 74, 0, 72, 0, 71, 0, 69, 0, 67, 0, 72, 0, 0, 67, 0, 0, 72, 0, 0, 0, 0, 0], BASS = [48, 55, 55, 48, 55, 55, 43, 55, 55, 43, 55, 55, 43, 53, 53, 43, 53, 53, 48, 55, 55, 48, 55, 55, 48, 55, 55, 41, 53, 53, 48, 55, 55, 41, 53, 53, 43, 53, 53, 43, 53, 53, 48, 55, 43, 48, 48, 0];
class Gallopers extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, W = M.wheel; this.poles = M.horses.map(() => this.body(R.ColliderDesc.cylinder(9, .85))); const T = w.track; this.sw = spot(T, [W.c[0], 0, W.c[1]], 9); this.gold = 0; this.ZK = Math.PI / 180;
  }
  // horse k at t: where its pole stands, which way it looks, how high its hooves are
  horse(k, t) { const M = this.M, [a0, r] = M.horses[k], a = a0 * this.ZK + M.w * t, c = Math.cos(a), s = Math.sin(a); return { p: V(M.c[0] + c * r, M.y, M.c[1] - s * r), a: a + Math.PI / 2, y: 1.1 + 5.4 * (1 - Math.cos(t * 1.55 + k * 2.4)), f: V(-s, 0, -c), o: V(c, 0, -s), pitch: .10 * Math.sin(t * 1.55 + k * 2.4) }; }
  hooves(h) { return [[7.4, 2.4], [-19.8, 1.8]].map(([x, y]) => ({ p: V(h.p.x + h.f.x * x + h.o.x * 3.1, this.M.y + h.y + y - 1.7 + x * h.pitch, h.p.z + h.f.z * x + h.o.z * 3.1), h: h.y + y - 1.7 + x * h.pitch })); }
  wheelAt(t) { return this.M.wheel.w * t; }
  // is there gold under a place on the wheel at t
  shiny(x, z, t) { const W = this.M.wheel, dx = x - W.c[0], dz = z - W.c[1], d = Math.hypot(dx, dz); if (d < 4 || d > W.r - 1.6) return false; return W.gold.includes(Math.floor(mod(Math.atan2(-dz, dx) - this.wheelAt(t), TAU) / TAU * W.n)); }
  cards(p) { const [x, y, z0, z1, w] = this.M.cards; return Math.abs(p.x - x) < w / 2 + .6 && p.z > z0 && p.z < z1 + 6 && p.y > y - 1 && p.y < y + 3; }
  tick(dt, t) {
    const M = this.M, W = M.wheel; this.gold = Math.max(0, this.gold - dt * 2);
    this.cars(o => { o.belt = o.ground > 0 && this.cards(o.p) ? V(0, 0, M.v) : null; o.beltW = null; if (o.p.y < 2.5 && o.ground > 1 && this.shiny(o.p.x, o.p.z, t) && !(o.zip > t - 1.1 && o.zip <= t) && o.speed > 4) { o.zip = t; o.boost = Math.max(o.boost, 1.1); o.boostK = Math.max(o.boostK, 1); o.push(mul(o.f, 7)); o.events.push(['boost', 2]); this.gold = 1; this.say('win', o.p, 1); } });
    M.horses.forEach((_, k) => {
      const h = this.horse(k, t); this.move(this.poles[k], V(h.p.x, M.y + 9, h.p.z), null, dt); const v = mul(h.f, M.w * M.horses[k][1]), feet = this.hooves(h);
      this.cars(o => {
        if (o.p.y < M.y - 1 || o.p.y > M.y + 6 || Math.abs(o.p.x - h.p.x) > 30 || Math.abs(o.p.z - h.p.z) > 30) return; if (past(o, h.p.x, h.p.z, 1, t)) this.say('clack', h.p, 1);
        for (const f of feet) if (f.h < 2.1 && knock(o, V(f.p.x, o.p.y, f.p.z), v, 1.9, dt, { max: 20, e: .7, up: .1 }) > 4) this.say('clop', f.p, 1);
      });
      this.once('h' + k, Math.floor((t * 1.55 + k * 2.4) / TAU), () => this.say('clop', h.p, .35));
    });
    if (this.w.cars.length) this.once('tune', Math.floor(t * 5.4), () => { const n = Math.floor(t * 5.4), a = TUNE[n % TUNE.length], q = V(-132, 30, 22), b = n % 2 ? 0 : BASS[(n / 2 | 0) % BASS.length]; if (a) this.say('pipe' + a, q, .55); if (b) this.say('bass' + b, q, .4); }); this.bt = t;
  }
  busy(p) { const M = this.M, W = M.wheel; return Math.hypot(p.x - W.c[0], p.z - W.c[1]) < W.r + 5 || Math.hypot(p.x - M.c[0], p.z - M.c[1]) < M.r + 6 || this.cards(p); }
  hums(e) { const M = this.M, dx = e.x - M.c[0], dz = e.z - M.c[1], d = Math.hypot(dx, dz) || 1, r = Math.min(d, M.r); return [['wheel', V(M.c[0] + dx / d * r, M.y, M.c[1] + dz / d * r), .4, .5]]; }
  // where nothing stands when somebody is put back
  clear(a) { if (Math.abs(a.p.y - this.M.y) > 1) return null; const t = this.bt || 0; for (const l of [0, -2.5, 2.5, -5, 5]) { const p = add(a.p, a.r, l); if (this.M.horses.every((_, k) => { const h = this.horse(k, t); return Math.hypot(h.p.x - p.x, h.p.z - p.z) > 5; })) return l; } return 0; }
  mind(c, b) {
    const M = this.M, T = this.w.track, t = this.bt || 0, v = Math.max(9, c.speed);
    if (this.sw !== null && c.p.y < 3) { const d = ahead(T, c.s, this.sw); if (d > -10 && d < 60 && hash(Math.floor(t / 9), (b.ph * 9 | 0) + 3) < .7) { for (const q of [d - 12, d, d + 12]) { if (q < 6) continue; const a = T.at(c.s + q); for (const l of [0, 3, -3, 6, -6, 8.5, -8.5]) { const p = add(a.p, a.r, l); if (this.shiny(p.x, p.z, t + q / v)) return { aim: l }; } } } return null; }
    if (Math.abs(c.p.y - M.y - .6) > 1.6) return null; let best = null, bd = 34; M.horses.forEach((_, k) => { const h = this.horse(k, t), pts = [[h.p, 2.5, 0]]; for (const [p, r] of pts) { const f = dot(sub(p, c.p), c.f); if (f < -1 || f > bd) continue; const e = Math.max(0, f - 2) / Math.max(8, v - M.w * 46), g = this.horse(k, t + Math.min(e, 1.2)), L = [[g.p, 2.7]]; for (const q of this.hooves(g)) if (q.h < 2.8) L.push([q.p, 3.4]); for (const [q, rr] of L) { const i = T.find(V(q.x, c.p.y, q.z), c.idx).i, lat = latOf(T, q, i); if (Math.abs(lat) > T.W[i] / 2 + 1 || Math.abs(lat - c.lat) > 5) continue; bd = f; best = { lat, r: rr }; } } }); return best || { aim: Math.max(0, T.at(c.s + 14).o * .5) + 2.2 };   // the floor takes them round: they have to hold against it
  }
}
KINDS.gallopers = Gallopers;
// ---- the prize stalls: ducks of tin that run up and down the road of the shooting gallery (knock one over and it pushes you on), the pan whose floor turns, the pegs one has to go round
const DOWN = 4;
class Gallery extends Machine {
  constructor(w, M) { super(w, M); const D = M.ducks, T = w.track; this.L = D.x[1] - D.x[0]; this.n = Math.floor(this.L / D.gap); this.hit = new Float64Array(this.n * 3).fill(-99); this.sd = [spot(T, [D.x[1] - 4, D.y, D.z[1]], 9), spot(T, [D.x[0] + 4, D.y, D.z[1]], 9)]; this.pe = M.pegs.map(p => { const s = spot(T, p, 8), a = T.at(s); return { p, s, lat: dot(sub(V(...p), a.p), a.r) }; }); }
  // duck i of row k at t: where it is, how far it has fallen over (0 stands, 1 lies)
  duck(k, i, t) { const D = this.M.ducks, g = this.L / this.n, x = mod(i * g + k * g / 3 + D.v[k] * t, this.L), e = t - this.hit[k * this.n + i], a = Math.min(x, this.L - x), hid = 1 - sat(a / 2.2); return { p: V(D.x[0] + x, D.y, D.z[k]), d: D.v[k], fall: e < 0 || e > DOWN ? 0 : Math.min(1, e * 9) * (1 - sat((e - DOWN + .5) * 2)), hid }; }
  tick(dt, t) {
    const D = this.M.ducks; this.bt = t; if (this.hit.some(h => h > t + 1)) this.hit.fill(-99);
    this.cars(o => {
      if (o.p.y < 6) for (const q of this.pe) if (past(o, q.p[0], q.p[2], -Math.sign(q.lat), t)) this.say('clack', V(...q.p), 1);   // the rings on the pegs are rubber
      if (Math.abs(o.p.y - D.y - .6) > 1.7 || Math.abs(o.p.z - D.z[1]) > 9 || o.p.x < D.x[0] || o.p.x > D.x[1]) return;
      for (let k = 0; k < 3; k++) { if (Math.abs(o.p.z - D.z[k]) > 2.2) continue; for (let i = 0; i < this.n; i++) { const d = this.duck(k, i, t); if (d.fall > .02 || d.hid > .5 || Math.abs(d.p.x - o.p.x) > 3.4 || o.speed < 5) continue; this.hit[k * this.n + i] = t; o.boost = Math.max(o.boost, .62); o.boostK = Math.max(o.boostK, .8); o.push(mul(o.f, 4)); o.events.push(['boost', 1]); this.say('tinduck', d.p, 1); } }
    });
  }
  busy(p) { const P = this.M.pan; return Math.hypot(p.x - P[0], p.z - P[2]) < P[4] + 3 || p.z < this.M.ducks.z[2] + 12 && p.x > this.M.ducks.x[0] - 25 && p.x < this.M.ducks.x[1] + 4; }
  hums(e) { const P = this.M.pan; return [['wheel', V(P[0], P[1] + 2, P[2]), .7, .8]]; }
  clear(a) { for (const o of this.pe) if (Math.abs(ahead(this.w.track, a.s ?? 0, o.s)) < 5) return -Math.sign(o.lat) * 3; return null; }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0; for (const o of this.pe) { const d = ahead(T, c.s, o.s); if (d > -2 && d < 30) return { lat: o.lat, r: 2.9 }; }
    const D = this.M.ducks; if (this.sd[0] === null || Math.abs(c.p.y - D.y - .6) > 2) return null; const u = ahead(T, this.sd[0], c.s); if (u < -30 || c.p.x < D.x[0] + 10) return null; let best = null, bd = 60;
    for (let k = 0; k < 3; k++) for (let i = 0; i < this.n; i++) { const p = this.duck(k, i, t), d = c.p.x - p.p.x; if (p.fall > .02 || p.hid > 0 || d < 6) continue; const e = d / Math.max(12, c.speed + D.v[k]), off = Math.abs(p.p.z - c.p.z); if (off > e * 11 + 1 || d + off > bd) continue; bd = d + off; const f = T.find(V(p.p.x, c.p.y, p.p.z), c.idx); best = { aim: f.lat }; } return hash(b.ph * 9 | 0, 5) < .85 ? best : null;
  }
}
KINDS.gallery = Gallery;
// ---- the hall of mirrors: a floor of boards that rolls in waves a little faster than a car drives, so that its front side carries whoever stays on it; doors that turn round their middle; a barrel that rolls under the wheels
class MirrorHall extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, W = M.wave, B = M.barrel, n = W.n; this.dx = (W.x[1] - W.x[0]) / n; this.K = TAU / W.len;
    this.planks = Array.from({ length: n }, () => this.body(R.ColliderDesc.cuboid(this.dx / 2, 1.8, W.w / 2), { g: (4 << 16) | 0xffff, f: .5, r: .1 })); this.planks.forEach(k => w.surf.set(k.b.collider(0).handle, 'wood')); this.leaf = M.doors.map(() => this.body(R.ColliderDesc.cuboid(6.3, 8, .45)));
    for (const [h, s] of w.surf) if (s === 'steel') w.moving.set(h, { w: 0, v: p => V(0, -B.w * (p.z - B.z), B.w * (p.y - B.y)) }); this.ds = M.doors.map(d => spot(w.track, [d[0], 0, d[1]], 6)); this.sw = spot(w.track, [W.x[1], 0, W.z], 8);
  }
  // how high the floor stands at x, and how steep (towards +x)
  roll(x, t) { const W = this.M.wave, a = this.K * (x + W.v * t), e = Math.min(1, (x - W.x[0]) / 13, (W.x[1] - x) / 13), k = Math.max(0, e), E = k * k * (3 - 2 * k), dE = k > 0 && k < 1 ? 6 * k * (1 - k) / 13 * (x - W.x[0] < W.x[1] - x ? 1 : -1) : 0, h = W.amp / 2 * (1 + Math.sin(a)); return { y: W.y + h * E, s: W.amp / 2 * this.K * Math.cos(a) * E + h * dE }; }
  door(k, t) { const d = this.M.doors[k]; return mod(d[3] + d[2] * t, TAU); }
  tick(dt, t) {
    const W = this.M.wave, Q = a => ({ x: 0, y: 0, z: Math.sin(a / 2), w: Math.cos(a / 2) }); this.planks.forEach((b, i) => { const x = W.x[0] + (i + .5) * this.dx, r = this.roll(x, t), a = Math.atan(r.s); this.move(b, V(x + Math.sin(a) * 1.8, r.y - Math.cos(a) * 1.8, W.z), Q(a), dt); });
    this.M.doors.forEach((d, k) => { const a = this.door(k, t); this.move(this.leaf[k], V(d[0], 8.6, d[1]), { x: 0, y: Math.sin(a / 2), z: 0, w: Math.cos(a / 2) }, dt); this.once('d' + k, Math.floor(a / Math.PI), () => this.say('creak', V(d[0], 6, d[1]), .3)); }); this.bt = t;
  }
  busy(p) { const W = this.M.wave; return Math.abs(p.z - W.z) < 11 && p.x > W.x[0] - 4 && p.x < W.x[1] + 4 || this.M.doors.some(d => Math.hypot(p.x - d[0], p.z - d[1]) < 9) || Math.abs(p.z - this.M.barrel.z) < 13 && p.x > this.M.barrel.x[0] - 6 && p.x < this.M.barrel.x[1] + 12; }
  hums(e) { const B = this.M.barrel, W = this.M.wave; return [['wheel', V(clamp(e.x, ...B.x), B.y - B.r, B.z), .6, .6], ['wheel', V(clamp(e.x, ...W.x), 2, W.z), .5, 1.2]]; }
  clear(a) { const T = this.w.track; for (const s of this.ds) if (Math.abs(ahead(T, T.S[a.i], s)) < 9) return 7.4; return null; }
  // round a door on the side where it opens away from you
  mind(c) { const T = this.w.track, i = this.ds.findIndex(s => { const d = ahead(T, c.s, s); return d > -5 && d < 34; }); if (i < 0) return null; const d = this.M.doors[i], a = T.at(this.ds[i]), tip = V(d[2] * a.r.z, 0, -d[2] * a.r.x); return { aim: 7.6 * (dot(tip, a.t) > 0 ? 1 : -1) }; }
}
KINDS.mirrorhall = MirrorHall;
// ---- the roller coaster: the chain that pulls everybody up, and the empty trains, which go round in the left lane as fast as the height they have lost lets them. Behind a train there is no wind: whoever stays there for a moment is flung forward
const WAKE = 24, FILL = .75;
class Rattler extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track; this.c0 = spot(T, M.chain[0], 9); this.c1 = spot(T, M.chain[1], 9); const N = Math.floor(T.len), top = M.chain[1][1], on = s => s >= this.c0 && s <= this.c1; this.N = N; this.ds = T.len / N; let at = this.c1, e = 0; const v = new Float64Array(N);
    for (let i = 0; i < N; i++) { const s = T.mod(this.c1 + i * this.ds), y = T.at(s).p.y, k = Math.floor(s / this.ds) % N; e = i * this.ds * .55; v[k] = on(s) && i > 9 ? 17 : clamp(Math.sqrt(Math.max(0, 15 * 15 + 2 * 13 * (top - y) - e)), 15, 41); }
    for (let r = 0; r < 26; r++) for (let i = 0; i < N; i++) v[i] = (v[(i + N - 1) % N] + v[i] * 2 + v[(i + 1) % N]) / 4; this.v = v; this.T_ = new Float64Array(N + 1); for (let i = 0; i < N; i++) this.T_[i + 1] = this.T_[i] + this.ds / v[i]; this.P = this.T_[N]; this.wag = Array.from({ length: M.n * M.cars }, () => this.body(R.ColliderDesc.cuboid(3.3, 1.35, 1.95), { f: .05, r: .1 })); this.kick = 0;
  }
  // how far along the front of train k is at t
  head(k, t) { const u = mod(t + k * this.P / this.M.n, this.P); let a = 0, b = this.N; while (b - a > 1) { const m = (a + b) >> 1; if (this.T_[m] <= u) a = m; else b = m; } return (a + (u - this.T_[a]) / (this.T_[a + 1] - this.T_[a])) * this.ds; }
  pace(s) { return this.v[Math.floor(mod(s, this.w.track.len) / this.ds) % this.N]; }
  lane(w) { return this.M.lane * Math.min(1, (w - 1.2) / 13.8); }
  // carriage j of train k: its middle on the road, and which way it lies
  wagon(k, j, t) { const T = this.w.track, s = this.head(k, t) - 3.4 - j * this.M.gap, a = T.at(T.mod(s + 2.1)), b = T.at(T.mod(s - 2.1)), pa = add(a.p, a.r, this.lane(a.w)), pb = add(b.p, b.r, this.lane(b.w)), f = norm(sub(pa, pb)), u = norm(add(a.u, b.u)); return { p: mul(add(pa, pb), .5), f, u, s }; }
  tick(dt, t) {
    const M = this.M, T = this.w.track, up = T.mod(this.c1 - this.c0); this.bt = t; this.kick = Math.max(0, this.kick - dt);
    for (let k = 0; k < M.n; k++) { for (let j = 0; j < M.cars; j++) { const c = this.wagon(k, j, t); this.move(this.wag[k * M.cars + j], add(c.p, c.u, 1.75), basis(c.f, c.u), dt); } const s = this.head(k, t); this.once('r' + k, Math.floor(s / 9), () => this.say('clack', T.at(s).p, .5)); if (s > this.c0 && s < this.c1) this.once('l' + k, Math.floor(s / 4.5), () => this.say('ratchet', T.at(s).p, .7)); }
    this.cars(o => {
      const d = T.mod(o.s - this.c0); o.belt = o.ground > 0 && d < up && o.s >= 0 && Math.abs(o.lat) < o.w_ / 2 + 1 ? mul(T.at(o.s).t, 15) : null; if (o.belt && t - (o.rat || 0) > .22 || o.rat > t) { o.rat = t; if (o.belt) this.say('ratchet', o.p, .5); }
      let w = 0; for (let k = 0; k < M.n; k++) { const e = ahead(T, o.s, this.head(k, t) - M.cars * M.gap), l = this.lane(o.w_ || 15); if (e > 1 && e < WAKE && Math.abs(o.lat - l) < 3.2 && o.ground > 0) w = 1; }
      o.wake = clamp((o.wake || 0) + (w ? dt / FILL : -dt * 1.5), 0, 1); if (o.wake >= 1 && !(o.sling > t - 3 && o.sling <= t) && o.speed > 12) { o.sling = t; o.wake = 0; o.boost = Math.max(o.boost, 1.3); o.boostK = Math.max(o.boostK, 1); o.push(mul(o.f, 6)); o.events.push(['boost', 2]); this.say('zip', o.p, .8); }
    });
  }
  busy(p) { return p.y > 3.2; }
  hums(e) { let b = null, bd = 1e9; for (let k = 0; k < this.M.n; k++) { const c = this.wagon(k, 1, this.bt || 0), d = len(sub(c.p, e)); if (d < bd) { bd = d; b = c; } } return b ? [['grind', b.p, .9, .5 + this.pace(b.s) / 50]] : []; }
  clear(a) { return Math.min(4, a.w / 2 - 1.8); }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, M = this.M, l = this.lane(c.w_ || 15), side = Math.min(3.8, (c.w_ || 15) / 2 - 1.7);
    for (let k = 0; k < M.n; k++) { const h = this.head(k, t), front = ahead(T, c.s, h), back = front - M.cars * M.gap, vt = this.pace(h); if (back > 0 && back < 12 + Math.max(0, c.speed - vt) * 1.3) { if (!(c.sling > t - 3 && c.sling <= t) && back > 7 && c.speed < vt + 7 && b.ph % 1 < .6) return { aim: l }; return { aim: side }; } if (front > -26 && back < 3) { if (front < 0 && c.speed > vt + 3) continue; return { aim: side }; } }
    return null;
  }
}
KINDS.rattler = Rattler;
