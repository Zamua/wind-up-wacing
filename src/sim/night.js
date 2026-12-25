// The moving parts of the laundromat and the movie theater. Like those in machines.js they follow the race clock, so that every player sees the same drum at the same angle.
import { V, add, sub, mul, dot, len, norm, clamp, sat, lerp } from './math.js'; import { Machine, KINDS, hash, knock } from './machines.js';
const mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); };
// a dryer turns one way for a while, slows down and turns the other way. Its angle and its speed at t
export const TURN = { T: 8, r: 1.0, w: 1.15, back: .72, throw: 56, low: 14 };   // it turns fast one way, which carries a car along, and slowly back
export function turn(t, o = 0, w1 = TURN.w, w2 = TURN.back) { const { T, r } = TURN, n = Math.floor((t + o) / 2 / T), u = mod(t + o, 2 * T), a = u < T, q = a ? u : u - T, A = q < r ? q * q / 2 / r : q < T - r ? q - r / 2 : T - r - (T - q) ** 2 / 2 / r, F = T - r; return [n * F * (w1 - w2) + (a ? w1 * A : w1 * F - w2 * A), (a ? w1 : -w2) * clamp(Math.min(q, T - q) / r, 0, 1)]; }
// ---- foam that a car ploughs through: a field of heights. Whoever comes first makes the way, those behind drive in it, and it slowly closes again
export class Foam {
  constructor(o) {
    this.o = o; const c = this.c = 1.25, nx = this.nx = Math.ceil((o.x[1] - o.x[0]) / c) + 1, nz = this.nz = Math.ceil((o.z[1] - o.z[0]) / c) + 1, b = this.base = new Float32Array(nx * nz); this.k = 0;
    const n2 = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j, s = q => q * q * (3 - 2 * q), g = (a, d) => hash(i + a + 40, j + d + 90); return lerp(lerp(g(0, 0), g(1, 0), s(u)), lerp(g(0, 1), g(1, 1), s(u)), s(v)); };
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const x = o.x[0] + i * c, z = o.z[0] + j * c, w = 9 * n2(x / 13, z / 13) + 3 * n2(x / 5, z / 5), e = Math.min(x - o.x[0], o.x[1] - x, o.z[1] - z) - w, near = Math.exp(-((x - o.src[0]) ** 2 + (z - o.src[1]) ** 2) / 260), lump = .62 + .75 * n2(x / 7 + 3, z / 7) + .22 * n2(x / 2.6, z / 2.6); b[j * nx + i] = Math.max(0, ss(0, 9, e) * o.h * lump + near * o.top * ss(0, 6, e + 8)); }
    this.h = Float32Array.from(b);
  }
  at(x, z) { const o = this.o, u = (x - o.x[0]) / this.c, v = (z - o.z[0]) / this.c, i = Math.floor(u), j = Math.floor(v), n = this.nx; if (i < 0 || j < 0 || i >= n - 1 || j >= this.nz - 1) return 0; const a = u - i, b = v - j, h = this.h, k = j * n + i; return lerp(lerp(h[k], h[k + 1], a), lerp(h[k + n], h[k + n + 1], a), b); }
  clear(x, z, k = 0) { const i = Math.round((x - this.o.x[0]) / this.c), j = Math.round((z - this.o.z[0]) / this.c); if (i >= 0 && j >= 0 && i < this.nx && j < this.nz) { const q = j * this.nx + i; this.h[q] = Math.min(this.h[q], this.base[q] * k); } }
  tick(dt) {   // it wells up again and its walls sag
    if (++this.k % 8) return; const d = dt * 8, { nx, nz, h, base } = this, up = this.o.h / (this.o.fill || 13) * d; for (let j = 1; j < nz - 1; j++) for (let i = 1; i < nx - 1; i++) { const k = j * nx + i, a = (h[k - 1] + h[k + 1] + h[k - nx] + h[k + nx]) / 4 - h[k]; h[k] = Math.min(base[k], h[k] + up + Math.max(0, a) * .55 * d); }
  }
}
const WAY = [[-3.7, .80], [-2.6, .42], [-1.4, 0], [-.4, 0], [.4, 0], [1.4, 0], [2.6, .42], [3.7, .80]];   // how much foam is left beside a car, from one side to the other
class Laundry extends Machine {
  constructor(w, M) { super(w, M); this.foam = new Foam(M.foam); const A = w.alt, on = (s, i) => s === 'loop' && A.S[i] > w.fork; if (A) { this.in = A.S[A.St.findIndex(on)]; this.out = A.S[A.St.findLastIndex(on)]; } }   // in, out: where the course enters the drum and where it leaves it
  drum(c) { const p = c.p; for (const D of this.M.drums) { if (p.z < D.z[0] - 1 || p.z > D.z[1] + 1) continue; const x = p.x - D.x, y = p.y - D.y, q = Math.hypot(x, y); if (q < D.r + 1 && q > D.r - 3.2) return [D, x / q, y / q]; } return null; }
  // the rim of the door stands still: over the last stretch the drum lets go of a car, or it would throw it over the side of the way out
  last(c) { return c.alt ? sat((c.alt.s - this.out + 26) / 18) : 0; }
  // is the drum going to carry a car along that is just coming up to the turning?
  pays(c) { return turn((this.bt || 0) + (this.in - c.s) / clamp(c.speed, 26, 42) + .4, this.M.drums[0].o)[1] > TURN.w * .6; }
  // The way in turns from straight ahead to round and round within two car lengths of the back wall. The drum takes a car along a little, so that nobody has to steer upside down
  guide(c, dt) {
    if (c.flung > 0 && c.alt && c.f) {   // thrown out of the door: the flight stays on its line, and so does the bend after it
      c.flung -= dt; const { T: A, i, s: at } = c.alt, s = A.St[i], R = A.R[i], up = V(0, 1, 0); if ((s === 'air' || s === 'tape' || s === 'ramp' && !c.spun && at > this.out) && dot(c.f, A.T[i]) > .3) { const v = Math.max(1, c.speed), bend = dot(sub(A.T[(i + 5) % A.n], A.T[i]), R) / 5 * v, lv = dot(c.v, R), a = c.body.angvel(), want = Math.asin(clamp(dot(c.f, R) - dot(A.T[(i + 3) % A.n], R) + c.lat * .02, -1, 1)) * 5 - bend, k = Math.min(1, dt * 8); c.body.setAngvel(add(a, up, (want - a.y) * k), true); c.push(mul(R, (bend * v * (s === 'air' ? 0 : .6) + clamp(-c.lat * 2 - lv * 3, -40, 40)) * dt)); }
    }
    const { T, i } = this.w.here(c); if (T.St[i] !== 'loop' || c.ground < 2 || c.speed < 8 || !c.f) return; const w = T.W[i]; if (Math.abs(c.lat) > w / 2 + 8) return; const j = (i + 3) % T.n, U = T.U[i], R = T.R[i], T1 = T.T[j]; if (dot(c.f, T.T[i]) < .2) return;
    const go = c.spun, lv = dot(c.v, R), bend = dot(sub(T.T[(i + 5) % T.n], T.T[i]), R) / 5 * c.speed, e = Math.asin(clamp(dot(c.f, R) - dot(T1, R) + c.lat * .045, -1, 1)), a = c.body.angvel(), wu = dot(a, U), want = e * 9 - bend, k = Math.min(1, dt * 14) * .8; c.body.setAngvel(add(a, U, (want - wu) * k), true);
    const slow = (go ? TURN.throw : TURN.low) - dot(c.v, T.T[i]); if (slow > 0 && (go ? c.input.brake < .5 : c.input.gas > .3)) c.push(mul(T.T[i], Math.min(slow, 10) * (go ? 7 : 3.2) * dt)); const l = 60 + 90 * this.last(c); c.push(mul(R, (bend * c.speed * .95 + clamp(-c.lat * 7 - lv * 6, -l, l)) * dt));
  }
  tick(dt, t) {
    const F = this.foam; this.bt = t;
    for (const c of this.w.cars) {
      if (!c.p) continue; const near = c.p.y < 3 && c.p.x > F.o.x[0] - 4 && c.p.x < F.o.x[1] + 4 && c.p.z > F.o.z[0] - 4 && c.p.z < F.o.z[1] + 4;
      if (near) { if (!c.remote && !c.ride) { let h = 0; for (const s of [-.8, 0, .8]) { const q = add(add(c.p, c.f, c.half + 1.2), c.r, s); h += F.at(q.x, q.z) / 3; } const v = c.speed; if (h > .8 && !(c.foam > .3) && v > 12 && !(t < c.foamT)) { this.say('splash', c.p, .35); c.foamT = t + 1.2; } c.foam = h; if (h > .3 && v > 3) c.push(mul(c.f, -Math.min(1, h / 3.2) * 8.5 * sat(v / 22) * dt)); c.slick = Math.max(c.slick || 0, .12); c.slip = .66; } for (let a = -c.half - .2; a <= c.half + .5; a += .8) for (const s of WAY) { const q = add(add(c.p, c.f, a), c.r, s[0]); F.clear(q.x, q.z, s[1]); } } else c.foam = 0;
    }
    F.tick(dt);
    this.cars(c => {   // inside a drum the ground goes round
      const d = this.drum(c); if (d && c.rib === undefined) c.spun = turn(t, d[0].o)[1] > TURN.w * .6; else if (d) c.spun = c.spun && turn(t, d[0].o)[1] > -.1; this.guide(c, dt); if (!d) { if (c.rib !== undefined) { c.flung = 2.6; if (c.spun && c.speed > 20) { c.boost = .55; c.boostK = 1; c.events.push(['boost', 2]); this.say('ding', c.p, .8); } else this.say('drop', c.p, .5); } c.belt = null; c.rib = undefined; return; } const [D, x, y] = d, [a, w] = turn(t, D.o); const v = w * D.r * (1 - this.last(c)); c.belt = V(-y * v, x * v, 0);
      const f = mod(Math.atan2(x, -y) - a, 2.0944); if (c.rib !== undefined && Math.abs(f - c.rib) > 1.2 && c.ground >= 2) { c.push(V(-x * 1.3, -y * 1.3, 0)); this.say('thud', c.p, .22); } c.rib = f;
    });
    this.M.drums.forEach((D, k) => this.once('d' + k, Math.floor((t + D.o) / TURN.T), () => this.say('clunk', V(D.x, D.y, D.z[0]), .5)));
    this.once('f', Math.floor(t / .73), () => { const L = this.M.tumble; if (L && L.length) { const q = L[Math.floor(hash(Math.floor(t / .73), 4) * L.length)]; this.say('thud', V(q[0], q[1], q[2]), .16); } });
  }
  hums(e) { let b = null, bd = 1e9, g = 0; for (const D of this.M.drums) { const d = Math.hypot(D.x - e.x, D.y - e.y, D.z[0] + 10 - e.z); if (d < bd) { bd = d; b = V(D.x, D.y, D.z[0] + 10); g = Math.abs(turn(this.bt || 0, D.o)[1]) / TURN.w; } } const o = this.foam.o; return [['roll', b, .55 * g, .5 + .25 * g], ['water', V(o.src[0], 3, o.src[1]), .45, 1.5]]; }
  // no toys where the two ways part and meet, on the way into the dryer, or under those who fly out of it
  busy(p) { const A = this.w.alt, F = this.w.fork - 20; return !!A && A.P.some((q, i) => A.S[i] > F && Math.hypot(q.x - p.x, q.z - p.z) < 14); }
}
KINDS.laundry = Laundry;

// ---- the movie theater. Spilled popcorn that every car kicks about: each piece is a little ball of its own, and it stays wherever it is thrown
export class Corn {
  constructor(o) {
    this.o = o; const n = this.n = 460, P = this.p = new Float32Array(n * 3), S = this.s = new Float32Array(n); this.v = new Float32Array(n * 3); this.spin = new Float32Array(n * 2); this.on = new Uint8Array(n).fill(1); let k = 0;
    for (let i = 0; k < n && i < 40000; i++) { const x = lerp(o.x[0], o.x[1], hash(i, 11)), z = lerp(o.z[0], o.z[1], hash(i, 12)), dx = x - o.src[0], dz = z - o.src[1], d = Math.hypot(dx * .8 - 4, dz * .62 - 6), w = Math.exp(-d * d / 420) + .10; if (hash(i, 13) > w) continue; const s = S[k] = .40 + .26 * hash(i, 14), near = Math.exp(-(dx * dx + dz * dz) / 60); P[k * 3] = x; P[k * 3 + 1] = s * .72 + near * 2.6 * hash(i, 15); P[k * 3 + 2] = z; this.spin[k * 2] = hash(i, 16) * 6.28; this.spin[k * 2 + 1] = hash(i, 17) * 6.28; k++; }
    this.i = 0;
  }
  tick(dt, cars, say) {
    const { o, p, v, s, spin, on, n } = this, x0 = o.x[0] - .5, x1 = o.x[1] + 1, z0 = o.z[0] - 14, z1 = o.z[1];
    for (const c of cars) {
      if (!c.p || c.p.y > 4 || c.ghost > 0 || c.p.x < x0 - 4 || c.p.x > x1 + 4 || c.p.z < z0 - 4 || c.p.z > z1 + 4) { if (c.corn) c.corn = 0; continue; } const f = c.f, r = c.r, sp = c.speed || 0, L = c.half + .55; let hit = 0, under = 0;
      for (let i = 0; i < n; i++) {
        const j = i * 3, dx = p[j] - c.p.x, dz = p[j + 2] - c.p.z; if (dx > 4 || dx < -4 || dz > 4 || dz < -4) continue; const a = dx * f.x + dz * f.z, b = dx * r.x + dz * r.z; if (a < -L || a > L || b < -1.35 || b > 1.35 || p[j + 1] > c.p.y + 1.2) continue; under++; if (sp < 1.5) { const q = Math.sign(b || 1) * 2; v[j] += r.x * q; v[j + 2] += r.z * q; on[i] = 1; continue; } if (v[j + 1] > 1.5) continue;
        const h = hash(this.i++, i), g = hash(this.i, i + 7), u = hash(this.i, i + 19), out = (h - .5) * .62 * sp + Math.sign(b) * 2, up = (.10 + .34 * g * g) * sp + 2, go = (.25 + .55 * u) * sp; v[j] = f.x * go + r.x * out; v[j + 1] = up; v[j + 2] = f.z * go + r.z * out; on[i] = 1; hit++;
      }
      c.corn = lerp(c.corn || 0, under, .2); if (hit && !c.remote && !c.ride) { c.push(mul(c.f, -Math.min(.5, hit * .05))); if (c.corn > .1) { c.slick = Math.max(c.slick || 0, .10); c.slip = .62; } } if (hit && sp > 8 && say) say('set', c.p, Math.min(.34, .07 + hit * .05));
    }
    for (let i = 0; i < n; i++) {
      if (!on[i]) continue; const j = i * 3, r = s[i] * .72; v[j + 1] -= 34 * dt; p[j] += v[j] * dt; p[j + 1] += v[j + 1] * dt; p[j + 2] += v[j + 2] * dt; spin[i * 2] += v[j] * dt * 1.6; spin[i * 2 + 1] += v[j + 2] * dt * 1.6;
      if (p[j] < x0) { p[j] = x0; v[j] = Math.abs(v[j]) * .4; } if (p[j] > x1) { p[j] = x1; v[j] = -Math.abs(v[j]) * .4; } if (p[j + 2] < z0) { p[j + 2] = z0; v[j + 2] = Math.abs(v[j + 2]) * .4; } if (p[j + 2] > z1) { p[j + 2] = z1; v[j + 2] = -Math.abs(v[j + 2]) * .4; }
      if (p[j + 1] < r) { p[j + 1] = r; const k = Math.exp(-dt * 7); if (v[j + 1] < -3) v[j + 1] *= -.38; else v[j + 1] = 0; v[j] *= k; v[j + 2] *= k; if (Math.abs(v[j]) + Math.abs(v[j + 2]) < .25 && v[j + 1] === 0) { v[j] = v[j + 2] = 0; on[i] = 2; } } if (on[i] === 2) on[i] = 0;
    }
  }
}
class Cinema extends Machine {
  constructor(w, M) { super(w, M); this.corn = new Corn(M.pop); }
  tick(dt, t) {
    this.bt = t; this.corn.tick(dt, this.w.cars, (...e) => { if (!(t < this.crT)) { this.crT = t + .05; this.say(...e); } }); const [X, Z, R, Y] = this.M.platter, w = this.M.w;
    this.cars(c => { const dx = c.p.x - X, dz = c.p.z - Z, on = dx * dx + dz * dz < (R + .6) ** 2 && c.p.y > Y - 1 && c.p.y < Y + 5; if (on) { c.belt = V(-w * dz, 0, w * dx); c.beltW = V(0, -w, 0); c.plat = true; } else if (c.plat) { c.belt = c.beltW = null; c.plat = false; } });
  }
  hums(e) { const [X, Z, , Y] = this.M.platter; return [['roll', V(X, Y, Z), .28, .8], ['reel', V(...this.M.lens), .5, 1]]; }
  busy(p) { const [X, Z, R, Y] = this.M.platter; return Math.hypot(p.x - X, p.z - Z) < R + 6 && p.y > Y - 4; }
}
KINDS.cinema = Cinema;
