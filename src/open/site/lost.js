// Three who got lost out here: a robot in the box with the padlock, a beetle at the dark end of the pipe, and a kite that came down in the tree house on the other side of the water.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V, clamp, lerp, ease } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js';
import { padlock, eyes } from '../square/lost.js'; import { qsfx } from '../square/sound.js'; import { SHAPE, Item, top } from '../things.js'; import { Flame } from '../flame.js'; import { P, KH, hill } from './ground.js';
const PI = Math.PI, H = PI / 2, W = (x, y, z = 0) => V(x, z, -y), Bx = (w, h, d, x, y, z) => new T.BoxGeometry(w, h, d).translate(x, y, z), over = (S, d, f) => { const t0 = S.sess.t; return () => { const k = Math.min(1, (S.sess.t - t0) / d); f(k); return k >= 1; }; };
const shot = (S, e, a, f = 40, o = {}) => { const at = q => [q[0], q[2], -q[1]]; S.cam({ x: 0, y: 0, z: 0, yaw: 0 }, at(e), at(a), f, { ...o, e2: o.e2 && at(o.e2), a2: o.a2 && at(o.a2) }); };
const RIM = KH + 25.4, BOX = [-786, 378], TURN = .55, tube = (s, z = 1.8) => { const x = -700 + Math.cos(TURN) * s, y = -20 + Math.sin(TURN) * s; return P(x, y, hill(-700, -20) + z, TURN + PI); }, HIGH = [92, -50, 84], DEEP = -14;   // tube(-63) is its mouth
// hung at its back, z runs to the front
const lid = () => [[Bx(46, 4.6, 26, 0, 2.3, 13), '#c98f24', .4], [Bx(44, .9, 24, 0, 4.9, 13), '#e8a92a', .35], [Bx(14, 1.3, 2, 0, 6.6, 13), '#2a2d31', .5], ...[-6, 6].map(x => [Bx(2, 2, 2, x, 5.6, 13), '#2a2d31', .5]), [Bx(4.4, 5.2, .6, 0, 1.4, 26.3), '#aab0b6', .3, .9]];
export class Lost {
  constructor(S) {
    this.S = S; const K = this.things = [], T_ = (f, p, o) => { const t = new Thing(S.core, S.sess.rv, f(), p.x, p.y, p.z, p.yaw, { lift: 4, ...o }); K.push(t); return t; }, sits = (L, p) => { if (!L.free) { const t = S.locks.toy(L, p); t.p.set(p.x, p.y, p.z); t.yaw = p.yaw; } return L; };
    this.lid = T_(lid, P(BOX[0], 391, RIM), { lift: 9 }); this.shut = T_(padlock, P(BOX[0], 364.4, RIM - 2.4, H)); this.key = T_(SHAPE.key, P(0, 0, -90), { lift: 1 }); this.key.m.visible = false; this.eyes = T_(eyes, { ...tube(DEEP, 3.4) }, { gain: 3, lift: 0 }); this.eyes.m.scale.setScalar(1.5); this.wax = new Item(S, 'candle', P(0, 0, -90)); this.wax.t.m.visible = false; this.flame = new Flame(S, this.wax); this.t = 3; this.kn = 0;
    const [x, y] = BOX, m = tube(-66), z = hill(x, 350);
    this.box = sits(S.lock({ id: 'chest', at: P(x, 360, z), from: P(x, 356, z), item: 'key', toy: 'robot', near: 20, up: 22, home: [[-740, -330], [-704, -360], [-700, -430], [-560, -440]], open: OPEN.chest, last: OPEN.gone, was: () => { this.lid.m.rotation.x = -1.95; this.shut.m.position.set(x + 9, z + 1.1, -352); this.shut.m.rotation.set(H, 0, .7); this.shut.light(); } }), P(x, 378, KH + 10, -H));
    this.pipe = sits(S.lock({ id: 'pipe', at: m, from: tube(-52), item: 'candle', toy: 'beetle', near: 24, up: 17, home: [[-770, 40], [-800, -60], [-772, -230], [-704, -330], [-700, -430], [-560, -440]], open: OPEN.pipe, last: OPEN.off, was: () => { this.eyes.m.visible = false; } }), tube(DEEP)); if (this.pipe.t) this.pipe.t.show(false);
    this.kite = sits(S.lock({ id: 'tree', at: P(...HIGH), item: 'umbrella', toy: 'kite', near: 30, see: 380, tall: 400, up: 11, seen_: () => { const p = S.sess.me.v.mid; return p.y > 196 || p.y > 82 && S.sess.me.c.ground > 1 && Math.hypot(p.x - HIGH[0], p.z + HIGH[1]) < 60; }, open: OPEN.kite, last: OPEN.wind }), P(...HIGH, PI));
  }
  // somebody in that box would like to be let out
  tick(dt) {
    const S = this.S, me = S.sess.me.v.mid, n = S.near(P(...BOX, 20)); this.flame.tick(dt); if (this.wax.t.m.visible) this.wax.tick(dt);
    if (!this.box.free && S.mode === 'roam') { if ((this.t -= dt) < 0) { if (n.v > .02) { this.kn = 1; for (const w of [0, .22, .44]) S.later(w, () => { sfx('tin', { ...n, v: Math.min(.7, n.v * 2), k: .7 }); this.kv = 1; }); } this.t = 5 + Math.random() * 5; } this.kv = Math.max(0, (this.kv || 0) - dt * 7); this.lid.m.rotation.x = -.045 * Math.sin(this.kv * PI); if (this.kv > 0) this.lid.light(); }
    if (!this.pipe.free) { const t = (S.sess.t * .23) % 1; this.eyes.m.scale.y = t < .025 || t > .06 && t < .08 ? .12 : 1.5; this.eyes.m.position.y = tube(DEEP, 3.4).y + .12 * Math.sin(S.sess.t * 1.3); }
    const k = this.kite, t = k.t; if (t && !k.free) t.yaw = PI + .16 * Math.sin(S.sess.t * 1.7) + .07 * Math.sin(S.sess.t * 4.1); if (this.up) this.sail(dt);
  }
  // the wind takes it, a turn over the building site and away over the roofs
  sail(dt) { const u = this.up, q = u.t; u.k += dt / 11; if (u.k >= 1) { q.show(false); this.up = null; return; } this.way ||= new T.CatmullRomCurve3([u.a, W(0, -30, 112), W(-150, 90, 170), W(-380, 90, 235), W(-520, 260, 262), W(-380, 470, 300), W(-60, 640, 380), W(420, 900, 560)]); const s = ease(Math.min(1, u.k * 1.02)) * .7 + u.k * .3, p = this.way.getPoint(clamp(s, 0, 1)), d = this.way.getTangent(clamp(s, 0, 1)), w = S_(this.S.sess.t); q.p.copy(p); q.yaw = Math.atan2(-d.z, d.x) + w * .3; q.tick(dt); q.t.m.rotation.set(w * .35, q.yaw, .5 + w * .1, 'YZX'); }
  dispose() { this.flame.dispose(); this.wax.dispose(); for (const t of this.things) t.dispose(); if (this.up) this.up.t.dispose(); }
}
const S_ = t => Math.sin(t * 2.1) + .4 * Math.sin(t * 5.3);
const OPEN = {
  // a small lock, and a key that somebody has carried through the whole town
  *chest(S, L) {
    const X = S.lost, me = S.sess.me, k = X.key.m, l = X.shut.m, d = X.lid.m, t = L.t, [x] = BOX, z = L.at.y; d.rotation.x = 0; S.go(me, [W(x, 343)], 8); shot(S, [x + 17, 336, z + 7], [x + 1, 364, z + 16], 46, { e2: [x + 14, 341, z + 9], d: 4 }); me.eye = () => l.position; yield .7; const a = me.v.obj.position.clone().setY(me.v.mid.y + 1.4), b = V(l.position.x, l.position.y - 2.1, l.position.z + 1.6); k.visible = true;
    yield over(S, .8, q => { const s = ease(q); k.position.lerpVectors(a, b, s); k.position.y += Math.sin(q * PI) * 5; k.rotation.set(q * 5 * (1 - s), H * s, 0); X.key.light(); }); sfx('tick', { v: .8 }); yield .25; yield over(S, .3, q => { k.rotation.x = q * H; }); sfx('wood', { v: .6 }); qsfx('twist', { v: .5 }); k.visible = false; yield .25; const p = l.position.clone();
    yield over(S, .75, q => { l.position.set(p.x + 9 * q, lerp(p.y, z + 1.1, q * q), p.z + 12.4 * q); l.rotation.set(H * q, H * (1 - q), .7 * q); X.shut.light(); }); sfx('tin', { v: .7 }); yield .3; shot(S, [x - 30, 326, z + 35], [x - 1, 370, z + 25], 34, { e2: [x - 24, 331, z + 33], d: 4 }); me.eye = () => V(x, z + 25, -372); yield .3; tsfx('open', { v: 1 }); yield over(S, .9, q => { d.rotation.x = -1.95 * ease(q) - .1 * Math.sin(Math.max(0, q - .75) * 4 * PI); X.lid.light(); }); sfx('wood', { v: .5 });
    t.t.gain = 1.25; yield .35; yield t.hop(P(x, 366.8, RIM), 7, .5); tsfx('pat', { v: .6 }); for (const s of [.8, -1.6, .8]) { t.yaw += s; t.sv = 2; sfx('tick', { v: .4 }); yield .28; } S.honk(me, .5); yield .5; yield t.hop(L.from, 3, .55); sfx('tin', { v: .5 }); t.sv = -5; yield .3;
  },
  // through the open gate and home
  *gone(S, L, t) { const [x] = BOX, me = S.sess.me; me.eye = () => t.p.clone().setY(t.p.y + 3); t.go(L.home.map(q => ({ x: q[0], z: q[1] })), (a, b) => S.ground(a, b, t.p.y), 6); shot(S, [x - 9, 335, L.at.y + 6], [x + 30, 340, L.at.y + 3], 42, { at: () => t.p.clone().setY(t.p.y + 2) }); yield .5; S.honk(me, .5); yield 1.9; },
  // as dark in there as in the drain. Two eyes, and then a light
  *pipe(S, L) {
    const X = S.lost, me = S.sess.me, e = X.eyes.m, t = L.t, m = tube(-74), z = m.y; S.go(me, [V(m.x, 0, m.z)], 8); me.eye = () => e.position; { const a = tube(-92), b = tube(-86), q = tube(-30); shot(S, [a.x - 2.5, 4 - a.z, z + 5.4], [q.x, -q.z, z + 2.6], 34, { e2: [b.x - 2.5, 4 - b.z, z + 4.6], d: 4.4 }); } yield 1.4; S.honk(me, .4); yield .3; e.position.y += 1; sfx('tick', { v: .4 }); yield .7;
    X.wax.to(() => top(me, 'candle')); X.flame.light(); yield .5; t.t.gain = 3.2; t.show(true); e.visible = false; t.p.copy(e.position).setY(tube(0).y); t.yaw = TURN + PI; t.sv = 3; yield .5;
    const y = tube(0).y; for (const [s, h, d] of [[-20, 1.6, .3], [-27, 2, .28]]) { yield t.hop(tube(s), h, d); tsfx('pat', { v: .4 }); yield .06; } t.t.gain = 2.2; yield .45; S.mood(me, 'happy'); shot(S, [m.x + 30, -m.z + 34, z + 9], [m.x + 11, -m.z + 5, z + 3], 38, { e2: [m.x + 24, -m.z + 30, z + 8], d: 3 }); for (const s of [-36, -44, -52]) { yield t.hop(tube(s), 1.8, .28); tsfx('pat', { v: .5 }); yield .04; } t.t.gain = 1.4; t.p.y = y; yield .2; X.flame.out(); S.later(3.4, () => { X.wax.t.m.visible = false; });
  },
  // off it goes, past you and out into the night
  *off(S, L, t) { const me = S.sess.me, b = tube(-40), a = tube(-80); shot(S, [b.x, -b.z + 5, b.y + 6], [a.x, -a.z, a.y + 2], 46, { a2: [a.x - 14, 14 - a.z, a.y + 1], d: 2.2 }); me.eye = () => t.p.clone().setY(t.p.y + 2); t.go([[-764, 50], [-782, 44], [-800, 10]].map(q => ({ x: q[0], z: q[1] })), (x, z) => S.ground(x, z, t.p.y), 6); S.honk(me, .5); yield 2.2; },
  // it has been up here since the last big wind, and nobody can fly who has nobody to pull
  *kite(S, L) {
    const t = L.t, [x, y, z] = HIGH, me = S.sess.me; t.yaw = PI; S.go(me, [W(70, y)], 8); shot(S, [67, -60, z + 5.4], [x - 5, y - 1, z + 2.6], 38, { e2: [70, -58, z + 4.8], d: 4 }); me.eye = () => t.p.clone().setY(t.p.y + 3); yield 1.1; S.honk(me, .6); yield .2; yield t.hop(t.p, 2.4, .3); sfx('tick', { v: .5 }); yield .4; for (const s of [.5, -1, .5]) { t.yaw += s; t.sv = 2; yield .22; } L.from = P(x - 6, y, z);
  },
  // to the edge, and there the wind takes it
  *wind(S, L, t) {
    const [x, y, z] = HIGH, me = S.sess.me; shot(S, [94, -40, z + 10], [40, -52, z + 6], 50, {}); me.eye = () => t.p.clone().setY(t.p.y + 3); t.go([{ x: 60, z: 61 }, { x: 44, z: 54 }], () => z, 7); yield () => !t.path.length && !t.q; t.yaw = PI; yield .5; sfx('gust', { v: .6 }); yield .35; L.t = null; S.lost.up = { t, k: 0, a: t.p.clone() }; tsfx('hop', { v: .6 }); shot(S, [2, -82, z + 3], [52, -46, z + 13], 50, { a2: [44, -42, z + 22], d: 1.8 }); yield .7; S.mood(me, 'happy'); S.honk(me, .8); yield 1.1; shot(S, [44, -66, z + 9], [0, -30, z + 24], 27, { at: () => t.p.clone().setY(t.p.y + 2) }); yield 3; me.eye = null;
  },
};
