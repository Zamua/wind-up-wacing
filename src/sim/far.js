// The moving parts of the three places far from home: the toy store, the museum and the airport. Like the others they follow the race clock and nothing else.
import { V, add, sub, mul, dot, len, norm, cross, clamp, sat, lerp } from './math.js'; import { Machine, KINDS, knock, hash } from './machines.js';
const G_ = 26, TAU = Math.PI * 2, mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const spot = (T, p, r = 4) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - p[0], T.P[i].z - p[2]) + Math.abs(T.P[i].y - p[1]) * 2; if (d < bd) { bd = d; b = i; } } return bd < r * 3 ? T.S[b] : null; };   // how far along the course a place is
const ahead = (T, a, b) => { let d = (b - a) % T.len; if (d > T.len / 2) d -= T.len; if (d < -T.len / 2) d += T.len; return d; };
// ---- the toy store: a drum that throws you up to the shelf, rubber wheels that shoot you into the loops, tin robots marching over the table and humming tops on the floor
class Toystore extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track, D = M.drum; this.sb = M.boost.map(p => spot(T, p)); this.sd = spot(T, D.c); this.kick = M.boost.map(() => 0); this.dent = 0; this.dentV = 0; this.hit = V(D.c[0], D.c[1], D.c[2]);
    const up = Math.sqrt(2 * G_ * (D.top - D.c[1])), T9 = up / G_ + Math.sqrt(2 * (D.top - D.to[1]) / G_); this.up = up; this.T9 = T9; const m = M.march; this.bots = Array.from({ length: m.n }, () => this.body(R.ColliderDesc.cylinder(3, 2.2))); this.tops = M.tops.map(() => this.body(R.ColliderDesc.cylinder(3, 2.6)));
    this.sm = spot(T, [m.c[0], m.c[1], m.c[2]], 9); this.st = M.tops.map(q => spot(T, [q[0], 0, q[2]], 9));
  }
  // robot k at t: they walk in a ring, one step after the other, with a stop between two steps
  robot(k, t) { const m = this.M.march, st = 2.1, q = t * st, n = Math.floor(q), u = q - n, a = (n + ss(.15, .85, u)) / st * m.w + k / m.n * TAU, x = Math.cos(a) * m.r[0], z = Math.sin(a) * m.r[1], dx = -Math.sin(a) * m.r[0], dz = Math.cos(a) * m.r[1]; return { p: V(m.c[0] + x, m.c[1], m.c[2] + z), a: Math.atan2(-dz, dx), u, n: n + k, v: mul(norm(V(dx, 0, dz)), Math.hypot(dx, dz) * m.w) }; }
  // top k at t: round and round in a slow loop over the road, leaning a little
  top(k, t) { const q = this.M.tops[k], w = (k ? -1 : 1) * .62, a = t * w + k * 2, r = q[3], x = Math.cos(a) * r * .8, z = Math.sin(2 * a) * r * .5; return { p: V(q[0] + x, 0, q[2] + z), v: V(-Math.sin(a) * r * .8 * w, 0, Math.cos(2 * a) * r * w), spin: t * 21, lean: .10 + .05 * Math.sin(t * 1.7 + k), la: t * 4.4 + k }; }
  tick(dt, t) {
    const M = this.M, D = M.drum, T = this.w.track, m = M.march;
    for (let k = 0; k < m.n; k++) { const r = this.robot(k, t); this.move(this.bots[k], V(r.p.x, r.p.y + 3, r.p.z), null, dt); this.cars(o => { if (Math.abs(o.p.y - r.p.y) < 5 && Math.abs(o.p.x - r.p.x) < 7 && Math.abs(o.p.z - r.p.z) < 7 && knock(o, V(r.p.x, o.p.y, r.p.z), r.v, 2.3, dt, { max: 30, e: .8, up: .08 }) > 5) this.say('tin', r.p, .9); }); }
    if (this.w.cars.length) this.once('march', Math.floor(t * 2.1), () => this.say('clack', V(m.c[0], m.c[1], m.c[2]), .5));
    M.tops.forEach((q, k) => { const r = this.top(k, t); this.move(this.tops[k], V(r.p.x, 3, r.p.z), null, dt); this.cars(o => { if (o.p.y < 5 && Math.abs(o.p.x - r.p.x) < 7 && Math.abs(o.p.z - r.p.z) < 7) { const h = knock(o, V(r.p.x, o.p.y, r.p.z), r.v, 2.7, dt, { max: 34, e: 1.05, up: .1 }); if (h > 4) { o.body.applyTorqueImpulse(V(0, (k ? -1 : 1) * 2.4 * o.m, 0), true); this.say('tin', r.p, .8); } } }); });
    // the rubber wheels take a car by its sides
    this.sb.forEach((s, k) => { this.kick[k] = Math.max(0, this.kick[k] - dt * 3); this.cars(o => { const d = ahead(T, s, o.s); if (d < -1.5 || d > 7 || Math.abs(o.p.y - M.boost[k][1]) > 4 || o.ground < 2 || o.ride || dot(o.f, T.T[o.idx]) < .5) return; if (!(o.zip > t - .8 && o.zip <= t)) { o.zip = t; o.events.push(['boost', 2]); this.say('zip', o.p, 1); } this.kick[k] = 1; o.boost = Math.max(o.boost, .75); o.boostK = Math.max(o.boostK, 1); const v = dot(o.v, T.T[o.idx]); if (v < 52) o.push(mul(T.T[o.idx], Math.min(150 * dt, 52 - v))); }); });
    // the drum
    this.dentV += (-this.dent * 900 - this.dentV * 9) * dt; this.dent += this.dentV * dt;
    this.cars(o => {
      const d = Math.hypot(o.p.x - D.c[0], o.p.z - D.c[2]); if (d < D.r && o.p.y > D.c[1] - 1 && o.p.y < D.c[1] + 1.25 && o.v.y < 6 && !(o.drum > t - .5 && o.drum <= t)) {
        const z = o.p.z - D.c[2], to = V(D.to[0], D.to[1], D.to[2]), v = V((to.x + clamp(o.p.x - D.c[0], -4, 4) - o.p.x) / this.T9, this.up, (to.z - o.p.z) / this.T9); if (dot(o.f, V(0, 0, -1)) < .1) return; o.drum = t; o.body.setLinvel(v, true); o.body.setAngvel(V(), true); o.drift = 0; o.wind = o.level = 0; o.boost = 0; o.fly = t; o.events.push(['boing']); this.dentV = -26; this.hit = V(o.p.x, D.c[1], o.p.z); this.say('drumhit', this.hit, 1);
      }
    }); this.bt = t;
  }
  busy(p) { const M = this.M, D = M.drum, m = M.march; return Math.hypot(p.x - D.c[0], p.z - D.c[2]) < D.r + 3 || Math.abs(p.x - m.c[0]) < m.r[0] + 5 && Math.abs(p.z - m.c[2]) < m.r[1] + 4 && p.y > m.c[1] - 2 && p.y < m.c[1] + 6 || M.tops.some(q => Math.hypot(p.x - q[0], p.z - q[2]) < q[3] + 5 && p.y < 5) || this.sb.some((s, k) => Math.hypot(p.x - M.boost[k][0], p.z - M.boost[k][2]) < 11 && Math.abs(p.y - M.boost[k][1]) < 5); }
  hums(e) { const t = this.bt || 0; let b = null, bd = 1e9; this.M.tops.forEach((q, k) => { const p = this.top(k, t).p, d = Math.hypot(p.x - e.x, p.y - e.y, p.z - e.z); if (d < bd) { bd = d; b = p; } }); return [['hum', b, .6, 1], ['wheel', V(...this.M.boost[0]), .5 + .5 * this.kick[0], 1 + .3 * this.kick[0]]]; }
  // the other drivers look where a robot or a top will be when they get there
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, v = Math.max(9, c.speed), L = []; if (c.p.y > 10 && c.p.y < 16) { if (Math.abs(ahead(T, c.s, this.sm)) < 46) for (let k = 0; k < this.M.march.n; k++) L.push([this.robot(k, t), k]); } else if (c.p.y < 4) this.M.tops.forEach((q, k) => { if (this.st[k] !== null && Math.abs(ahead(T, c.s, this.st[k])) < 46) L.push([this.top(k, t), k]); }); let best = null, bd = 38;
    for (const [r, k] of L) { const f = dot(sub(r.p, c.p), c.f); if (f < -1 || f > bd) continue; const eta = Math.max(0, f - 2) / v, q = c.p.y > 10 ? this.robot(k, t + eta) : this.top(k, t + eta), i = T.find(V(q.p.x, c.p.y, q.p.z), c.idx).i, lat = dot(sub(q.p, T.P[i]), T.R[i]); if (Math.abs(lat) > T.W[i] / 2 + 1.5) continue; bd = f; best = { lat, r: 4.1 }; } return best;
  }
}
KINDS.toystore = Toystore;
// ---- the museum at night. Laser beams that blink in a wave or walk across the road, the guard's torch, and stones that slide out of the walls of the tomb. A beam or the light on you and the car plays dead for a moment
class Museum extends Machine {
  constructor(w, M) { super(w, M); const T = w.track, { R } = this; this.sg = M.gates.map(g => spot(T, [g[0], 0, g[1]])); this.sw = M.walk.map(g => spot(T, [g[0], 0, g[1]])); this.ss = M.stones.map(g => spot(T, [g[0] + g[3] * 11, 0, g[2]], 6)); this.bodies = M.stones.map(() => this.body(R.ColliderDesc.cuboid(4.4, 3, 3), { f: .2, r: .1 })); this.was = new Map(); this.alarm = 0; this.trip = [0, 0, 0, 0, 0]; }
  on(k, t) { return mod(t - this.M.gates[k][5], this.M.per) < this.M.per * this.M.on; }                      // is gate k shining at t
  walker(k, t) { const g = this.M.walk[k], a = Math.sin(t * TAU / g[5] + g[6] * TAU) * g[4]; return V(g[0] + g[2] * a, 0, g[1] + g[3] * a); }
  torch(t) { const c = this.M.torch; return V(c.c[0] + c.a[0] * Math.sin(t * .53 + 2.1), 0, c.c[1] + c.a[1] * Math.sin(t * .97 + .6)); }   // where the light falls
  stone(k, t) { const g = this.M.stones[k], c = mod(t + g[5] * 3.6, 3.6), e = ss(0, .45, c) - ss(1.2, 1.9, c); return { p: V(g[0] + g[3] * g[4] * e, g[1], g[2]), e, c }; }
  dead(o, t, time, k) { if (o.limp > 0 || o.safe_ > t && o.safe_ < t + 9 || o.ride || o.hurt > 1.2) return false; o.safe_ = t + time + 2.4; o.limp = time; o.boost = 0; o.drift = 0; o.wind = o.level = 0; o.push(mul(o.v, -k)); o.events.push(['limp', 1]); return true; }
  tick(dt, t) {
    const M = this.M; this.bt = t; this.alarm = Math.max(0, this.alarm - dt); this.trip = this.trip.map(v => Math.max(0, v - dt));
    this.cars(o => {
      const q = this.was.get(o.id), jump = !q || Math.hypot(o.p.x - q.x, o.p.z - q.z) > 4; this.was.set(o.id, { x: o.p.x, z: o.p.z }); if (jump || o.p.y > 4.2) return; let hit = -1;
      M.gates.forEach((g, k) => { const a = (q.x - g[0]) * g[2] + (q.z - g[1]) * g[3], b = (o.p.x - g[0]) * g[2] + (o.p.z - g[1]) * g[3], h = o.half * .9; if (Math.abs((o.p.x - g[0]) * -g[3] + (o.p.z - g[1]) * g[2]) < g[4] && this.on(k, t) && a + h < 0 !== b + h < 0 || Math.abs(b) < h && Math.abs((o.p.x - g[0]) * -g[3] + (o.p.z - g[1]) * g[2]) < g[4] && this.on(k, t) && !this.on(k, t - dt)) hit = k; });
      M.walk.forEach((g, k) => { const p = this.walker(k, t), d = sub(p, o.p), f = dot(d, o.f), r = dot(d, o.r); if (Math.abs(f) < o.half && Math.abs(r) < 1.05) hit = 3 + k; });
      if (hit >= 0 && this.dead(o, t, .7, .45)) { this.alarm = 2.2; this.trip[hit] = .5; this.say('alarm', o.p, 1); }
      const c = this.torch(t); if (o.speed > 5 && Math.hypot(o.p.x - c.x, o.p.z - c.z) < M.torch.r - .6 && o.p.y < 3 && this.dead(o, t, .8, .5)) this.say('huh', V(M.torch.hand[0], M.torch.hand[1], M.torch.hand[2]), 1);
    });
    M.stones.forEach((g, k) => { const s = this.stone(k, t); this.move(this.bodies[k], s.p, null, dt); const n = Math.floor((t + g[5] * 3.6) / 3.6); this.once('s' + k, n, () => this.say('grind', s.p, .8)); this.cars(o => { if (o.p.y < 6 && Math.abs(o.p.z - s.p.z) < 3 + 1.2 && Math.abs(o.p.x - s.p.x) < 4.4 + 1.6 && this.bodies[k].v.x * g[3] > 1) o.hurt = Math.max(o.hurt || 0, .5); }); });
  }
  busy(p) { const M = this.M; return p.y < 6 && (M.gates.some(g => Math.hypot(p.x - g[0], p.z - g[1]) < 12) || M.walk.some(g => Math.hypot(p.x - g[0], p.z - g[1]) < 12) || M.stones.some(g => Math.abs(p.z - g[2]) < 8 && Math.abs(p.x - g[0]) < 22)); }
  hums(e) { const g = this.M.gates[1]; return [['hum', V(g[0], 2, g[1]), .5, 2.1]]; }
  // the others wait for a dark gate, drive round a beam that walks and round the light
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, v = Math.max(9, c.speed), M = this.M; if (c.p.y > 4) return null; const care = hash(Math.floor(t / 7), (b.ph * 9 | 0) + 3) < .86;
    for (let k = 0; k < this.sg.length; k++) { const d = ahead(T, c.s, this.sg[k]) - 2; if (d < 0 || d > 34 || !care) continue; const e = d / v, per = M.per, u = mod(t + e - M.gates[k][5], per); if (u < per * M.on + .10) { const wait = per * M.on + .12 - u; return wait / (e + wait) > .06 && d < 26 ? { slow: Math.min(1, wait * 1.4) } : null; } if (u > per - .09) return { slow: 1 }; }
    for (let k = 0; k < this.sw.length; k++) { const d = ahead(T, c.s, this.sw[k]); if (d < -2 || d > 40 || !care) continue; const q = this.walker(k, t + Math.max(0, d) / v), g = M.walk[k]; return { lat: (q.x - g[0]) * g[2] + (q.z - g[1]) * g[3], r: 2.6 }; }
    for (let k = 0; k < this.ss.length; k++) { const d = ahead(T, c.s, this.ss[k]); if (d < -3 || d > 30) continue; const g = M.stones[k], q = this.stone(k, t + Math.max(0, d) / v); if (q.e < .15) continue; const i = T.find(V(g[0] + g[3] * 11, 0, g[2]), c.idx).i, lat = dot(sub(V(q.p.x + g[3] * 1.5, 0, q.p.z), T.P[i]), T.R[i]); return { lat, r: 5.6 }; }
    const p = this.torch(t), dd = dot(sub(p, c.p), c.f); if (dd > -4 && dd < 42 && Math.abs(c.p.z - M.torch.c[1]) < 14 && care) { const q = this.torch(t + Math.max(0, dd) / v), i = T.find(V(q.x, 0, q.z), c.idx).i; return { lat: dot(sub(q, T.P[i]), T.R[i]), r: M.torch.r + 1 }; } return null;
  }
}
KINDS.museum = Museum;
