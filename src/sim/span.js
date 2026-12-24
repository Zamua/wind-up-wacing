// A length of toy track that somebody taped to the edge of a table and propped up with a tower of blocks. Knock the tower over and the loose end comes down: from then on it is a way up, for everybody.
// Track is soft: each bit of it falls by itself until it lies where it will stay, so what stands on it falls along. Every machine works this out alone, from the moment it began.
import { V, clamp } from './math.js'; import { G } from './car.js';
export const RIM = 1.25;
export class Span {
  // at: where it is taped down, h: which way it leaves (0 = +x, a quarter turn = +z), legs: [length, turn] one after the other, round: how softly it bends at the top and at the foot, w: half its width
  constructor(w, { at, h, legs, round = 15, w: W = 4.8, bank = .2, blocks = 12 }) {
    this.w = w; this.W = W; this.at = at; this.t0 = null; this.S = []; let x = at.x, z = at.z, a = h, s = 0; const run = this.run = legs.reduce((q, l) => q + l[0], 0), top = at.y, m = top / (run - round), add = k => { const f = s < round ? m * s * s / 2 / round : s < run - round ? m * (s - round / 2) : top - m * (run - s) ** 2 / 2 / round; this.S.push({ x, z, a, s, fall: Math.min(f, top - .05), k, b: 0 }); };
    for (const [l, turn] of legs) { const n = Math.max(2, Math.round(l / 1.6)); for (let i = 0; i < n; i++) { add(turn / l); a += turn / n / 2; x += Math.cos(a) * l / n; z += Math.sin(a) * l / n; a += turn / n / 2; s += l / n; } } add(0); const S = this.S, big = Math.max(...S.map(q => Math.abs(q.k))) || 1;
    S.forEach((q, i) => { let b = 0, n = 0; for (let j = Math.max(0, i - 4); j <= Math.min(S.length - 1, i + 4); j++) { b += S[j].k / big; n++; } q.b = bank * b / n * clamp((top - q.fall) / 8, 0, 1); }); this.foot = S[S.length - 1]; const tw = S[S.length - 3]; this.tower = V(tw.x, 0, tw.z);
    this.low = this.mesh(1e9, q => top - q.fall < 5, 1); this.high = this.mesh(1e9, q => top - q.fall >= 5, 1); this.flat = null; this.gate = new Set(); w.w.step(); this.blocks = Array.from({ length: blocks }, (_, i) => w.prop({ k: 'block', p: [tw.x + Math.sin(i * 7.3) * .16, i * 3.2 - .02 + .02 * (i > 0), tw.z + Math.cos(i * 5.1) * .16], r: tw.a + Math.sin(i * 3.7) * .16 })); for (const o of this.blocks) o.b.collider(0).setMass(.045);   // hollow ones: they fly, but they do not shake a cake off
  }
  // a place on it. lat: to the right of its middle, up: above it, t: seconds since it began to fall
  put(o, q, lat, up, t) { const d = Math.min(q.fall, G / 2 * t * t), k = q.fall > .01 ? d / q.fall : 0, b = q.b * k; o.x = q.x - Math.sin(q.a) * lat; o.z = q.z + Math.cos(q.a) * lat; o.y = this.at.y - d + .07 + up - Math.sin(b) * lat; return o; }
  mesh(t, only, over = 0) { const S = this.S, R = this.w.R, P = [], I = [], W = this.W, v = V(); let n = -1; const on = S.map(only), use = S.map((_, i) => on[i] || over && on[i + 1]); S.forEach((q, i) => { if (!use[i]) { n = -1; return; } const b = P.length / 3; for (const [l, u] of [[-W, RIM], [-W, 0], [W, 0], [W, RIM]]) { this.put(v, q, l, u, t); P.push(v.x, v.y, v.z); } if (n >= 0) for (let k = 0; k < 3; k++) I.push(n + k, b + k, n + k + 1, b + k, b + k + 1, n + k + 1); n = b; }); return this.w.fixed(R.ColliderDesc.trimesh(new Float32Array(P), new Uint32Array(I), R.TriMeshFlags.FIX_INTERNAL_EDGES), 'plastic'); }
  // where on it is this place, if at all
  over(p, wide = this.W) { let b = null, bd = 9; for (const q of this.S) { const dx = p.x - q.x, dz = p.z - q.z, along = Math.abs(dx * Math.cos(q.a) + dz * Math.sin(q.a)); if (along < bd && Math.abs(dz * Math.cos(q.a) - dx * Math.sin(q.a)) < wide) { bd = along; b = q; } } return bd < 1.6 ? b : null; }
  // the room was looked at with the way open; now it is closed until somebody opens it
  shut(g) { this.g = g; for (let a = 0; a < g.n; a++) { const q = this.over(g.pos(a), this.W + .3); if (q && Math.abs(g.Y[a] - (this.at.y - q.fall)) < 1.6 && q.s > 2.5) this.gate.add(a); } g.lock(this.gate); this.low.setEnabled(false); this.high.setEnabled(false); this.flat = this.mesh(0, () => true); this.w.w.step(); }
  // is somebody on it, or by the tower, where the map of the open way has a hole?
  mind(p) { return !!this.over(p, this.W + 3.5); }
  // has the tower gone from under it?
  fallen() { if (this.gone_) return true; const T = this.tower; let k = 0; for (const o of this.blocks) { const p = o.b.translation(); if (Math.hypot(p.x - T.x, p.z - T.z) > 1.5) k++; } const p = this.blocks[this.blocks.length - 1].b.translation(); return this.gone_ = k >= 2 || p.y < this.at.y - 3.6; }
  drop(t) { if (this.t0 !== null) return; this.t0 = this.w.t - t; this.w.w.removeCollider(this.flat, true); this.flat = null; this.high.setEnabled(true); this.g.unlock(); if (!this.fallen()) this.blocks.forEach((o, i) => { const a = i * 2.4; o.b.applyImpulse(V(Math.cos(a) * 1.6, .4, Math.sin(a) * 1.6), true); o.b.applyTorqueImpulse(V(Math.sin(a), .5, Math.cos(a)), true); }); this.gone_ = true; }
  // the foot of it only becomes solid once it has come down and nobody stands there
  tick() { if (this.t0 === null || this.low.isEnabled()) return; const t = this.w.t - this.t0; if (t < Math.sqrt(2 * this.at.y / G)) return; if (t < 6) for (const c of this.w.cars) if (c.p && c.p.y < 7) { const q = this.over(c.p, this.W + 2); if (q && this.at.y - q.fall < 5.5) return; } this.low.setEnabled(true); }
  age() { return this.t0 === null ? 0 : this.w.t - this.t0; }
}
