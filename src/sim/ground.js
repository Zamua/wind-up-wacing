// Where a toy car can drive when nobody laid a course for it: every flat enough place in a room, floor, tables and ramps, and how to get from one to the other.
import { V, clamp } from './math.js';
const SOLID = (1 << 16) | 4, D8 = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]];
export class Ground {
  // skip(x, y, z): places to leave out, such as the inside of a loop. rail(p): high places that do not let a car go over their edge
  constructor(w, { cell = 2, top = 60, wide = 1.85, from, skip = () => false, rail = () => false } = {}) {
    const R = w.R, B = w.J.bounds, ray = new R.Ray(V(), V(0, -1, 0)), up = new R.Ray(V(), V(0, 1, 0)), S = [];
    this.w = w; this.c = cell; this.x0 = B[0]; this.z0 = -B[3]; const nx = this.nx = Math.ceil((B[1] - B[0]) / cell), nz = this.nz = Math.ceil((B[3] - B[2]) / cell); this.col = Array.from({ length: nx * nz }, () => []);
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) {
      const x = this.x0 + (i + .5) * cell, z = this.z0 + (j + .5) * cell; let y = top; for (let k = 0; k < 12 && y > -1; k++) {
        ray.origin = V(x, y, z); const h = w.w.castRayAndGetNormal(ray, y + 3, true, undefined, SOLID); if (!h) break; const at = y - h.timeOfImpact; y = at - .25; if (h.normal.y < .74 || at < -.6) continue;
        up.origin = V(x, at + .35, z); const o = w.w.castRay(up, 2.3, true, undefined, SOLID); if (o || skip(x, at, z)) continue; this.col[j * nx + i].push(S.length); S.push([x, at, z, i, j]);
      }
    }
    const n = this.n = S.length; this.X = new Float32Array(n); this.Y = new Float32Array(n); this.Z = new Float32Array(n); S.forEach((s, i) => { this.X[i] = s[0]; this.Y[i] = s[1]; this.Z[i] = s[2]; });
    // neighbours at about the same height; a way down over an edge is another kind of link
    this.L = new Int32Array(n * 8).fill(-1); this.open = new Uint8Array(n); const near = (i, j, y, d) => { if (i < 0 || j < 0 || i >= nx || j >= nz) return -1; let b = -1, bd = d; for (const q of this.col[j * nx + i]) { const e = Math.abs(this.Y[q] - y); if (e < bd) { bd = e; b = q; } } return b; };
    S.forEach((s, a) => { let k = 0; D8.forEach(([dx, dz], d) => { const b = near(s[3] + dx, s[4] + dz, s[1], (dx && dz ? 1.45 : 1.1) * cell * .66); this.L[a * 8 + d] = b; }); });
    // something thin may stand between two places (the leg of a table, the rim of a track), or there is a step that is too high for wheels
    const side = new R.Ray(V(), V()), cut = (a, d) => { const b = this.L[a * 8 + d]; if (b < 0) return; this.L[a * 8 + d] = -1; const e = (d + 4) % 8; if (this.L[b * 8 + e] === a) this.L[b * 8 + e] = -1; }, top_ = (x, y, z) => { ray.origin = V(x, y + 1, z); const h = w.w.castRay(ray, 3, true, undefined, SOLID); return h ? y + 1 - h.timeOfImpact : -99; };
    for (let a = 0; a < n; a++) for (let d = 0; d < 4; d++) { const b = this.L[a * 8 + d]; if (b < 0) continue; const x = this.X[a], y = this.Y[a], z = this.Z[a], dx = this.X[b] - x, dy = this.Y[b] - y, dz = this.Z[b] - z; side.dir = V(dx, dy, dz); let bad = false; for (const h of [.45, 1.1]) { side.origin = V(x, y + h, z); if (w.w.castRay(side, 1, true, undefined, SOLID)) { bad = true; break; } } if (!bad && Math.abs(dy) > .25) { let l = y; for (let k = 1; k <= 5 && !bad; k++) { const t = k < 5 ? top_(x + dx * k / 5, y + dy * k / 5, z + dz * k / 5) : this.Y[b]; if (Math.abs(t - l) > .5) bad = true; l = t; } } if (bad) cut(a, d); }
    // and a car has a width: where something solid comes closer than that to the middle of a place, it is no place
    const L0 = this.L.slice(); for (let a = 0; a < n; a++) { let k = 0; for (let d = 0; d < 8; d++) if (this.L[a * 8 + d] >= 0) k++; if (k === 8) continue; side.origin = V(this.X[a], this.Y[a] + 1.4, this.Z[a]); for (let d = 0; d < 8; d++) { const [i, j] = D8[d], l = 1 / Math.hypot(i, j); const b = L0[a * 8 + d], c = L0[a * 8 + (d + 4) % 8], up = b >= 0 ? this.Y[b] - this.Y[a] : c >= 0 ? this.Y[a] - this.Y[c] : 0; side.dir = V(i * l, up * l / cell, j * l); if (w.w.castRay(side, wide, true, undefined, SOLID)) { for (let e = 0; e < 8; e++) cut(a, e); break; } } }
    for (let a = 0; a < n; a++) { let k = 0; for (let d = 0; d < 8; d++) if (this.L[a * 8 + d] >= 0) k++; this.open[a] = k; }
    // room to every side, in units
    this.room = new Float32Array(n).fill(99); let q = []; for (let a = 0; a < n; a++) if (this.open[a] < 8) { this.room[a] = 0; q.push(a); } while (q.length) { const N = []; for (const a of q) for (let d = 0; d < 8; d++) { const b = this.L[a * 8 + d]; if (b < 0) continue; const r = this.room[a] + (d & 1 ? 1.41 : 1) * cell; if (r < this.room[b] - .01) { this.room[b] = r; N.push(b); } } q = N; }
    // what can be reached at all
    const st = from.map(p => this.near(p)).filter(a => a >= 0); this.ok = new Uint8Array(n); for (const a of st) this.ok[a] = 1; while (st.length) { const a = st.pop(); for (let d = 0; d < 8; d++) { const b = this.L[a * 8 + d]; if (b >= 0 && !this.ok[b]) { this.ok[b] = 1; st.push(b); } } }
    // over the edge: straight on from a place a few steps before the rim, to the ground a car's jump further out
    this.J = new Map(); for (let a = 0; a < n; a++) if (this.ok[a] && this.Y[a] > 6 && this.open[a] < 8 && !rail(this.pos(a))) for (let d = 0; d < 8; d++) {
      if (this.L[a * 8 + d] >= 0) continue; const [dx, dz] = D8[d], l = Math.hypot(dx, dz), b = this.near(V(this.X[a] + dx / l * 17, 0, this.Z[a] + dz / l * 17), 3); if (b < 0 || !this.ok[b] || this.Y[b] > this.Y[a] - 6 || this.room[b] < 5 || this.blocked(a, b)) continue;
      let q = a, clear = true; for (let k = 0; k < 4 && clear; k++) { q = this.L[q * 8 + (d + 4) % 8]; if (q < 0) clear = false; } if (!clear || this.room[q] < 4) continue; const o = this.J.get(q); if (o === undefined || this.room[b] > this.room[o]) this.J.set(q, b);
    }
    this.back(); this.rev = null; this.F = new Map();
  }
  // some places are only there once something has happened. Locked, nobody finds them and no way goes over them; ver tells whoever keeps ways that they are old
  lock(S) { const K = this.kept = { L: this.L.slice(), ok: this.ok.slice(), J: this.J }; for (const a of S) { this.ok[a] = 0; for (let d = 0; d < 8; d++) { const b = this.L[a * 8 + d]; this.L[a * 8 + d] = -1; if (b >= 0) this.L[b * 8 + (d + 4) % 8] = -1; } } this.J = new Map([...K.J].filter(([a, b]) => !S.has(a) && !S.has(b))); this.back(); this.gate = S; }
  unlock() { const K = this.kept; if (!K) return; this.kept = null; this.L = K.L; this.ok = K.ok; this.J = K.J; this.back(); this.ver = (this.ver | 0) + 1; }
  back() { this.JR = new Map(); for (const [a, b] of this.J) { if (!this.JR.has(b)) this.JR.set(b, []); this.JR.get(b).push(a); } }
  blocked(a, b) { const R = this.w.R, y = this.Y[a] + 1.2, d = V(this.X[b] - this.X[a], 0, this.Z[b] - this.Z[a]), dl = Math.hypot(d.x, d.z); for (const l of [3.6, 6]) if (this.w.w.castRay(new R.Ray(V(this.X[a] + d.x / dl * l, y, this.Z[a] + d.z / dl * l), V(0, -1, 0)), 6.5, true, undefined, SOLID)) return true;   // something stands there, it is no edge
    const low = this.w.w.castRay(new R.Ray(V(this.X[a], y - .85, this.Z[a]), d), .35, true, undefined, SOLID), h = low || this.w.w.castRay(new R.Ray(V(this.X[a], y, this.Z[a]), d), 1.25, true, undefined, SOLID); if (h) return true; const g = this.w.w.castRay(new R.Ray(V(this.X[b], y, this.Z[b]), V(0, -1, 0)), 80, true, undefined, SOLID); return !g || Math.abs(y - g.timeOfImpact - this.Y[b]) > 1; }
  near(p, tol = 2.6, rad = 3) { const i = Math.floor((p.x - this.x0) / this.c), j = Math.floor((p.z - this.z0) / this.c); let b = -1, bd = 1e9; for (let r = 0; r <= rad && b < 0; r++) for (let a = -r; a <= r; a++) for (let c = -r; c <= r; c++) { if (Math.max(Math.abs(a), Math.abs(c)) !== r) continue; const x = i + a, z = j + c; if (x < 0 || z < 0 || x >= this.nx || z >= this.nz) continue; for (const q of this.col[z * this.nx + x]) { const dy = Math.abs(this.Y[q] - p.y); if (dy > tol && !(this.Y[q] < p.y && dy < 60 && tol > 50) || this.ok && !this.ok[q]) continue; const d = (this.X[q] - p.x) ** 2 + (this.Z[q] - p.z) ** 2 + dy * dy * 2; if (d < bd) { bd = d; b = q; } } } return b; }
  below(p) { let b = -1, by = -1e9; const i = Math.floor((p.x - this.x0) / this.c), j = Math.floor((p.z - this.z0) / this.c); if (i < 0 || j < 0 || i >= this.nx || j >= this.nz) return -1; for (const q of this.col[j * this.nx + i]) if (this.Y[q] <= p.y + 1.5 && this.Y[q] > by) { by = this.Y[q]; b = q; } return b; }
  // every place within so many steps
  around(a, k) { const S = new Set([a]); let q = [a]; while (k--) { const N = []; for (const b of q) for (let d = 0; d < 8; d++) { const e = this.L[b * 8 + d]; if (e >= 0 && !S.has(e)) { S.add(e); N.push(e); } } q = N; } return S; }
  pos(a) { return V(this.X[a], this.Y[a], this.Z[a]); }
  // how far everywhere is from here (seconds at full speed, about). jump: may it go over an edge. wide: how much room it needs
  field(goal, o) { const g = this.fieldBit(goal, o); let r; while (!(r = g.next()).done); return r.value; }
  // the same in small bites, so that nobody sees the picture stop: next() until done
  *fieldBit(goal, { jump = true, wide = 0, flat = false, bite = 1500 } = {}) {
    const n = this.n, D = new Float64Array(n).fill(1e9), H = [], c = this.c, push = (d, a) => { let i = H.length; H.push([d, a]); while (i) { const p = i - 1 >> 1; if (H[p][0] <= d) break; H[i] = H[p]; i = p; } H[i] = [d, a]; }, pop = () => { const t = H[0], l = H.pop(); if (H.length) { let i = 0; for (; ;) { let k = i * 2 + 1; if (k >= H.length) break; if (k + 1 < H.length && H[k + 1][0] < H[k][0]) k++; if (H[k][0] >= l[0]) break; H[i] = H[k]; i = k; } H[i] = l; } return t; };
    for (const g of Array.isArray(goal) ? goal : [goal]) if (g >= 0) { D[g] = 0; push(0, g); } if (!H.length) return D; const X = this.X, Z = this.Z, Y = this.Y; let eaten = 0; while (H.length) {
      if (++eaten % bite === 0) yield; const [d, a] = pop(); if (d > D[a]) continue; for (let k = 0; k < 8; k++) { const b = this.L[a * 8 + k]; if (b < 0 || this.room[b] < wide || flat && Y[b] > 4) continue; const e = d + (k & 1 ? 1.41 : 1) * c * (1 + 30 / (1.5 + this.room[b] * this.room[b])); if (e < D[b]) { D[b] = e; push(e, b); } }
      if (jump) for (const b of this.JR.get(a) || []) { const e = d + 34; if (e < D[b]) { D[b] = e; push(e, b); } }
    } return D;
  }
  // the next steps downhill towards the goal of a field
  way(D, a, far = 44) { const O = []; let l = 0; while (a >= 0 && l < far) { let b = -1, bd = D[a]; for (let k = 0; k < 8; k++) { const q = this.L[a * 8 + k]; if (q >= 0 && D[q] < bd) { bd = D[q]; b = q; } } const j = this.J.get(a); if (j !== undefined && D[j] + 34 < bd + .01 && D[j] < bd - 20) { O.push({ a: j, p: this.pos(j), hop: true }); break; } if (b < 0) break; l += Math.hypot(this.X[b] - this.X[a], this.Z[b] - this.Z[a]); a = b; O.push({ a, p: this.pos(a) }); } return O; }
}
