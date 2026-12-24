// The road in the air: the paper plane that brings back whoever fell off, the soap bubble that saves you once, the gusts, the edge that leans back at you, and the neighbour's train. No three.js in here.
import { V, add, sub, mul, dot, cross, len, norm, basis, rot, lerp, clamp, sat, mixv } from './math.js'; import { KINDS, Machine } from './machines.js';
const LOOSE = (2 << 16) | 1, CARS = (2 << 16) | 0xffff, FREE = (8 << 16) | 4 | 16, THIN = /^(wire|string|fairy|leaf)/, OPEN = { glow: 1, wire: 1, air: 1 }, UP = V(0, 1, 0), HOP = 2;
const ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); };
// k: how it brings you. fly: seconds it carries you, v: how fast you are let go, h: how high above the road
export const WAY = { plane: { fly: 1.95, v: 24, h: 3.6 }, lift: { fly: 1.35, v: 30, h: 2.2 } }, SEAT = -1.35, GONE = 1.5, RUN = 40, RUNV = 41;   // SEAT: the plane's middle below the car's. RUN, RUNV: how far before the gap, and how fast, a car starts again
// the paper plane and the car on it, a little bigger than drawn: what must never touch anything
const SKIN = { plane: [[7.8, -.3, 0], [7.4, -1.65, 0], [-5.4, -1.65, 0], [-6, 1.3, 5.6], [-6, 1.3, -5.6], [-6, .1, 0], [7.8, .3, 0], [-6, 1.4, 0]], car: [[2.5, -.7, 1.3], [2.5, -.7, -1.3], [-2.5, -.7, 1.3], [-2.5, -.7, -1.3], [1.2, 1.5, .9], [1.2, 1.5, -.9], [-2, 1.5, .9], [-2, 1.5, -.9]] };
const mixq = (a, b, k) => { const s = a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w < 0 ? -k : k, q = { x: a.x * (1 - k) + b.x * s, y: a.y * (1 - k) + b.y * s, z: a.z * (1 - k) + b.z * s, w: a.w * (1 - k) + b.w * s }, l = Math.hypot(q.x, q.y, q.z, q.w) || 1; return { x: q.x / l, y: q.y / l, z: q.z / l, w: q.w / l }; };
// all the way round evenly, and never the other way about: both ends keep their signs
const turnq = (a, b, k) => { const c = clamp(a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w, -1, 1), h = Math.acos(c), s = Math.sin(h); if (h > 3.1 || s < .02) return mixq(a, b, k); const u = Math.sin((1 - k) * h) / s, v = Math.sin(k * h) / s; return { x: a.x * u + b.x * v, y: a.y * u + b.y * v, z: a.z * u + b.z * v, w: a.w * u + b.w * v }; }, neg = q => ({ x: -q.x, y: -q.y, z: -q.z, w: -q.w }), dq = (a, b) => a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w;
const ORD = [4, 0, 8, 2, 6, 1, 5, 9, 3, 7], STEP = .04, LOOP = .84;   // the way is worked out at once when somebody falls, a pose for every 25th of a second
export class Street extends Machine {
  constructor(w, M) { super(w, M); this.run = [RUN, RUNV]; this.t = 0; this.planes = []; this.blow = 0; this.warn = 0; this.gust = 0; this.wind = M.wind ? V(...M.wind.dir) : null; const { R } = this; this.skin = { plane: new R.ConvexPolyhedron(new Float32Array(SKIN.plane.flat()), null), dart: new R.ConvexPolyhedron(new Float32Array(SKIN.plane.flatMap(([x, y, z]) => [x + Math.sign(x) * 1.8, y, z])), null), car: new R.ConvexPolyhedron(new Float32Array(SKIN.car.flat()), null), ball: new R.Ball(2.5), eye: new R.Ball(.7) }; if (M.plane) this.seen(w.J, w.buf); if (M.rail) this.rail(M.rail); }
  // what hangs about the road in the air without anything ever bumping into it: balloons, washing, signs, wires. The plane has to keep clear of those too, so here they are once more, for looking only. Bit 16: things, bit 32: thin things
  seen(J, buf) {
    const T = this.w.track, cell = 12, near = new Set(), key = (x, y, z) => Math.round(x / cell) * 1e6 + Math.round(y / cell) * 1e3 + Math.round(z / cell) + 5e8; for (let i = 0; i < T.n; i += 6) if (OPEN[T.St[i]] || Math.abs(T.P[i].x) < this.M.plane.x) for (let x = -4; x < 5; x++) for (let y = -3; y < 5; y++) for (let z = -4; z < 5; z++) near.add(key(T.P[i].x + x * cell, T.P[i].y + y * cell, T.P[i].z + z * cell));
    for (const thin of [false, true]) { const P = [], X = []; for (const m of J.meshes) { if (THIN.test(m.m) !== thin || m.m === 'nightsky') continue; const q = m.q || .01, a = new Int16Array(buf, m.p, m.v * 4), x = m.v > 65535 ? new Uint32Array(buf, m.x, m.i) : new Uint16Array(buf, m.x, m.i), at = new Map(), put = i => { let j = at.get(i); if (j === undefined) { at.set(i, j = P.length / 3); P.push(a[i * 4] * q, a[i * 4 + 1] * q, a[i * 4 + 2] * q); } return j; };
        for (let i = 0; i < m.i; i += 3) { const [u, v, w] = [x[i], x[i + 1], x[i + 2]].map(j => j * 4), big = Math.max(Math.abs(a[u] - a[v]), Math.abs(a[u + 1] - a[v + 1]), Math.abs(a[u + 2] - a[v + 2]), Math.abs(a[u] - a[w]), Math.abs(a[u + 1] - a[w + 1]), Math.abs(a[u + 2] - a[w + 2])) * q > 30; if (big || near.has(key((a[u] + a[v] + a[w]) * q / 3, (a[u + 1] + a[v + 1] + a[w + 1]) * q / 3, (a[u + 2] + a[v + 2] + a[w + 2]) * q / 3))) X.push(put(x[i]), put(x[i + 1]), put(x[i + 2])); } }
      if (X.length) this.w.w.createCollider(this.R.ColliderDesc.trimesh(new Float32Array(P), new Uint32Array(X)).setCollisionGroups(((thin ? 32 : 16) << 16) | 8)); this[thin ? 'nthin' : 'nseen'] = X.length / 3; }
  }
  // ---- falling off
  fell(c, f) { if (c.ride || !this.M.plane) return false; const low = c.p.y < this.M.plane.low && Math.abs(c.p.x) < this.M.plane.x; return (OPEN[this.w.track.St[c.idx]] || low) && f.h < -2.6 && c.ground < 2 && (f.h < -5 || Math.abs(f.lat) > f.w / 2 + .4) && c.v.y < -5; }
  // first thing every step for a car that drives here: true when it has been taken care of. Finding a way takes a few steps where there is little room; it goes on falling meanwhile
  mindful(c, f, dt) {
    if (!this.fell(c, f)) { c.seek = null; this.edge(c, f, dt); return false; } const q = c.seek || (c.seek = { k: c.bubble > 0 ? 'lift' : 'plane', i: 0 }), o = this.plan(c, q); if (o) { this.board(c, o); return true; } if (o === null) { if (q.k === 'lift') { q.k = 'plane'; q.i = 0; } else { this.w.rescue(c); return true; } } return false;
  }
  // a place to be put down: never past a gap you still have to jump, with a run-up for the one ahead, and not on top of a toy. A bubble may carry you over
  spot(c, k, d) {
    const T = this.w.track, air = s => T.at(s).st === 'air', L = T.len; let s = c.safe + d, v = WAY[k].v; if (k === 'lift') { s = c.prog + d; let g = null; for (let q = -5; q < 36 && g === null; q++) if (air(s + q)) g = s + q; if (g !== null) { const run = g - RUN; if (run > c.prog + 12) { s = run; v = RUNV; } else { while (air(g)) g++; s = g + 6; } } } else { for (let q = c.safe; q < s; q += 2) if (air(q)) return null; for (let q = 0; q < 34; q += 2) if (air(s + q)) { s += q - RUN; v = RUNV; break; } }
    for (const p of this.w.pieces) if (p.rad > 0) { const ds = ((p.s - s) % L + L) % L; if (ds < 20 || ds > L - 6) return null; } return T.at(s).st === 'loop' ? null : { s, v };
  }
  plan(c, q) {
    const T = this.w.track, k = q.k, p0 = { ...c.p }, v0 = { ...c.v }, q0 = { ...c.q }, lift = k === 'lift', L = lift ? LIFTS : WAYS[q.fast ?? (q.fast = c.speed > 20 ? 1 : 0)]; let was = null, P = null;
    for (let n = 0; n < 6; q.i++) {
      const y = L[q.i]; if (!y) return null; const [F, b, d, out, top, side, kind] = y;
      if (was !== F) { was = F; const V1 = V(v0.x * (1 - b), v0.y - 19.5 * F, v0.z * (1 - b)), p1 = V(p0.x + v0.x * F * (1 - b / 2), p0.y + v0.y * F - 9.75 * F * F, p0.z + v0.z * F * (1 - b / 2)), f = T.find(p1, c.idx); this.mask = FREE; P = (lift ? this.touch(p1, q0, this.skin.ball) : this.touch(add(p1, UP, SEAT), basis(V1, UP), this.skin.plane)) ? null : { sg: Math.sign(f.lat) || 1, on: c.prog + ((f.s - c.s + T.len * 1.5) % T.len) - T.len / 2, go: (WAY[k].fly + .3) * (.30 * clamp(dot(V1, T.T[f.i]), 0, 40) + .36 * WAY[k].v) }; }
      if (!P) continue; const to = this.spot(c, k, kind ? P.on + (lift ? 0 : -c.safe) + P.go + d - (lift ? c.prog : 0) : d); if (!to || kind && to.s < P.on + 8) continue; n++;
      const R3 = x => Math.round(x * 1e3) / 1e3, o = this.make([k, R3(to.s), to.v, side * P.sg, out, top, 0, c.idx, ...[p0.x, p0.y, p0.z, v0.x, v0.y, v0.z, q0.x, q0.y, q0.z, q0.w].map(R3), 0, kind, F, b, 0]), r = this.clear(o); if (r === 2 || r === 1 && q.i > 7) return this.ends(o);
    }
  }
  // m: everything the way is made of, so that it looks the same on another screen
  make(m) {
    const [k, s, v, g, out, top, ex, idx, a, b, c_, d, e, f_, qx, qy, qz, qw, , kind, F, br] = m, T = this.w.track, p0 = V(a, b, c_), v0 = V(d, e, f_), q0 = { x: qx, y: qy, z: qz, w: qw }, A = T.at(s), fall = t => { const h = t - br * t * t / 2 / F; return V(p0.x + v0.x * h, p0.y + v0.y * t - 9.75 * t * t, p0.z + v0.z * h); }, P1 = fall(F), V1 = V(v0.x * (1 - br), v0.y - 19.5 * F, v0.z * (1 - br)), f = T.find(P1, idx), s1 = f.s + Math.round((s - f.s) / T.len) * T.len, lo = f.w / 2 + out, H = WAY[k].h, o = { k, by: this, t: 0, m, s, s1, v, g, p0, q0, A, F, end: add(add(A.p, A.r, A.o * .3), A.u, H) };
    // in the measure of the road: how far along, how far beside it, how high. u: 0 when it has you, 1 when it lets you go
    const far = Math.abs(s - s1), D = WAY[k].fly + (kind ? .3 : .1 + Math.max(0, far - 45) / 80) + (Math.sign(f.lat) === g ? 0 : .3), low = Math.min(f.h, -5.5), over = k === 'lift' ? .38 : .42, run = kind ? 0 : v * LOOP * D / 6.283, sp = clamp(dot(V1, T.T[f.i]), 0, 40), at = u => {
      const c = 1 - u, si = lerp(f.lat, g * lo, ss(0, .26, u)) * (1 - ss(over, .90, u)) + A.o * .3 * ss(over, .90, u); if (kind) return [s1 * (c * c * (1 + 2 * u)) + s * (u * u * (3 - 2 * u)) + sp * D * u * c * c - v * D * u * u * c, si, f.h + (low - f.h) * ss(0, .2, u) + (top - low) * ss(.12, .60, u) + (H - top) * ss(.56, 1, u)];
const x = Math.min(1, u / LOOP), z = s - v * (1 - LOOP) * D; return [lerp(s1, z, ss(0, 1, x)) + run * Math.sin(x * 6.283) + v * Math.max(0, u - LOOP) * D, si, lerp(f.h, H + 5, ss(.3, 1, x)) + (top - H * .4 - 2 - f.h * .3) * (1 - Math.cos(x * 6.283)) / 2 - 5 * ss(.68, 1, u)]; }, on = u => { const [x, y, z] = at(u), q = T.at(x); return add(add(q.p, q.r, y), q.u, z); }, e1 = sub(V1, mul(sub(on(.01), P1), 100 / D)), way = t => { if (t <= F) return fall(t); const x = t - F, r = Math.max(0, 1 - x / .7); return add(on(Math.min(1, x / D)), e1, x * r * r); };
    o.D = F + D; o.N = Math.ceil(o.D / STEP); o.h = o.D / o.N; o.P = []; o.Q = []; o.B = []; for (let i = 0; i <= o.N; i++) o.P.push(way(i * o.h));
    // which way is up: out of the turn it is flying, like water in a bucket. Carried along from pose to pose, so it never flips
    let up = V(0, 1, 0), was = null; for (let i = 0; i <= o.N; i++) {
      const t = i * o.h, a = o.P[Math.max(0, i - 1)], b = o.P[Math.min(o.N, i + 1)], pa = o.P[Math.max(0, i - 2)], pb = o.P[Math.min(o.N, i + 2)], p = o.P[i], sp = sub(b, a), land = ss(o.D - .5, o.D - .06, t), dir = norm(add(mul(norm(len(sp) > .02 ? sp : A.t), 1 - land), A.t, land)); let ac = mul(add(add(pa, pb), p, -2), i < 2 || i > o.N - 2 ? 0 : .25 / o.h / o.h); const want = norm(add(add(V(0, 26, 0), sub(ac, mul(dir, dot(ac, dir))), (kind ? .15 : .8) * (1 - land)), A.u, 200 * land));
      if (was) { const ax = cross(was, dir), sn = len(ax), cs = dot(was, dir); if (sn > 1e-5) { const h = Math.atan2(sn, cs) / 2, z = mul(ax, Math.sin(h) / sn); up = rot({ x: z.x, y: z.y, z: z.z, w: Math.cos(h) }, up); } } was = dir; let w = sub(want, mul(dir, dot(want, dir))); if (len(w) > .05) { w = norm(w); const c = dot(w, up); up = norm(add(mul(up, 1 - .30), c < -.9 ? cross(dir, up) : w, .30 + .7 * land)); } up = norm(sub(up, mul(dir, dot(up, dir))));
      let full = basis(dir, up); if (dq(full, i ? o.B[i - 1] : o.q0) < 0) full = neg(full); o.B.push(full); o.Q.push(k === 'lift' ? mixq(o.q0, basis(A.t, A.u), ss(0, 1, t / o.D)) : turnq(o.q0, full, ss(0, F * 1.3, t)));
    }
    for (let k = 0; k < 2; k++) for (const L of [o.B, o.Q]) { const M = L.map((q, i) => i && i < o.N ? mixq(mixq(L[i - 1], L[i + 1], .5), q, .5) : q); for (let i = 0; i <= o.N; i++) L[i] = M[i]; }
    o.sharp = 0; for (let i = 0; i < o.N; i++) { const a = o.B[i], b = o.B[i + 1]; o.sharp = Math.max(o.sharp, 2 * Math.acos(Math.min(1, Math.abs(a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w))) / o.h); }   // how quickly it has to turn, in radians a second
    return o;
  }
  // where the car is on its way at t, and the plane under it
  pose(o, t) { const x = clamp(t / o.h, 0, o.N), i = Math.min(o.N - 1, Math.floor(x)), k = x - i, a = o.P[Math.max(0, i - 1)], b = o.P[i], c = o.P[i + 1], d = o.P[Math.min(o.N, i + 2)], h = (p, q, r, s) => .5 * (2 * q + (r - p) * k + (2 * p - 5 * q + 4 * r - s) * k * k + (3 * q - p - 3 * r + s) * k * k * k); return { p: V(h(a.x, b.x, c.x, d.x), h(a.y, b.y, c.y, d.y), h(a.z, b.z, c.z, d.z)), q: mixq(o.Q[i], o.Q[i + 1], k), b: mixq(o.B[i], o.B[i + 1], k) }; }
  paper(o, t) {
    if (t >= o.D) {   // let go: it shoots out from under the car along the road, then up and away
      const T = this.w.track, H = WAY[o.k].h + SEAT, [li, si] = AWAY[o.m[6]], g = t - o.D, p = x => { const r = Math.max(0, x - .2), a = T.at(o.s + o.v * x + 80 * Math.min(x, .4) ** 2 + 64 * Math.max(0, x - .4)); return add(add(add(a.p, a.r, o.A.o * .3 + si * o.g * r * r), a.u, H), UP, li * r * r); }, dir = sub(p(g + .03), p(Math.max(0, g - .03)));
      return { p: p(g), q: basis(dir, add(o.A.u, o.A.r, si * o.g * .05 * sat(g * 3 - .8))), k: 1 - ss((o.last ?? GONE) - .25, o.last ?? GONE, g) };
    }
    const z = this.pose(o, t), k = sat(t / o.F), come = COME[o.m[22]], P = add(z.p, rot(z.b, UP), SEAT); if (!come) return { p: P, q: z.b, k: ss(o.F - .02, o.F + .14, t) };   // no room to come from anywhere: it unfolds under you
    if (k >= 1) return { p: P, q: z.b, k: 1 };
    const q = T_(this.w.track, o), e = (1 - k) ** 2, off = add(add(mul(q.r, o.g * come[0] * e), UP, come[1] * e), q.t, come[2] * e); return { p: add(P, off), q: mixq(basis(mul(off, -1), add(UP, q.r, -o.g * .7)), z.b, ss(.25, 1, k)), k: ss(.12, .4, k) };
  }
  touch(p, q, s) { return this.w.w.intersectionWithShape(p, q, s, undefined, this.mask); }
  // nothing in the way while it carries you: 2, only a wire or a string: 1. A rough look first, most bad ways show at once
  clear(o) {
    const lift = o.k === 'lift'; if (o.sharp > 17 && !lift) return 0; const S = this.skin; let r = o.sharp > 11 && !lift ? 1 : 2; const bad = (p, q, s) => { this.mask = r === 2 ? FREE | 32 : FREE; if (!this.touch(p, q, s)) return false; if (r === 1) return true; this.mask = FREE; if (this.touch(p, q, s)) return true; r = 1; return false; };
    for (let k = 0; k < 10; k++) for (let i = 2 * o.N - (lift ? 6 : 0) - ORD[k]; i >= 1; i -= 10) { const t = i * o.h / 2, z = this.pose(o, t); if (lift) { if (t > .32 && bad(z.p, z.q, S.ball)) return 0; continue; } if (t > .06 && bad(z.p, z.q, S.car) || t > o.F && bad(add(z.p, rot(z.b, UP), SEAT), z.b, S.plane)) return 0; }
    return r;
  }
  // how the plane comes, and how it leaves
  ends(o) { if (o.k === 'plane') { this.mask = FREE | 32; for (o.m[22] = 0; o.m[22] < COME.length; o.m[22]++) { let ok = true; for (let t = o.F * .2; t < o.F && ok; t += .01) { const a = this.paper(o, t); ok = !this.touch(a.p, a.q, this.skin.plane); } if (ok) break; } o.m[18] = 0; } return o; }
  // the way out for the empty plane: the first that is free, or as far as it gets. Looked for while it still carries the car, one direction a step
  leaving(o) { const q = o.out || (o.out = { i: 0, far: 0, bi: 0 }); if (q.i < 0) return; this.mask = FREE | 32; o.m[6] = q.i; let g = 0; while (g < GONE) { const h = g < .4 ? .02 : .04, a = this.paper(o, o.D + g + h); if (this.touch(a.p, a.q, g < .4 ? this.skin.plane : this.skin.dart)) break; g += h; } if (g > q.far) { q.far = g; q.bi = q.i; } if (g >= GONE || ++q.i >= AWAY.length) q.i = -1; o.m[6] = q.bi; o.last = o.m[18] = Math.round(Math.min(GONE, q.far) * 100) / 100; }
  board(c, o) { c.ride = o; o.c = c; c.pull = null; c.boost = 0; c.drift = 0; c.wind = c.level = 0; c.sock = 0; c.limp = 0; Object.assign(o, { prog: c.prog, lat: c.lat, y: 0 }); if (o.k === 'lift') c.bubble = Math.max(c.bubble, 3); for (const q of c.cols) q.setCollisionGroups(LOOSE); c.events.push(['fall', o.k]); if (o.k === 'plane') { this.planes.push(o); this.say('dart', c.p); } }
  put(c, o) { const e = .02, z = this.pose(o, o.t), v = mul(sub(this.pose(o, o.t + e).p, this.pose(o, o.t - e).p), 1 / (o.t < e || o.t > o.D - e ? e : 2 * e)), B = c.body; B.setTranslation(z.p, true); B.setRotation(z.q, true); B.setLinvel(v, true); B.setAngvel(V(), true); c.read(); c.speed = len(v); c.ground = 0; c.air = 0; c.flip = 0; c.steer = lerp(c.steer, 0, .1); c.slipA = 0; for (const w of c.wheels) { w.x = lerp(w.x, -.12, .1); w.on = false; } }
  drive(c, dt) { const o = c.ride; o.t += dt; if (o.k === 'plane') this.leaving(o); this.put(c, o); if (o.t < o.D) return; const T = this.w.track, B = c.body; this.end(c); B.setTranslation(o.end, true); B.setRotation(basis(o.A.t, o.A.u), true); B.setLinvel(add(mul(o.A.t, o.v), o.A.u, HOP), true); c.read(); c.speed = o.v; c.prog = c.safe = o.s; c.s = ((o.s % T.len) + T.len) % T.len; c.idx = T.idx(c.s); c.lost = c.stuck = 0; c.at = null; c.cut = null; c.out = c.offK = 0; c.ghost = 1.2; c.hurt = .5; if (o.k === 'lift' && this.w.gifts) this.w.gifts.emit('hit', c.id, 'fall', c.id, 1); }
  end(c) { const o = c.ride; c.ride = null; for (const x of c.cols) x.setCollisionGroups(CARS); c.events.push(['back', o.k]); if (o.k === 'plane') { o.t = Math.max(o.t, o.D); this.say('whoosh', c.p); } }
  // somebody else's car: they tell what the way is made of and how far they are
  echo(c, y, lead, dt) { let o = c.ride && c.ride.by === this ? c.ride : null; if (!y) { if (o) this.end(c); return false; } if (o && (o.m[8] !== y[9] || o.m[10] !== y[11])) { this.end(c); o = null; } if (!o) { o = this.make(y.slice(1)); o.t = y[0]; this.board(c, o); } o.m[6] = y[7]; o.last = o.m[18] = y[19]; o.t += dt; const e = y[0] + lead - o.t; o.t = Math.min(o.D, o.t + (Math.abs(e) > .3 ? e : e * .08)); this.put(c, o); return true; }
  // ---- wind: the same for everybody, it goes by the race clock. The leaves come first
  gusts(dt) {
    const W = this.M.wind; if (!W) return; const a = this.t + W.at, n = Math.floor(a / W.every), x = a - n * W.every, on = x - W.warn, z = W.zones[0], m = this.w.track.at((z[0] + z[1]) / 2).p; this.warn = x < W.warn + W.blow ? sat(x / .5) * sat((W.warn + W.blow - x) / .5) : 0; this.blow = on > 0 && on < W.blow ? Math.sin(on / W.blow * Math.PI) ** .7 : 0; this.once('gust', n, () => this.say('gust', m)); if (this.blow < .01) return;
    this.cars(c => { if (!c.ride && W.zones.some(z => c.s > z[0] && c.s < z[1]) && Math.abs(c.p.y - this.w.track.P[Math.max(0, c.idx)].y) < 6) c.push(mul(this.wind, W.k * this.blow * dt)); });
  }
  // the edge leans back at you a little: enough for a shaky thumb, not for somebody who drives off. After a bump it holds: a nudge is no reason to fall
  edge(c, f, dt) {
    const st = this.w.track.St[c.idx]; if (c.calm > 0) c.kept = .8; else if (c.kept > 0) c.kept -= dt; if (st !== 'glow' && st !== 'wire' || c.ground < 1 || f.h < -1.5) return; const r = this.w.track.R[c.idx], sg = Math.sign(f.lat), out = dot(c.v, r) * sg, hard = c.kept > 0 && !(c.hurt > 0), help = c.help || 0, over = Math.abs(f.lat) - (f.w / 2 - (hard ? 2.0 : 2.6)); if (over <= 0) return;
    if (hard) c.push(mul(r, -sg * (Math.min(over, 2.4) * 26 + Math.max(0, out) * 7) * dt)); else if (help) c.push(mul(r, -sg * (Math.min(over, 1.8) * 7 + clamp(out, 0, 4) * 3) * help * dt));
  }
  // ---- the train goes round and round
  rail(L) { const P = L.p.map(q => V(...q)), n = P.length, S = [0]; for (let i = 0; i < n; i++) S.push(S[i] + len(sub(P[(i + 1) % n], P[i]))); this.rl = { P, S, n, len: S[n], v: L.v, cars: L.cars, toot: L.toot || 0 }; const { R } = this; this.rl.B = L.cars.map(([d, h]) => { const b = this.body(R.ColliderDesc.cuboid(h, 1.7, 1.15).setTranslation(0, 1.9, 0), { f: .1, r: .2, g: (4 << 16) | 0xffff }); this.w.surf.set(b.b.collider(0).handle, 'prop'); return b; }); }
  onrail(s) { const r = this.rl; s = ((s % r.len) + r.len) % r.len; let i = 0; while (i < r.n - 1 && r.S[i + 1] <= s) i++; const k = (s - r.S[i]) / (r.S[i + 1] - r.S[i]); return mixv(r.P[i], r.P[(i + 1) % r.n], k); }
  busy(p) { const r = this.rl; if (!r) return false; for (let i = 0; i < r.n; i++) if (Math.abs(p.y - r.P[i].y) < 4 && Math.hypot(p.x - r.P[i].x, p.z - r.P[i].z) < 9) return true; return false; }   // nothing of the players' toys may stand on the rails
  wagon(i, t = this.t) { const r = this.rl, [d, h] = r.cars[i], s = r.v * t - d, a = this.onrail(s - h * .62), b = this.onrail(s + h * .62); return { p: mixv(a, b, .5), t: norm(sub(b, a)) }; }
  hums(eye) { const L = []; if (this.rl) L.push(['rail', this.wagon(1).p, .8, 2]); if (this.wind) { const z = this.M.wind.zones[0]; L.push(['air', this.w.track.at((z[0] + z[1]) / 2).p, .25 + 2.2 * Math.max(this.warn * .4, this.blow), 1 + this.blow * .5]); } return L; }
  tick(dt, t) {
    this.t = t; this.gusts(dt); if (this.rl) { this.rl.B.forEach((b, i) => { const q = this.wagon(i, t + dt); this.move(b, q.p, basis(q.t, UP), dt); this.cars(c => { if (Math.abs(c.p.y - q.p.y) < 4 && (c.p.x - q.p.x) ** 2 + (c.p.z - q.p.z) ** 2 < 22) c.hurt = Math.max(c.hurt || 0, 1.2); }); }); const T = this.rl.len / this.rl.v; this.once('toot', Math.floor((t + this.rl.toot) / T), () => this.say('toot', this.wagon(0).p)); }
    for (const o of this.planes) if (o.t >= o.D && !(o.c.ride === o)) o.t += dt; this.planes = this.planes.filter(o => o.t < o.D + (o.last ?? GONE) || o.c.ride === o);
  }
}
// the ways it tries, best first. [when it has you, how much of your speed it takes first, how far along the road, how far out beside it, how high over it, which side, 1: on along the road, 0: round in a loop and back]
const WAYS = [[], []], LIFTS = []; for (const [F, b] of [[.40, 0], [.24, .35], [.16, .7]]) { const on = [], back = []; for (const d of [6, 18]) for (const [o, h] of [[9.5, 9], [8, 7.5], [12, 12]]) for (const g of [1, -1]) on.push([F, b, d, o, h, g, 1]); for (const d of [16, 0, 32, -45]) for (const [o, h] of [[9.5, 16], [8, 11], [12, 21]]) for (const g of [1, -1]) back.push([F, b, d, o, h, g, 0]); WAYS[0].push(...on, ...back); WAYS[1].push(...back, ...on); }   // slow: on along the road. Fast: a loop
for (const b of [0, .6]) for (const d of [0, 10, 24]) for (const [o, h] of [[6, 7], [5, 9], [8, 6], [4, 11]]) for (const g of [1, -1]) LIFTS.push([.10, b, d, o, h, g, 1]);
const COME = [[30, -6, -16], [22, -18, -10], [0, -26, -12], [-26, -8, -14], [10, -6, -30]], AWAY = [[36, 8], [36, -8], [50, 0], [12, 34], [12, -34], [40, 20], [40, -20], [16, 0], [0, 0]], T_ = (T, o) => o.T0 || (o.T0 = T.at(T.S[Math.max(0, o.m[7])]));
KINDS.street = Street;
