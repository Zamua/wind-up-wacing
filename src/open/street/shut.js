// What is shut in this street, and who sits behind it. A mouse in the garden with the locked gate, a plane in a flower pot behind a hose that somebody has left running, and a penguin in a pumpkin that nobody has lit yet.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V, clamp, lerp, ease, facing } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { qsfx, qloop } from '../square/sound.js';
import { Door, padlock } from '../padlock.js'; import { Brolly } from '../under/small.js'; import { Item, top } from '../things.js'; import { Flame } from '../flame.js'; import { P } from './day.js';
const PI = Math.PI, H = PI / 2, flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), W = (x, y, z = 0) => V(x, z, -y);
const shot = (S, e, a, f = 40, o = {}) => { const at = q => [q[0], q[2], -q[1]]; S.cam({ x: 0, y: 0, z: 0, yaw: 0 }, at(e), at(a), f, { ...o, e2: o.e2 && at(o.e2), a2: o.a2 && at(o.a2) }); };
// ---- the pumpkin on your porch: hollow, open at the top (bake/button.py, the same curve)
export const PUMP = { x: -50, y: 380, z: 26, R: 11, seed: 1 }; const CURVE = [[0, .5], [.18, .86], [.55, 1], [.95, .9], [1.2, .55]], rib = a => 1 - .10 * Math.abs(Math.sin(5 * a + PUMP.seed)), wide = v => { let i = 0; while (i < CURVE.length - 2 && v > CURVE[i + 1][0]) i++; const [a, b] = [CURVE[i], CURVE[i + 1]]; return lerp(a[1], b[1], clamp((v - a[0]) / (b[0] - a[0]), 0, 1)); };
const shape = (P_, X) => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P_, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(new Float32Array(P_.length / 3 * 2), 2)); g.setIndex(X); g.computeVertexNormals(); return g; };
// its lid: the piece somebody cut out, with the stem on it. 0 is where it rests on the edge
const lid = () => { const n = 60, R = PUMP.R, L = [[.02, -.16], [.44, -.13], [.52, -.03], [.555, .005], [.42, -.03], [.2, -.075], [.02, -.115]], p = [], x = []; for (const [r, h] of L) for (let i = 0; i < n; i++) { const a = i / n * 2 * PI, q = R * r * rib(a); p.push(q * Math.cos(a), R * h, -q * Math.sin(a)); } for (let j = 0; j < L.length - 1; j++) for (let i = 0; i < n; i++) { const a = j * n + i, b = j * n + (i + 1) % n; x.push(a, b, a + n, b, b + n, a + n); } const c = new T.CatmullRomCurve3([V(0, -.16 * R, 0), V(.1 * R, .2 * R, 0), V(.32 * R, .42 * R, -.1 * R)]); return [[shape(p, x), '#d8701a', .4], [new T.TubeGeometry(c, 12, R * .115, 9), '#6b7a3a', .7], [new T.SphereGeometry(R * .115, 9, 7).translate(.32 * R, .42 * R, -.1 * R), '#8a8a4c', .8]]; };
// two eyes, a nose and a mouth full of teeth, cut into the side that looks at the street
const face = () => {
  const T_ = [], p = [], x = []; for (const e of [1, -1]) T_.push([[e * .62, .62], [e * .20, .62], [e * .38, .94]]); T_.push([[-.09, .50], [.09, .50], [0, .64]]); const n = 8, lo = u => .20 + .34 * u * u, hi = u => .42 + .10 * u * u;
  for (let i = 0; i < n; i++) { const a = -.8 + 1.6 * i / n, b = a + 1.6 / n, m = (a + b) / 2; if (i % 2) T_.push([[a, lo(a)], [b, lo(b)], [m, hi(m)]]); else T_.push([[a, lo(a) + .02], [b, lo(b) + .02], [b, hi(b)]], [[a, lo(a) + .02], [b, hi(b)], [a, hi(a)]]); }
  const at = (u, v) => { const a = -H + u, r = PUMP.R * wide(v) * rib(a) + .07; p.push(r * Math.cos(a), PUMP.R * v, -r * Math.sin(a)); return p.length / 3 - 1; }, N = 5;
  for (const [a, b, c] of T_) { const I = []; for (let i = 0; i <= N; i++) for (let j = 0; j <= N - i; j++) { const s = i / N, t = j / N; I[i * 10 + j] = at(a[0] + (b[0] - a[0]) * s + (c[0] - a[0]) * t, a[1] + (b[1] - a[1]) * s + (c[1] - a[1]) * t); } for (let i = 0; i < N; i++) for (let j = 0; j < N - i; j++) { x.push(I[i * 10 + j], I[i * 10 + 10 + j], I[i * 10 + j + 1]); if (j < N - i - 1) x.push(I[i * 10 + 10 + j], I[i * 10 + 11 + j], I[i * 10 + j + 1]); } }
  return shape(p, x);
};
const REST = P(-31.5, 389, 26), IN = P(PUMP.x, PUMP.y, PUMP.z + 1.6), RIM = PUMP.z + 1.2 * PUMP.R;
export class Lid extends Thing {
  constructor(S) { super(S.core, S.sess.rv, lid(), PUMP.x, RIM, -PUMP.y, 0, { lift: 2 }); }
  // on its way to the boards beside the pumpkin, 1: there it lies
  off(k) { const m = this.m, q = ease(k); m.position.set(lerp(PUMP.x, REST.x, q), lerp(RIM, REST.y + 1.75, k * k) + Math.sin(k * PI) * 7, lerp(-PUMP.y, REST.z, q)); m.rotation.set(.0, .8 * k, .13 * k, 'YXZ'); this.light(); }
}
// the gate of the garden next door, where the bake has left a gap for it
export const gardenGate = (S, open) => { const g = S.sess.J.meta.garden; return new Door(S, g[0], g[1], g[2], open, { side: 1, w: g[3] - .8, h: 40, n: 4, cols: ['#e9e4d6', '#f1ecdf'], rail: '#dcd6c6', gap: .7 }); };
// ---- the hose: a thin high arc that comes down right in front of the pot. What falls on an umbrella stays on it
const G = 26, D_ = .6, DOWN = [481.3, -222.2];
export class Shut {
  constructor(S) {
    this.S = S; const M = S.sess.J.meta, g = M.garden, core = S.core; this.L = []; this.things = [];
    // the gate, with a garden behind it
    this.gate = gardenGate(S, false); S.extra.push(this.gate);
    S.lock({ id: 'garden', at: P(g[0], g[1] - 5, g[2]), from: P(g[0], g[1] + 2, g[2]), item: 'key', toy: 'mouse', near: 24, up: 20, home: [[573, 387], [569, 362], [562, 330], [556, 262], [470, 214], [380, 176], [300, 168]].map(q => [q[0], -q[1]]), open: padlock(this.gate, { cam: [50, 9, -15], at: [6, 13, 1], to: [46, 8.4, -14], fov: 48, near: 24 }), was: () => this.gate.done() });
    // the pot
    this.from = V(M.hose[0], M.hose[2], -M.hose[1]); this.down = W(...DOWN, S.turf.y(DOWN[0], -DOWN[1])); this.brolly = new Brolly(S); this.n = 0; const a = M.pot[3] * PI / 180, pot = d => { const x = M.pot[0] + d * Math.cos(a), y = M.pot[1] + d * Math.sin(a); return P(x, y, S.ground(x, -y, M.pot[2] + 1), a); }; this.pot = pot;
    const plane = S.lock({ id: 'pot', at: P(DOWN[0], DOWN[1] - 4, this.down.y), from: pot(6), item: 'umbrella', toy: 'plane', near: 26, up: 13, home: [[466, -212], [440, -196], [400, -176], [320, -168]].map(q => [q[0], -q[1]]), open: OPEN.pot }); this.sits(plane, pot(1));
    // the pumpkin
    this.lid = new Lid(S); this.fm = new T.MeshBasicMaterial({ color: '#0d0603', toneMapped: false, fog: false, side: T.DoubleSide }); this.face = new T.Mesh(face(), this.fm); this.face.position.set(PUMP.x, PUMP.z, -PUMP.y); this.face.userData.nosh = this.face.userData.norefl = 1; core.scene.add(this.face); this.lit = 0; this.glow = 0; this.wax = new Item(S, 'candle', P(0, 0, -90)); this.wax.t.m.visible = false; this.flame = new Flame(S, this.wax); this.up = 0; this.t = 4;
    this.jack = this.sits(S.lock({ id: 'pumpkin', at: P(PUMP.x, PUMP.y, PUMP.z), item: 'candle', toy: 'penguin', near: 20, up: 17, see: 60, home: [[-10, 356], [20, 356], [30, 330], [30, 280], [40, 220], [120, 168]].map(q => [q[0], -q[1]]), open: OPEN.pumpkin, was: () => { this.lit = 1; this.off(1); } }), IN);
  }
  sits(L, p) { if (!L.free) { const t = this.S.locks.toy(L, p); t.p.set(p.x, p.y, p.z); t.yaw = p.yaw || 0; } return L; }
  off(k) { this.lid.off(k); }
  // where a drop comes down that leaves the hose now
  drop() {
    const D = this.S.sess.dust, a = this.from, b = this.down, me = this.S.sess.me.v, x = b.x + (Math.random() - .5) * 3.4, z = b.z + (Math.random() - .5) * 3.4, up = 21 + Math.random() * 2.4; let t = 0, y = a.y, v = up; const dome = this.brolly.k > .6 && Math.hypot(x - me.mid.x, z - me.mid.z) < 5.1 ? me.obj.position.y + me.d.roof + 6.6 : -99, low = Math.max(dome, b.y); while (t < 3 && (v > 0 || y > low)) { v = v * Math.exp(-D_ / 60) - G / 60; y += v / 60; t += 1 / 60; }
    const f = D_ / (1 - Math.exp(-D_ * t)), p = D.add(a.x, a.y, a.z, (x - a.x) * f, up, (z - a.z) * f, .13 + Math.random() * .12, t * 1.28, [1.5, 1.75, 2.0], .8, 1); p.f = low; p.floor = low; if (this.n++ % 7 === 0) this.S.later(t, () => D.add(x, low + .3, z, 0, .5, 0, .8, .7, [.62, .68, .74], .22, 0, 1.6));
  }
  tick(dt) {
    const S = this.S, me = S.sess.me, p = me.v.mid; this.brolly.tick(dt); this.flame.tick(dt); if (this.wax.t.m.visible) this.wax.tick(dt); const d = flat(p, this.down); if (d < 260 && dt > 0) { this.w = (this.w || 0) + dt * 62; while (this.w > 1) { this.w--; this.drop(); } } if (dt > 0) { const n = S.near(this.down); qloop('spray', d < 200 ? n.v * .5 : 0, n.pan || 0, 1); }
    if (S.mode === 'roam') { this.brolly.to = 0; if (d < 4.4 && !(this.wet > S.sess.t)) { this.wet = S.sess.t + 2.2; S.mood(me, 'startled'); me.a.hit({ sq: .5, bob: .6 }); sfx('splash', { v: .4 }); S.later(1.2, () => S.mood(me, 'awake')); } }
    // somebody in there lifts the lid, sees how bright it is out here and how dark in there, and goes down again
    const L = this.jack, t = L.t; if (!L.free && t && S.mode === 'roam') { if ((this.t -= dt) < 0) { this.t = 5 + Math.random() * 5; this.peek = 1.9; t.yaw = facing(t.p, p); } this.peek = Math.max(0, (this.peek || 0) - dt); const g = this.peek > .35 ? 1 : 0; if (g && this.up < .02 && dt > 0) { const n = S.near(this.lid.m.position); if (n.v > .05) sfx('wood', { ...n, v: n.v * .3 }); } this.up += (g - this.up) * (1 - Math.exp(-dt * 9)); t.p.y = lerp(IN.y, RIM - 2.75, this.up); this.lid.m.position.set(PUMP.x, RIM + 1.9 * this.up, -PUMP.y); this.lid.m.rotation.set(.16 * this.up, 0, .05 * this.up); this.lid.light(); }
    this.glow += (this.lit - this.glow) * (1 - Math.exp(-dt * 5)); const T_ = S.sess.t, k = this.glow * (1 + .10 * Math.sin(T_ * 9.1) + .07 * Math.sin(T_ * 15.7) + .05 * Math.sin(T_ * 27)); this.fm.color.setRGB(.004 + 2.5 * k, .002 + 1.05 * k, .001 + .20 * k);
  }
  dispose() { qloop('spray'); this.brolly.dispose(); this.lid.dispose(); this.wax.dispose(); this.flame.dispose(); this.S.core.scene.remove(this.face); this.face.geometry.dispose(); this.fm.dispose(); }
}
const OPEN = {
  // tin and water don't go together. Somebody with an umbrella stops right under the water
  *pot(S, L) {
    const X = S.shut, me = S.sess.me, t = L.t, [x, y] = DOWN, z = X.down.y, m = X.pot(6); S.go(me, [W(x + 1, y + 13)], 12); shot(S, [x + 19, y + 17, z + 8], [x - 1, y - 6, z + 6], 46, { e2: [x + 16, y + 15, z + 6.4], d: 6 }); me.eye = () => t.p.clone().setY(t.p.y + 2); yield () => me.pi.done; yield* S.spin(me, facing(me.v.mid, m), .35); t.yaw = facing(t.p, me.v.mid); t.sv = 2; sfx('tick', { v: .4 }); yield .5;
    X.brolly.to = 1; qsfx('brolly', { v: .7 }); S.mood(me, 'firm'); yield .7; S.go(me, [W(x, y + .4)], 6); yield () => me.pi.done; yield .3; shot(S, [x + 12, y + 6.5, z + 3.6], [x - 1, y - 5, z + 4.4], 48, { e2: [x + 10.5, y + 6, z + 3.2], d: 5 }); yield .9; yield t.hop(X.pot(4), 2, .4); tsfx('pat', { v: .5 }); t.sv = 2; yield .45; L.from = X.pot(5);
  },
  // it is dark in a pumpkin, until somebody comes with a light
  *pumpkin(S, L) {
    const X = S.shut, me = S.sess.me, t = L.t, q = X.lid.m, { x, y, z } = PUMP; X.peek = 0; X.up = 0; q.position.set(x, RIM, -y); q.rotation.set(0, 0, 0); X.lid.light(); t.p.set(IN.x, IN.y, IN.z); S.go(me, [W(x - 2, 357), W(x - 1, 368.2)], 9); shot(S, [x + 7, 344, z + 7], [x, 372, z + 6], 48, { e2: [x + 5.5, 347, z + 6], d: 5 }); me.eye = () => V(x, z + 8, -370); yield () => me.pi.done; yield* S.spin(me, H, .3); yield .2;
    X.wax.to(() => top(me, 'candle')); X.flame.light(); yield .9; const a = X.flame.tip.clone(), b = V(x, z + 4.4, -371.5), D = S.sess.dust; sfx('gust', { v: .25 }); yield* S.tween(.32, u => { const c = a.clone().lerp(b, u); c.y += Math.sin(u * PI) * .8; D.add(c.x, c.y, c.z, 0, .6, 0, .5, .3, [1.0, .5, .14], .9, 1); }, true); X.lit = 1; tsfx('lamp', { k: 2, v: .8 }); S.glint(V(x, z + 6, -369), [2.4, 1.1, .3], 8); S.mood(me, 'curious'); yield .9; X.flame.out(); yield .3;
    // somebody in there has noticed
    for (let i = 0; i < 2; i++) { yield* S.tween(.24, u => { q.position.y = RIM + Math.sin(u * PI) * 1.5; q.rotation.x = .14 * Math.sin(u * PI); X.lid.light(); }, true); sfx('wood', { v: .35 }); yield .16; } shot(S, [x + 12, 334, z + 19], [x + 4, 374, z + 9], 44, { e2: [x + 11, 337, z + 18], d: 5 }); yield .3; t.yaw = facing(t.p, me.v.mid); const y0 = t.p.y; tsfx('open', { v: .8 });
    yield* S.tween(.75, u => { X.off(u); t.p.y = lerp(y0, RIM - 1.6, ease(clamp(u * 1.6, 0, 1))); }, true); sfx('wood', { v: .6 }); S.puff(q.position.clone(), 6, .6); me.eye = () => t.p.clone().setY(t.p.y + 2); yield .5; for (const s of [.7, -1.4, .7]) { t.yaw += s; t.sv = 2; yield .24; } S.honk(me, .5); yield .4; yield t.hop(W(x + 12, 366, z + 7.6), 5, .5); tsfx('pat', { v: .5 }); yield .15; const f = P(x + 21, 353.6, z); yield t.hop(f, 3.4, .5); tsfx('pat', { v: .7 }); L.from = f; yield .25; X.wax.t.m.visible = false;
  },
};
