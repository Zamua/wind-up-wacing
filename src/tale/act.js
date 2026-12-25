// How everybody in the story moves: numbers on springs, and scenes written down as a list of things to wait for.
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, ease = k => k * k * (3 - 2 * k), turn = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
const TAU = Math.PI * 2;
// [how quick, how firm]. Nothing at all: goes where it is told at once
export const CAR = { up: [8, .75], low: [6, .8], brow: [5, .8], gx: [3.2, .85], gy: [3.6, .85], glow: [4, 1], core: [5, .8], bob: [3.4, .26], pitch: [2.9, .30], roll: [2.9, .26], sq: [4.2, .30], winkL: [8, .8], winkR: [8, .8], p0: [7, 1], p1: [7, 1], p2: [7, 1], p3: [9, 1], vib: [6, 1], beam: [4, 1] };
export const FACE = { up: .06, low: .12, brow: 0, gx: 0, gy: 0, glow: 1, core: .48, bob: 0, pitch: 0, roll: 0, sq: 0, winkL: 0, winkR: 0, p0: 0, p1: 0, p2: 0, p3: 0, vib: 0, beam: 1 };
const HAND = {}; for (const h of 'rl') Object.assign(HAND, { [h + 'x']: [3.0, .72], [h + 'y']: [3.0, .72], [h + 'z']: [3.0, .72], [h + 'a']: [3.2, .78], [h + 'b']: [3.2, .78], [h + 't']: [0, 0], [h + 'h']: [0, 0], [h + 'g']: [5, .9] });
export const PUP = { up: [1.9, .26], fx: [1.7, .42], sx: [1.7, .38], hy: [2.4, .55], hp: [2.4, .5], hr: [2.4, .42], gx: [6, .9], gy: [6, .9], lid: [8, .95], brow: [5, .8], bl: [5, .7], smile: [4, .95], mo: [6, .9], lidA: [2.8, .40], crank: [0, 0], ox: [4, .9], oz: [4, .9], oy: [0, 0], bt: [4.2, .28], bs: [6, 1], show: [0, 0], fill: [0, 0], cl: [3.4, .95], cq: [0, 0], ...HAND };
export class Act {
  constructor(spr, base) { this.spr = spr; this.v = { ...base }; this.g = { ...base }; this.d = {}; for (const k in spr) this.d[k] = 0; this.q = []; this.blinkT = 1 + Math.random() * 3; this.t = 0; }
  set(o) { Object.assign(this.g, o); return this; }
  hit(o) { for (const k in o) this.d[k] = (this.d[k] || 0) + o[k]; return this; }
  snap(o) { if (o) this.set(o); for (const k in this.g) { this.v[k] = this.g[k]; this.d[k] = 0; } return this; }   // at once, for a cut
  in(s, f) { this.q.push([this.t + s, f]); return this; }   // a little later: numbers, or something to do
  tick(dt) {
    this.t += dt; if (this.q.length) { const due = this.q.filter(q => q[0] <= this.t).sort((a, b) => a[0] - b[0]); if (due.length) { this.q = this.q.filter(q => q[0] > this.t); for (const [, f] of due) typeof f === 'function' ? f(this) : this.set(f); } }
    const n = Math.max(1, Math.ceil(dt * 240)), h = dt / n, { v, g, d, spr } = this; for (const k in spr) { const [fr, z] = spr[k]; if (g[k] === undefined) continue; if (v[k] === undefined) v[k] = g[k]; if (!fr) { v[k] = g[k]; continue; } const w = TAU * fr; for (let i = 0; i < n; i++) { d[k] += (w * w * (g[k] - v[k]) - 2 * z * w * d[k]) * h; v[k] += d[k] * h; } }
    if ((this.blinkT -= dt) < 0) { this.blinkT = 2 + Math.random() * 3.5; this.bl = .11; } if (this.bl > 0) this.bl -= dt; return v;
  }
  get blink() { return this.bl > 0; }
}
// A scene is a generator. It yields seconds, something that must come true, or a promise. When the scene is skipped, seconds pass at once and only what is marked must still come true.
export class Play {
  constructor() { this.st = []; this.w = 0; this.fast = false; }
  run(g) { this.st = [g]; this.w = 0; this.f = null; this.next(); return this; }
  get on() { return this.st.length > 0; } stop() { this.st = []; this.f = null; this.w = 0; }
  next(v) { let guard = 0; while (this.st.length && guard++ < 4000) { const { value, done } = this.st[this.st.length - 1].next(v); v = undefined; if (done) { this.st.pop(); v = value; continue; } if (typeof value === 'number') { if (this.fast) continue; this.w += value; if (this.w > 0) return; continue; } if (typeof value === 'function') { this.f = value; if (this.check()) continue; return; } if (value && value.then) { let ok = 0, er = null; value.then(() => ok = 1, e => { er = e; ok = 2; }); this.f = () => { if (ok === 2) throw er; return ok; }; this.f.must = true; return; } if (value && value.next) { this.st.push(value); continue; } } }
  check() { const f = this.f; if (this.fast && !f.must || f()) { this.f = null; return true; } return false; }
  tick(dt) { if (!this.st.length) return; if (this.f) { if (!this.check()) return; this.w = 0; return this.next(); } this.w -= dt; if (this.w <= 0 || this.fast) { if (this.fast) this.w = 0; this.next(); } }
}
export const must = f => { f.must = true; return f; };
