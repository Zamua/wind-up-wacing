// The teddy with one eye. 17 high when it stands, stuffed with something that has slipped a little. Shape: bake/drainfolk.py.
// new Teddy(core, rv, await beast('under_teddy'), w, { x, y, z, yaw }), then act(dt) before every picture. pose('point'), go(P, v), look(p), set({ sit: 1 }), play dead: set({ fall: 1 }).
import { Soft, V, lerp, clamp, PI, T } from './soft.js';
const SP = { sit: [2.2, .7], fall: [1.7, .42], hy: [2.6, .6], hp: [2.8, .55], hr: [2.2, .42], lean: [2.2, .5], sq: [3.4, .24], lid: [7, .9], bob: [3, .3] }, BASE = { sit: 1, fall: 0, hy: 0, hp: 0, hr: 0, lean: 0, sq: 0, lid: 0, bob: 0 }; for (const s of 'rl') for (const k of ['u', 'o', 'b']) { SP[s + k] = [2.7, .5]; BASE[s + k] = 0; }
// arms, right and left: u how far up and ahead (0 down, 1.6 ahead, 3 up), o away from the body, b bent
export const HOLD = {
  rest: { ru: .5, ro: .1, rb: .5, lu: .5, lo: .1, lb: .5 }, wave: { ru: 2.7, ro: .5, rb: .3, lu: .3, lo: .1, lb: .3 }, point: { ru: 1.65, ro: -.1, rb: 0, lu: .3, lo: .1, lb: .4 }, pointL: { lu: 1.65, lo: -.1, lb: 0, ru: .3, ro: .1, rb: .4 }, cheer: { ru: 2.9, ro: .5, rb: .1, lu: 2.9, lo: .5, lb: .1 }, hug: { ru: 1.5, ro: -.5, rb: .7, lu: 1.5, lo: -.5, lb: .7 }, mouth: { ru: 2.0, ro: -.5, rb: 1.3, lu: 2.0, lo: -.5, lb: 1.3 }, give: { ru: 1.35, ro: -.25, rb: .2, lu: 1.35, lo: -.25, lb: .2 }, eyes: { ru: 2.35, ro: -.3, rb: 1.1, lu: 2.35, lo: -.3, lb: 1.1 }, limp: { ru: .9, ro: 1.0, rb: .1, lu: .6, lo: 1.1, lb: .2 }, head: { ru: 2.7, ro: .1, rb: .9, lu: 2.7, lo: .1, lb: .9 },
};
export class Teddy extends Soft {
  constructor(core, rv, shape, w, at) { super(core, rv, shape, w, at, SP, { ...BASE, ...HOLD.rest }, { lift: 6, dark: .7 }); this.ph = 0; this.blT = 3; this.act(0); }
  pose(n, o) { this.a.set({ ...HOLD[n], ...o }); return this; }
  // where its paws meet, or one of them
  hand(s) { const a = this.at('foreR', V(1.0, -2.6, 1.1)), b = this.at('foreL', V(1.0, -2.6, -1.1)); return s === 'r' ? a : s === 'l' ? b : a.add(b).multiplyScalar(.5); }
  get neck() { return this.at('chest', V(2.7, 1.6, 0)); }
  act(dt) {
    this.t += dt; const S = this; S.walk(dt, .8, 6); const v = S.a.tick(dt), b = S.b, go = clamp(S.v / 9, 0, 1), sit = clamp(v.sit * (1 - go), 0, 1), fall = v.fall; S.ph += dt * S.v * .62; const st = Math.sin(S.ph), hip = b.hip, br = Math.sin(S.t * 2.1) * .012, rock = st * .16 * go, sq = v.sq * .05;
    hip.p.set(hip.r.x, lerp(hip.r.y, 2.75, sit) * (1 - fall) + 2.9 * fall + Math.abs(st) * .5 * go + v.bob * .3, 0); hip.q.setFromEuler(E.set(rock * .8, st * .10 * go, fall * 1.5 - v.lean * .5, 'YZX')); hip.s.set(1 + sq, 1 - sq * 1.4, 1 + sq);
    const c = S.hang('chest', 'hip', 0, -v.lean * .35 + .05 * sit, -rock * .5); c.s.set(1 + br + sq, 1 + br - sq, 1 + br + sq); const h = S.hang('head', 'chest', clamp(v.hy, -1.3, 1.3), v.hp - .05 * sit + fall * .2, v.hr - rock * .5); h.s.setScalar(1);
    if ((S.blT -= dt) < 0) { S.blT = 2 + Math.random() * 4; S.bk = .13; } S.bk = (S.bk || 0) - dt; S.hang('lid', 'head', 0, lerp(1.7, -1.35, S.bk > 0 ? 1 : clamp(v.lid, 0, 1))); 
    for (const [n, k, s] of [['R', 'r', 1], ['L', 'l', -1]]) {
      const swing = go * st * s * .55; S.hang('ear' + n, 'head', 0, 0, 0); const a = S.hang('arm' + n, 'chest', 0, 0, 0); a.q.multiply(Q.setFromEuler(E.set(-s * (v[k + 'o'] + .06 * go), 0, v[k + 'u'] + swing, 'YXZ'))); a.s.setScalar(1); const f = S.hang('fore' + n, 'arm' + n); f.q.multiply(Q.setFromEuler(E.set(0, 0, v[k + 'b'], 'YXZ')));
      const l = S.hang('leg' + n, 'hip', 0, sit * 1.42 * (1 - fall * .8) - swing * 1.1 + v.lean * .5 * (1 - sit) + fall * .1, s * -.16 * sit); l.s.setScalar(1); S.hang('foot' + n, 'leg' + n, 0, sit * -.1 + swing * .4);
    } S.put(S.p.x, S.p.y, S.p.z, S.dir, [3.4 + 2.4 * Math.max(sit, fall), 3.2, sit * 1.4 - fall * 4, 0]);
  }
  get top() { return this.at('head', V(0, 4.6, 0)); }
}
const E = new T.Euler(), Q = new T.Quaternion();
