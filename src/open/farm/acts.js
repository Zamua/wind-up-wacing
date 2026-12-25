// The scenes of the fields. Nobody speaks. Places as in the bake: x to the east, y to the north.
import { V, clamp, lerp, facing, rel, ease } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { P, CROSS, ARCH, SCARE, BAY } from './day.js'; import { fsfx } from './sound.js'; import { straw } from './big.js'; import * as T from 'three';
const PI = Math.PI, H = PI / 2, W = (x, y, z = 0) => V(x, z, -y), W0 = { x: 0, y: 0, z: 0, yaw: 0 };
const shot = (S, e, a, f = 40, o = {}) => { const at = q => [q[0], q[2], -q[1]]; S.cam(W0, at(e), at(a), f, { ...o, e2: o.e2 && at(o.e2), a2: o.a2 && at(o.a2) }); };
const eng = (S, a = 0, u = 0, s = 0) => rel({ ...S.eng.p, yaw: S.eng.yaw }, a, u, s), top = S => () => S.eng.at(3, 12), on = S => ({ x: S.eng.p.x, y: S.eng.p.y, z: S.eng.p.z, yaw: S.eng.yaw });
export const ACT = {
  // round and round whoever stands there with their arms out, because it looks like somebody to hold on to
  *found(S) {
    const me = S.sess.me, e = S.eng, a0 = S.ringAt; e.stop(); const b0 = S.ring(a0), g = b => ({ ...b, y: S.ground(b.x, b.z, 40) }), b = g(b0), back = g(S.ring(a0 - .52)), far = g(S.ring(a0 - 1.1)); e.place(b.x, b.z, b.yaw, b.y); e.fear = .9; e.lids(.1); S.put(me, { ...far, y: far.y + 1 }); me.eye = () => e.at(0, 5); S.mood(me, 'curious');
    S.cam(b, [-44, 13, 3], [4, 5, 0], 42, { e2: [-34, 10, 2], d: 4 }); S.go(me, [back].map(q => [q.x, q.z]), 9); yield 2.3; S.honk(me, .4); e.hop(1.3); e.smoke = 0; yield .25; fsfx('toot', { v: .5, k: 1.35 }); e.puffs(9); yield .5;
    // it turns round, very slowly, and there you are
    S.cam(on(S), [-19, 5.2, -7.4], [0, 5.6, 0], 40, { e2: [-17, 5, -6], d: 7 }); e.look(() => me.v.mid); e.face(facing(e.p, me.v.mid)); yield 1.5; e.lids(-.15); yield .7; e.lids(.45); e.fear = .5; yield .8; S.mood(me, 'warm'); S.hop(me, .6); S.honk(me, .35); yield .8; e.fear = .2; e.lids(.1); e.toot(.5); yield .9;
    // what it has lost
    const q = on(S); S.cam(q, [21, 6.4, 8], [1, 6.6, 0], 40, { e2: [18, 6.2, 6.4], d: 8 }); S.hud.bubble('e', 'wagon', top(S), { t: 5 }); e.look(() => eng(S, -30, 5, 0)); yield .9; for (let i = 0; i < 3; i++) { fsfx('hook', { v: .45, k: 1 }); e.hop(.35); yield .55; } e.lids(.62); e.look(() => eng(S, 14, -2, 0)); yield 1.3; S.mood(me, 'firm'); S.hop(me, 1); tsfx('answer', { v: .5 }); e.look(() => me.v.mid); yield .5; e.lids(-.05); e.fear = 0; e.smoke = 1; e.toot(.9, 2); e.hop(1.2); yield 1.2;
  },
  // the hen has the best seat in the yard
  *hen(S) {
    const me = S.sess.me, h = S.nest, w = S.wag[0], c = { x: w.p.x, y: w.p.y, z: w.p.z, yaw: w.yaw }; me.eye = () => h.at('head'); S.mood(me, 'curious'); S.cam(c, [46, 14, 20], [2, 11, 0], 44, { e2: [40, 12, 17], d: 5 }); S.go(me, [[rel(c, 19, 0, -5).x, rel(c, 19, 0, -5).z]], 9); h.eyes = 1; h.look(me.v.mid, 1); yield 1.3; S.honk(me, .4); yield .3; h.a.set({ up: .5 }); h.cluck(5, 1); h.a.hit({ sp: 12 }); yield .8; h.a.set({ up: 0 }); S.hud.bubble('h', 'wheat', () => h.at('head').setY(h.at('head').y + 6), { t: 3.2 }); h.cluck(2); yield 1.8; S.mood(me, 'firm'); yield .5;
  },
  *swap(S) {
    const me = S.sess.me, h = S.nest, w = S.wag[0], c = { x: w.p.x, y: w.p.y, z: w.p.z, yaw: w.yaw }, q = rel(c, 17, 0, -9), g = V(q.x, S.ground(q.x, q.z, 30), q.z); S.map.carry('wheat'); S.cam(c, [48, 14, 27], [6, 9, -3], 46, { e2: [42, 12, 23], d: 6 }); const s = rel(c, 25, 0, -4); S.go(me, [[s.x, s.z]], 9); h.eyes = 1; h.look(me.v.mid); me.eye = () => h.at('head'); yield 1.4; S.mood(me, 'happy'); const it = S.ear; it.to(me); yield .1; S.map.carry(null); it.toss({ x: g.x, y: g.y + .5, z: g.z }, 6, .6); tsfx('hop', { v: .6 }); yield .7;
    h.look(g); h.cluck(6, 1); yield .5; const l = rel(c, 11, 0, -9); h.over({ x: l.x, y: S.ground(l.x, l.z, 30), z: l.z }, .8, 10); yield 1.1; h.face(g); for (let i = 0; i < 4; i++) { h.a.set({ hp: -1.5 }); yield .16; h.a.set({ hp: -.9 }); sfx('tick', { v: .4 }); yield .16; } it.t.m.visible = false; h.a.set({ hp: 0 }); h.cluck(3); yield .4;
    // what she was sitting on
    S.cam(c, [13, 11, 7], [0, 5.4, 0], 36, { e2: [11, 10, 6], d: 4 }); S.mood(me, 'curious'); fsfx('pop', { v: .4 }); yield 1.4; S.hop(me, .9); S.mood(me, 'warm'); w.bv = 1; yield .7;
  },
  // there it is again, all of it
  *whole(S) {
    const me = S.sess.me, e = S.eng, R = S.row; S.go(me, [[BAY.x + 30, BAY.z + 4]], 10); const a = S.rail(.17), b = { ...a, y: S.ground(a.x, a.z, 30) }; me.eye = () => e.at(0, 5); S.fade = 1; S.fadeTo = 0; S.fadeV = 3; e.place(b.x, b.z, b.yaw, b.y); const L = R.drop(); L.sort((p, q) => q.i - p.i); for (const w of L) R.hitch(w, S.behind); R.tick(.001); const m = rel(b, -2, 1, -19); S.put(me, { x: m.x, y: S.ground(m.x, m.z, 30) + 1, z: m.z, yaw: b.yaw - H * .7 });
    S.cam(b, [22, 9, 21], [-8, 4, 0], 44, { e2: [17, 7.6, 17], d: 6 }); e.smoke = 1; e.look(() => R.L[2].p); yield 1.2; for (const w of [...R.L]) { fsfx('hook', { v: .7 }); w.bob = .9; S.later(.12, () => w.bob = 0); e.hop(.5); yield .42; } e.lids(-.2); yield .5; e.look(() => me.v.mid); e.toot(1, 3); e.puffs(16, 1.3); S.mood(me, 'happy'); S.hop(me, 1.2); S.honk(me, .7); yield 1.4;
    // home is on the other side
    S.hud.bubble('e', 'track', top(S), { t: 3 }); e.look(W(1640, -2280, 40)); yield .7; shot(S, [1664, -1940, 132], [1640, -2270, 22], 38, { e2: [1656, -1980, 120], d: 5 }); yield 2.6;
  },
  *penned(S) {
    const [x0, x1, y0, y1] = S.sess.J.meta.pen, e = S.eng; shot(S, [x0 - 84, (y0 + y1) / 2 + 26, 50], [(x0 + x1) / 2, (y0 + y1) / 2, 16], 46, { e2: [x0 - 64, (y0 + y1) / 2 + 20, 42], d: 4 }); for (const s of S.flock.L) { s.eyes = 1; s.face(W(x0 - 20, y1)); } yield .5; for (const i of [0, 3, 1]) { S.flock.L[i].baa(.9 + i * .06); yield .35; } S.flock.L[2].hop(); yield .7; if (S.k > 1) { const b = on(S); S.cam(b, [24, 8, 16], [0, 5, 0], 42, { e2: [21, 7, 13], d: 4 }); e.look(() => S.sess.me.v.mid); e.toot(1, 2); e.hop(1); yield 1.5; } for (const s of S.flock.L) s.eyes = 0;
  },
  // whoever has lost here clears the way
  *free(S) {
    const t = S.trestle, l = S.lead, p = t.p, e = S.eng; shot(S, [p.x - 46, -p.z + 34, p.y + 24], [p.x + 10, -p.z, p.y + 6], 42, { e2: [p.x - 38, -p.z + 28, p.y + 19], d: 5 }); S.put(l, { x: p.x + 30, y: S.ground(p.x + 30, p.z - 16, 40) + 1, z: p.z - 16, yaw: -H - .9 }); S.mood(l, 'firm'); yield .9; S.honk(l, .5); t.away(); tsfx('rev', { v: .5 }); yield 1.5; S.mood(l, 'warm'); S.hop(l, .7); if (S.k > 1) e.toot(1, 2); yield 1.2;
  },
  // over to the other side, between two of the big ones
  *cross(S) {
    const me = S.sess.me, e = S.eng, R = S.row, tr = S.train, x = CROSS.x, gy = (y, q = x) => S.ground(q, -y, 60); tr.off(); tr.on = false; const go = (y0, y1, v) => e.go([...S.along(y0, y1)], v); { const b = S.railY(-2176); e.place(b.x, b.z, b.yaw, gy(-2176)); R.fresh(); R.tick(.001); } S.put(me, { x: x - 24, y: gy(-2196, x - 24) + 1, z: 2196, yaw: -H }); S.mood(me, 'firm'); e.look(W(x, -2300, 30)); e.lids(.05);
    shot(S, [x - 50, -2134, 46], [x + 4, -2216, 26], 44, { e2: [x - 42, -2146, 40], d: 4 }); S.honk(me, .5); yield .8; tr.send(5.6, 1); yield 1.1; e.fear = .5; e.look(() => S.lampAt); me.eye = () => S.lampAt; S.mood(me, 'curious'); yield 1.2;
    // the bells know it first
    shot(S, [x - 8, -2222, 31], [x - 2, -2160, 31], 46, { e2: [x - 7, -2219, 30.4], d: 5 }); e.fear = 1; e.lids(-.2); e.look(() => V(clamp(tr.x, x - 900, x + 900), 100, 2270)); me.eye = () => V(clamp(tr.x, x - 900, x + 900), 100, 2270); S.mood(me, 'startled'); yield 2.1; shot(S, [x + 62, -2146, 52], [x - 60, -2290, 62], 58, { e2: [x + 58, -2142, 50], d: 9 }); yield 1.1; e.lids(1); e.hop(1.4); S.puff(me.v.mid, 6, 1); yield 3.2; shot(S, [x - 38, -2160, 33], [x + 16, -2184, 28], 44, { e2: [x - 36, -2162, 32], d: 6 }); yield () => tr.x === null || tr.nose - 5200 > 0; yield .8;
    // quiet. One eye, then the other
    tr.off(); e.fear = .35; e.lids(.55); e.look(() => me.v.mid); yield .9; e.lids(0); S.mood(me, 'warm'); S.honk(me, .4); S.hop(me, .6); S.go(me, [[x - 22, 2222], [x - 8, 2300], [x - 30, 2344]], 24, { through: true }); yield 1.9; e.lids(.1); e.toot(.6); yield .5;
    shot(S, [x + 42, -2262, 40], [x - 4, -2212, 27], 44, { e2: [x + 40, -2322, 38], a2: [x - 4, -2276, 27], d: 6.5 }); go(-2176, -2332, 15); e.look(() => me.v.mid); yield () => S.wag[S.lastI].p.z > 2266; const w = R.L.pop(), wp = w.p.clone(); fsfx('hook', { v: .9, k: .7 }); w.set(x, 2268, -H, wp.y + 1).light(); yield .9; S.honk(me, .4); yield .6;
    // it isn't all there
    tr.send(6.1, -1); yield .7; e.look(() => w.p); me.eye = () => w.p; S.mood(me, 'startled'); S.hud.bubble('a', 'bang', () => S.above(me), { t: 1.2 }); shot(S, [x - 34, -2352, 34], [x + 2, -2262, 27], 40, { e2: [x - 26, -2340, 31], d: 3 }); e.lids(-.25); e.fear = .8; yield 1.2; S.put(me, { x: x - 22, y: gy(-2226, x - 22) + 1, z: 2226, yaw: -H }); S.mood(me, 'cross');
    shot(S, [x - 48, -2246, 38], [x, -2268, 28], 46, { e2: [x - 50, -2282, 38], a2: [x, -2312, 27], d: 4.2 }); S.put(me, { x, y: gy(-2240) + 1, z: 2240, yaw: -H }); tsfx('rev', { v: .8 }); S.go(me, [[x, 2262], [x, 2346]], 19, { through: true }); let last = 0; yield () => { const z = me.v.mid.z; if (z > w.p.z - 6.6 && z !== last) { last = z; w.d += z + 6.6 - w.p.z; w.set(x, z + 6.6, -H, w.p.y + 1).light(); if (Math.random() < .3) S.puff(me.v.mid.clone().setY(me.v.mid.y - .4), 2, .6); } return w.p.z > 2338; }; me.pi.halt(); R.hitch(w); fsfx('hook', { v: 1 });
    // and there it goes
    shot(S, [x - 40, -2384, 32], [x + 2, -2300, 40], 56, { e2: [x - 38, -2388, 31], d: 6 }); e.look(() => V(clamp(tr.x, x - 900, x + 900), 90, 2270)); me.eye = () => V(clamp(tr.x ?? x, x - 900, x + 900), 90, 2270); yield () => tr.nose > -60 || tr.x === null; me.a.hit({ bob: 3 }); S.puff(me.v.mid, 14, 1.4); e.hop(1.2); e.lids(1); yield 2.2; S.fade = 0; e.fear = 0; e.lids(0); e.look(() => me.v.mid); me.eye = () => e.at(0, 5); S.mood(me, 'happy'); S.honk(me, .6); e.toot(1, 3); yield 1.4;
    // as fast as it can
    { const b = S.railX(1420); e.place(b.x, b.z, b.yaw, S.ground(b.x, b.z, 30)); R.fresh(); R.tick(.001); const m = S.railX(1450); S.put(me, { x: 1440, y: S.ground(1440, 2432, 30) + 1, z: 2432, yaw: PI }); } e.look(null); e.lids(.5); e.smoke = 3; e.go(S.railTo(1420), 56); S.go(me, [[1300, 2434], [1238, 2430]], 38); me.eye = () => e.at(0, 5); shot(S, [1330, -2424, 15], [1420, -2454, 12], 48, { e2: [1262, -2424, 14], a2: [1330, -2454, 11], d: 3.4 }); fsfx('toot', { v: .8, n: 2 }); yield 2.4;
    shot(S, [1234, -2414, 30], [1180, -2474, 18], 46, { e2: [1228, -2420, 26], d: 5 }); yield () => e.p.z > 2466; S.boards.crash(); fsfx('steam', { v: .8 }); S.sess.shake = .5; yield 1.1; e.toot(.8, 2); yield () => S.wag.every(w => w.p.z > 2492) || e.p.z > 2540; fsfx('toot', { v: .3, n: 3, k: .92, wet: 1 }); S.mood(me, 'curious'); yield 1.2; S.hop(me, .8); yield .6;
  },
  // whoever stands in front of something that big comes out somewhere else, rolled up
  *rolled(S) {
    const me = S.sess.me, b = S.straw_, at = P(1716, -1840), y = S.ground(at.x, at.z, 40), O = { x: at.x, y, z: at.z, yaw: PI - .5 }; me.v.obj.visible = false; S.held = () => [V(at.x, y - 40, at.z), new T.Quaternion()]; S.cam(O, [44, 10, 15], [0, 11, 0], 42, { e2: [38, 9, 13], d: 5 }); S.fade = 1; S.fadeTo = 0; S.fadeV = 5; const from = rel(O, -120, 0, 26); fsfx('rustle', { v: .6 });
    yield* S.tween(1.3, k => { const e = 1 - (1 - k) * (1 - k), x = lerp(from.x, O.x, e), z = lerp(from.z, O.z, e), r = facing(from, O); b.put(x, S.ground(x, z, 40), z, r, -(1 - e) * 122 / 16); }, true); yield .5; const r0 = facing(from, O); for (let i = 0; i < 3; i++) { sfx('horn', { v: .16, k: 1 }); yield* S.tween(.22, k => b.put(O.x, y + Math.sin(k * PI) * 1.2, O.z, r0 + Math.sin(k * PI * 2) * .12, 0), true); yield .28; }
    b.burst(1); S.held = null; me.c.ride = null; me.v.obj.visible = true; S.put(me, { x: O.x, y: y + 5, z: O.z, yaw: O.yaw }); S.mood(me, 'startled'); me.a.hit({ sq: 3 }); yield .7; for (let i = 0; i < 4; i++) { me.a.hit({ roll: i % 2 ? 3.4 : -3.4 }); straw(S, me.v.mid, 5, 2); fsfx('rustle', { v: .3 }); yield .2; } S.mood(me, 'cross'); S.honk(me, .4); yield .7;
  },
  // she has to know
  *lick(S) {
    const me = S.sess.me, c = S.cow; me.eye = () => c.at('head'); const p = me.v.mid, d = Math.atan2(-(p.z - c.p.z), p.x - c.p.x); c.stop(); const g = V(p.x - Math.cos(d) * 78, 0, p.z + Math.sin(d) * 78); c.place({ x: g.x, y: S.ground(g.x, g.z, 60), z: g.z }, d); c.eyes = 1; const O = { x: p.x, y: S.ground(p.x, p.z, 20), z: p.z, yaw: d + PI }; S.put(me, { ...O, y: O.y + .8 }); S.mood(me, 'startled'); S.cam(O, [-52, 14, 58], [34, 40, 0], 60, { e2: [-42, 10, 46], a2: [22, 30, 0], d: 4 }); c.a.set({ hp: -.6, hy: 0 }); yield 1.2; c.a.set({ hp: -1.22 }); S.mood(me, 'curious'); yield 1.1; c.voice('rustle'); yield .4;
    c.lick(); yield .28; fsfx('slurp', { v: .9 }); me.a.hit({ roll: 5, bob: 3, sq: -2 }); S.mood(me, 'startled'); yield .9; c.a.set({ hy: .25, hr: .2 }); yield .6; S.hud.bubble('c', 'heart', () => c.at('head').setY(c.at('head').y + 24), { t: 2 }); c.moo(); yield .5; S.mood(me, 'happy'); me.a.hit({ roll: 2 }); yield 1.4; c.a.set({ hy: 0, hr: 0, hp: 0 }); c.eyes = 0;
  },
};
