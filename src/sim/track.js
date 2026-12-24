// The course through a room: a closed line with a width, an up and a racing line.
// Or an open one, from A to B through several places (track.segs in the file). There s runs from the lead-in (negative, before the start line) to the end, every place is a piece [i0, i1) of the line, and the next one begins at the same s somewhere else altogether. Looking ahead past the end of a place shows how the next one goes on, seen from here: at(s, from).
import { V, add, sub, mul, dot, cross, len, norm, lerp, mixv, clamp } from './math.js'; import { Door } from './door.js';
export class Track {
  constructor(J, buf, slow) {   // slow: whoever makes it goes through pull() until it is done, a little at a time
    this.name = J.name; const t = J.track; if (t.segs) return this.way(t, buf); let n = this.n = t.n; const f = o => new Float32Array(buf.slice(o, o + n * 12)), v = (a, i) => V(a[i * 3], a[i * 3 + 1], a[i * 3 + 2]), p = f(t.p), u = f(t.u); this.P = []; this.U = []; for (let i = 0; i < n; i++) { this.P.push(v(p, i)); this.U.push(norm(v(u, i))); }
    this.W = new Float32Array(buf.slice(t.w, t.w + n * 4)); const st = new Uint8Array(buf.slice(t.st, t.st + n)); this.St = Array.from(st, i => t.styles[i]); this.fill(); n = this.n; this.S = new Float32Array(n + 1); for (let i = 0; i < n; i++) this.S[i + 1] = this.S[i] + len(sub(this.P[(i + 1) % n], this.P[i])); this.len = this.S[n];
    this.T = this.P.map((_, i) => norm(sub(this.P[(i + 1) % n], this.P[(i + n - 1) % n]))); this.R = this.T.map((t, i) => norm(cross(t, this.U[i]))); this.U = this.U.map((u, i) => cross(this.R[i], this.T[i])); if (!slow) this.line();
  }
  // ---- the open kind. len: so long that nobody ever gets round it, and all sums that go round a circle come out right on a line too
  way(t, buf) {
    const F = (o, n) => new Float32Array(buf.slice(o, o + n * 4)), p = F(t.p, t.n * 3), u = F(t.u, t.n * 3), w = F(t.w, t.n), st = new Uint8Array(buf.slice(t.st, t.st + t.n)), v = (a, i) => V(a[i * 3], a[i * 3 + 1], a[i * 3 + 2]); this.open = true; this.P = []; this.U = []; this.St = []; this.segs = []; const W = [], G = []; let start = 0;
    t.segs.forEach(([a, b], k) => { const i0 = this.P.length; for (let i = a; i < b; i++) { if (i === t.start) start = this.P.length; const e = i + 1 < b ? i + 1 : i, A = v(p, i), B = v(p, e), m = e === i || t.styles[st[i]] === 'air' ? 1 : Math.max(1, Math.round(len(sub(B, A)))); for (let q = 0; q < m; q++) { const h = q / m; this.P.push(mixv(A, B, h)); this.U.push(norm(mixv(norm(v(u, i)), norm(v(u, e)), h))); W.push(lerp(w[i], w[e], h)); this.St.push(t.styles[st[i]]); G.push(k); } } this.segs.push({ k, i0, i1: this.P.length }); });
    const n = this.n = this.P.length; this.W = new Float32Array(W); this.G = new Uint8Array(G); this.S = new Float32Array(n + 1); for (let i = 1; i < n; i++) this.S[i] = this.S[i - 1] + (G[i] === G[i - 1] ? len(sub(this.P[i], this.P[i - 1])) : 0); const s0 = this.S[start]; for (let i = 0; i < n; i++) this.S[i] -= s0; this.S[n] = this.S[n - 1] + 1; this.len = 1e6; this.goal = t.goal; this.end = this.S[n - 1];
    const E = i => this.segs[G[i]]; this.T = this.P.map((_, i) => norm(sub(this.P[Math.min(i + 1, E(i).i1 - 1)], this.P[Math.max(i - 1, E(i).i0)]))); this.R = this.T.map((t, i) => norm(cross(t, this.U[i]))); this.U = this.U.map((_, i) => cross(this.R[i], this.T[i])); this.O = new Float32Array(n); this.C = new Float32Array(n); for (const g of this.segs) { g.s0 = this.S[g.i0]; g.s1 = this.S[g.i1 - 1]; this.line(g.i0, g.i1); }
    // the short ways, off the course: where each leaves and comes back, and a line with a width
    this.cuts = (t.cuts || []).map(c => { const P = c.p.map(q => V(q[0], q[1], q[2])), S = [0]; for (let i = 1; i < P.length; i++) S.push(S[i - 1] + len(sub(P[i], P[i - 1]))); return { ...c, P, S, W: c.p.map(q => q[3]), len: S[P.length - 1] }; });
    this.doors = (t.doors || []).map(d => new Door(d));   // doors[k] leads out of place k
  }
  part(s) { return this.segs[this.G[this.idx(s)]]; }
  // where on a short way: how far along, how far beside it, how high above it
  beside(c, p) { let b = null; for (let i = 0; i + 1 < c.P.length; i++) { const A = c.P[i], d = sub(c.P[i + 1], A), L = c.S[i + 1] - c.S[i], t = norm(d), e = sub(p, A), al = clamp(dot(e, t), 0, L), r = norm(cross(t, V(0, 1, 0))), q = sub(e, mul(t, al)), D = len(q); if (!b || D < b.d) b = { d: D, s: c.S[i] + al, lat: dot(q, r), h: q.y, w: lerp(c.W[i], c.W[i + 1], al / (L || 1)), t }; } return b; }
  mod(s) { return this.open ? s : ((s % this.len) + this.len) % this.len; }
  // where one stretch of the course was laid straight on to the next, there is only a point at each end: put the points between them in
  fill() { const P = [], U = [], W = [], St = [], n = this.n; for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = this.P[i], b = this.P[j], m = Math.max(1, Math.round(len(sub(b, a)))); for (let q = 0; q < (this.St[i] === 'air' ? 1 : m); q++) { const k = q / m; P.push(mixv(a, b, k)); U.push(norm(mixv(this.U[i], this.U[j], k))); W.push(lerp(this.W[i], this.W[j], k)); St.push(this.St[i]); } } this.P = P; this.U = U; this.W = new Float32Array(W); this.St = St; this.n = P.length; }
  idx(s) { if (this.open) { let a = 0, b = this.n; while (b - a > 1) { const m = a + b >> 1; if (this.S[m] <= s) a = m; else b = m; } return a; } s = ((s % this.len) + this.len) % this.len; let a = 0, b = this.n; while (b - a > 1) { const m = a + b >> 1; if (this.S[m] <= s) a = m; else b = m; } return a; }
  at(s, from) {
    if (this.open && from !== undefined) { const g = this.segs[this.G[from]], D = this.doors[g.k]; if (D && s > g.s1) { const a = this.at(s, this.segs[g.k + 1].i0); a.p = D.move(a.p, -1); for (const e of ['t', 'u', 'r']) a[e] = D.turn(a[e], -1); return a; } }   // on through the opening, as it looks from this side
    if (this.open) { const g = from === undefined ? null : this.segs[this.G[from]], lo = g ? g.s0 : this.S[0], hi = g ? g.s1 : this.end, q = clamp(s, lo, hi), i = g ? clamp(this.idx(q), g.i0, g.i1 - 1) : this.idx(q), j = i + 1 < this.segs[this.G[i]].i1 ? i + 1 : i, k = clamp((q - this.S[i]) / (this.S[j] - this.S[i] || 1), 0, 1), t = norm(mixv(this.T[i], this.T[j], k)); return { i, p: add(mixv(this.P[i], this.P[j], k), t, s - q), t, u: norm(mixv(this.U[i], this.U[j], k)), r: norm(mixv(this.R[i], this.R[j], k)), w: lerp(this.W[i], this.W[j], k), o: lerp(this.O[i], this.O[j], k), st: this.St[i] }; }
    s = ((s % this.len) + this.len) % this.len; const i = this.idx(s), j = (i + 1) % this.n, k = (s - this.S[i]) / (this.S[i + 1] - this.S[i] || 1); return { i, p: mixv(this.P[i], this.P[j], k), t: norm(mixv(this.T[i], this.T[j], k)), u: norm(mixv(this.U[i], this.U[j], k)), r: norm(mixv(this.R[i], this.R[j], k)), w: lerp(this.W[i], this.W[j], k), o: lerp(this.O[i], this.O[j], k), st: this.St[i] }; }
  // nearest place on the course, looking only a little way back and ahead of where we were
  find(p, hint, back = 26, fwd = 42) {
    const n = this.n; let bi = -1, bd = 1e9; const all = hint === undefined || hint < 0, a = all ? 0 : -back, b = all ? n : fwd;
    for (let k = a; k < b; k++) { let i = (all ? 0 : hint) + k; if (this.open) { if (i < 0 || i >= n) continue; } else i = (i % n + n) % n; const q = this.P[i], dx = p.x - q.x, dy = p.y - q.y, dz = p.z - q.z, d = dx * dx + dy * dy * 1.6 + dz * dz + (all ? 0 : Math.abs(k) * .02); if (d < bd) { bd = d; bi = i; } }
    const q = this.P[bi], t = this.T[bi], d = sub(p, q), al = clamp(dot(d, t), -1.2, 1.2); return { i: bi, s: this.mod(this.S[bi] + al), lat: dot(d, this.R[bi]), h: dot(d, this.U[bi]), d: Math.sqrt(bd), w: this.W[bi], st: this.St[bi] };
  }
  line(i0, i1) {
    if (this.open) {   // the same with two loose ends
      const n = i1 - i0, k = 4, m = Math.max(2, Math.ceil(n / k)), O = new Float32Array(m), ix = i => i0 + Math.min(n - 1, i * k), lim = i => Math.max(.2, this.W[ix(i)] / 2 - 1.9), pos = (i, o) => add(this.P[ix(i)], this.R[ix(i)], o); for (let it = 0; it < 900; it++) for (let i = 1; i < m - 1; i++) { const md = mixv(pos(i - 1, O[i - 1]), pos(i + 1, O[i + 1]), .5), w = dot(sub(md, this.P[ix(i)]), this.R[ix(i)]); O[i] = clamp(lerp(O[i], w, .55), -lim(i), lim(i)); }
      for (let i = 0; i < n; i++) { const a = Math.min(m - 1, Math.floor(i / k)), b = Math.min(m - 1, a + 1); this.O[i0 + i] = lerp(O[a], O[b], (i % k) / k); } const q = i => { i = clamp(i, i0, i1 - 1); return add(this.P[i], this.R[i], this.O[i]); }; for (let i = i0 + 1; i < i1 - 1; i++) { const a = q(i - 5), b = q(i), c = q(i + 5), d1 = norm(sub(b, a)), d2 = norm(sub(c, b)), r = this.R[i]; this.C[i] = (dot(d2, r) - dot(d1, r)) / (len(sub(c, a)) / 2 || 1); } return;
    } for (const _ of this.pull());
  }
  // pull a string tight inside the road; it cuts the corners the way a driver would
  *pull() {
    const n = this.n, k = 4, m = Math.floor(n / k), O = new Float32Array(m), lim = i => Math.max(.2, this.W[i * k] / 2 - 1.9), pos = (i, o) => add(this.P[i * k], this.R[i * k], o);
    for (let it = 0; it < 900; it++) { if (it % 60 === 59) yield; for (let i = 0; i < m; i++) { const a = (i + m - 1) % m, b = (i + 1) % m, A = pos(a, O[a]), B = pos(b, O[b]), md = mixv(A, B, .5), w = dot(sub(md, this.P[i * k]), this.R[i * k]); O[i] = clamp(lerp(O[i], w, .55), -lim(i), lim(i)); } }
    yield; this.O = new Float32Array(n); for (let i = 0; i < n; i++) { const a = Math.floor(i / k) % m, b = (a + 1) % m; this.O[i] = lerp(O[a], O[b], (i % k) / k); }
    this.C = new Float32Array(n); const q = i => { i = (i % n + n) % n; return add(this.P[i], this.R[i], this.O[i]); }; for (let i = 0; i < n; i++) { const a = q(i - 5), b = q(i), c = q(i + 5), d1 = norm(sub(b, a)), d2 = norm(sub(c, b)), r = this.R[i]; this.C[i] = (dot(d2, r) - dot(d1, r)) / (len(sub(c, a)) / 2 || 1); }   // signed curvature, + is right
  }
}
