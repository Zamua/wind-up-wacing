// The course through a room: a closed line with a width, an up and a racing line.
import { V, add, sub, dot, cross, len, norm, lerp, mixv, clamp } from './math.js';
export class Track {
  constructor(J, buf) {
    this.name = J.name; const t = J.track; let n = this.n = t.n; const f = o => new Float32Array(buf.slice(o, o + n * 12)), v = (a, i) => V(a[i * 3], a[i * 3 + 1], a[i * 3 + 2]), p = f(t.p), u = f(t.u); this.P = []; this.U = []; for (let i = 0; i < n; i++) { this.P.push(v(p, i)); this.U.push(norm(v(u, i))); }
    this.W = new Float32Array(buf.slice(t.w, t.w + n * 4)); const st = new Uint8Array(buf.slice(t.st, t.st + n)); this.St = Array.from(st, i => t.styles[i]); this.fill(); n = this.n; this.S = new Float32Array(n + 1); for (let i = 0; i < n; i++) this.S[i + 1] = this.S[i] + len(sub(this.P[(i + 1) % n], this.P[i])); this.len = this.S[n];
    this.T = this.P.map((_, i) => norm(sub(this.P[(i + 1) % n], this.P[(i + n - 1) % n]))); this.R = this.T.map((t, i) => norm(cross(t, this.U[i]))); this.U = this.U.map((u, i) => cross(this.R[i], this.T[i])); this.line();
  }
  // where one stretch of the course was laid straight on to the next, there is only a point at each end: put the points between them in
  fill() { const P = [], U = [], W = [], St = [], n = this.n; for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = this.P[i], b = this.P[j], m = Math.max(1, Math.round(len(sub(b, a)))); for (let q = 0; q < (this.St[i] === 'air' ? 1 : m); q++) { const k = q / m; P.push(mixv(a, b, k)); U.push(norm(mixv(this.U[i], this.U[j], k))); W.push(lerp(this.W[i], this.W[j], k)); St.push(this.St[i]); } } this.P = P; this.U = U; this.W = new Float32Array(W); this.St = St; this.n = P.length; }
  idx(s) { s = ((s % this.len) + this.len) % this.len; let a = 0, b = this.n; while (b - a > 1) { const m = a + b >> 1; if (this.S[m] <= s) a = m; else b = m; } return a; }
  at(s) { s = ((s % this.len) + this.len) % this.len; const i = this.idx(s), j = (i + 1) % this.n, k = (s - this.S[i]) / (this.S[i + 1] - this.S[i] || 1); return { i, p: mixv(this.P[i], this.P[j], k), t: norm(mixv(this.T[i], this.T[j], k)), u: norm(mixv(this.U[i], this.U[j], k)), r: norm(mixv(this.R[i], this.R[j], k)), w: lerp(this.W[i], this.W[j], k), o: lerp(this.O[i], this.O[j], k), st: this.St[i] }; }
  // nearest place on the course, looking only a little way back and ahead of where we were
  find(p, hint, back = 26, fwd = 42) {
    const n = this.n; let bi = -1, bd = 1e9; const all = hint === undefined || hint < 0, a = all ? 0 : -back, b = all ? n : fwd;
    for (let k = a; k < b; k++) { const i = (((all ? 0 : hint) + k) % n + n) % n, q = this.P[i], dx = p.x - q.x, dy = p.y - q.y, dz = p.z - q.z, d = dx * dx + dy * dy * 1.6 + dz * dz + (all ? 0 : Math.abs(k) * .02); if (d < bd) { bd = d; bi = i; } }
    const q = this.P[bi], t = this.T[bi], d = sub(p, q), al = clamp(dot(d, t), -1.2, 1.2); return { i: bi, s: ((this.S[bi] + al) % this.len + this.len) % this.len, lat: dot(d, this.R[bi]), h: dot(d, this.U[bi]), d: Math.sqrt(bd), w: this.W[bi], st: this.St[bi] };
  }
  line() {   // pull a string tight inside the road; it cuts the corners the way a driver would
    const n = this.n, k = 4, m = Math.floor(n / k), O = new Float32Array(m), lim = i => Math.max(.2, this.W[i * k] / 2 - 1.9), pos = (i, o) => add(this.P[i * k], this.R[i * k], o);
    for (let it = 0; it < 900; it++) for (let i = 0; i < m; i++) { const a = (i + m - 1) % m, b = (i + 1) % m, A = pos(a, O[a]), B = pos(b, O[b]), md = mixv(A, B, .5), w = dot(sub(md, this.P[i * k]), this.R[i * k]); O[i] = clamp(lerp(O[i], w, .55), -lim(i), lim(i)); }
    this.O = new Float32Array(n); for (let i = 0; i < n; i++) { const a = Math.floor(i / k) % m, b = (a + 1) % m; this.O[i] = lerp(O[a], O[b], (i % k) / k); }
    this.C = new Float32Array(n); const q = i => { i = (i % n + n) % n; return add(this.P[i], this.R[i], this.O[i]); }; for (let i = 0; i < n; i++) { const a = q(i - 5), b = q(i), c = q(i + 5), d1 = norm(sub(b, a)), d2 = norm(sub(c, b)), r = this.R[i]; this.C[i] = (dot(d2, r) - dot(d1, r)) / (len(sub(c, a)) / 2 || 1); }   // signed curvature, + is right
  }
}
