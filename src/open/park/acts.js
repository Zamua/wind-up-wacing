// The scenes of the park. Nobody speaks. Places are given like in the bake: x to the east, y to the north.
import { MOOD, V, clamp, lerp, facing, rel, ease, turn } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { P, JETTY, DOCK, SHORE, STONES, GATE, BRIDGE, SAND } from './day.js'; import { Item } from '../things.js'; import * as T from 'three';
const PI = Math.PI, H = PI / 2, UP = V(0, 1, 0), W = (x, y, z = 0) => V(x, z, -y), yaw_ = (y, p = 0, r = 0) => new T.Quaternion().setFromEuler(new T.Euler(r, y, p, 'YZX'));
const shot = (S, e, a, f = 40, o = {}) => { const at = q => [q[0], q[2], -q[1]]; S.cam({ x: 0, y: 0, z: 0, yaw: 0 }, at(e), at(a), f, { ...o, e2: o.e2 && at(o.e2), a2: o.a2 && at(o.a2) }); };
const PIER = { x: JETTY[1].x, y: 6.4, z: JETTY[1].z, yaw: -.44 };   // the end of the landing, looking out over the water
const over = d => d.at('head').setY(d.at('head').y + 4.6);
// she comes to the end of the landing, if she isn't there yet
function* here(S, me) { S.go(me, [rel(PIER, -9, 0, 0)], 11); if (S.pad.m !== 'wait') S.pad.come(DOCK); const t = S.sess.t; yield () => S.pad.m === 'wait' || S.sess.t > t + 5; if (S.pad.m !== 'wait') { S.duck.p.set(DOCK.x, S.land.wl, DOCK.z); S.duck.dir = DOCK.yaw; } S.pad.still(); S.duck.swim(0); }
export const ACT = {
  // the tracks end in the water, and there is somebody who may know more. She wants something first
  *wish(S) {
    const me = S.sess.me, d = S.duck; me.eye = W(1640, -644, 1); S.mood(me, 'curious'); S.cam(PIER, [-30, 8.5, -13], [14, 1, 3], 44, { e2: [-26, 7.4, -11], d: 5 }); yield* here(S, me); S.mood(me, 'what' in MOOD ? 'what' : 'curious'); yield .4; S.hud.bubble('a', 'friend', () => S.above(me), { t: 1.8 }); S.honk(me, .6); me.eye = () => d.at('head'); yield 1.1;
    // first one eye, then the other
    S.cam(PIER, [-8, 6.6, -17], [9, 8.4, 1], 42, { e2: [-6, 7.0, -15.4], d: 5 }); d.set({ up: 1.35 }); d.look(me.v.mid); yield 1.0; d.side = -d.side; d.look(me.v.mid); d.a.set({ hr: .3 }); yield .9; d.quack(); S.quack_(); S.mood(me, 'startled'); me.a.hit({ bob: 1.2 }); yield .55; d.quack(.8); S.quack_(1.08); S.hud.bubble('w', 'bread', () => over(d), { t: 3 }); yield 1.2; S.mood(me, 'firm');
    // over there somebody has left everything lying about
    d.look(W(1600, -372, 10)); yield .5; shot(S, [1512, -476, 30], [1592, -378, 6], 36, { e2: [1524, -462, 25], d: 3.4 }); tsfx('answer', { v: .5 }); yield 2.6; S.cam(PIER, [-8, 6.6, -17], [9, 8.4, 1], 42, { d: 2 }); d.look(me.v.mid); d.a.set({ hr: 0 }); S.hop(me, .7); yield 1;
  },
  // bread. And because of it she remembers
  *feed(S) {
    const me = S.sess.me, d = S.duck, w = S.water; me.eye = () => d.at('head'); S.mood(me, 'happy'); S.cam(PIER, [-26, 7.4, -11], [10, 4, 2], 42, { e2: [-22, 6.8, -9], d: 4 }); yield* here(S, me); S.honk(me, .6); d.look(me.v.mid, 1, 1); d.set({ up: 1.3 }); yield .6;
    S.cam(PIER, [-13, 7.4, -25], [9, 7.2, 1], 44, { e2: [-11, 7.0, -23], d: 6 }); d.set({ ahead: 1.05, up: .5, beak: .5 }); yield .6; S.map.carry(null); S.bread.to(() => [d.bill, d.billq, 1.05], .3); d.set({ beak: .12 }); sfx('tick', { v: .5 }); me.a.hit({ sq: .5 }); yield .5; d.set({ ahead: 0, up: 1.25 }); for (let i = 0; i < 4; i++) { d.hit({ hp: 7, beak: 7, up: 3 }); sfx('scratch', { v: .3 }); S.glint(d.bill, [2.4, 1.9, 1.0], 2); yield .26; } S.bread.to(me, .5); S.map.carry('bread'); d.set({ beak: 0 }); d.hit({ wag: 40 }); yield .5; d.shake(.7); yield .8; d.quack(.6); S.quack_(1.15); S.hud.bubble('w', 'heart', () => over(d), { t: 1.6 }); S.hop(me, 1); yield 1.3;
    // your friend was here
    S.mood(me, 'curious'); S.hud.bubble('a', 'friend', () => S.above(me), { t: 1.8 }); S.honk(me, .4); yield .9; d.look(null); d.set({ lid: .5, hr: .35, up: 1 }); yield .9; d.set({ lid: 0, hr: 0, up: 1.5 }); d.hit({ up: 6, wag: 20 }); S.quack_(1.2); yield .7;
    S.cam({ x: DOCK.x, y: 1.2, z: DOCK.z, yaw: DOCK.yaw }, [16, 13, -46], [1, 9.5, 0], 42, { e2: [12, 11.5, -42], d: 9 }); S.hud.bubble('w', 'what', () => over(d), { t: 1.5 }); yield .7; d.set({ preen: 1 }); yield 1.3; d.set({ preen: 0 }); d.set({ hr: .3 }); yield .5; d.a.set({ hr: -.3 }); yield .4; d.a.set({ hr: 0 }); d.set({ dab: 1 }); w.ring(d.p.x, d.p.z, .7); sfx('splash', { v: .3 }); yield 1.6; d.set({ dab: 0 }); yield .8; d.shake(1); yield .7; d.set({ up: 1.2 }); for (const s of [1, -1, 1]) { d.a.set({ hy: s * .7 }); yield .3; } d.a.set({ hy: 0 }); yield .4;
    // over there
    d.look(W(1590, -980, 10)); S.quack_(1); d.quack(.8); yield .6; shot(S, [1640, -596, 26], [1590, -900, 4], 40, { e2: [1630, -650, 22], d: 4 }); yield 2.7; S.cam(PIER, [-20, 8.4, -20], [9, 6.4, 1], 42, { d: 2 }); d.look(me.v.mid); S.mood(me, 'firm'); S.hop(me, .8); yield .9;
  },
  // all aboard: a jump from the end of the landing, or up her wing on land
  *aboard(S, south) {
    const me = S.sess.me, d = S.duck; S.from_ = south; S.pad.still(); d.look(me.v.mid); me.eye = () => d.at('head'); S.honk(me, .5);
    if (south) { S.cam({ ...STONES, y: 7, yaw: SHORE.yaw }, [36, 15, -62], [-10, 8, -4], 46, { e2: [22, 16, -62], a2: [-2, 7, -14], d: 3.6 }); yield* ashore(S, d); const pl = d.plank(); S.go(me, [V(pl.a.x + 7, 0, pl.a.z), V(pl.a.x + 2, 0, pl.a.z)], 12); yield 1.4; yield* up(S, me, d, .8); d.set({ ramp: 0, low: 0 }); yield .5; yield* afloat_(S, d); }
    else { S.cam(PIER, [-40, 9.5, -13], [6, 6, 1], 40, { e2: [-34, 8.6, -14], d: 3.4 }); S.go(me, [rel(PIER, -22, 0, 0)], 12); d.set({ up: 1.1 }); yield 1.0; yield* S.spin(me, PIER.yaw, .35); S.mood(me, 'firm'); tsfx('rev', { v: .7 }); me.a.hit({ pitch: 1.6, sq: .6 }); yield .5; S.go(me, [rel(PIER, 2, 0, 0)], 34, { through: true }); yield .62; yield* up(S, me, d, .5); d.hit({ bob: -9, roll: -4, wag: 30 }); S.water.ring(d.p.x, d.p.z, .9); sfx('splash', { v: .5 }); S.quack_(1.25); d.quack(.7); }
    S.mood(me, 'happy'); S.hop(me, .8); yield .7;
  },
  // land. She walks out of the water, sits down and stretches a wing
  *ashore(S) {
    const me = S.sess.me, d = S.duck, first = S.k < 4 && S.south; S.pad.still(); S.rides = false; me.eye = null;
    if (S.south) {
      S.cam({ ...STONES, y: 7, yaw: SHORE.yaw }, [44, 15, -56], [-10, 9, 0], 46, { e2: [22, 17, -62], a2: [-3, 7, -14], d: 4 }); yield* ashore(S, d); yield .3; const pl = d.plank(), b = V(pl.a.x + 12, 0, pl.a.z + 1); S.held = null; const [p0, q0] = d.seat(), y1 = facing(d.p, b); sfx('tin', { v: .4 });
      yield* S.tween(.5, k => { S.carry(me, p0, q0.clone().slerp(yaw_(y1), ease(k))); }, true); yield* S.tween(.75, k => { const e = k * k, p = p0.clone().lerp(pl.b, Math.min(1, e * 3)); if (e > .333) p.lerpVectors(pl.b, pl.a, (e - .333) / .667); S.carry(me, p.setY(p.y + .62), yaw_(y1, e > .3 ? -.42 : -.1)); }, true); me.c.ride = null; S.put(me, { x: b.x, y: 7.4, z: b.z, yaw: y1 }); S.go(me, [V(b.x + 10, 0, b.z + 2)], 9); S.mood(me, 'happy'); d.set({ ramp: 0 }); yield .7; S.honk(me, .6); d.quack(.6); S.quack_(1.1); d.set({ low: 0 }); yield .7;
      if (first && S.squad) yield* arrest(S, me, d);
    } else {
      const f = { x: d.p.x, y: 1.2, z: d.p.z }; d.p.set(DOCK.x, S.land.wl, DOCK.z); d.dir = DOCK.yaw; S.cam(PIER, [-20, 8, -28], [4, 5, 0], 42, { e2: [-18, 7.5, -26], d: 3 }); yield .5; S.held = null; const [p0, q0] = d.seat(), g = rel(PIER, -12, .7, 0); S.mood(me, 'firm'); d.hit({ bob: -7 }); yield* S.tween(.7, k => { const p = p0.clone().lerp(g, k); p.y += Math.sin(k * PI) * 5; S.carry(me, p, q0.clone().slerp(yaw_(PIER.yaw + PI), ease(k))); }, true); me.c.ride = null; S.put(me, { x: g.x, y: 6.6, z: g.z, yaw: PIER.yaw + PI }); sfx('thud', { v: .3 }); S.hop(me, .8); S.quack_(1.1); d.quack(.6); yield .8;
    }
  },
  // toys don't swim
  *dunk(S) {
    const me = S.sess.me, p = me.v.mid.clone(), yaw = Math.atan2(-me.v.f.z, me.v.f.x), wl = S.land.wl, b = { x: p.x, y: wl, z: p.z, yaw }; S.mood(me, 'startled'); S.cam(b, [-13, 7, 9], [0, .4, 0], 44, { e2: [-11, 6, 8], d: 3 }); S.carry(me, p, yaw_(yaw)); const duck = S.flag('duck');
    yield* S.tween(1.0, k => { const e = 1 - (1 - k) * (1 - k); S.carry(me, V(p.x, lerp(p.y, wl - .55, e) + Math.sin(k * 9) * .3 * (1 - k), p.z), yaw_(yaw + k * .5, -.35 * e, Math.sin(k * 7) * .16)); }); me.a.set({ glow: .4 }); for (let i = 0; i < 3; i++) { S.water.ring(p.x, p.z, .3); sfx('drop', { v: .3 }); yield* S.tween(.24, k => S.carry(me, V(p.x, wl - .55 - (i + k) * .42, p.z), yaw_(yaw + .5 + i * .1, -.35 - i * .06))); }
    // whoever has a friend here doesn't stay in long
    if (duck) { const d = S.duck; S.pad.still(); d.dir = yaw + PI; const t = V(p.x + Math.cos(yaw) * 15, wl, p.z - Math.sin(yaw) * 15); d.p.copy(t); d.set({ ahead: 1, up: .2, beak: .5 }); { const e = u => S.land.deep(p.x - Math.sin(yaw) * 30 * u, p.z - Math.cos(yaw) * 30 * u), u = e(1) > e(-1) ? -1 : 1; S.cam(b, [-9, 8, 40 * u], [9, 7.5, 0], 44, { e2: [-7, 7.5, 37 * u], d: 4 }); } yield .3; S.quack_(); d.set({ beak: .2 }); const q0 = me.at_.p.clone(); yield* S.tween(.7, k => { const m = d.bill; S.carry(me, q0.clone().lerp(V(m.x, m.y - .6, m.z), ease(k)), yaw_(yaw + .8, -.35 + 1.2 * ease(k))); if (k > .1) d.set({ ahead: lerp(1, .2, k), up: lerp(.2, 1.4, k) }); }, true); for (let i = 0; i < 6; i++) S.drip(me.v.mid); yield .35; }
    yield* S.black(.3); me.c.ride = null; if (duck) { S.duck.set({ ahead: 0, up: 1, beak: 0 }); if (S.k > 2) { const to = S.dry && -S.dry.z < -740 ? SHORE : DOCK; S.duck.p.set(to.x, wl, to.z); S.duck.dir = to.yaw; S.pad.to = to; S.pad.m = 'wait'; } else S.pad.round(); }
  },
  // the best toy it has found all day
  *picked(S) {
    const me = S.sess.me, C = S.child, k = C.kid; C.m = 'scene'; k.stand(); const m = me.v.mid.clone(), g0 = S.ground(m.x, m.z), y = facing(m, k.p), f = { x: m.x, y: g0, z: m.z, yaw: y }; me.eye = null; S.mood(me, 'startled'); S.cam(f, [-11, 1.6, 4.4], [14, 17, 0], 52, { e2: [-10, 1.5, 3.8], a2: [14, 25, 0], d: 1.6 }); const p0 = k.p.clone(), at = rel(f, 14, 0, 0), y1 = y + PI, d0 = k.dir;
    yield* S.tween(.55, u => { k.p.x = lerp(p0.x, at.x, u); k.p.z = lerp(p0.z, at.z, u); k.p.y = S.ground(k.p.x, k.p.z); k.dir = d0 + turn(y1 - d0) * ease(u); }, true); me.a.set({ gy: .5 }); k.look(m); k.smile(.8); yield .35; k.laugh(.9); yield .5;
    S.cam({ ...f, yaw: y1 }, [4, 7, -34], [-6, 11, 0], 50, { e2: [3, 7.5, -33], d: 3 }); k.set({ crouch: 1 }); const yaw = Math.atan2(-me.v.f.z, me.v.f.x), T0 = S.sess.t; k.reach(V(m.x, m.y + .4, m.z), yaw); yield () => k.gap < .35 || S.sess.t > T0 + 1.9; k.grab(); sfx('tin', { v: .4 }); yield .12; S.held = () => k.hand; k.set({ crouch: 0 }); k.reach(null).fly(); S.cam({ ...f, yaw: y1 }, [3, 8, -33], [-6, 13, 0], 50, { a2: [-7, 33, 0], d: 1.0 }); k.look(null); k.set({ hp: .02 }); yield .9;
    // over hill and dale
    const b = () => ({ x: k.p.x, y: k.p.y, z: k.p.z, yaw: k.dir }); S.cam(b, [44, 42, 15], [6, 37, 4], 42, { e2: [38, 41, -9], d: 4.6 }); tsfx('brrm', { d: 1.6, v: .7 }); k.set({ jaw: .25, joy: .7 }); const y2 = k.dir; let was = S.sess.t; S.later(1.0, () => S.mode === 'scene' && S.mood(me, 'happy')); S.later(1.9, () => S.mode === 'scene' && tsfx('brrm', { d: 1.5, v: .7 }));
    yield* S.tween(3.1, u => { k.dir = y2 + Math.sin(u * PI * 2) * .5; const v = 13 * Math.min(1, u * 5) * Math.min(1, (1 - u) * 5); const dt = S.sess.t - was; was = S.sess.t; k.walk(v); k.p.x += Math.cos(k.dir) * v * dt; k.p.z -= Math.sin(k.dir) * v * dt; k.p.y = S.ground(k.p.x, k.p.z); if (Math.random() < .10) S.glint(me.v.mid, [2.2, 1.9, 1.1], 1); }, true); k.stand(); k.laugh(1.2); yield .5; yield* S.black(.25);
    // and here is where it lives
    const G = S.lift(), g = { x: G.x, y: S.ground(G.x, G.z), z: G.z, yaw: G.yaw }, side = S.k > 3 ? 1 : -1, s = rel(g, 0, 0, 14 * side); k.p.set(s.x, S.ground(s.x, s.z), s.z); k.dir = facing(s, g); k.fly(0); k.set({ crouch: 1 }); k.reach(V(g.x, g.y + 9, g.z), g.yaw); S.cam(g, [26, 7, -15 * side], [0, 8, 5 * side], 46, { e2: [23, 6, -14 * side], d: 5 }); yield .9; S.fadeTo = 0; S.fadeV = 5; yield .3; k.reach(V(g.x, g.y + 1.0, g.z), g.yaw); yield .75; S.held = null; k.set({ grip: .2 }); S.put(me, { ...g, y: g.y + .7 }); me.a.hit({ sq: .8 }); sfx('tin', { v: .5 }); yield .15; k.reach(V(g.x, g.y + 5.5, g.z), g.yaw); yield .3; for (let i = 0; i < 2; i++) { k.reach(V(g.x, g.y + 2.6, g.z), g.yaw); yield .17; tsfx('pat', { v: .5 }); me.a.hit({ sq: .5, bob: -.4 }); k.reach(V(g.x, g.y + 5.6, g.z), g.yaw); yield .2; } k.reach(null); k.set({ crouch: 0 }); k.look(me.v.mid); k.laugh(1); yield .7; k.wave(1.4); S.honk(me, .4); yield 1.2;
  },
  // the padlock of the shed. What has slept in there has slept for a long time
  *shed(S, L) {
    const me = S.sess.me, D = S.door, sh = S.sess.J.meta.shed, b = { x: sh[0], y: sh[2], z: -sh[1], yaw: H }, h = D.hang; S.cam(b, [84, 15, 36], [6, 19, 3], 46, { e2: [78, 14, 34], d: 6 }); S.go(me, [rel(b, 34, 0, 10), rel(b, 30, 0, 8)], 13); yield 1.5; yield* S.spin(me, facing(me.v.mid, h), .4); S.mood(me, 'firm'); S.honk(me, .5); yield .3;
    // it goes up there by itself, and it fits
    const key = new Item(S, 'key', me.v.mid), m = key.t.m, set = (x, y, z, r) => { m.position.set(x, y, z); m.rotation.set(r, -H, 0, 'YXZ'); m.scale.setScalar(1.7); key.t.light(); }, gone = () => { S.items.splice(S.items.indexOf(key), 1); key.dispose(); }; key.t.sh.visible = false; S.junk = gone; const p0 = me.v.mid.clone().setY(me.v.mid.y + 1.6), l = D.l.m; S.map.carry(null);
    yield* S.tween(.8, u => { const e = ease(u); set(lerp(p0.x, h.x, e), lerp(p0.y, h.y - 1.2, e) + Math.sin(u * PI) * 7, lerp(p0.z, h.z - 3.2, e), u * PI * 4); }, true); sfx('click', { v: .6 }); yield .3; yield* S.tween(.35, u => set(h.x, h.y - 1.2, h.z - 2.8, ease(u) * H), true); sfx('set', { v: .8 }); S.glint(h, [2.2, 1.8, 1.0], 3); yield .35;
    yield* S.tween(.38, u => { D.fall(u); set(l.position.x, l.position.y + 1.6, l.position.z, H); }, true); sfx('thud', { v: .6 }); S.puff(l.position.clone(), 6, .6); yield .25; yield* S.tween(.45, u => { const q = me.v.mid, a = l.position; set(lerp(a.x, q.x, u), lerp(a.y + 1.6, q.y + 1.6, u) + Math.sin(u * PI) * 6, lerp(a.z, q.z, u), u * PI * 4); }, true); S.junk = null; gone(); S.map.carry('key');
    sfx('creak', { v: .8 }); S.mood(me, 'curious'); yield* S.tween(1.5, u => D.turn(1.95 * ease(u)), true); sfx('wood', { v: .4 }); for (let i = 0; i < 8; i++) S.sess.dust.add(b.x + (Math.random() - .5) * 26, b.y + Math.random() * 30, b.z - 3, 0, .4, -2 - Math.random() * 3, .5, 2.2, [.5, .46, .40], .4, -.3, .6); yield .5;
  },
  // they know how to lose
  *gate(S) {
    const me = S.sess.me, Q = S.squad, h = S.clown, w = S.after_(); S.put(me, w); S.mood(me, 'happy'); if (Q) { const all = S.men.guard, c = { ...h.at, yaw: h.at.yaw }; all.forEach((s, i) => { const b = rel(c, 24 + (i % 2) * 5, 0, (i - (all.length - 1) / 2) * 5.4); s.halt(); s.st = null; s.p.set(b.x, S.ground(b.x, b.z, 14), b.z); s.dir = c.yaw + PI; }); S.cam(c, [46, 7, -20], [10, 3, 0], 42, { e2: [42, 6.4, -17], d: 6 }); yield .5; Q.all(s => all.includes(s) && s.face(me.v.mid), .05); yield .7; tsfx('answer', { v: .5 }); all.forEach((s, i) => S.later(i * .05, () => s.salute())); yield .9; S.honk(me, .8); S.hop(me, 1); yield 1; }
    // what was up comes down
    const B = BRIDGE[0]; shot(S, [B.x + 62, -B.z - 26, 22], [B.x, -B.z + 44, 14], 46, { e2: [B.x + 56, -B.z - 16, 19], a2: [B.x, -B.z + 50, 8], d: 4 }); yield .5; if (Q) S.men.bridge.forEach(s => s.nod(1)); yield .5; S.bridge.lower(); yield 2.5;
    // and what was down goes up
    shot(S, [GATE.x + 26, -GATE.z - 78, 14], [GATE.x, -GATE.z - 20, 14], 46, { e2: [GATE.x + 20, -GATE.z - 70, 13], d: 4 }); if (Q) S.men.gate.forEach(s => s.face(GATE.x > s.p.x ? 0 : PI)); yield .7; S.bar.lift(); yield 1.0; if (Q) S.men.gate.forEach(s => s.salute()); yield 1.4;
  },
};
// out of the water, up the bank, down on her feathers, and one wing on the ground
function* ashore(S, d) { const a = SHORE, b = STONES, L = S.land; S.water.boat(null); if (Math.hypot(d.p.x - b.x, d.p.z - b.z) > 3) { d.p.set(a.x, L.wl, a.z); d.dir = facing(a, b); yield* S.tween(2.6, k => { const x = lerp(a.x, b.x, k), z = lerp(a.z, b.z, k), g = L.y(x, z); if (g > L.wl - 6.2) { d.walk(24); d.p.set(x, Math.max(g, L.wl - 7.1), z); } else { d.swim(24); d.p.set(x, L.wl, z); } }, true); d.walk(0); d.p.y = S.ground(b.x, b.z, 12); } d.set({ ramp: 1, low: 1 }); yield 1.1; }
function* afloat_(S, d) { const a = STONES, b = SHORE, L = S.land, y0 = d.dir; yield* S.tween(.9, k => { d.dir = y0 + turn(facing(a, b) - y0) * ease(k); }, true); d.walk(20); yield* S.tween(2.2, k => { const x = lerp(a.x, b.x, k), z = lerp(a.z, b.z, k), g = L.y(x, z); if (g > L.wl - 6.2) { d.walk(24); d.p.set(x, Math.max(g, L.wl - 7.1), z); } else { d.swim(24); d.p.set(x, L.wl, z); } }, true); d.swim(8); }
// onto her back in one go
function* up(S, me, d, t) { const c = me.c.body.translation(), p0 = V(c.x, c.y, c.z), q0 = me.v.obj.quaternion.clone(); yield* S.tween(t, k => { const [p, q] = d.seat(); S.carry(me, p0.clone().lerp(p, k).setY(lerp(p0.y, p.y, k) + Math.sin(k * PI) * 3.4), q0.clone().slerp(q, ease(k))); }, true); S.held = () => d.seat(); sfx('tin', { v: .5 }); me.a.hit({ sq: .8 }); }
// halt! Who goes there
function* arrest(S, me, d) {
  const L = S.men.shore, m = me.v.mid.clone(), c = { x: m.x, y: S.ground(m.x, m.z, 12), z: m.z, yaw: SHORE.yaw }; L.forEach((s, i) => { const a = c.yaw + (i - (L.length - 1) / 2) * .8, r = 13 + (i % 2) * 3; s.to_ = V(m.x + Math.cos(a) * r, 0, m.z - Math.sin(a) * r); s.p.set(m.x + Math.cos(a) * (r + 13), 0, m.z - Math.sin(a) * (r + 13)); s.p.y = S.ground(s.p.x, s.p.z, 12) - 6; s.dir = a + PI; s.on = true; });
  S.mood(me, 'curious'); S.cam(c, [-12, 3.0, 5], [12, 2.2, 0], 46, { e2: [-11, 2.8, 4.4], d: 6 }); yield .6; for (const s of L) { s.hop({ x: s.to_.x, z: s.to_.z }, 6); sfx('pop', { v: .4 }); yield .11; } S.mood(me, 'startled'); me.a.hit({ bob: 1.8 }); S.honk(me, .7); yield .8; for (const s of [1, -1]) { me.a.set({ gx: s * .7 }); yield .32; } me.a.set({ gx: 0 }); d.quack(); S.quack_(.9); yield .4;
  // the one who points
  const o = L.find(s => s.kind === 'officer') || L[0], g = { x: SAND.x, z: SAND.z }; S.cam({ x: o.p.x, y: o.p.y, z: o.p.z, yaw: o.dir }, [15, 3.2, -9], [-3, 3, 2], 42, { e2: [13.6, 3, -8], d: 5 }); o.hop(null, 1.4); yield .5; o.shake(1); yield .7; o.face(g); yield .7; me.eye = V(g.x, 20, g.z); S.mood(me, 'awake'); shot(S, [1330, -1010, 60], [1130, -985, 12], 40, { e2: [1306, -1000, 52], d: 3 }); tsfx('answer', { v: .5 }); yield 2.2; S.cam(c, [-12, 3.0, 5], [12, 2.2, 0], 46, { d: 3 }); S.mood(me, 'firm'); L.forEach((s, i) => s.march([[s.p.x - 8, m.z + 34 + i * 3], [SAND.x + 170, SAND.z - 170], [SAND.x + (i - 2) * 7, SAND.z - 116]], 15)); yield 1.4;
}
