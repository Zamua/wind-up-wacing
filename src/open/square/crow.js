// The crow. It likes whatever shines, sees everything from above, and never does anything for nothing. It stands, hops, pecks and flies along lines through the air; what it has in its beak goes where the beak goes.
// Its body has the bones of the town pigeon (bake/crow.py), and pigeon.js poses them: here is only what a crow wants with them.
import { V, clamp, PI, turn, sm, T } from '../beast.js'; import { Pigeon } from '../pigeon.js'; import { Act } from '../../tale/act.js'; import { under } from '../../tale/props.js'; import { qsfx } from './sound.js';
// sp: wings spread, bp: its beak up or down in the air, br: leaning into a bend, ln: bending down, tl: tail up, sq: landing on its feet
const SP = { hy: [5.5, .62], hp: [5.5, .6], hr: [4, .55], sp: [3.2, .75], bp: [3, .6], br: [2.4, .7], sq: [4.5, .3], beak: [9, .7], tl: [4, .45], ln: [3.2, .6] }, BASE = { hy: 0, hp: 0, hr: 0, sp: 0, bp: 0, br: 0, sq: 0, beak: 0, tl: 0, ln: 0 };
export const K = 1.16; const W = V(), EU = new T.Euler();
// what the crow does, in the words pigeon.js understands
class Mind extends Act { constructor(o) { super(SP, BASE); this.o = o; } tick(dt) { return this.o.says(super.tick(dt)); } }
const OUT = { up: 1, ahead: 0, hy: 0, hp: 0, hr: 0, beak: 0, lid: 0, puff: 0, fly: 0, beat: 0, brake: 0, wr: 0, wl: 0, tail: 0, fan: 0, low: 0, ramp: 0, bow: 0, peck: 0, tilt: 0, bank: 0, wag: 0, bob: 0, sq: 0, spin: 0 };
export class Crow extends Pigeon {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, at); this.world = w; this.g.scale.setScalar(K); this.a = new Mind(this); this.want = this.dir; this.hop = null; this.air = null; this.nT = 0; this.idle = true; this.ready = true; this.told = (n, k) => { if ((n === 'beat' || n === 'clap') && this.beat) this.beat(k); }; this.act(0); }
  get leg() { return 1.7; }
  says(v) { const g = OUT, ln = clamp(v.ln, 0, 1.2) * (1 - clamp(v.sp, 0, 1)), dn = ln * clamp(-v.hp * 1.6, 0, 1), fl = this.wing ? clamp(v.sp, 0, 1.05) : 0, op = this.wing ? 0 : clamp(v.sp, 0, 1); Object.assign(g, { hy: v.hy, hp: v.hp + (this.air ? v.bp * .3 : 0), hr: v.hr, beak: v.beak, tail: v.tl, sq: v.sq * 1.4, peck: dn, ahead: (ln - dn) * .8, bow: (ln - dn) * .45, fly: fl, beat: this.amp ?? 0, brake: this.lands || 0, fan: Math.max(this.lands || 0, .1 * fl), tilt: v.bp * .7 * (1 - (this.lands || 0)), bank: v.br, wr: op, wl: op, up: 1.05 + .25 * Math.max(0, v.hp) }); return g; }
  set(o) { this.a.set(o); return this; } hit(o) { this.a.hit(o); return this; }
  set eye(f) { this.eye_ = f; } get eye() { return this.eye_; }
  at(n, off) { const b = this.b[n], o = (off ? off.clone().applyQuaternion(b.q) : V()).add(b.p).multiplyScalar(K); return o.applyEuler(EU.set(0, this.yaw, 0)).add(this.g.position); }
  get bill() { return this.at('head', V(6.0, -.35 - this.a.v.beak * .5, 0)); } get top() { return this.at('head', V(0, 2.2, 0)); } get chest() { return this.at('body', V(3.6, .5, 0)); }
  get busy() { return !!this.air || !!this.hop; }
  face(p) { this.want = Math.atan2(-(p.z - this.p.z), p.x - this.p.x); return this; }
  look(p, k = 1) { const h = this.at('head'), d = W.copy(p).sub(h), y = turn(Math.atan2(-d.z, d.x) - this.dir), e = Math.atan2(d.y, Math.hypot(d.x, d.z)); this.a.set({ hy: clamp(y, -1.7, 1.7) * k, hp: clamp(e, -1.1, .8) * k }); return this; }
  caw(n = 1) { for (let i = 0; i < n; i++) this.a.in(i * .42, a => { a.set({ beak: 1, ln: .5, hp: .25 }); a.hit({ tl: 4 }); this.say && this.say(); }).in(i * .42 + .22, { beak: 0, ln: 0 }); return this; }
  peck(n = 1, deep = 1) { for (let i = 0; i < n; i++) this.a.in(i * .34, { ln: 1.15 * deep, hp: -1.0 * deep }).in(i * .34 + .15, a => { a.set({ ln: .55 * deep, hp: -.5 * deep }); this.onpeck && this.onpeck(); }); this.a.in(n * .34 + .05, { ln: 0, hp: 0 }); return this; }
  jump(to, h = 3.4, d = .3) { this.hop = { a: this.p.clone(), b: to.clone(), t: 0, d, h }; this.a.set({ sp: .25 }).in(d * .8, { sp: 0 }); return this; }
  // a few hops along the ground
  go(P, step = 7) { this.way = P.map(p => V(p.x, p.y ?? this.p.y, p.z)); this.step = step; return this; }
  // through the air: points it passes, how fast, what comes then
  fly(P, v = 95, then) { const c = new T.CatmullRomCurve3([this.p.clone(), ...P.map(p => V(p.x, p.y, p.z))], false, 'centripetal'); this.way = null; this.hop = null; this.air = { c, L: c.getLength(), s: 0, v, u: 12, then }; this.a.set({ hy: 0, hp: 0, ln: 0, beak: 0 }); this.a.hit({ sq: 2.2 }); this.wing = true; this.clap = .6; return this; }
  tick(dt) { }
  act(dt) {
    if (!this.ready) return; const A = this.a, F = this.air; if (A.v.sp < .08 && !F) this.wing = false; const ease = 1 - Math.exp(-dt * 6);
    if (F) {
      F.u = Math.min(F.v, F.u + dt * 130); const left = F.L - F.s, v = Math.min(F.u, 16 + left * 1.5); F.s = Math.min(F.L, F.s + v * dt); const k = F.s / F.L, p = F.c.getPointAt(k), n = F.c.getPointAt(Math.min(1, k + .012 + 4 / F.L)), d = n.clone().sub(p), h = Math.hypot(d.x, d.z), y = Math.atan2(-d.z, d.x), up = Math.atan2(d.y, h + .01); if (h > .05) { const w = turn(y - this.dir); this.dir += w * (1 - Math.exp(-dt * 7)); this.want = this.dir; A.set({ br: clamp(w * 1.4, -.8, .8) }); } this.p.copy(p); const land = this.lands = sm(46, 6, left), glide = sm(.02, -.22, up) * (1 - land); A.set({ sp: 1, bp: clamp(up, -.7, .7) * .7 * (1 - land), tl: 0 }); this.amp = (this.amp ?? 1) + ((glide > .5 ? 0 : .8) - (this.amp ?? 1)) * ease;
      if (F.s >= F.L - .02) { this.air = null; A.set({ sp: 0, bp: 0, br: 0, tl: 0 }).hit({ sq: 2.4 }); this.nT = .6; F.then && F.then(); }
    } else {
      if (!this.hop && A.g.sp && !A.q.length) A.set({ sp: 0, bp: 0, br: 0 }); this.amp = (this.amp ?? 0) * (1 - ease); this.lands = (this.lands ?? 0) * (1 - ease);
      if (!this.hop && this.way) { const g = this.way[0], d = Math.hypot(g.x - this.p.x, g.z - this.p.z); if (d < 1.2) { this.way.shift(); if (!this.way.length) this.way = null; } else { const l = Math.min(d, this.step), x = this.p.x + (g.x - this.p.x) / d * l, z = this.p.z + (g.z - this.p.z) / d * l, y = under(this.world, x, Math.max(this.p.y, g.y) + 9, z, 30) ?? g.y; this.face(g); this.jump(V(x, y, z), 1.6 + l * .22, .2 + l * .008); } }
      const h = this.hop; if (h) { h.t += dt; const k = clamp(h.t / h.d, 0, 1); this.p.lerpVectors(h.a, h.b, k); this.p.y += Math.sin(k * PI) * h.h; if (k >= 1) { this.p.copy(h.b); this.hop = null; A.hit({ sq: 1.6 }); } }
      this.dir += turn(this.want - this.dir) * (1 - Math.exp(-dt * 9));
      if (this.idle && !h && !this.way && (this.nT -= dt) < 0) { this.nT = .35 + Math.random() * 1.3; const r = Math.random(); if (this.eye && r < .62) { this.look(this.eye()); A.set({ hr: (Math.random() - .5) * .9 }); } else A.set({ hy: (Math.random() - .5) * 2.2, hp: (Math.random() - .4) * .5, hr: (Math.random() - .5) * .5 }); if (r > .9) A.hit({ tl: 5 }); }
    }
    super.act(dt); this.sh.visible = !this.air;
  }
}
// a crow says what it thinks
export const caw = (S, p, v = 1) => { const n = S.near(p); qsfx('caw', { ...n, v: (n.v ?? .7) * v }); };
