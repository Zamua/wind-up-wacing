// The moving parts of the rooms outside the house. Everything follows the race clock and nothing else, so every player sees the same ball in the same place; only the pins and what a hit does to a car is worked out where that car is driven.
import { V, add, sub, mul, dot, len, norm, cross, clamp, sat, lerp, basis } from './math.js';
const mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); }, ONLY = (4 << 16) | 1;   // ONLY: touches loose things, cars are dealt with below
export const hash = (a, b = 0) => { let h = Math.imul(a | 0, 374761393) ^ Math.imul((b | 0) + 1013, 668265263); h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
// something heavy against a car: how deep, and off it goes. p, v: its middle and its speed, r: how big. Returns how hard it was
export function knock(c, p, v, r, dt, o = {}) {
  const d = sub(p, c.p), q = add(add(add(c.p, c.f, clamp(dot(d, c.f), -c.half, c.half)), c.u, clamp(dot(d, c.u), -.5, .7)), c.r, clamp(dot(d, c.r), -.95, .95)), e = sub(q, p), l = len(e); if (l >= r) return 0; let n = V(e.x, 0, e.z); n = len(n) > .05 ? norm(n) : norm(V(v.x, 0, v.z)); const cl = dot(sub(v, c.v), n), m = c.m;
  c.body.applyImpulse(mul(n, (r - l) * 60 * m * dt), true); if (cl <= 1) return 0; const k = Math.min(o.max || 58, cl * (o.e || 1.2) + 2); c.body.applyImpulse(add(mul(n, k * m), V(0, 1, 0), Math.min(9, cl * (o.up ?? .17)) * m), true); if (cl > 7) c.body.applyTorqueImpulse(add(mul(c.u, Math.sign(dot(cross(n, c.f), c.u) || 1) * Math.min(3.4, cl * .07) * m), c.f, Math.sign(dot(n, c.r) || 1) * Math.min(1.2, cl * .02) * m), true);
  if (cl > 5) { c.hurt = Math.max(c.hurt || 0, 1.3); c.drift = 0; c.wind = c.level = 0; c.events.push(['hit', cl]); } return cl;
}
export class Machine {
  constructor(w, M) { this.w = w; this.M = M; this.R = w.R; this.snd = []; this.kin = []; }
  body(d, o = {}) { const { R } = this, b = this.w.w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(0, -80 - this.kin.length * 20, 0)); this.w.w.createCollider(d.setFriction(o.f ?? .3).setRestitution(o.r ?? .3).setCollisionGroups(o.g ?? ONLY), b); const k = { b, on: false, p: V(0, -80, 0), q: { x: 0, y: 0, z: 0, w: 1 }, v: V() }; this.kin.push(k); return k; }
  // to a place, or away. The first step after a while away is a jump, not a very fast ride
  move(k, p, q, dt) { if (!p) { if (k.on !== false) { k.on = false; k.p = V(0, -80, 0); k.b.setTranslation(k.p, true); k.v = V(); } return; } k.v = k.on ? mul(sub(p, k.p), 1 / dt) : V(); if (k.on && len(k.v) < 200) { k.b.setNextKinematicTranslation(p); if (q) k.b.setNextKinematicRotation(q); } else { k.v = V(); k.b.setTranslation(p, true); if (q) k.b.setRotation(q, true); } k.on = true; k.p = p; if (q) k.q = q; }
  cars(f) { for (const c of this.w.cars) if (!c.remote && c.p && !(c.ride && c.ride.by !== this)) f(c); }
  say(...e) { if (this.snd.length < 24) this.snd.push(e); }
  once(k, n, f) { const q = this.on_ || (this.on_ = {}); if (q[k] === n) return; const first = q[k] === undefined; q[k] = n; if (!first) f(); }
}
// ---- the bowling alley. Lanes run along +x; M: y of each lane, x0 the foul line, x1 where the lane ends, w its width, low the floor of the pit
const RB = 3.5, G_ = 26, HI = 33;
class Bowling extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track; this.balls = M.z.map(() => this.body(R.ColliderDesc.ball(RB), { f: .4 })); this.tun = this.body(R.ColliderDesc.ball(RB)); this.bars = M.z.map(() => this.body(R.ColliderDesc.cuboid(.7, 1.9, M.w / 2 - .8))); this.table = M.z.map(() => HI); this.pins = M.z.map((z, k) => w.props.filter(o => o.k === 'pin' && Math.abs(o.home.p.z - z) < M.w / 2)); this.st = M.z.map(() => -1); this.lit = M.z.map(() => -1); this.tl = -1;
    this.P = [14, 10.6, 10.6, 11.8]; this.O = [3.1, 0, 5.2, 7.4]; this.PT = 19; this.OT = 6; this.x9 = M.x1 + 21.4; this.sk = M.z.map(z => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - M.cross, T.P[i].z - z) + Math.abs(T.P[i].y) * 3; if (d < bd) { bd = d; b = i; } } return bd < 6 ? T.S[b] : null; });
  }
  cyc(k, t) { const a = t + this.O[k], P = this.P[k], n = Math.floor(a / P); return [a - n * P, n]; }
  // the ball of lane k at t: it waits at the top of its ramp, runs down the lane, through the pins, and drops into the pit
  ball(k, t) {
    const M = this.M, [c, n] = this.cyc(k, t), v = 62 + 9 * hash(n, k), z0 = M.ramp[k], aim = M.z[k] + (k === 3 ? [-7, 0, 7] : k ? [-5, 0, 5] : [-8, 0, 8])[Math.floor(hash(n, k + 7) * 3)], xs = M.x0 - 17, xf = M.x0 - 2, hop = 9, a = v * v / (2 * (xf - xs)), tr = v / a; let x, y = RB, z = z0, dn = 0; const u = c - 1;
    if (c > 9.3) return { p: V(xs, RB + hop - 7.5 * (1 - ss(9.3, 10.0, c)), z0), x: xs, v, n, c, wait: 1 }; if (u < 0) return { p: V(xs + Math.sin(c * 60) * .05 * c, RB + hop, z0), x: xs, v, n, c, wait: 1 };
    if (u < tr) { x = xs + a * u * u / 2; y = RB + hop * Math.max(0, 1 - (x - xs) / (xf - xs - 1.2)); } else { x = xf + v * (u - tr); z = lerp(z0, aim, sat((x - xf) / (162 - xf))); const te = u - tr - (M.x1 - xf) / v; if (te > 0) { const h = Math.max(0, te); y = Math.max(M.low + RB, RB - G_ * h * h / 2); x = Math.min(x, this.x9 - RB); if (k === 0) { const g = ss(1.1, 2.0, te); z = lerp(z, M.hatch[2], g); x = lerp(x, M.hatch[0], g); y -= ss(1.9, 2.35, te) * 9; if (te > 2.4) return null; } else if (te > 1.0) return null; } }
    return { p: V(x, y, z), x, v, n, c, tr };
  }
  bar(k, t) { const [c] = this.cyc(k, t), M = this.M, dn = ss(5.75, 6.35, c) - ss(7.5, 8.1, c), go = ss(6.4, 7.45, c) - ss(8.2, 9.2, c); return { x: lerp(M.x1 - 38, M.x1 + 17, go), up: (1 - dn) * 30, dn }; }
  set(k, t) { const [c] = this.cyc(k, t); return c < 7.7 ? HI : c < 8.8 ? HI * (1 - ss(7.75, 8.8, c)) : HI * ss(8.95, 9.9, c); }   // how high the pin table hangs
  // the ball that comes home through the tunnel, now and then
  home_(t) { const M = this.M, a = t + this.OT, n = Math.floor(a / this.PT), c = a - n * this.PT, x0 = M.x1 + 7, x9 = M.lift, v = 54, z = (hash(n, 31) < .5 ? -1 : 1) * 3.0, lo = M.low + RB; if (c < 1) return { p: null, c, n }; const f = c - 1, tf = Math.sqrt(2 * 30 / G_); if (f < tf) return { p: V(x0, lo + 30 - G_ * f * f / 2, z), c, n, z, fall: 1 }; const g = f - tf, bo = Math.abs(Math.sin(g * 7)) * Math.exp(-g * 4) * 2.2, x = x0 - v * Math.max(0, g - .15) * ss(0, .8, g); if (x > x9) return { p: V(x, lo + bo, z), c, n, z, v }; const T9 = .15 + (x0 - x9) / v, up = ss(0, .9, g - T9); return up < 1 ? { p: V(x9, lo + 14 * up, z * (1 - ss(0, .3, g - T9))), c, n, z } : { p: null, c, n }; }
  spin(p, r = RB) { const a = -p.x / r / 2; return { x: 0, y: 0, z: Math.sin(a), w: Math.cos(a) }; }
  tick(dt, t) {
    const M = this.M, w = this.w; M.z.forEach((z, k) => {
      const b = this.ball(k, t), K = this.balls[k], [c, n] = this.cyc(k, t); this.move(K, b && b.p, b && this.spin(b.p), dt); K.n = n; this.lit[k] = c < 5.2 ? c : -1;
      if (b && !b.wait) { if (K.v.x > 20) this.cars(o => { if (Math.abs(o.p.x - b.p.x) < 8 && Math.abs(o.p.z - b.p.z) < 6 && knock(o, b.p, K.v, RB, dt) > 5) this.say('thud', b.p, 1); }); const ti = 1 + b.tr + (M.x1 - 36 - M.x0) / b.v; if (c > ti) this.once('p' + k, n, () => this.say('strike', V(M.x1 - 30, 5, z), k ? .5 : 1)); if (c > 1) this.once('r' + k, n, () => this.say('drop', b.p, 1)); }
      const B = this.bar(k, t); this.move(this.bars[k], V(B.x, 2.1 + B.up, z), null, dt); if (B.dn > .1) this.once('s' + k, n, () => this.say('motor', V(B.x, 8, z), k ? .4 : .8));
      if (k === 0 && B.up < 4) this.cars(o => { if (Math.abs(o.p.z - z) > M.w / 2 || o.p.y > 6 || o.p.y < -3 || Math.abs(o.p.x - B.x) > o.half + .9) return; const vx = this.bars[k].v.x, f = o.p.x > B.x - .5, dv = f ? Math.max(0, vx + 5 - o.v.x) : Math.min(0, vx - 3 - o.v.x); if (Math.abs(dv) > .5) { o.body.applyImpulse(V(dv * o.m, f ? 1.2 * o.m : 0, 0), true); o.hurt = Math.max(o.hurt || 0, .7); if (Math.abs(dv) > 8) o.events.push(['hit', Math.abs(dv) * .7]); } });
      // the pins: swept away, then set down again. While the table carries them they do not fall
      const h = this.table[k] = this.set(k, t), carry = c > 7.7 && c < 8.84, ph = carry ? 1 : 0; if (carry) for (const o of this.pins[k]) { if (this.st[k] !== 1) { o.gone = false; o.b.setLinvel(V(), false); o.b.setAngvel(V(), false); } if (h < 9 && !o.gone && w.cars.some(q => q.p && Math.abs(q.p.x - o.home.p.x) < 3.4 && Math.abs(q.p.z - o.home.p.z) < 3 && q.p.y > -2)) o.gone = true; o.b.setTranslation(o.gone ? V(o.home.p.x, M.low - 12, o.home.p.z) : V(o.home.p.x, o.home.p.y + h, o.home.p.z), true); o.b.setRotation(o.home.q, true); o.b.setLinvel(V(), true); o.b.setAngvel(V(), true); } else if (this.st[k] === 1) { for (const o of this.pins[k]) { o.b.setTranslation(o.gone ? V(o.home.p.x, M.low - 12, o.home.p.z) : o.home.p, true); o.b.setLinvel(V(), true); o.b.sleep(); o.moved = true; } this.say('set', V(M.x1 - 20, 4, z), k ? .4 : .8); } this.st[k] = ph;
    });
    const H = this.home_(t), K = this.tun; this.move(K, H.p, H.p && this.spin(H.p), dt); this.tl = H.c < 2.6 ? H.c : -1; if (H.p) { this.cars(o => { if (Math.abs(o.p.x - H.p.x) < 9 && Math.abs(o.p.z - H.p.z) < 6 && o.p.y < -6 && knock(o, H.p, K.v, RB, dt, { max: 40, up: .1 }) > 5) this.say('thud', H.p, 1); }); if (!H.fall) this.once('t', H.n, () => this.say('thud', H.p, 1.4)); }
    this.cars(o => this.gutter(o, dt)); this.bt = t;
  }
  // no driving back up out of a gutter: it carries you along. Beside lane 1 it ends in the pit, on the way; from the others you are fetched back
  gutter(o, dt) {
    const M = this.M, p = o.p; let g = null; if (p.x > M.x0 - 1 && p.x < M.x1 + 6 && p.y < (o.gut ? 1.2 : -.9) && p.y > -7) for (let k = 0; k < 4; k++) for (const s of [1, -1]) { const z = M.z[k] + s * (M.w / 2 + 4); if (Math.abs(p.z - z) < (o.gut ? 5.6 : 4.4)) g = [k, z]; }
    if (!g) { if (o.gut) { o.gut -= dt; if (o.gut < 0) o.gut = 0; }
      // the lip: a car that only drifts towards the edge is held back a little. One that was hit is not
      else if (!(o.hurt > 0) && p.y > -.5 && p.y < 1.3 && p.x > M.x0 && p.x < M.x1) for (let k = 0; k < 4; k++) { const d = p.z - M.z[k], sg = Math.sign(d), over = Math.abs(d) - (M.w / 2 - 3); if (over > 0 && over < 3.2) o.body.applyImpulse(V(0, 0, -sg * (over * 15 + Math.max(0, o.v.z * sg) * 5.5) * o.m * dt), true); }
      return; } if (!o.gut) { o.gutT = 0; o.events.push(['gutter']); } o.gut = .5; o.gutT += dt; o.lost = o.stuck = 0; o.hurt = Math.max(o.hurt || 0, .3); const m = o.m, v = o.v; o.limp = Math.max(o.limp, 0); o.body.applyImpulse(V((30 - v.x) * 3.2 * m * dt, p.y > -2.4 ? -46 * m * dt : 0, ((g[1] - p.z) * 26 - v.z * 8) * m * dt), true); const y = cross(o.f, V(1, 0, 0)).y; o.body.applyTorqueImpulse(V(0, (y * 9 - o.w.y * 2.4) * m * dt, 0), true);
    if (g[0] && o.gutT > 1.5) { o.gut = 0; o.hurt = 0; o.wantBack = 'gutter'; }
  }
  busy(p) { const M = this.M; return p.y > -3 && p.y < 5 && p.x > M.x0 - 24 && p.x < M.x1 + 6 && M.z.some(z => Math.abs(p.z - z) < M.w / 2 + 2); }   // nothing of the players' toys may stand here
  hums(e) { let b = null, bd = 1e9, g = 0; for (const K of [...this.balls, this.tun]) { if (!K.on) continue; const v = Math.abs(K.v.x); if (v < 8) continue; const d = Math.hypot(K.p.x - e.x, K.p.y - e.y, K.p.z - e.z); if (d < bd) { bd = d; b = K; g = Math.min(1, v / 50); } } return [['roll', b && b.p, g, .7 + g * .6]]; }
  // for the other drivers: { lat, r } something to stay clear of, or { slow } wait for it
  mind(c, b) {
    const M = this.M, T = this.w.track, t = this.bt || 0, p = c.p, v = Math.max(8, c.speed); if (p.y < -6 && p.x < M.x1 + 4 && p.x > M.lift - 4) { const H = this.home_(t); if (H.p && !H.fall && H.p.x > p.x - 4 && H.p.x - p.x < 60) return { lat: dot(sub(V(p.x, p.y, H.z), T.P[c.idx]), T.R[c.idx]), r: RB + 1.6 }; return null; }
    if (p.y < -3 || p.y > 6) return null; for (const k of [0, 3]) if (Math.abs(p.z - M.z[k]) < M.w / 2 && p.x > M.x0 && p.x < M.x1) { const B = this.ball(k, t); if (!B || B.x > p.x + 6 || hash(B.n, b.ph * 9 | 0) > .82) return null; const tau = B.wait ? 9 : (p.x - B.x) / Math.max(6, B.v - c.v.x); if (tau > 1.7 || B.wait) return null; const q = this.ball(k, t + Math.max(0, tau)); return q ? { lat: dot(sub(q.p, T.at(c.s + v * .3).p), T.at(c.s + v * .3).r), r: RB + 1.7 } : null; }
    for (const k of [1, 2]) { const s = this.sk[k]; if (s === null) continue; const d = s - c.s; if (d < 7 || d > 62) continue; const [cc, n] = this.cyc(k, t); if (hash(n, (b.ph * 9 | 0) + 5) > .84) return null; const B = this.ball(k, t); if (!B) continue; const xf = M.x0 - 2, te = 1 + 2 * 15 / B.v + (M.cross - xf) / B.v - cc, eta = d / v; if (te > -.25 && Math.abs(eta - te) < .75 && eta < 2.2) return { slow: d > 9 && eta < te + .2 ? 1 : 0 }; } return null;
  }
}
// ---- the arcade: a puck that is hit from end to end of the air hockey table, and a claw that is after whoever drives through its machine
const PR = 3.0;
class Arcade extends Machine {
  constructor(w, M) {
    super(w, M); const { R } = this, T = w.track; this.puck = this.body(R.ColliderDesc.cylinder(.55, PR), { r: .8 }); this.mal = [0, 1].map(() => this.body(R.ColliderDesc.cylinder(1.5, 3.6), { g: (4 << 16) | 3, r: .6 })); this.P = 2.05;
    const K = M.claw; let a = null; for (let i = 0; i < T.n; i++) if (Math.hypot(T.P[i].x - K.mid[0], T.P[i].z - K.mid[1]) < 1.6 && Math.abs(T.P[i].y - K.y) < 2) { a = T.S[i]; break; } this.sm = a; this.out = T.at(a + K.out).p; this.cl = { p: V(K.home[0], K.hang, K.home[1]), v: V(), h: 0, g: 0, ph: 'idle', t: 0, c: null, lamp: 0 }; this.seen = new Map(); this.cool = 2;
  }
  // the ends of the shots: the near mallet stays clear of where the cars come in, the far one of where they go out
  end(n) { const M = this.M, L = M.ends[((n % 2) + 2) % 2]; return V(L[0], M.hz + .55, lerp(L[1], L[2], hash(n, 3))); }
  shot(t) { const P = this.P, n = Math.floor(t / P), u = t / P - n; return [n, u]; }
  puckAt(t) {
    const M = this.M, [n, u] = this.shot(t), a = this.end(n), b = this.end(n + 1), sg = n % 2 ? -1 : 1, x0 = a.x + sg * (3.6 + PR), x1 = b.x - sg * (3.6 + PR), k = Math.floor(hash(n, 9) * 3), W = k === 1 ? M.rail[0] + PR : k === 2 ? M.rail[1] - PR : null; let z;
    if (W === null) z = lerp(a.z, b.z, u); else { z = lerp(a.z, 2 * W - b.z, u); if (k === 1 ? z < W : z > W) z = 2 * W - z; } return { p: V(lerp(x0, x1, u), M.hz + .55, z), n, u, bank: W === null ? null : (W - a.z) / (2 * W - b.z - a.z) };
  }
  // a mallet waits where the puck will come, draws back and strikes
  mallet(e, t) { const [n, u] = this.shot(t), k = ((n % 2) + 2) % 2, last = k === e ? n : n - 1, f = (k === e ? u : 1 + u) / 2, a = this.end(last), b = this.end(last + 2), sg = e ? -1 : 1, back = f < .08 ? 0 : 4.5 * ss(.08, .5, f) * (1 - ss(.93, 1, f)); return V(a.x - sg * back * .9 + (f < .14 ? sg * 1.6 * Math.sin(f / .14 * Math.PI) : 0), this.M.hz + 1.5, lerp(a.z, b.z, ss(.18, .82, f))); }
  busy(p) { const M = this.M; return Math.abs(p.y - M.hz) < 2.5 && p.x > M.ends[0][0] - 6 && p.x < M.ends[1][0] + 6 && p.z > M.rail[0] - 3 && p.z < M.rail[1] + 3 || p.x > M.claw.x[0] && p.x < M.claw.x[1] && p.z > M.claw.z[0] && p.z < M.claw.z[1] + 8 && p.y > M.claw.y - 3 && p.y < M.claw.y + 6; }
  tick(dt, t) {
    const M = this.M, Q = this.puckAt(t); this.move(this.puck, Q.p, null, dt); this.mal.forEach((m, e) => this.move(m, this.mallet(e, t), null, dt)); this.once('s', Q.n, () => this.say('puck', Q.p, 1)); if (Q.bank !== null) this.once('b', Q.n + (Q.u > Q.bank ? .5 : 0), () => Q.u > Q.bank && this.say('puck', Q.p, .6));
    this.cars(o => { if (Math.abs(o.p.y - M.hz) < 2.4 && Math.abs(o.p.x - Q.p.x) < 7 && Math.abs(o.p.z - Q.p.z) < 7) { const k = knock(o, V(Q.p.x, o.p.y, Q.p.z), this.puck.v, PR, dt, { max: 30, e: .85, up: .1 }); if (k > 5) this.say('puck', Q.p, 1); } });
    { const T = this.w.track; this.cars(o => { if (o.idx >= 0 && T.St[o.idx] === 'skee' && T.P[o.idx].y > 7.6 && o.input.gas > .3 && o.speed > -4 && o.speed < 32 && o.ground >= 2 && dot(o.f, T.T[o.idx]) > .7) o.push(mul(T.T[o.idx], 30 * dt)); }); }   // whoever stopped halfway up still gets through the ring
    this.claw(dt, t); this.bt = t;
  }
  // The claw follows the cars and not the clock: it wants the next one that comes through the ring. Each player's own machine decides whether his own car was caught; when somebody else's car goes up, the claw is wherever that car is
  aim(c, eta) { const T = this.w.track, K = this.M.claw, s = c.prog + Math.max(12, c.speed) * eta, a = T.at(s), p = add(a.p, a.r, clamp(c.lat, -a.w / 2, a.w / 2)); return V(clamp(p.x, K.x[0] + 5, K.x[1] - 4), 0, clamp(p.z, K.z[0] + 5, K.z[1] - 5)); }
  claw(dt, t) {
    const K = this.M.claw, C = this.cl, L = this.w.track.len, w = this.w; C.t += dt; this.cool -= dt; let to = null, sp = 40; const go = ph => { C.ph = ph; C.t = 0; }, rel = c => { let d = (c.prog - this.sm) % L; if (d > L / 2) d -= L; if (d < -L / 2) d += L; return d; };
    const up = w.cars.find(c => c.remote && c.p && c.p.x > K.x[0] && c.p.x < K.x[1] && c.p.z > K.z[0] && c.p.z < K.z[1] && c.p.y > K.y + 7 && c.p.y < K.hang + 2); if (up && C.c !== up && !(C.c && !C.c.remote)) { C.c = up; go('far'); }
    if (C.ph === 'idle') {
      to = V(lerp(K.x[0] + 12, K.x[1] - 8, .5 + .5 * Math.sin(t * .7)), 0, lerp(K.z[0] + 8, K.z[1] - 14, .5 + .5 * Math.sin(t * .53 + 1))); sp = 14;
      if (this.cool <= 0) for (const c of w.cars) { if (!c.p || c.ride || c.ghost > 0 || c.done) continue; const d = rel(c), lap = Math.floor(c.prog / L); if (d < -66 || d > -34 || this.seen.get(c) === lap) continue; this.seen.set(c, lap); if (hash(lap * 8 + (c.id | 0), 21) < .55) { C.c = c; go('hunt'); this.say('claw', C.p, 1); break; } }
    } else if (C.ph === 'hunt') {
      const c = C.c, d = rel(c), v = Math.max(9, c.speed), eta = -d / v; to = this.aim(c, Math.max(.05, eta)); sp = 62; if (c.ride || c.ghost > 0 || d > 14 || d < -90 || C.t > 5) { C.c = null; go('back'); } else if (eta < .46) { C.to = this.aim(c, .34); go('drop'); this.say('winch', C.p, 1); }
    } else if (C.ph === 'drop') { to = C.to; sp = 30; C.h = ss(0, .32, C.t); if (C.t > .22 && C.t < .5) this.grab(); if (C.t > .5) go(C.c && C.c.ride && C.c.ride.by === this ? 'lift' : 'miss'); } else if (C.ph === 'miss') { C.c = null; C.h = 1 - ss(.15, .9, C.t); if (C.t > .9) go('back'); }
    else if (C.ph === 'lift') { C.h = 1 - ss(.1, .85, C.t); if (C.t > .85) go('carry'); } else if (C.ph === 'carry') { to = V(this.out.x, 0, this.out.z); sp = 26; C.h = .66 * ss(.25, .8, C.t); if (C.t > .8 && Math.hypot(C.p.x - to.x, C.p.z - to.z) < .7 || C.t > 2) go('open'); } else if (C.ph === 'open') { const c = C.c; if (C.t > .12 && c) { if (c.ride && c.ride.by === this) this.let(c); C.c = null; } if (C.t > .5) go('back'); }
    else if (C.ph === 'far') { const c = C.c; if (!up) { C.c = null; go('back'); } else { C.p = V(c.p.x, 0, c.p.z); C.h = clamp((K.hang - 4.4 - c.p.y) / (K.hang - K.y - 4.4), 0, 1); } } else if (C.ph === 'back') { C.h = Math.max(0, C.h - dt * 2); if (C.t > .6) { this.cool = 1.2; go('idle'); } }
    if (C.c && C.c.ride && C.c.ride.by === this && !w.cars.includes(C.c)) C.c = null;
    if (to) { const d = V(to.x - C.p.x, 0, to.z - C.p.z), l = len(d), v = Math.min(sp, l * 9); C.v = add(C.v, sub(mul(d, l > .001 ? v / l : 0), C.v), Math.min(1, dt * 12)); } else C.v = mul(C.v, Math.max(0, 1 - dt * 10)); C.p = add(C.p, C.v, dt);
    const shut = ['lift', 'carry', 'far'].includes(C.ph) || C.ph === 'drop' && C.t > .34 || C.ph === 'miss' && C.t < .7; C.g += ((shut ? 1 : 0) - C.g) * Math.min(1, dt * 16); C.lamp = ['hunt', 'drop'].includes(C.ph) ? 1 : 0; C.y = lerp(K.hang, K.y + 4.6, C.h); C.sw = (C.sw || 0) + (C.v.x * .012 - (C.sw || 0)) * dt * 4;
  }
  grab() { const C = this.cl, K = this.M.claw; if (C.c && C.c.ride && C.c.ride.by === this) return; let b = null, bd = 3.5; this.cars(c => { if (c.ride || c.ghost > 0 || c.done || c.p.y > K.y + 3.4 || c.p.y < K.y - 1) return; const d = Math.hypot(c.p.x - C.p.x, c.p.z - C.p.z); if (d < bd) { bd = d; b = c; } }); if (!b) return; C.c = b; b.drift = 0; b.wind = b.level = 0; b.ride = { k: 'claw', t: 0, prog: b.prog, v: 0, lat: b.lat, by: this, y: b.p.y, q: b.q }; b.events.push(['grab']); this.say('clunk', C.p, 1); }
  // while it hangs there the car has no say
  drive(c, dt) { const C = this.cl, r = c.ride, K = this.M.claw; r.t += dt; const a = Math.min(1, r.t * 6), y = Math.max(K.y + .9, C.y - 4.0); c.body.setTranslation(V(lerp(c.p.x, C.p.x, a), lerp(c.p.y, y, a), lerp(c.p.z, C.p.z, a)), true); const sw = Math.sin(r.t * 7) * .10 * Math.exp(-r.t * .5), h = Math.atan2(-c.f.z, c.f.x), T = this.w.track, o = T.at(this.sm + K.out), want = Math.atan2(-o.t.z, o.t.x), dh = Math.atan2(Math.sin(want - h), Math.cos(want - h)), H = (h + (C.ph === 'carry' ? dh * Math.min(1, dt * 5) : 0)) / 2, q1 = { x: 0, y: Math.sin(H), z: 0, w: Math.cos(H) }, s = Math.sin(sw / 2), k = Math.cos(sw / 2); c.body.setRotation({ x: q1.w * s, y: q1.y * k, z: -q1.y * s, w: q1.w * k }, true); c.body.setLinvel(V(C.v.x, 0, C.v.z), true); c.body.setAngvel(V(), true); c.read(); c.speed = 0; c.lost = c.stuck = 0; if (r.t > 5) this.let(c); }
  let(c) { const T = this.w.track, K = this.M.claw, s = this.sm + K.out + Math.round((c.prog - this.sm) / T.len) * T.len, a = T.at(s); c.ride = null; c.prog = s; c.safe = s; c.s = ((s % T.len) + T.len) % T.len; c.idx = a.i; c.lost = c.stuck = c.out = c.offK = 0; c.cut = null; c.body.setLinvel(add(mul(a.t, 11), V(0, -5, 0)), true); c.hurt = Math.max(c.hurt || 0, .8); this.say('clunk', this.cl.p, .7); }
  hums(e) { const M = this.M, d = V((M.ends[0][0] + M.ends[1][0]) / 2, M.hz, (M.rail[0] + M.rail[1]) / 2); return [['air', d, .8, 1]]; }
  mind(c, b) { const M = this.M; if (Math.abs(c.p.y - M.hz) > 2 || c.p.x < M.ends[0][0] - 8) return null; const T = this.w.track, Q = this.puckAt((this.bt || 0) + .35), q = add(c.p, c.v, .35); if (Math.hypot(Q.p.x - q.x, Q.p.z - q.z) > 13) return null; const a = T.at(c.s + Math.max(8, c.speed) * .35); return { lat: dot(sub(Q.p, a.p), a.r), r: PR + 1.4 }; }
}
// ---- the backyard: a sprinkler that keeps swinging over the same bit of road, and a tyre on a rope that swings across it
export const SWEEP = t => .62 * Math.sin(t * .55), SWING = t => .165 * Math.sin(t * 1.15);
class Yard extends Machine {
  constructor(w, M) { super(w, M); const S = M.swing, L = S[1] - S[3] - 1; this.L = L; this.tyre = this.body(this.R.ColliderDesc.cylinder(2.7, S[3]), { g: ONLY }); this.q = basis(V(1, 0, 0), V(0, 0, 1)); this.side = 0; this.lead = Math.asin(1); }
  // where the water that left at t comes down, seen from the sprinkler, and how long it was in the air
  land(t) { const a = SWEEP(t), k = 31 * Math.cos(a) / 13; return { z: 31 * Math.sin(a) * k, k }; }
  // seconds since water last fell this far from the sprinkler; 9 when it is dry. Wet grass stays slippery for a while
  wet(t, d) { let was = null; for (let q = 0; q <= 2.6; q += .13) { const l = this.land(t - q - 2.1), z = l.z; if (was !== null && (z - d) * (was - d) <= 0 || Math.abs(z - d) < 1.2) return q; was = z; } return 9; }
  at(t) { const S = this.M.swing, a = SWING(t); return V(S[0], S[1] - this.L * Math.cos(a), S[2] + this.L * Math.sin(a) * -1); }
  tick(dt, t) {
    const M = this.M, S = M.swing, P = M.spr, p = this.at(t), v = mul(sub(p, this.at(t - .02)), 50); this.move(this.tyre, V(p.x, p.y, p.z), { x: 0, y: 0, z: Math.SQRT1_2, w: Math.SQRT1_2 }, dt); if (Math.abs(v.z) < 1) this.once('w', Math.round(t * 1.15 / Math.PI), () => this.say('creak', p, .6));
    this.cars(o => {
      const c = o.p; if (Math.abs(c.x - p.x) < 9 && c.y < 6 && Math.abs(c.z - p.z) < 9) { const k = knock(o, V(p.x + clamp(c.x - p.x, -1.2, 1.2), c.y, p.z), v, 3.1, dt, { max: 40, e: 1.0, up: .13 }); if (k > 4 && !(o.tyreAt > t - .8 && o.tyreAt <= t)) { o.tyreAt = t; const s = Math.sign(c.z - p.z) || 1; o.body.applyImpulse(V(0, 0, s * 13 * o.m), true); this.say('thud', p, 1); } }
      const H = M.hose; if (H && c.x > H[0] && c.x < H[1] && c.z > H[2] && c.z < H[3] && c.y < 1.5 && o.ground >= 2) { o.hose = (o.hose || 0) + dt; if (o.hose > .9) { o.hose = 0; o.wantBack = 'hose'; } } else o.hose = 0;   // too slow for the jump: no way over the hose
      const dx = c.x - P[0], dz = c.z - P[2]; if (c.y < 4 && Math.abs(dz) > 16 && Math.abs(dz) < 38 && Math.abs(dx) < 4.5 + Math.abs(dz) * .24) { const q = this.wet(t, dz); if (q < 2.4) { o.slick = Math.max(o.slick || 0, .22); o.slip = .34; if (q < .28) { o.body.applyImpulse(V(0, 0, Math.sign(dz) * 26 * o.m * dt), true); if (!(o.splash > t - 1 && o.splash <= t)) { o.splash = t; o.events.push(['splash']); this.say('splash', c, .8); } } } }
    }); this.bt = t;
  }
  hums(e) { const P = this.M.spr, l = this.land((this.bt || 0) - 2.1); return [['water', V(P[0], 3, P[2] + l.z * .7), .9, 1]]; }
  busy(p) { const P = this.M.spr, S = this.M.swing; return Math.abs(p.x - S[0]) < 9 && Math.abs(p.z - S[2]) < 14; }
  // pass behind the tyre, not in front of it
  mind(c, b) { const S = this.M.swing, T = this.w.track, d = Math.hypot(c.p.x - S[0], c.p.z - S[2]); if (d > 50 || c.p.y > 5) return null; const f = dot(sub(V(S[0], c.p.y, S[2]), c.p), c.f); if (f < 0) return null; if (hash(b.ph * 9 | 0, Math.floor(c.prog / T.len) + 3) > .8) return null; const q = this.at((this.bt || 0) + f / Math.max(9, c.speed)), i = T.find(V(S[0], 0, S[2]), c.idx).i; return { lat: dot(sub(V(q.x, 0, q.z), T.P[i]), T.R[i]), r: 5.2 }; }
}
export const KINDS = { bowling: Bowling, arcade: Arcade, yard: Yard };
export function machines(w) { const M = w.J.meta.mach, K = M && KINDS[M.k]; return K ? new K(w, M) : null; }
