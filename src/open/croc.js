// The crocodile: a pool toy, 71 long, blown up, with a leak. It cannot walk, it slides, and everything it does squeaks. Shape: bake/drainfolk.py.
// new Croc(core, rv, await beast('under_croc'), w, { x, z, yaw }), then act(dt) before every picture. go(P, v), face(p), look(p), set({ jaw: 1 }), hit({ sq: 2 }).
// jaw: 0 shut, 1 wide open. fill: 1 full of air, 0 flat. lid: 0 open, 1 shut. glow: how much its eyes throw back in the dark
import { Soft, V, lerp, clamp, PI, turn, T } from './soft.js';
const H = PI / 2, SP = { jaw: [2.6, .5], hy: [1.9, .6], hp: [2.2, .5], hr: [2.2, .5], lid: [6, .8], fill: [.55, .9], sq: [3.0, .22], glow: [3, 1], gx: [5, .9], gy: [5, .9], tw: [2.2, .3], lift: [1.8, .4], roll: [1.8, .3], pitch: [1.6, .4], puff: [2.4, .3] }, BASE = { jaw: 0, hy: 0, hp: 0, hr: 0, lid: .12, fill: 1, sq: 0, glow: .03, gx: 0, gy: 0, tw: 0, lift: 0, roll: 0, pitch: 0, puff: 0 };
export const BACK = V(-1, 10.2, 0), LEAK = V(-9.5, 9.6, -3.4), LEN = 71;
export class Croc extends Soft {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, w, at, SP, BASE, { lift: 7, dark: .75 }); this.floor = at.y || 0; this.quick = 1.7; this.ph = 0; this.wag = 0; this.blT = 2; this.mat.uniforms.uPod.value.set(-1, 0, 0, 0); this.act(0); }
  place(p, yaw) { if (p.y !== undefined) this.floor = p.y; return super.place(p, yaw); }
  get snout() { return this.at('head', V(20, .6, 0)); } get tip() { return this.at('head', V(17, -2.4, 0)); }   // between its teeth
  // where one stands on its back, and how it is turned there
  get back() { return this.at('body', V(1.5, 5.1, 0)); } get leak() { return this.at('body', V(LEAK.x + 2, LEAK.y - 5.2, LEAK.z)); }
  act(dt) {
    this.t += dt; const S = this; S.walk(dt, 5, 1.6); const v = S.a.tick(dt), b = S.b, k = clamp(v.fill, 0, 1.15), f = lerp(.34, 1, k), wide = lerp(1.16, 1, k), go = clamp(S.v / 26, 0, 1.4); S.ph += dt * (1.4 + S.v * .16); const br = Math.sin(S.t * 1.7) * .012, B = b.body, sq = v.sq * .05 + v.puff * .10;
    B.s.set(1 - sq * .4, f * (1 + br + sq), wide * (1 + br + sq * .5)); B.q.setFromEuler(E.set(v.roll + Math.sin(S.t * 1.1) * .012, 0, v.pitch + go * .03, 'YZX')); B.p.set(B.r.x, B.r.y * f + v.lift + sq * 2, 0);
    const bd = clamp(S.bend || 0, -1.5, 1.5), wv = i => Math.sin(S.ph - i * .95) * (.05 + go * .13) + Math.sin(S.t * 9 - i) * .16 * S.wag; const c = S.hang('chest', 'body', bd * .13, -v.pitch * .4); c.s.copy(B.s); const h = S.hang('head', 'chest', v.hy * .85 + bd * .10, v.hp * .7 + v.jaw * .20 - (1 - k) * .14, v.hr); h.s.set(1, lerp(.62, 1, k) * (1 + sq * .6), lerp(1.08, 1, k)); const j = S.hang('jaw', 'head', 0, -v.jaw * .56 - (h.q.z > 0 ? 0 : 0)); j.s.set(1, lerp(.7, 1, k), 1);
    S.wag *= Math.exp(-dt * .7); const t0 = S.hang('t0', 'body', -bd * .16 - wv(0) + v.tw * .3, 0); t0.s.copy(B.s); const t1 = S.hang('t1', 't0', -bd * .24 - wv(1) + v.tw * .4, (1 - k) * .03); t1.s.set(1, lerp(.45, 1, k), wide); const t2 = S.hang('t2', 't1', -bd * .30 - wv(2) * 1.3 + v.tw * .5, 0); t2.s.set(1, lerp(.6, 1, k), 1);
    if ((S.blT -= dt) < 0) { S.blT = 2.4 + Math.random() * 4; S.bk = .16; } S.bk = (S.bk || 0) - dt; const shut = S.bk > 0 ? 1 : v.lid;
    for (const [n, s] of [['L', -1], ['R', 1]]) { const e = S.hang('eye' + n, 'head', clamp(v.gx, -.85, .85) - s * .02, clamp(v.gy, -.5, .5)); e.s.setScalar(1); const l = S.hang('lid' + n, 'head', 0, lerp(1.75, -.62, clamp(shut, 0, 1)), s * .10 * (v.brow || 0)); l.s.setScalar(1); const p = Math.sin(S.ph * 1.1 + (s > 0 ? PI : 0)) * (.06 + go * .30); const q = S.hang('f' + n, 'chest', p * s * -1, -.02 - (1 - k) * .05, 0); q.s.copy(B.s); const r = S.hang('b' + n, 'body', -p * s * -1, 0, 0); r.s.copy(B.s); }
    S.mat.uniforms.uGlow.value.x = Math.max(.021, v.glow * (shut > .8 ? .2 : 1)); S.put(S.p.x, S.p.y, S.p.z, S.dir, [21, 9.5 * wide, -2, 0], v.lift);
  }
  // both eyes on something, and the head comes after them
  watch(p, head = .5) { const y = this.look(p, head), h = this.at('eyeL').add(this.at('eyeR')).multiplyScalar(.5), d = p.clone().sub(h), a = turn(Math.atan2(-d.z, d.x) - this.dir - this.a.v.hy * .85); this.a.set({ gx: clamp(a, -.8, .8), gy: clamp(Math.atan2(d.y, Math.hypot(d.x, d.z)) - this.a.v.hp * .7, -.5, .45) }); return y; }
}
const E = new T.Euler();
