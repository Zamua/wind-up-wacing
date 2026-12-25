// The squirrel. Fourteen high, and everything smaller than itself could be a nut. It moves in hops from one place that holds it to the next, so it runs over fences, hedges and parked cars alike.
import { Body, V, lerp, clamp, PI, turn, sm, elbow, aim, rot, X, T } from '../beast.js'; import { under } from '../../tale/props.js'; import { Act } from '../../tale/act.js';
const H = PI / 2, D68 = Math.atan2(4.7, 1.9), SP = { up: [2.6, .62], lean: [2.4, .55], hy: [4.5, .6], hp: [4.5, .6], hr: [3.4, .5], ear: [6, .4], curl: [2, .5], flick: [2.2, .22], sq: [4, .3], px: [4.5, .6], py: [4.5, .6], pz: [4.5, .6], tw: [5, .5], crou: [3, .7], tb: [2, .4] }, BASE = { up: 1, lean: 0, hy: 0, hp: 0, hr: 0, ear: 0, curl: 0, flick: 0, sq: 0, px: 3.9, py: 6.3, pz: .9, tw: 0, crou: 0, tb: 0 };
// paws: [ahead, up, apart] in its own frame when it sits
export const PAWS = { rest: { px: 3.9, py: 6.3, pz: .9 }, beg: { px: 3.6, py: 7.6, pz: .45 }, hold: { px: 4.5, py: 7.9, pz: .95 }, eat: { px: 4.3, py: 9.1, pz: .8 }, reach: { px: 6.6, py: 3.6, pz: 1.1 }, dig: { px: 4.6, py: 1.4, pz: 1.0 }, cheeks: { px: 3.6, py: 10.0, pz: 1.5 } };
const SIT = [[-3.4, 1.7], [-6.0, 2.3], [-7.1, 5.7], [-6.0, 9.7], [-5.8, 12.9], [-7.8, 14.5]], RUN = [[-4.9, 4.2], [-7.6, 5.3], [-11.2, 5.4], [-15.0, 5.0], [-18.2, 5.6], [-20.2, 6.4]];
const REST = SIT.map(p => V(p[0], p[1], 0)), LEN = REST.slice(1).map((p, i) => p.distanceTo(REST[i])), DIR = REST.slice(1).map((p, i) => p.clone().sub(REST[i]).normalize()), W = V();
export class Squirrel extends Body {
  constructor(core, rv, shape, w, at) {
    super(core, rv, shape, { lift: 7, dark: .6 }); this.w = w; this.a = new Act(SP, BASE); this.p = V(at.x, at.y, at.z); this.dir = at.yaw || 0; this.want = this.dir; this.hop = null; this.todo = []; this.v = 62; this.ph = 0; this.t = 0; this.tl = REST.map(p => p.clone()); this.held = null; this.nib = 0; this.dig = 0; this.pat = 0; this.breath = 0; this.bk = 0; this.blT = 2; const r = n => this.b[n].r; this.L = { a: r('armR').distanceTo(r('foreR')), f: r('foreR').distanceTo(r('pawR')) }; this.act(0);
  }
  get busy() { return !!this.hop || this.todo.length > 0; }
  set(o) { this.a.set(o); return this; } hit(o) { this.a.hit(o); return this; }
  // where it can stand near a point. Houses and tree trunks are too high to hop onto
  ground(x, z, y = this.p.y) { return under(this.w, x, y + 17, z, 60); }
  go(P, v = 62) { this.todo = P.map(p => [p[0], p[1], p[2]]); this.v = v; return this; }
  stop() { this.todo = []; return this; }
  face(p) { this.want = Math.atan2(-(p.z - this.p.z), p.x - this.p.x); return this; }
  next_() {   // the next hop on its way
    const g = this.todo[0]; if (!g) return; const dx = g[0] - this.p.x, dz = g[1] - this.p.z, d = Math.hypot(dx, dz), L = Math.min(d, (15 + this.v * .06 + Math.random() * 3) * clamp(this.v / 38, .4, 1)); if (d < 1.4) { this.todo.shift(); return this.next_(); } let x = this.p.x + dx / d * L, z = this.p.z + dz / d * L, y = this.ground(x, z); if (y === null) y = this.p.y; if (d - L < 1.4) this.todo.shift(); const up = Math.max(0, y - this.p.y); this.want = Math.atan2(-dz, dx); this.hop = { a: this.p.clone(), b: V(x, y, z), t: 0, d: Math.max(.17, L / this.v + up * .008), h: 1.6 + L * .13 + up * .35 }; this.a.set({ up: 0 }); this.land = false;
  }
  jump(h = 9, back = 0) { const c = Math.cos(this.dir), n = Math.sin(this.dir), x = this.p.x - c * back, z = this.p.z + n * back, y = this.ground(x, z) ?? this.p.y; this.todo = []; this.hop = { a: this.p.clone(), b: V(x, y, z), t: 0, d: .30 + h * .022, h, startle: 1 }; this.a.set({ ear: .5 }).in(.7, { ear: 0 }).hit({ flick: 9 }); }
  act(dt) {
    this.t += dt; const A = this.a, b = this.b; if (!this.hop && this.todo.length) this.next_(); let phi = -1, air = 0, pitch = 0; const h = this.hop;
    if (h) { h.t += dt; const k = clamp(h.t / h.d, 0, 1), e = k; phi = k; this.p.lerpVectors(h.a, h.b, e); air = Math.sin(k * PI); this.p.y += air * h.h; pitch = Math.cos(k * PI) * (h.startle ? .15 : .42) + (h.b.y - h.a.y) * .03; if (k >= 1) { this.p.copy(h.b); this.hop = null; A.hit({ sq: 1.2 }); this.land = true; if (this.onland) this.onland(this); if (!this.todo.length) A.set({ up: this.rest_ ?? 1 }); } }
    const dy = turn(this.want - this.dir); this.dir += dy * (1 - Math.exp(-dt * (h ? 16 : 7))); const v = A.tick(dt), sit = h && !h.startle ? 0 : clamp(v.up, -.05, 1.1), th = lerp(.06 + pitch, D68, sit) + v.curl * .3 - v.lean * .5 * sit, cr = v.crou; this.breath = Math.sin(this.t * 3.6) * .04 * sit;
    // the back
    const hip = b.hip, ch = b.chest, hd = b.head, hq = th - D68; hip.p.set(lerp(-2.7, -1.2, sit) + v.lean * .5, lerp(4.1, 2.9, sit) - cr * 1.2 - v.sq * .4, 0); rot(hip, 0, hq * .9, 0); hip.s.set(1 + v.sq * .06, 1 - v.sq * .08, 1 + v.sq * .06); const L = 5.07 * (1 + this.breath * .2 + v.lean * .08); ch.p.copy(hip.p).add(W.set(Math.cos(th) * L, Math.sin(th) * L, 0)); rot(ch, 0, hq, 0); ch.s.setScalar(1 + this.breath);
    const nx = lerp(2.75, 1.6, sit), ny = lerp(1.7 + pitch * -1.2, 3.4, sit); hd.p.copy(ch.p).add(W.set(nx + v.lean * 1.7 * sit, ny - v.lean * 1.5 * sit, 0)); hd.p.z += Math.sin(v.hy) * -.35; rot(hd, clamp(v.hy, -1.5, 1.5), v.hp - (h && !h.startle ? pitch * .4 : 0), v.hr);
    const on = (n, own) => { const c = b[n], o = own || hd; c.p.copy(c.r).sub(o.r).applyQuaternion(o.q).multiply(own ? o.s : X1).add(o.p); return c; }, ears = -.5 * v.ear - .25 * (h ? 1 : 0); for (const [n, s] of [['earR', 1], ['earL', -1]]) { const c = on(n); c.q.copy(hd.q).multiply(Q.setFromAxisAngle(Z, -ears + (this.t % 3.7 < .12 && s > 0 ? .3 : 0))); }
    this.blT -= dt; if (this.blT < 0) { this.blT = 1.5 + Math.random() * 4; this.bk = .1; } this.bk -= dt; for (const n of ['eyeR', 'eyeL']) { const c = on(n); c.q.copy(hd.q); c.s.set(1, this.bk > 0 || this.shut ? .12 : 1, 1); }
    // arms and legs
    if (this.nib) { this.a.g.px = 4.3; this.a.g.py = 9.1 + Math.sin(this.t * 21) * .12; this.a.g.tw = Math.sin(this.t * 2.4) * .6; } for (const [k, s] of [['R', 1], ['L', -1]]) {
      const arm = on('arm' + k, ch), fo = b['fore' + k], pw = b['paw' + k]; let g; if (h && !h.startle) { const f = phi, r = f < .5 ? lerp(-1.2, 4.2, f * 2) : lerp(4.2, 2.2, f * 2 - 1); g = W.set(ch.p.x + r + s * .25, ch.p.y - lerp(3.0, 1.1, air) - (f > .7 ? (f - .7) * 3 : 0), s * 1.35).clone(); } else if (sit < .5 && !this.dig) g = V(ch.p.x + .9 + s * .3, .45, s * 1.5); else g = V(v.px + (sit < 1 ? 0 : 0) + v.lean * .8, v.py - v.lean * .5, s * v.pz); if (this.dig) { const a = this.t * 17 + (s > 0 ? PI : 0); g = V(ch.p.x + 1.6 + Math.cos(a) * 1.5, .9 + Math.max(0, Math.sin(a)) * 1.6, s * .9); } if (this.pat) { g = V(ch.p.x + 1.9, .8 + Math.abs(Math.sin(this.t * 9 + (s > 0 ? H : 0))) * 2.6, s * 1.1); }
      const e = elbow(arm.p, g, this.L.a, this.L.f, W.set(-.7, -.9, s * .55)); const far = g.clone().sub(e).normalize().multiplyScalar(this.L.f).add(e); fo.p.copy(e); pw.p.copy(far); aim(arm, arm.p, e, U(arm.r, fo.r)); aim(fo, e, far, U(fo.r, pw.r)); if (h && !h.startle || sit < .5) pw.q.copy(fo.q).multiply(Q.setFromAxisAngle(Z, .5)); else pw.q.copy(fo.q);
      const tg = on('thigh' + k, hip), ft = b['foot' + k]; if (h && !h.startle) { const f = phi, r = f < .3 ? -5.2 - f * 6 : lerp(-7.0, .6, sm(.3, 1, f)), fy = f < .3 ? 1.0 + f * 7 : lerp(3.1, .9, sm(.3, 1, f)); ft.p.set(r + s * .2, fy, s * 1.9); rot(ft, 0, f < .55 ? -1.25 : lerp(-1.25, .15, sm(.55, 1, f))); tg.q.copy(hip.q).multiply(Q.setFromAxisAngle(Z, f < .5 ? -.9 : lerp(-.9, .7, sm(.5, 1, f)))); } else { ft.p.set(lerp(-1.6, -.4, sit), .8 + (h ? air * -1.2 : 0), s * 2.1); rot(ft, 0, h ? -air * .7 : 0); tg.q.copy(hip.q).multiply(Q.setFromAxisAngle(Z, lerp(.55, 0, sit))); }
    }
    // the tail comes after everything else
    const T_ = this.tl, wav = this.t * 9, fl = v.flick + v.tb; for (let i = 0; i < 6; i++) { const s = SIT[i], r = RUN[i], k = i / 5, gx = lerp(r[0], s[0], sit), gy = lerp(r[1] + Math.sin(wav - i * .9) * .7 * k * (h ? 1.6 : .4) - pitch * i * 1.1, s[1] - (cr * 1.0) + this.breath * i, sit), gz = Math.sin(this.t * 1.3 - i * .5) * .35 * k + fl * k * k * (i % 2 ? .5 : .4); const g = W.set(gx + v.lean * .4 - Math.abs(fl) * k * .5, gy + fl * k * .55, gz); if (!i) T_[0].copy(g).add(V(hip.p.x - lerp(-2.7, -1.2, sit), 0, 0)); else T_[i].lerp(g, dt ? 1 - Math.exp(-dt * (15 - i * 1.6)) : 1); }
    for (let i = 1; i < 6; i++) { const d = T_[i].clone().sub(T_[i - 1]).normalize(); T_[i].copy(T_[i - 1]).addScaledVector(d, LEN[i - 1] * (1 + .10 * (1 - sit))); const c = b['t' + (i - 1)]; c.p.copy(T_[i - 1]); c.q.setFromUnitVectors(DIR[i - 1], d); }
    const gy = h ? lerp(h.a.y, h.b.y, phi) : this.p.y; this.put(this.p.x, this.p.y, this.p.z, this.dir, h ? [5.6, 3.0, 0, 0] : [4.2 + (1 - sit) * 1.6, 3.5, -.4, 0], this.p.y - gy);
  }
  // whatever it holds between its paws: where that is, and how it lies
  get hold() { const a = this.at('pawR'), c = this.at('pawL'), o = V(Math.cos(this.dir), 0, -Math.sin(this.dir)); return a.add(c).multiplyScalar(.5).addScaledVector(o, .5); }
  get nose() { return this.at('head', V(2.6, -.4, 0)); } get top() { return this.at('head', V(0, 4.2, 0)); }
  look(p, k = 1) { const h = this.at('head'), d = W.copy(p).sub(h), y = turn(Math.atan2(-d.z, d.x) - this.dir), e = Math.atan2(d.y, Math.hypot(d.x, d.z)); this.a.set({ hy: clamp(y, -1.45, 1.45) * k, hp: clamp(e, -.95, .7) * k }); return y; }
}
const Q = new T.Quaternion(), Z = V(0, 0, 1), X1 = V(1, 1, 1), U = (a, b) => b.clone().sub(a).normalize();
