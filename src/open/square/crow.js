// The crow. It likes whatever shines, sees everything from above, and never does anything for nothing. It stands, hops, pecks and flies along lines through the air; what it has in its beak goes where the beak goes.
import { Body, V, lerp, clamp, PI, turn, sm, rot, T } from '../beast.js'; import { Act } from '../../tale/act.js'; import { under } from '../../tale/props.js'; import { qsfx } from './sound.js';
const SP = { hy: [5.5, .62], hp: [5.5, .6], hr: [4, .55], sp: [3.2, .75], bp: [3, .6], br: [2.4, .7], sq: [4.5, .3], beak: [9, .7], tl: [4, .45], ln: [3.2, .6] }, BASE = { hy: 0, hp: 0, hr: 0, sp: 0, bp: 0, br: 0, sq: 0, beak: 0, tl: 0, ln: 0 };
export const K = 1.7; const X = V(1, 0, 0), W = V(), q0 = new T.Quaternion(), q1 = new T.Quaternion(), q2 = new T.Quaternion(), M = new T.Matrix4(), EU = new T.Euler(), C0 = V(0, 6.4, 0);
const SPREAD = [1, -1].map(s => new T.Quaternion().setFromRotationMatrix(M.makeBasis(V(0, 0, -s), V(1, 0, 0), V(0, -s, 0))));   // a wing that lies along the body, turned out flat to the side
export class Crow extends Body {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, { lift: 9, dark: .6 }); this.w = w; this.g.scale.setScalar(K); this.a = new Act(SP, BASE); this.p = V(at.x, at.y, at.z); this.dir = this.want = at.yaw || 0; this.t = Math.random() * 9; this.fl = 0; this.hop = null; this.air = null; this.nT = 0; this.idle = true; this.ph = 0; this.b.head.s.setScalar(1); this.act(0); }
  set(o) { this.a.set(o); return this; } hit(o) { this.a.hit(o); return this; }
  at(n, off) { const b = this.b[n], o = (off ? off.clone().applyQuaternion(b.q) : V()).add(b.p).multiplyScalar(K); return o.applyEuler(EU.set(0, this.yaw, 0)).add(this.g.position); }
  get bill() { return this.at('head', V(3.3, -.55 - this.a.v.beak * .5, 0)); } get top() { return this.at('head', V(0, 2.4, 0)); } get chest() { return this.at('body', V(1.5, 1, 0)); }
  get busy() { return !!this.air || !!this.hop; }
  face(p) { this.want = Math.atan2(-(p.z - this.p.z), p.x - this.p.x); return this; }
  look(p, k = 1) { const h = this.at('head'), d = W.copy(p).sub(h), y = turn(Math.atan2(-d.z, d.x) - this.dir), e = Math.atan2(d.y, Math.hypot(d.x, d.z)); this.a.set({ hy: clamp(y, -1.5, 1.5) * k, hp: clamp(e, -1.1, .8) * k }); return this; }
  caw(n = 1) { for (let i = 0; i < n; i++) this.a.in(i * .42, a => { a.set({ beak: 1, ln: .5, hp: .25 }); a.hit({ tl: 4 }); this.say && this.say(); }).in(i * .42 + .22, { beak: 0, ln: 0 }); return this; }
  peck(n = 1, deep = 1) { for (let i = 0; i < n; i++) this.a.in(i * .34, { ln: 1.15 * deep, hp: -1.0 * deep }).in(i * .34 + .15, a => { a.set({ ln: .55 * deep, hp: -.5 * deep }); this.onpeck && this.onpeck(); }); this.a.in(n * .34 + .05, { ln: 0, hp: 0 }); return this; }
  jump(to, h = 3.4, d = .3) { this.hop = { a: this.p.clone(), b: to.clone(), t: 0, d, h }; this.a.set({ sp: .25 }).in(d * .8, { sp: 0 }); return this; }
  // a few hops along the ground
  go(P, step = 7) { this.way = P.map(p => V(p.x, p.y ?? this.p.y, p.z)); this.step = step; return this; }
  // through the air: points it passes, how fast, what comes then
  fly(P, v = 95, then) { const c = new T.CatmullRomCurve3([this.p.clone(), ...P.map(p => V(p.x, p.y, p.z))], false, 'centripetal'); this.way = null; this.hop = null; this.air = { c, L: c.getLength(), s: 0, v, u: 12, then }; this.a.set({ hy: 0, hp: 0, ln: 0, beak: 0 }); this.a.hit({ sq: 2.2 }); this.fl = 0; return this; }
  tick(dt) { }
  act(dt) {
    this.t += dt; const A = this.a, b = this.b, F = this.air; let glide = 0, land = 0;
    if (F) {
      F.u = Math.min(F.v, F.u + dt * 130); const left = F.L - F.s, v = Math.min(F.u, 16 + left * 1.5); F.s = Math.min(F.L, F.s + v * dt); const k = F.s / F.L, p = F.c.getPointAt(k), n = F.c.getPointAt(Math.min(1, k + .012 + 4 / F.L)), d = n.clone().sub(p), h = Math.hypot(d.x, d.z), y = Math.atan2(-d.z, d.x), up = Math.atan2(d.y, h + .01); if (h > .05) { const w = turn(y - this.dir); this.dir += w * (1 - Math.exp(-dt * 7)); this.want = this.dir; A.set({ br: clamp(w * 1.4, -.8, .8) }); } this.p.copy(p); land = sm(46, 6, left); glide = sm(.02, -.22, up) * (1 - land); A.set({ sp: 1, bp: clamp(up, -.7, .7) * .7 * (1 - land) + land * .75, tl: land * -.6 }); this.fl += dt * (11 + 7 * clamp(up * 2, 0, 1) + land * 6) * (1 - glide * .93); const q = Math.floor(this.fl / 6.283); if (q !== this.lastf) { this.lastf = q; this.beat && this.beat(1 - glide); } this.amp = lerp(this.amp ?? 1, glide > .5 ? .10 : 1, 1 - Math.exp(-dt * 6));
      if (F.s >= F.L - .02) { this.air = null; A.set({ sp: 0, bp: 0, br: 0, tl: 0 }).hit({ sq: 2.4 }); this.nT = .6; F.then && F.then(); }
    } else {
      if (!this.hop && this.way) { const g = this.way[0], d = Math.hypot(g.x - this.p.x, g.z - this.p.z); if (d < 1.2) { this.way.shift(); if (!this.way.length) this.way = null; } else { const l = Math.min(d, this.step), x = this.p.x + (g.x - this.p.x) / d * l, z = this.p.z + (g.z - this.p.z) / d * l, y = under(this.w, x, Math.max(this.p.y, g.y) + 9, z, 30) ?? g.y; this.face(g); this.jump(V(x, y, z), 1.6 + l * .22, .2 + l * .008); } }
      const h = this.hop; if (h) { h.t += dt; const k = clamp(h.t / h.d, 0, 1); this.p.lerpVectors(h.a, h.b, k); this.p.y += Math.sin(k * PI) * h.h; if (k >= 1) { this.p.copy(h.b); this.hop = null; A.hit({ sq: 1.6 }); } }
      this.dir += turn(this.want - this.dir) * (1 - Math.exp(-dt * 9)); this.amp = 1; this.fl += dt * 14;
      if (this.idle && !h && !this.way && (this.nT -= dt) < 0) { this.nT = .35 + Math.random() * 1.3; const r = Math.random(); if (this.eye && r < .62) { this.look(this.eye()); A.set({ hr: (Math.random() - .5) * .9 }); } else A.set({ hy: (Math.random() - .5) * 2.2, hp: (Math.random() - .4) * .5, hr: (Math.random() - .5) * .5 }); if (r > .9) A.hit({ tl: 5 }); }
    }
    const v = A.tick(dt), sp = clamp(v.sp, 0, 1.1), fold = 1 - sp, on = (n, own, k = 1) => { const c = b[n], o = b[own]; c.p.copy(c.r).sub(o.r).multiplyScalar(k).applyQuaternion(o.q).add(o.p); return c; };
    q0.setFromEuler(EU.set(v.br, 0, v.bp - v.ln * .62 * fold, 'YZX')); const by = 6.4 - v.sq * .35 - v.ln * 1.1 * fold + (F ? Math.sin(this.fl + 1.2) * .55 * this.amp : 0); b.body.p.set(v.ln * .9 * fold, by, 0); b.body.q.copy(q0); b.body.s.set(1 + v.sq * .05, 1 - v.sq * .07, 1 + v.sq * .05);
    const hd = on('head', 'body'); hd.p.x += v.ln * .7 * fold - (F ? .3 : 0); hd.p.y -= v.ln * 1.6 * fold; rot(hd, clamp(v.hy, -1.6, 1.6), v.hp + (F ? v.bp * .3 : 0), v.hr); on('beak', 'head').q.copy(hd.q).multiply(q1.setFromAxisAngle(V(0, 0, 1), -v.beak * .42)); this.blT = (this.blT ?? 2) - dt; if (this.blT < 0) this.blT = 1 + Math.random() * 3; for (const e of ['eyeR', 'eyeL']) { const c = on(e, 'head'); c.q.copy(hd.q); c.s.set(1, this.blT < .09 ? .15 : 1, 1); }
    const tl = on('tail', 'body'); tl.q.copy(q0).multiply(q1.setFromAxisAngle(V(0, 0, 1), -v.tl * .35 - (F ? .08 : 0))); tl.s.set(1 + sp * .1, 1, 1 + sp * 1.1);
    [['R', 1], ['L', -1]].forEach(([n, s], i) => {
      const w = on('wing' + n, 'body'), f = Math.sin(this.fl) * .82 * this.amp * sp + sp * .16, f2 = Math.sin(this.fl - 1.0) * .62 * this.amp * sp; q1.identity().slerp(SPREAD[i], sp); q2.setFromAxisAngle(X, -s * f); w.q.copy(q0).multiply(q2).multiply(q1); w.s.set(1 + sp * .72, 1 + sp * .45, 1); const t = b['tip' + n]; W.copy(t.r).sub(w.r).multiply(w.s).applyQuaternion(w.q); t.p.copy(w.p).add(W); q2.setFromAxisAngle(X, -s * (f + f2)); t.q.copy(q0).multiply(q2).multiply(q1); t.s.set(1 + sp * 1.25, 1 + sp * 1.15, 1);
      const l = on('leg' + n, 'body'), c = b['claw' + n]; if (F) { const u = land; l.q.copy(q0).multiply(q1.setFromAxisAngle(V(0, 0, 1), lerp(-1.0, .5, u))); c.p.copy(c.r).sub(l.r).applyQuaternion(l.q).add(l.p); c.q.copy(l.q); } else { const h = this.hop, k = h ? Math.sin(clamp(h.t / h.d, 0, 1) * PI) : 0; c.p.set(c.r.x + (h ? -k * .8 : 0), .5 + k * .3, c.r.z); c.q.identity(); W.copy(c.p).sub(l.p).normalize(); l.q.setFromUnitVectors(q1.identity() && V(.3, -3.9, .1 * s).normalize(), W); }
    });
    const gy = F ? this.gy ?? this.p.y : this.hop ? lerp(this.hop.a.y, this.hop.b.y, this.hop.t / this.hop.d) : this.p.y; this.put(this.p.x, this.p.y, this.p.z, this.dir, [3.6 + sp * 5, 2.4 + sp * 6, 0, 0], (this.p.y - gy) / K); this.sh.visible = !F;
  }
}
// a crow says what it thinks
export const caw = (S, p, v = 1) => { const n = S.near(p); qsfx('caw', { ...n, v: (n.v ?? .7) * v }); };
