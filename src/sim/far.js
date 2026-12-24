// The moving parts of the three places far from home: the toy store, the museum and the airport. Like the others they follow the race clock and nothing else.
import { V, add, sub, mul, dot, len, norm, cross, clamp, sat, lerp } from './math.js'; import { Machine, KINDS, UNSEEN, knock, hash } from './machines.js';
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
  constructor(w, M) { super(w, M); const T = w.track, { R } = this; this.sg = M.gates.map(g => spot(T, [g[0], 0, g[1]])); this.sw = M.walk.map(g => spot(T, [g[0], 0, g[1]])); this.ss = M.stones.map(g => spot(T, [g[0] + g[3] * 11, 0, g[2]], 6)); this.bodies = M.stones.map(() => this.body(R.ColliderDesc.cuboid(4.4, 3, 3), { f: .2, r: .1, g: UNSEEN })); this.was = new Map(); this.alarm = 0; this.run = [14, 41]; this.trip = [0, 0, 0, 0, 0]; }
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
// ---- the airport: the ground moves. A carousel, belts with the traffic and against it, suitcases that ride along, a plate that shoves them off the belt, a loader that climbs, a tug with two carts that crosses the apron
const along = (P, u) => { let i = 1; while (i < P.length - 1 && P[i][4] < u) i++; const a = P[i - 1], b = P[i], k = sat((u - a[4]) / (b[4] - a[4])); return { p: V(lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)), a: lerp(a[3], b[3], ss(0, 1, k)), t: norm(V(b[0] - a[0], b[1] - a[1], b[2] - a[2])) }; };      // a way made of straight pieces: x, y, z, how it is turned, how far along
class Airport extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track; let l = 0; this.way = M.bags.way.map((p, i, A) => { if (i) l += Math.hypot(p[0] - A[i - 1][0], p[1] - A[i - 1][1], p[2] - A[i - 1][2]); return [...p, l]; }); this.wayL = l; this.nb = Math.floor(l / M.bags.gap); const kin = d => this.body(R.ColliderDesc.roundCuboid(d[0] / 2 - .5, d[1] / 2 - .5, d[2] / 2 - .5, .5), { f: .5, r: .1, g: (64 << 16) | 1 });   // 64: nothing the camera would shrink back from
    this.kind = k => mod(k * 3 + 1, M.sizes.length); this.bb = Array.from({ length: this.nb + 1 }, () => M.sizes.map(kin)); this.rb = M.ring.bags.map(([, k]) => kin(M.sizes[k])); this.pb = this.body(R.ColliderDesc.cuboid(M.push.w / 2, 2.6, .5), { r: .1 }); this.tb = M.tug.cars.map(q => this.body(R.ColliderDesc.roundCuboid(q[1] / 2 - .5, q[2] / 2 - .5, q[3] / 2 - .5, .5), { r: .2 }));
    const r = M.ring; this.rl = 2 * (r.s - r.n) + TAU * r.r; l = 0; this.tway = M.tug.way.map((p, i, A) => { if (i) l += Math.hypot(p[0] - A[i - 1][0], p[2] - A[i - 1][2]); return [...p, l]; }); this.twayL = l; this.sp = spot(T, [M.push.x, r.y, M.push.z], 9); this.sx = spot(T, [M.tug.x, 0, M.tug.z], 9); this.s0 = spot(T, [r.c, r.y, r.s + r.r], 9);
    // when, after a suitcase has started, the plate meets it
    const at = this.way.findIndex(p => Math.abs(p[0] - M.push.x) < .1 && Math.abs(p[2] - M.push.z) < .1); this.pu = this.way[at][4]; this.pv = M.bags.v;
  }
  // how the ground moves at p, and how it turns. Where the belt leaves the carousel it runs straight on, or it would turn everybody past the exit
  ground(p) {
    const M = this.M, r = M.ring;
    if (Math.abs(p.y - r.y - .8) < 2.4) {
      const dz = p.z > r.s ? p.z - r.s : p.z < r.n ? p.z - r.n : 0, dx = p.x - r.c, d = Math.hypot(dx, dz); if (Math.abs(d - r.r) < r.w) return dx < 0 && p.z < r.n - 13 ? { v: V(-r.v, 0, 0), w: 0 } : dz ? { v: V(dz / r.r * r.v, 0, -dx / r.r * r.v), w: r.v / r.r } : { v: V(0, 0, -Math.sign(dx) * r.v), w: 0 };
      for (const a of M.arcs) { const x = p.x - a.c[0], z = p.z - a.c[1], q = Math.hypot(x, z); if (x < .5 && Math.abs(q - a.r) < a.w) return { v: V(z / a.r * a.v, 0, -x / a.r * a.v), w: a.v / a.r }; }
    }
    for (const b of M.belts) { const [ax, ay, az, bx, by, bz, w, v] = b, L = Math.hypot(bx - ax, bz - az), fx = (bx - ax) / L, fz = (bz - az) / L, u = (p.x - ax) * fx + (p.z - az) * fz, e = (p.x - ax) * -fz + (p.z - az) * fx; if (u < 0 || u > L || Math.abs(e) > w) continue; const h = ay + (by - ay) * u / L; if (p.y < h - 1.2 || p.y > h + 3.4) continue; const n = norm(V(bx - ax, by - ay, bz - az)); return { v: mul(n, v), w: 0 }; } return null;
  }
  // suitcase k on its way: down the chute, along the belt, through the scanner, and off sideways
  bag(k, t) { const M = this.M.bags, q = t * M.v / M.gap + k, n = Math.floor(q / (this.nb + 1)), u = (q - n * (this.nb + 1)) * M.gap; if (u > this.wayL) return null; const o = along(this.way, u), i = this.kind(k), d = this.M.sizes[i]; return { p: V(o.p.x, o.p.y + d[1] / 2, o.p.z), a: o.a, tilt: Math.abs(o.t.y) > .1 && o.t.y > -.9 ? Math.asin(o.t.y) : 0, t: o.t, i, k, u, d }; }
  // suitcase on the carousel: along its ring, near the inner side
  ring(u) { const r = this.M.ring, s = mod(u, this.rl), a = TAU * r.r / 2, b = r.s - r.n; if (s < a) { const q = Math.PI + s / r.r; return { x: r.c + Math.cos(q) * r.r, z: r.s - Math.sin(q) * r.r, a: q + Math.PI / 2 }; } if (s < a + b) return { x: r.c + r.r, z: r.s - (s - a), a: Math.PI / 2 + TAU }; if (s < 2 * a + b) { const q = (s - a - b) / r.r; return { x: r.c + Math.cos(q) * r.r, z: r.n - Math.sin(q) * r.r, a: q + Math.PI / 2 + TAU }; } return { x: r.c - r.r, z: r.n + (s - 2 * a - b), a: Math.PI * 1.5 + TAU }; }
  loop(k, t) { const M = this.M.ring, [u0, i, tw] = M.bags[k], o = this.ring(u0 * this.rl + t * M.v), q = this.ring(u0 * this.rl + t * M.v), nx = Math.sin(o.a), nz = Math.cos(o.a), d = this.M.sizes[i]; return { p: V(o.x - nx * M.in, M.y + d[1] / 2, o.z - nz * M.in), a: o.a + tw, i, d, k: 20 + k, q }; }
  // the plate: out with every suitcase that comes past, and back again
  plate(t) { const M = this.M.push, per = this.M.bags.gap / this.pv, c = mod(t - this.pu / this.pv + .10, per), T = M.go / this.pv, e = c < T ? c / T : 1 - ss(T + .12, T + .62, c); return { e: Math.max(0, e), c, per, T }; }
  tugs(t) { const M = this.M.tug, L = M.per * M.v, u = mod(t, M.per) * M.v; return M.cars.map(([off]) => { const q = u - off; if (q < 0 || q > this.twayL) return null; const o = along(this.tway, q), f = along(this.tway, Math.min(this.twayL, q + 3)), b = along(this.tway, Math.max(0, q - 3)); return { p: V((f.p.x + b.p.x + o.p.x) / 3, 0, (f.p.z + b.p.z + o.p.z) / 3), a: Math.atan2(-(f.p.z - b.p.z), f.p.x - b.p.x), L }; }); }
  tick(dt, t) {
    const M = this.M, Y = a => ({ x: 0, y: Math.sin(a / 2), z: 0, w: Math.cos(a / 2) }); this.bt = t;
    this.cars(o => { const g = o.ground > 0 && !o.ride ? this.ground(o.p) : null; o.belt = g ? g.v : null; o.beltW = g && g.w ? V(0, g.w, 0) : null; });
    for (let k = 0; k <= this.nb; k++) { const b = this.bag(k, t), i = this.kind(k); let q = null; if (b) { q = Y(b.a); if (b.tilt) { const s = Math.sin(b.tilt / 2), c = Math.cos(b.tilt / 2); q = { x: q.y * s, y: q.y * c, z: q.w * s, w: q.w * c }; } } this.move(this.bb[k][i], b && b.p, q, dt); if (b) this.shove(b, this.bb[k][i], dt); }
    M.ring.bags.forEach((_, k) => { const b = this.loop(k, t); this.move(this.rb[k], b.p, Y(b.a), dt); this.shove(b, this.rb[k], dt); });
    const P = this.plate(t), pz = M.push.z0 + P.e * M.push.go; this.move(this.pb, V(M.push.x, M.push.y + 2.6, pz), null, dt); if (this.w.cars.length) this.once('p', Math.floor((t - this.pu / this.pv + .1) / P.per), () => this.say('clack', V(M.push.x, M.push.y + 3, pz), .7));
    this.tugs(t).forEach((q, k) => { const c = M.tug.cars[k], b = this.tb[k]; this.move(b, q && V(q.p.x, c[2] / 2 + .6, q.p.z), q && Y(q.a), dt); if (q) this.cars(o => { if (o.p.y < 6 && Math.hypot(o.p.x - q.p.x, o.p.z - q.p.z) < c[1] / 2 + 4) { const f = V(Math.cos(q.a), 0, -Math.sin(q.a)), d = clamp(dot(sub(o.p, q.p), f), -c[1] / 2 + 1.5, c[1] / 2 - 1.5); if (knock(o, V(q.p.x + f.x * d, o.p.y, q.p.z + f.z * d), b.v, c[3] / 2 + .5, dt, { max: 28, e: .7, up: .05 }) > 6) this.say('thud', o.p, .8); } }); });
  }
  shove(b, B, dt) { this.cars(o => { if (Math.abs(o.p.y - b.p.y) > 4.5 || Math.hypot(o.p.x - b.p.x, o.p.z - b.p.z) > b.d[0] / 2 + 3.2) return; if (len(sub(B.v, o.v)) > 12 && !(o.bump > (this.bt || 0) - .5 && o.bump <= this.bt)) { o.bump = this.bt; this.say('thud', o.p, .4); } }); }
  high(c) { const st = this.w.track.St[c.idx]; return c.p.y < 14 && (st === 'plate' || st === 'belt' && c.p.y > 5) ? 1 : 0; }   // from higher up one sees over the suitcases
  busy(p) { const M = this.M, r = M.ring; return Math.abs(p.x - M.push.x) < 14 && Math.abs(p.z - M.push.z) < 13 || p.y < 6 && Math.abs(p.x - M.tug.x) < 14 && Math.abs(p.z - M.tug.z) < 14 || !!this.ground(p); }
  hums(e) { const r = this.M.ring; let b = null, bd = 1e9; for (const q of [V(r.c + r.r, r.y, clamp(e.z, r.n, r.s)), V(clamp(e.x, -180, 40), r.y, -116), V(150, 10, clamp(e.z, -88, -20))]) { const d = Math.hypot(q.x - e.x, q.y - e.y, q.z - e.z); if (d < bd) { bd = d; b = q; } } return [['wheel', b, .45, .55]]; }
  // the others steer round the suitcases ahead of them, and wait for the plate and for the tug
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, v = Math.max(9, c.speed), M = this.M, care = hash(Math.floor(t / 7), (b.ph * 9 | 0) + 3) < .9;
    if (this.sp !== null && care) { const d = ahead(T, c.s, this.sp) - M.push.w / 2 - 1; if (d > -6 && d < 40) { const e = Math.max(0, d) / v, P = this.plate(t + e), end = P.T + .42; if (P.c < end && d > 0) { const w = end - P.c; return w / (e + w) > .06 && d < 30 ? { slow: Math.min(1, w * 1.3) } : null; } if (P.c > P.per - .22 && d > 0) return { slow: 1 }; } }
    if (this.sx !== null && care) { const d = ahead(T, c.s, this.sx) - 7; if (d > -4 && d < 48) { const e = Math.max(0, d) / v; for (const x of [0, .25]) if (this.tugs(t + e + x).some((q, k) => q && Math.abs(q.p.z - M.tug.z) < 9 + M.tug.cars[k][1] / 2)) return d < 34 && d > 0 ? { slow: 1 } : null; } }
    let best = null, bd = 34; const L = []; if (c.p.y > 5 && c.p.y < 12) { for (let k = 0; k <= this.nb; k++) { const q = this.bag(k, t); if (q && q.u < this.pu + 4) L.push([q, e => this.bag(k, t + e)]); } M.ring.bags.forEach((_, k) => L.push([this.loop(k, t), e => this.loop(k, t + e)])); }
    for (const [q, f] of L) { const d = dot(sub(q.p, c.p), c.f), e = dot(sub(q.p, c.p), c.r); if (d < -q.d[0] / 2 - 2 || d > bd || Math.abs(e) > 16 + d * .5) continue; const w = f(clamp((d - q.d[0] / 2) / Math.max(6, v - 12), 0, 1.6)) || q, i = T.find(V(w.p.x, c.p.y, w.p.z), c.idx).i, g = sub(w.p, T.P[i]), lat = dot(g, T.R[i]); if (Math.abs(lat) > T.W[i] / 2 + 2 || Math.abs(dot(g, T.T[i])) > 8) continue; bd = d; best = { lat, r: q.d[2] / 2 + 1.7 }; } return best;
  }
}
KINDS.airport = Airport;
