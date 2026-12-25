// Small things that matter in the open story, and the roof they travel on.
import * as T from 'three'; import { Thing, under } from '../tale/props.js'; import { V, lerp } from '../tale/stage.js'; import { sweep } from '../gfx/toys.js'; import { BITS, ONTOP } from './square/bits.js'; import { shape as ball } from './site/ball.js';
// half of a stick with two colours that wind round each other
const twist = (r, h, half, turns = 1.6, n = 40, m = 12) => { const P = [], N = [], X = []; for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const y = i / n, a = (half + j / m) * Math.PI + y * turns * 6.2832; P.push(Math.cos(a) * r, y * h, -Math.sin(a) * r); N.push(Math.cos(a), 0, -Math.sin(a)); if (i < n && j < m) { const q = i * (m + 1) + j; X.push(q, q + 1, q + m + 1, q + 1, q + m + 2, q + m + 1); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(X); return g; };
const PI = Math.PI, Cy = T.CylinderGeometry, lathe = (p, n = 36) => new T.LatheGeometry(p.map(a => new T.Vector2(...a)), n), star = (r, k, y) => { const s = new T.Shape(); for (let i = 0; i < 10; i++) { const a = i * PI / 5, q = i % 2 ? r * k : r; i ? s.lineTo(Math.sin(a) * q, Math.cos(a) * q) : s.moveTo(Math.sin(a) * q, Math.cos(a) * q); } return new T.ShapeGeometry(s).rotateX(-PI / 2).translate(0, y, 0); };
export const SHAPE = {
  ...BITS,
  ball: () => ball(1.9),
  cap: () => [[lathe([[0, .30], [.30, .30], [.42, .24], [.62, .22], [.74, .26], [.86, .16], [.90, 0], [.84, -.02], [.7, .06], [0, .1]], 44), '#d3d8dc', .16, 1], [new T.TorusGeometry(.58, .055, 10, 44).rotateX(PI / 2).translate(0, .235, 0), '#6db59a', .3], [star(.30, .45, .315), '#fff6dc', .3], ...[0, 1, 2, 3, 4, 5].map(i => [new Cy(.05, .05, .06, 10).translate(Math.cos(i * PI / 3) * .72, .27, Math.sin(i * PI / 3) * .72), '#8f979d', .2, 1])],
  candle: () => [[twist(.25, 2.9, 0), '#f3e9d6', .34], [twist(.25, 2.9, 1), '#c4281d', .34], [lathe([[0, 2.86], [.12, 2.87], [.20, 2.92], [.25, 2.9], [.26, 2.84]], 24), '#f6eedd', .3], [lathe([[.26, 0], [.44, .02], [.40, .09], [.30, .16], [.25, .30]], 24), '#f3e9d6', .34], ...[[.4, .9], [2.3, 1.3], [4.4, .7]].map(([a, l]) => [new T.CapsuleGeometry(.055, l, 4, 8).translate(Math.cos(a) * .25, 2.86 - l / 2, Math.sin(a) * .25), '#f6eedd', .3]), [new Cy(.032, .036, .34, 8).translate(0, 3.0, 0), '#2a2320', .9]],
  key: () => [[new T.TorusGeometry(.52, .13, 10, 28).rotateX(PI / 2).translate(-.95, .14, 0), '#c9a24a', .28, .9], [new Cy(.12, .12, 1.7, 12).rotateZ(PI / 2).translate(.38, .14, 0), '#c9a24a', .28, .9], [new T.BoxGeometry(.16, .13, .46).translate(1.08, .14, .26), '#c9a24a', .3, .9], [new T.BoxGeometry(.16, .13, .34).translate(.76, .14, .22), '#c9a24a', .3, .9], [new T.TorusGeometry(.30, .035, 6, 20).rotateX(PI / 2).translate(-1.55, .14, 0), '#b5342a', .7]],   // a small one, for a padlock
  acorn: () => [[lathe([[0, 0], [.10, .05], [.30, .30], [.62, .80], [.80, 1.35], [.84, 1.8], [.80, 2.0], [0, 2.0]]), '#d9962f', .22], [lathe([[0, 1.9], [.92, 1.86], [1.0, 2.0], [.98, 2.25], [.78, 2.62], [.40, 2.86], [0, 2.92]]), '#6d4524', .85], ...Array.from({ length: 34 }, (_, i) => { const r = i / 34, a = i * 2.4, q = 1.0 - r * .72; return [new T.SphereGeometry(.13, 8, 6).scale(1, .6, 1).translate(Math.cos(a) * q, 2.12 + r * .66, Math.sin(a) * q), i % 3 ? '#805430' : '#5e3b1e', .85]; }), sweep((t, o) => o.set(.10 * t * t * 3, 2.85 + t * .75, 0), t => .13 - .03 * t, '#5e3b1e', { n: 8, m: 8, ro: .9 })],
  // an ear of wheat as long as you are
  wheat: () => [[new Cy(.07, .09, 2.6, 8).rotateZ(PI / 2).translate(-1.1, .3, 0), '#d8b45a', .6], ...Array.from({ length: 15 }, (_, i) => { const k = i / 14, a = i * 2.4, r = .30 * (1 - k * .5); return [new T.SphereGeometry(.26, 10, 8).scale(1.5, .8, .8).rotateZ(.35 * Math.cos(a)).rotateY(-.35 * Math.sin(a)).translate(.2 + k * 1.7, .3 + Math.cos(a) * r, Math.sin(a) * r), i % 2 ? '#edbf55' : '#d79c33', .5]; }), ...Array.from({ length: 9 }, (_, i) => { const a = i * 2.4; return [new Cy(.012, .02, 1.3, 5).rotateZ(-PI / 2 + .28 * Math.cos(a)).rotateY(.28 * Math.sin(a)).translate(1.7 + i * .06, .3 + Math.cos(a) * .3, Math.sin(a) * .3), '#f0cf7a', .6]; })],
  // a slice off the picnic's loaf, with a bite of nothing out of it yet
  bread: () => { const g = (k, d) => { const s = new T.Shape(); [[-1, -1.05], [1, -1.05], [1, .1], [1.2, .45], [.95, .95], [.35, 1.12], [-.35, 1.12], [-.95, .95], [-1.2, .45], [-1, .1]].forEach(([x, y], i) => i ? s.lineTo(x * k, y * k) : s.moveTo(x * k, y * k)); return new T.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: .05, bevelThickness: .05, bevelSegments: 2 }).rotateX(-PI / 2); }; return [[g(1.05, .34), '#b9742c', .7], [g(.90, .40).translate(0, -.03, 0), '#f3dda8', .85]]; },
};
// how a thing lies on a roof: ahead of its middle, how high, how big, turned
const ON = { ...ONTOP, ball: { x: -.05, y: .02, k: .62, r: [.3, .5, 0] }, cap: { x: .52, y: .05, k: .92, r: [.0, 0, 0] }, acorn: { x: .30, y: .06, k: .70, r: [0, .4, 0] }, candle: { x: .46, y: -.02, k: .86, r: [0, 0, 0] }, key: { x: .15, y: .06, k: .9, r: [0, .5, 0] }, wheat: { x: .1, y: .02, k: .8, r: [0, .35, 0] }, bread: { x: .30, y: .02, k: .80, r: [0, .3, 0] } }, Q = new T.Quaternion(), E = new T.Euler(), QA = new T.Quaternion();
// its drawing. The key for padlocks is another than the one that winds you up
export const pict = k => k === 'key' ? 'padkey' : k;
// where it lies on that car now: [place, turn, how big]. up: how much higher, when something else lies below it
export const top = (o, kind, up = 0) => { const v = o.v, w = ON[kind], q = Q.copy(v.obj.quaternion).multiply(v.tilt.quaternion).multiply(QA.setFromEuler(E.set(...w.r))); return [v.obj.position.clone().addScaledVector(v.f, w.x).addScaledVector(v.u, v.d.roof + w.y + up + v.tilt.position.y), q, w.k]; };
// A thing in a place: it lies there, somebody holds it, or it is on its way. Once it is yours (S.gain) and on your roof, Top shows it
export class Item {
  constructor(S, kind, at) { this.S = S; this.kind = kind; (S.items ||= []).push(this); this.t = new Thing(S.core, S.sess.rv, SHAPE[kind](), at.x, at.y, at.z, 0, { lift: 1.2, shade: kind === 'acorn' ? [2.6, 2.6, .6] : [2.2, 2.2, .5] }); this.p = V(at.x, at.y, at.z); this.on = null; this.spin = 0; }
  // on: a car, or a function that gives [place, turn]
  to(on, d = 0) { this.from = { p: this.t.m.position.clone(), q: this.t.m.quaternion.clone(), t: 0, d }; this.on = on; this.t.m.visible = true; return this; }
  lie(x, y, z) { this.t.m.visible = true; this.on = null; this.from = null; this.p.set(x, y, z); this.t.m.position.copy(this.p); this.t.m.scale.setScalar(1); this.t.m.rotation.set(0, 0, 0); this.t.light(); return this; }
  toss(a, h = 5, d = .7, then) { this.t.m.visible = true; this.on = null; this.from = null; this.air = { a: this.t.m.position.clone(), b: V(a.x, a.y, a.z), t: 0, d, h, then }; return this; }
  tick(dt) {
    const m = this.t.m, sh = this.t.sh; if (this.air) { const A = this.air; A.t += dt; const k = Math.min(1, A.t / A.d); m.position.lerpVectors(A.a, A.b, k); m.position.y += Math.sin(k * PI) * A.h; m.quaternion.setFromEuler(E.set(k * 9, k * 5, 0)); m.scale.setScalar(1); if (sh) sh.visible = false; this.t.light(); if (k >= 1) { this.air = null; this.lie(A.b.x, A.b.y, A.b.z); A.then && A.then(); } return; }
    if (!this.on) { if (sh) sh.visible = true; if (this.spin) m.rotation.y += this.spin * dt; return; } if (sh) sh.visible = false;
    const [p, q, k = 1] = typeof this.on === 'function' ? this.on() : top(this.on, this.kind);
    const F = this.from; if (F && F.d && F.t < F.d) { F.t += dt; const e = Math.min(1, F.t / F.d), s = e * e * (3 - 2 * e); m.position.lerpVectors(F.p, p, s); m.position.y += Math.sin(e * PI) * 1.6; m.quaternion.slerpQuaternions(F.q, q, s); m.scale.setScalar(lerp(m.scale.x, k, s)); } else { m.position.copy(p); m.quaternion.copy(q); m.scale.setScalar(k); if (this.on === this.S.sess.me) m.visible = !this.S.have(this.kind); } if (m.visible) this.t.light();
  }
  get flies() { const F = this.from; return !!this.air || !!(F && F.d && F.t < F.d); }
  dispose() { this.t.dispose(); }
}
// What you carry, on your roof. It belongs to you and not to a place, so every place has one of these and shows what stands up in your pockets (pockets.js). A place that has roof_ sees to it by itself
export class Top {
  constructor(S) { this.S = S; this.k = null; this.t = null; this.u = 1; }
  pop() { this.u = 0; }   // it hops up there
  tick(dt = 0) {
    const S = this.S, me = S.sess.me, k = !S.roof_ && SHAPE[S.map.has] ? S.map.has : null; if (k !== this.k) { this.k = k; if (this.t) this.t.dispose(); this.t = k && new Thing(S.core, S.sess.rv, SHAPE[k](), 0, -50, 0, 0, { lift: 1.2 }); } if (!this.t) return;
    const m = this.t.m; m.visible = me.v.obj.visible && !(k === 'umbrella' && S.unrolled()) && !(S.items || []).some(i => i.kind === k && i.on === me && (i.flies || i.t.m.visible)); if (!m.visible) return; const [p, q, s] = top(me, k); this.u = Math.min(1, this.u + dt * 3.4); m.position.copy(p).addScaledVector(me.v.u, Math.sin(this.u * PI) * 3); m.quaternion.copy(q); m.scale.setScalar(s * Math.min(1, .3 + this.u * 1.4)); this.t.light();
  }
  dispose() { if (this.t) this.t.dispose(); this.t = null; }
}
export { under };
