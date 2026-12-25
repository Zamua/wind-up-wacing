// The moving parts of the holiday: the night train, the ski cabin, the beach and the cruise ship. Like the others they follow the race clock and nothing else.
import { V, add, sub, mul, dot, len, norm, cross, clamp, sat, lerp } from './math.js'; import { Machine, KINDS, UNSEEN, knock, hash } from './machines.js'; import { Foam } from './night.js';
const TAU = Math.PI * 2, mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); }, SOLID = (4 << 16) | 0xffff;
const spot = (T, p, r = 6) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - p[0], T.P[i].z - p[2]) + Math.abs(T.P[i].y - p[1]) * 2; if (d < bd) { bd = d; b = i; } } return bd < r * 3 ? T.S[b] : null; };   // how far along the course a place is
const ahead = (T, a, b) => { let d = (b - a) % T.len; if (d > T.len / 2) d -= T.len; if (d < -T.len / 2) d += T.len; return d; };
// ---- the night train. One sway moves everything: the two plates between the carriages, the door of the compartment, and what rolls about on the floor
const CALYPSO = [72, 0, 0, 76, 0, 0, 79, 0, 81, 0, 79, 76, 0, 0, 72, 0, 74, 0, 0, 77, 0, 0, 81, 0, 79, 0, 77, 74, 0, 0, 0, 0, 74, 0, 0, 77, 0, 0, 79, 0, 83, 0, 79, 77, 0, 0, 74, 0, 76, 0, 79, 0, 74, 0, 71, 0, 72, 0, 0, 72, 72, 0, 0, 0];   // what the band on the ship plays
class NightTrain extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track, D = M.door; this.pl = M.plates.map(p => { const k = this.body(R.ColliderDesc.cuboid(M.gx, .5, p.w), { f: .4, r: 0, g: SOLID }), h = k.b.collider(0).handle; w.surf.set(h, 'steel'); w.moving.set(h, { w: 0, v: () => V(0, 0, this.vel(p.a)) }); return k; });
    this.sp = M.plates.map(p => spot(T, [0, 0, p.z])); this.sd = spot(T, [D.x, 0, (D.z0 + D.z1) / 2]); this.door = this.body(R.ColliderDesc.cuboid(.6, D.h / 2, D.go / 2), { r: .1, g: (4 << 16) | 0x103 });
    this.legs = [0, 1, 2, 3].map(() => this.body(R.ColliderDesc.cylinder(2.6, .8), { g: UNSEEN })); this.tray = this.body(R.ColliderDesc.cuboid(17, 10, 6.5), { g: UNSEEN | 2 }); this.balls = M.oranges.map(() => this.body(R.ColliderDesc.ball(1.5), { g: UNSEEN }));
    this.st = [spot(T, [M.trolley.x0, 0, M.trolley.z]), spot(T, [M.trolley.x1, 0, M.trolley.z])]; this.hop = M.oranges.map(() => -9); this.so = M.oranges.map(o => spot(T, [o.x, 0, o.z]));
  }
  sway(t) { return Math.sin(t * TAU / this.M.P); }
  vel(a, t = this.bt || 0) { return a * TAU / this.M.P * Math.cos(t * TAU / this.M.P); }
  plate(k, t) { const p = this.M.plates[k]; return V(0, -.5, p.z + p.a * this.sway(t)); }
  edge(t) { const D = this.M.door; return D.z0 + D.go * (.5 + .5 * this.sway(t)); }                 // how far the door is out
  trolley(t) { const q = this.M.trolley, a = t * TAU / q.P; return { x: lerp(q.x0, q.x1, .5 - .5 * Math.cos(a)), v: (q.x1 - q.x0) / 2 * Math.sin(a) * TAU / q.P }; }
  orange(k, t) { const o = this.M.oranges[k], a = t * TAU / this.M.P - 1.1 - k * .35; return { p: V(o.x + 3 * Math.sin(t * .43 + k), 1.5, o.z + o.a * Math.sin(a)), v: V(0, 0, o.a * Math.cos(a) * TAU / this.M.P) }; }
  tick(dt, t) {
    const M = this.M, D = M.door; this.bt = t; this.pl.forEach((k, i) => this.move(k, this.plate(i, t), null, dt));
    const e = this.edge(t); this.move(this.door, V(D.x, D.h / 2 + .3, e - D.go / 2), null, dt);
    const q = this.trolley(t); this.legs.forEach((l, i) => { const p = V(q.x + (i & 1 ? 15.5 : -15.5), 2.7, M.trolley.z + (i & 2 ? 5.6 : -5.6)); this.move(l, p, null, dt); this.cars(o => { if (o.p.y < 5 && Math.abs(o.p.x - p.x) < 5 && Math.abs(o.p.z - p.z) < 4 && knock(o, V(p.x, o.p.y, p.z), V(q.v, 0, 0), 1.0, dt, { max: 24, e: .6, up: .05 }) > 6) this.say('clank', p, .9); }); }); this.move(this.tray, V(q.x, 15.6, M.trolley.z), null, dt);
    M.oranges.forEach((_, k) => { const o = this.orange(k, t); this.move(this.balls[k], o.p, null, dt); this.cars(c => { if (c.p.y < 3 && !(c.fruit > t - .7 && c.fruit <= t)) { const d = sub(o.p, c.p), f = dot(d, c.f), r = dot(d, c.r); if (Math.abs(f) < c.half + 1.4 && Math.abs(r) < 2.3) { c.fruit = t; this.hop[k] = t; c.push(add(mul(c.f, -Math.min(5, Math.abs(c.speed) * .16) * Math.sign(c.speed || 1)), mul(c.r, -Math.sign(r || 1) * 2.2))); c.events.push(['hit', 6]); this.say('thud', o.p, .5); } } }); });      // an orange costs a little speed and flies off for a moment
    this.cars(c => { if (Math.abs(c.p.x) < M.gx + 1 && c.p.y < -.7) c.wantBack = 'fell'; });      // down there the rails go by
    if (this.w.cars.length) { const n = Math.floor(t / M.P * 2 + .5); this.once('sway', n, () => { this.say('creak', V(0, 6, 0), .7); this.say('slide', V(D.x, 12, D.z0 + 8), .5); }); }
  }
  busy(p) { const M = this.M, D = M.door, q = M.trolley; return p.y < 5 && (Math.abs(p.x) < M.gx + 7 || Math.abs(p.x - D.x) < 8 || Math.abs(p.z - q.z) < 10 && p.x > q.x0 - 22 && p.x < q.x1 + 22 || M.oranges.some(o => Math.hypot(p.x - o.x, p.z - o.z) < 13)); }
  clear(a) { const T = this.w.track; for (const s of this.sp) { const d = ahead(T, T.S[a.i], s); if (d > -10 && d < 16) return 0; } return null; }
  hums(e) { return [['rails', V(clamp(e.x, -290, 290), -14, e.z), .55, 1], ['roll', V(this.trolley(this.bt || 0).x, 3, this.M.trolley.z), .3 * Math.min(1, Math.abs(this.trolley(this.bt || 0).v) / 12), 1.4]]; }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, v = Math.max(10, c.speed), M = this.M, at = (x, z, i) => dot(sub(V(x, T.P[i].y, z), T.P[i]), T.R[i]);
    for (let k = 0; k < this.sp.length; k++) { const d = ahead(T, c.s, this.sp[k]); if (d < -7 || d > 46) continue; const i = T.idx(this.sp[k]), z = this.plate(k, t + Math.max(0, d) / v).z, l = at(0, z, i), w = M.plates[k].w - 2.6; return { aim: clamp(c.lat * .5, l - w, l + w) }; }
    { const d = ahead(T, c.s, this.sd), D = M.door; if (d > -2 && d < 44) { const i = T.idx(this.sd), e = this.edge(t + Math.max(0, d) / v), a = at(D.x, e + 2.2, i), q = at(D.x, D.z1 - 2.4, i); return { aim: clamp(c.lat, Math.min(a, q), Math.max(a, q)) }; } }
    if (Math.abs(c.p.z - M.trolley.z) < 12 && c.p.y < 6) { const q = this.trolley(t), d = q.x - c.p.x; if (d > -20 && d < 60) return { aim: clamp(c.lat, -2.4, 2.4) }; }
    for (let k = 0; k < this.so.length; k++) { const d = ahead(T, c.s, this.so[k]); if (d < 0 || d > 32) continue; const o = this.orange(k, t + d / v); return { lat: at(o.p.x, o.p.z, T.idx(this.so[k])), r: 2.9 }; } return null;
  }
}
KINDS.nighttrain = NightTrain;
// ---- the ski cabin: a carpet that carries everybody up the hill, snowballs that grow on their way down, and deep snow in which the first car makes the way for the others
const CLEAR = [[-3.4, .85], [-2.4, .45], [-1.3, 0], [0, 0], [1.3, 0], [2.4, .45], [3.4, .85]];
class SkiCabin extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track; this.foam = new Foam({ fill: 34, ...M.foam }); this.balls = M.balls.map(b => { let l = 0; const W = b.way.map((p, i, A) => { if (i) l += Math.hypot(p[0] - A[i - 1][0], p[1] - A[i - 1][1], p[2] - A[i - 1][2]); return [...p, l]; }); return { W, L: l, P: b.P, o: b.o, body: this.body(R.ColliderDesc.ball(3)), s: spot(T, W.reduce((m, p) => { const d = q => { let e = 1e9; for (let i = 0; i < T.n; i += 3) e = Math.min(e, Math.hypot(T.P[i].x - q[0], T.P[i].z - q[2]) + 2 * Math.abs(T.P[i].y - q[1])); return e; }; return d(p) < d(m) ? p : m; }), 9) }; });
  }
  // ball k at t: where, how big, how fast, how far it has turned. It runs into the fence and is gone until the next one
  ball(k, t) { const b = this.balls[k], c = mod(t + b.o, b.P), n = Math.floor((t + b.o) / b.P), v0 = 9, a = 9, u = v0 * c + a * c * c / 2; if (u > b.L) { const e = (Math.sqrt(v0 * v0 + 2 * a * b.L) - v0) / a; return { p: null, n, since: c - e }; } let i = 1; while (i < b.W.length - 1 && b.W[i][3] < u) i++; const A = b.W[i - 1], B = b.W[i], f = (u - A[3]) / (B[3] - A[3]), r = 1.7 + 2.7 * u / b.L, d = norm(V(B[0] - A[0], B[1] - A[1], B[2] - A[2])); return { p: V(lerp(A[0], B[0], f) + Math.sin(u * .09 + n) * 1.6, lerp(A[1], B[1], f) + r * .93, lerp(A[2], B[2], f)), r, v: mul(d, v0 + a * c), n, u }; }
  tick(dt, t) {
    const M = this.M, C = M.carpet, F = this.foam; this.bt = t;
    this.cars(c => { const i = c.idx, T = this.w.track, on = i >= 0 && T.St[i] === 'belt' && Math.abs(c.p.x - C.x) < C.w + .4 && c.ground > 0; c.belt = on ? mul(T.T[i], C.v) : null; });
    this.balls.forEach((b, k) => { const q = this.ball(k, t); this.move(b.body, q.p, null, dt); if (q.p) { this.cars(c => { if (Math.abs(c.p.x - q.p.x) < 9 && Math.abs(c.p.z - q.p.z) < 9 && Math.abs(c.p.y - q.p.y) < 7 && knock(c, V(q.p.x, Math.max(c.p.y, q.p.y - q.r * .5), q.p.z), q.v, q.r, dt, { max: 30, e: .75, up: .14 }) > 5) this.say('snow', q.p, 1); }); } else this.once('b' + k, q.n, () => { const e = b.W[b.W.length - 1]; this.say('snow', V(e[0], e[1], e[2]), .8); }); });
    const o = F.o; for (const c of this.w.cars) {
      if (!c.p) continue; if (!(c.p.y < 3 && c.p.x > o.x[0] - 4 && c.p.x < o.x[1] + 4 && c.p.z > o.z[0] - 4 && c.p.z < o.z[1] + 4)) { c.foam = 0; continue; }
      if (!c.remote && !c.ride) { let h = 0; for (const s of [-.8, 0, .8]) { const q = add(add(c.p, c.f, c.half + 1.2), c.r, s); h += F.at(q.x, q.z) / 3; } const v = c.speed; if (h > .7 && !(c.foam > .3) && v > 12 && !(t < c.foamT)) { this.say('snow', c.p, .3); c.foamT = t + 1; } c.foam = h; if (h > .2 && v > 3) c.push(mul(c.f, -Math.min(1, h / 2) * 12 * sat(v / 24) * dt)); }
      for (let a = -c.half - .2; a <= c.half + .5; a += .8) for (const s of CLEAR) { const q = add(add(c.p, c.f, a), c.r, s[0]); F.clear(q.x, q.z, s[1]); }
    }
    F.tick(dt);
  }
  busy(p) { const M = this.M, o = this.foam.o; return this.balls.some(b => Math.abs(p.x - b.W[0][0]) < 9 && p.y > 20) || Math.abs(p.x - M.carpet.x) < 10 && p.z < M.carpet.z0 + 6 && p.z > M.carpet.z1 - 6; }
  hums(e) { const C = this.M.carpet; return [['belt', V(C.x, 30, clamp(e.z, C.z1, C.z0)), .5, .8], ['fire', V(...(this.w.J.meta.fire || [0, 0, 0])), .5, 1]]; }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, v = Math.max(9, c.speed), F = this.foam, o = F.o;
    if (c.p.y > 30) for (let k = 0; k < this.balls.length; k++) { const B = this.balls[k], d = ahead(T, c.s, B.s); if (d < -4 || d > 40 || hash(this.ball(k, t).n, b.ph * 9 | 0) > .85) continue; const q = this.ball(k, t + Math.max(0, d) / v); if (!q.p) continue; const i = T.idx(B.s), l = dot(sub(q.p, T.P[i]), T.R[i]); if (Math.abs(l) < T.W[i] / 2 + 5) return { lat: l + dot(q.v, T.R[i]) * .12, r: q.r + 1.7 }; }
    if (c.p.y < 3 && c.p.x > o.x[0] && c.p.x < o.x[1] && c.p.z > o.z[0] && c.p.z < o.z[1]) { const a = T.at(c.s + 5 + v * .30), h = a.w / 2 - 2.4; let best = c.lat, bs = 1e9; for (let l = -h; l <= h; l += 1) { const q = add(a.p, a.r, l), e = F.at(q.x, q.z) * 4 + Math.abs(l - c.lat) * .5 + Math.abs(l - a.o) * .35; if (e < bs) { bs = e; best = l; } } return { aim: best }; }
    return null;
  }
}
KINDS.skicabin = SkiCabin;
// ---- the beach: every wave runs a different way up the sand. What it has just left is firm and quick, what is dry holds a car back, and the water itself drags and carries
class Beach extends Machine {
  constructor(w, M) { super(w, M); const T = w.track; this.crab = M.crabs.map(c => { const s = spot(T, [c.x, 0, c.z]), i = T.idx(s); return { ...c, s, i, body: this.body(this.R.ColliderDesc.ball(1.5), { g: UNSEEN }), hop: -9 }; }); this.post = M.posts.map(p => { const s = spot(T, [p[0], 0, p[1]]), i = T.idx(s); return { s, l: dot(sub(V(p[0], T.P[i].y, p[1]), T.P[i]), T.R[i]), r: p[2] }; }); }
  // one wave at the place x: how far up the beach the water stands (as z, the sea lies towards -z) and whether it comes or goes
  front(x, t) { const P = this.M.P, q = (t + x * .006) / P, n = Math.floor(q), p = q - n, top = n => -(50.5 + 14 * hash(n, 3) + 1.8 * Math.sin(x * .045 + n * 2.1)), low = -84, a = top(n), UP = .34; return p < UP ? { z: lerp(low, a, 1 - (1 - p / UP) ** 2), up: 1 - p / UP, n } : { z: lerp(a, low, ss(UP + .04, 1, p)), up: -ss(UP + .04, .6, p), n }; }
  wet(x, z, t) { for (let k = 0; k < 4; k++) if (this.front(x, t - k * 1.6).z > z) return 1 - k * .2; const f = this.front(x, t - 7); return f.z > z ? .3 : 0; }
  crabAt(k, t) { const c = this.crab[k], T = this.w.track, a = t / c.P * TAU + k * 1.7, l = c.a * Math.asin(Math.sin(a) * .985) / 1.39; const p = add(T.P[c.i], T.R[c.i], l); return { p: V(p.x, p.y + 1.1, p.z), l, v: c.a / 1.39 * TAU / c.P * Math.sign(Math.cos(a)) }; }
  tick(dt, t) {
    const M = this.M, B = M.bed; this.bt = t;
    for (const c of this.w.cars) {
      if (!c.p) continue; const Q = M.moat, g = c.p.y < .6 ? Math.hypot(c.p.x - Q[0], c.p.z - Q[1]) : 0; if (g > Q[2] - 1 && g < Q[3] + 1 && c.p.y < .1 && !c.remote && !c.ride) { this.say('splash', c.p, .8); c.wantBack = 'fell'; continue; }
      const f = c.p.z < -36 && c.p.x > M.run[0] && c.p.y < 6 ? this.front(c.p.x, t) : null, d = f ? sat((f.z - c.p.z) / 14) : 0, was = c.wade || 0; c.wade = d; if (c.remote || c.ride) continue;
      if (f && c.ground > 0) {
        if (d > 0) { const v = c.speed; if (d > .05 && was <= .05 && v > 8) { this.say('splash', c.p, clamp(v / 40, .3, .9)); c.events.push(['wet']); } c.push(V(-c.v.x * d * 1.25 * dt, 0, (f.up > 0 ? 15 * f.up : 11 * f.up) * Math.min(1, d * 1.6) * dt - c.v.z * d * .6 * dt)); c.slick = Math.max(c.slick || 0, .10); c.slip = lerp(.8, .5, d); }
        else if (!this.wet(c.p.x, c.p.z, t) && c.speed > 10) c.push(mul(c.f, -.12 * c.speed * dt));
      }
      if (c.ground > 0 && Math.abs(c.p.x - B.x) < B.w - 1 && Math.abs(c.p.z - B.z) < B.d && c.p.y < B.y + 2.6 && !(t < c.sprung)) { c.sprung = t + .55; const v = Math.abs(c.v.y) < 14 ? 9.5 : 11; c.push(V(0, v - Math.max(-6, c.v.y), 0)); c.events.push(['boing']); this.say('boing', c.p, .8); this.dent = { t, x: c.p.x, z: c.p.z }; }
    }
    this.crab.forEach((k, i) => { const q = this.crabAt(i, t); this.move(k.body, V(q.p.x, q.p.y + .2, q.p.z), null, dt); this.cars(c => { if (c.p.y < q.p.y + 3 && !(c.fruit > t - .7 && c.fruit <= t)) { const d = sub(q.p, c.p), f = dot(d, c.f), r = dot(d, c.r); if (Math.abs(f) < c.half + 1.6 && Math.abs(r) < 2.7) { c.fruit = t; k.hop = t; c.push(add(mul(c.f, -Math.min(6, Math.abs(c.speed) * .2) * Math.sign(c.speed || 1)), mul(c.r, -Math.sign(r || 1) * 2.6))); c.events.push(['hit', 7]); this.say('clack', q.p, .9); } } }); });
    if (this.w.cars.length) { const n = this.front(0, t).n; this.once('wave', n, () => this.say('wave', V(0, 1, -74), .8)); }
  }
  busy(p) { return this.crab.some(c => { const T = this.w.track; return Math.hypot(p.x - T.P[c.i].x, p.z - T.P[c.i].z) < 14; }) || Math.abs(p.x - this.M.bed.x) < 24 && Math.abs(p.z - this.M.bed.z) < 13; }
  hums(e) { return [['surf', V(clamp(e.x, -170, 170), 0, -86), .9, 1]]; }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, v = Math.max(9, c.speed);
    for (const p of this.post) { const d = ahead(T, c.s, p.s); if (d > -4 && d < 46) return { lat: p.l, r: p.r + 1.9 }; }
    for (let k = 0; k < this.crab.length; k++) { const C = this.crab[k], d = ahead(T, c.s, C.s); if (d < 0 || d > 34) continue; const q = this.crabAt(k, t + d / v); return { lat: q.l, r: 3.2 }; }
    if (c.p.z < -40 && c.p.x < 110 && c.p.x > this.M.run[0] && c.p.y < 6) { const i = T.idx(c.s + 10 + v * .5), P = T.P[i], z = Math.max(this.front(P.x, t + .5).z, this.front(P.x, t + 1.1).z), l = (z + 1.6 - P.z) * T.R[i].z, h = T.W[i] / 2 - 2.2; return { aim: clamp(Math.max(c.lat * .8, l), -h, h) }; }
    return null;
  }
}
KINDS.beach = Beach;
// ---- the cruise ship: she rolls, and whatever is not screwed down goes to the low side: cars, pucks, the piano, and the water out of the pool
class CruiseShip extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track, at = (x, y, z) => { const s = spot(T, [x, y, z]), i = T.idx(s); return { s, i }; };
    this.legs = [[-1, -.72], [1, -.72], [0, .8]].map(() => this.body(R.ColliderDesc.cylinder(4.5, 1.5), { g: UNSEEN })); this.top = this.body(R.ColliderDesc.cuboid(M.piano.w, 5, M.piano.d), { g: UNSEEN | 2 }); this.leg = [[-1, -.72], [1, -.72], [0, .8]].map(q => [q[0] * (M.piano.w - 2.4), q[1] * (M.piano.d - 2.4)]);
    this.pucks = M.pucks.map(p => ({ ...p, ...at(p.x, p.y, p.z), hop: -9, dir: 1, body: this.body(R.ColliderDesc.cylinder(.55, 2.1), { g: UNSEEN }) })); this.sp = at(M.piano.x, 0, M.piano.z + 2); this.w4 = [];
  }
  // how far she leans, -1 to 1: at 1 starboard (+z) is low
  lean(t) { return Math.sin(t * TAU / this.M.P) * (.86 + .14 * Math.sin(t * .23)); }
  slid(a, t, late = 0) { return -a * Math.cos((t - late) * TAU / this.M.P); }               // where something ends up that slides to and fro by a on either side
  slidv(a, t, late = 0) { return a * TAU / this.M.P * Math.sin((t - late) * TAU / this.M.P); }
  spill(t) { const q = this.lean(t - .7), n = this.M.pool.reach; return { out: n * ss(.25, .97, q), port: 26 * ss(.35, 1, -q), v: Math.cos((t - .7) * TAU / this.M.P) }; }      // how far the pool runs out over the deck
  puck(k, t) { const p = this.pucks[k]; return V(p.x, p.y + .62, p.z + this.slid(p.a, t, k * .12)); }
  pianoAt(t) { const p = this.M.piano; return V(p.x, 0, p.z + this.slid(p.a, t, .35)); }
  tick(dt, t) {
    const M = this.M, B = M.pool, P = this.pianoAt(t), pv = V(0, 0, this.slidv(M.piano.a, t, .35)), L = this.lean(t), S = this.spill(t); this.bt = t;
    this.legs.forEach((l, i) => { const p = V(P.x + this.leg[i][0], 4.7, P.z + this.leg[i][1]); this.move(l, p, null, dt); this.cars(o => { if (o.p.y < 6 && Math.abs(o.p.x - p.x) < 5 && Math.abs(o.p.z - p.z) < 5 && knock(o, V(p.x, o.p.y, p.z), pv, 1.6, dt, { max: 24, e: .6, up: .05 }) > 6) this.say('chord', p, .9); }); }); this.move(this.top, V(P.x, M.piano.h + 5, P.z), null, dt);
    this.pucks.forEach((k, i) => { const p = this.puck(i, t); this.move(k.body, p, null, dt); this.cars(c => { if (Math.abs(c.p.y - k.y) < 4 && !(c.fruit > t - .7 && c.fruit <= t)) { const d = sub(p, c.p), f = dot(d, c.f), r = dot(d, c.r); if (Math.abs(f) < c.half + 1.9 && Math.abs(r) < 2.9) { c.fruit = t; k.hop = t; k.dir = Math.sign(f || 1); c.push(add(mul(c.f, -Math.min(5, Math.abs(c.speed) * .16) * Math.sign(c.speed || 1)), mul(c.r, -Math.sign(r || 1) * 2.4))); c.events.push(['hit', 6]); this.say('puck', p, .9); } } }); });
    for (const c of this.w.cars) {
      if (!c.p) continue; const inx = c.p.x > B.x0 && c.p.x < B.x1, out = inx && c.p.y < 3 && (c.p.z > B.z1 && c.p.z < B.z1 + S.out || c.p.z < B.z0 && c.p.z > B.z0 - S.port), was = c.wade || 0; c.wade = out ? .35 : 0; if (c.remote || c.ride) continue;
      if (inx && c.p.z > B.z0 && c.p.z < B.z1 && c.p.y < -.9) { this.say('splash', c.p, 1); c.wantBack = 'fell'; c.belt = null; continue; }
      c.belt = !this.w.held && c.ground > 0 && this.w.track.St[c.idx] !== 'plastic' ? V(0, 0, 5.2 * L * ss(0, 2, t)) : null;   // not on the grid: tyres that hold a car still would swing it round
      if (out && c.ground > 0) { if (!was) { this.say('splash', c.p, .5); c.events.push(['wet']); } c.slick = Math.max(c.slick || 0, .10); c.slip = .45; c.push(V(0, 0, (c.p.z > B.z1 ? 1 : -1) * 7 * Math.max(0, S.v) * dt)); }
    }
    if (this.w.cars.length) this.once('tune', Math.floor(t * 6.2), () => { const n = Math.floor(t * 6.2), a = CALYPSO[n % CALYPSO.length], q = V(204, 14, 0); if (a) this.say('pan' + a, q, .6); if (n % 8 === 0 || n % 8 === 5) this.say('pan' + (55 + [5, 0, 2, 5][(n >> 4) % 4]), q, .45); });   // the band by the pool
    if (this.w.cars.length) { const n = Math.floor(t / M.P * 2 + .5); this.once('roll', n, () => { this.say('creak', V(60, 20, 0), .8); this.say('slosh', V((B.x0 + B.x1) / 2, 0, n % 2 ? B.z1 : B.z0), .9); this.say('slide', P, .7); }); }
  }
  busy(p) { const M = this.M; return p.y < 6 && Math.abs(p.x - M.piano.x) < M.piano.w + 6 && Math.abs(p.z - M.piano.z) < M.piano.d + M.piano.a + 4 || p.y > 60 && M.pucks.some(k => Math.abs(p.x - k.x) < 7 && Math.abs(p.z - k.z) < 14); }
  hums(e) { return [['surf', V(clamp(e.x, -190, 200), -60, e.z > 0 ? 95 : -95), .6, .8]]; }
  mind(c, b) {
    const T = this.w.track, t = this.bt || 0, v = Math.max(9, c.speed);
    { const d = ahead(T, c.s, this.sp.s); if (d > -24 && d < 50) { const x = Math.max(0, d) / v, P = this.pianoAt(t + x); let best = null, bs = 1e9; for (let l = -5.6; l <= 5.6; l += .8) { let near = 9; this.leg.forEach(q => { const p = V(P.x + q[0], 0, P.z + q[1]), s = T.idx(this.sp.s + dot(sub(p, T.P[this.sp.i]), T.T[this.sp.i])), i = s; near = Math.min(near, Math.abs(dot(sub(p, T.P[i]), T.R[i]) - l)); }); const e = Math.max(0, 5 - near) * 3 + Math.abs(l - c.lat) * .5; if (e < bs) { bs = e; best = l; } } return { aim: best }; } }
    for (let k = 0; k < this.pucks.length; k++) { const q = this.pucks[k], d = ahead(T, c.s, q.s); if (d < 0 || d > 24) continue; return { lat: dot(sub(this.puck(k, t + d / v), T.P[q.i]), T.R[q.i]), r: 3.4 }; }
    return null;
  }
}
KINDS.cruiseship = CruiseShip;
