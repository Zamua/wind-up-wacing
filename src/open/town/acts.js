// The scenes of the town. Nobody speaks. Places are given like in the bake: x to the east, y to the north.
import { V, clamp, lerp, facing, rel, ease } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { wsfx } from './sound.js'; import { P, NAP, BOX, TOYS, STANDS } from './day.js'; import { IN } from './line.js';
const PI = Math.PI, H = PI / 2, W = (x, y, z = 0) => V(x, z, -y);
const shot = (S, e, a, f = 40, o = {}) => { const at = q => [q[0], q[2], -q[1]]; S.cam({ x: 0, y: 0, z: 0, yaw: 0 }, at(e), at(a), f, { ...o, e2: o.e2 && at(o.e2), a2: o.a2 && at(o.a2) }); };
const base = o => { const v = o.v; return { x: v.mid.x, y: v.mid.y - .6, z: v.mid.z, yaw: Math.atan2(-v.f.z, v.f.x) }; };
export const ACT = {
  // no light anywhere, everybody waits, and there is a reason
  *dark(S) {
    const me = S.sess.me, c = S.cat, M = S.master, at = () => c.top; S.go(me, [W(0, -70)], 9); S.mood(me, 'curious'); S.cam(P(0, -70, 0, -H), [-20, 5.2, 7], [24, 4.4, 0], 46, { e2: [-15, 4.2, 6], d: 4.5 }); yield 1.6; S.mood(me, 'startled'); me.eye = at; yield 1.2;
    shot(S, [15, -139, 5.5], [1, -120, 5.5], 44, { e2: [11, -138, 4.6], d: 4.6 }); wsfx('hah', { v: .5 }); yield 1.4; c.set({ ear: -.7 }); yield .16; c.set({ ear: 0 }); yield 1.5;
    // the one with the red cap has tried it before
    shot(S, [-33, -88, 8], [-11, -102, 3.4], 40, { e2: [-29, -88, 7], a2: [-7, -101, 3], d: 4.2 }); M.still = true; M.want = facing(M.p, W(0, -100)); yield .5; yield M.hop(M.p, 1.5, .3); tsfx('pat', { v: .4 }); yield .25; for (const q of [W(-9.4, -101.4), W(-5.0, -98.6)]) { yield M.hop(q, 2.2, .42); tsfx('pat', { v: .5 }); yield .1; } M.want = facing(M.p, W(0, -104)); yield .35; for (let i = 0; i < 2; i++) { M.sv = 5; sfx('tick', { v: .5 }); yield .26; }
    c.beat = 0; c.bk = 0; let u = 0; S.tween(.55, k => { c.beat = k < .45 ? -.5 * ease(k / .45) : lerp(-.5, .95, ease((k - .45) / .55)); }, true); yield .42; wsfx('swat', { v: .9 }); M.want = 1.2; yield M.hop(W(-17.4, -101.2, 1.3), 7, .7); sfx('tin', { v: .6 }); M.sv = -7; S.puff(M.p.clone(), 6, .6); yield* S.tween(.6, k => { c.beat = .95 * (1 - ease(k)); }, true); c.beat = null; yield .3;
    // but there is something
    M.want = facing(M.p, me.v.mid); yield .3; M.sv = 4; S.hud.bubble('m', 'wool', () => M.p.clone().setY(M.p.y + 6.6), { t: 3 }); sfx('tick', { v: .5 }); shot(S, [-9, -84, 6], [-17.0, -102, 5.0], 36, { e2: [-10, -87, 5.6], d: 3 }); yield 2.0;
    const h = S.clown, b = h.at, w = S.wool.p; S.cam(b, [21, 5.4, 9], [1, 3, -1.4], 42, { e2: [16, 4.4, 6.5], d: 4 }); yield .8; h.on = () => w; S.glint(w.clone().setY(w.y + 1.4), [3, 1.4, 1.2], 4); tsfx('found', { v: .4 }); yield 1.8; h.on = 'me';
    S.cam(base(me), [6.5, 1.2, -3.8], [0, .7, 0], 38, { e2: [5.8, 1.1, -3.4], d: 3 }); me.eye = null; S.mood(me, 'firm'); S.honk(me, .6); yield 1.1;
  },
  // nobody with whiskers can sleep while that rolls past
  *wake(S) {
    const me = S.sess.me, c = S.cat, w = S.wool; yield* S.black(.22); S.put(me, P(-1, -139, 0, -H)); w.tie(true); w.p.set(-1.4, 1.8, 133.6); me.eye = null; shot(S, [18, -146, 4], [1, -127, 5], 42, { e2: [14.5, -145, 3.6], d: 5 }); yield* S.light(.25); yield .5; w.bat(3, -1, 5); sfx('tick', { v: .3 }); yield .7;
    c.set({ ear: .5 }); yield .3; c.set({ lid: .55, pup: .25 }); wsfx('mrrp', { v: .7 }); yield .7; shot(S, [5, -147, 6.4], [0, -121, 6.6], 34, { e2: [3.4, -143, 6.4], d: 3.6 }); c.look(w.p); yield .5; c.set({ lid: 0, pup: .2 }); yield .45; c.set({ pup: 1, ear: .8 }); wsfx('meow', { v: .8, k: .8 }); me.eye = () => c.top; S.mood(me, 'startled'); yield 1.1;
    // first a good stretch
    S.purr = false; shot(S, [13, -150, 4], [0, -114, 8.5], 46, { e2: [11, -148, 3.4], d: 5 }); c.pose('stand').set({ hy: 13.6, cy: 6.2, cp: -.3, hp: -.24, fx: 11, nk: .3, jaw: .75, lid: .8, tail: .9, curl: .12 }); wsfx('hah', { v: .7 }); yield 1.4; c.pose('stand').set({ jaw: 0, lid: 0 }); yield .7; S.honk(me, .4); S.go(me, [W(-1, -146)], 6); yield .6;
    // and then
    S.cam(P(0, -146, 0, -H), [11, 1.3, 4.0], [-10, 6.4, 0], 50, { e2: [9.6, 1.1, 3.2], d: 3.4 }); c.pose('crouch').set({ bum: 1, sway: .8, pup: 1.1 }); c.look(w.p); wsfx('claws', { v: .5 }); yield 1.5; S.mood(me, 'startled'); me.a.hit({ sq: 1 }); S.honk(me, 1, true); yield .5;
  },
  // too small for one, just right for the other
  *fits(S) {
    const me = S.sess.me, c = S.cat; yield* S.black(.12); S.put(me, P(-189, -340, 0, PI)); S.wool.tie(true); me.eye = null; c.put_(-122, 341, PI, 0).pose('stand').go([[-140, 340], [-178, 340]], 46); shot(S, [-222, -329, 6], [-203, -340, 3.6], 46, { e2: [-221, -331, 5.4], d: 4 }); yield* S.light(.12); S.go(me, [W(-206, -340), W(-214, -341)], 16, { through: true }); yield .95; sfx('tin', { v: .4 }); yield () => !c.busy || c.p.x < -172; c.only = true; c.pose('crouch', true); wsfx('pad', { v: 1 }); sfx('thud', { v: 1 }); S.puff(V(-201, 4, 340), 12, 1.2);
    c.put_(-187.4, 340.8, PI, 0).set({ yaw: 0, pit: 0, pup: 1 }); yield .3; S.mood(me, 'startled'); yield* S.spin(me, 0, .35); for (let i = 0; i < 3; i++) { c.set({ swR: 1.35, cx: 8.2 }); wsfx('swat', { v: .7 }); yield .28; me.a.hit({ sq: .8 }); c.set({ swR: .2, cx: 6.2 }); wsfx('claws', { v: .5 }); yield .34; } c.set({ swR: 0, cx: 4 }); yield .35;
    // an eye, then
    c.only = false; c.pose('crouch', true).set({ cy: 5.2, cx: 5, nk: -1.0, pit: .1, lid: 0, pup: 1.1 }); c.a.snap(); c.put_(-183.4, 341.4, PI, 0); shot(S, [-219, -334, 3.4], [-201, -341, 4.6], 34, { e2: [-216, -335, 3.4], d: 3 }); me.eye = () => V(-199, 6, 341); for (const l of [0, 1, 0]) { c.set({ lid: l }); yield .34; } wsfx('mrrp', { v: .8 }); yield .5; c.set({ pup: .3 }); yield .7;
    // well. One could also stay
    c.put_(BOX.x, BOX.z, 0, .1).pose('sit', true).set({ hy: 5.2, cy: 9.6, cp: .5, hp: .55, pup: .5, lid: .1, ear: 0 }).a.snap(); S.wool.on = false; S.wool.lie(-168, 0, 336); shot(S, [-130, -348, 11], [-178, -340, 10.5], 38, { e2: [-135, -346, 10], a2: [-178, -340, 8], d: 6 }); yield .7; for (const y of [.8, -.8, 0]) { c.set({ yaw: y }); yield .42; } c.look(S.wool.p); yield .4; c.set({ swR: .5 }); yield .22; S.wool.bat(-3, .6, 2); c.set({ swR: 0 }); yield .7; c.pose('loaf'); wsfx('pad', { v: .5 }); yield .7; c.set({ lid: .62, pit: 0, yaw: 0 }); S.purr = true; wsfx('mrrp', { v: .5, k: 1 }); S.hud.bubble('c', 'heart', () => c.top.setY(c.top.y + 3), { t: 2 }); yield 2.0;
  },
  // the line is clear
  *runs(S) {
    const me = S.sess.me, L = S.line, M = S.master, K = S.wait; yield* S.black(.3); S.settled(); S.put(me, P(10, -150, 0, PI - .3)); S.mood(me, 'curious'); me.eye = () => L.e.p; for (const f of S.folk) f.still = true; M.want = H; shot(S, [-9, -78, 7], [0, -8, 9], 44, { e2: [-9, -80, 6], a2: [0, -30, 7], d: 4.4 }); yield* S.light(.4); yield .5; L.e.toot(1, 2); let on = L.from(34, 128, 27); yield 1.2; for (const f of K) { f.want = H; f.hop(f.p, 2.4, .36); yield .12; } wsfx('cheer', { v: .8 }); yield 1.5; shot(S, [10, -88, 8], [-6, -130, 4], 50, { e2: [10, -92, 7], d: 3.4 }); L.from(134, 218, 28); L.e.look(() => S.folk[0].p); for (const f of [M, ...K]) { f.hop(f.p, 3, .36); yield .1; } L.e.toot(.8, 1); yield 2.0;
    // onto the rollers
    shot(S, [-28, -271, 9], [-66, -263, 6], 48, { e2: [-31, -270, 8], d: 5 }); on = L.from(L.end - 58, L.end, 17); yield on; sfx('set', { v: .8 }); L.next('run'); L.goal = null; L.e.look(null); yield .5; S.spinning = 1; yield .7; wsfx('crackle', { v: .9 }); S.power.start(74); yield .5;
    // and there was light
    shot(S, [-30, -330, 26], [-68, -264, 33], 46, { e2: [-26, -326, 30], d: 2.4 }); yield 1.4; shot(S, [-96, -356, 62], [-20, -226, 8], 58, { e2: [-60, -330, 78], a2: [40, -190, 0], d: 6, ease: 'io' }); yield 2.2; S.traffic.run = true; S.alive = true; tsfx('won', { v: .7 }); yield 2.4; shot(S, [178, -270, 5], [171, -226, 22], 64, { e2: [175, -268, 5], a2: [171, -226, 25], d: 4 }); yield 2.8;
    S.put(me, P(4, -168, 0, 2.2)); S.mood(me, 'happy'); me.eye = null; me.a.set({ gx: 0 }); shot(S, [-9, -146, 6], [2, -166, 3], 42, { e2: [-7, -149, 5], d: 5 }); for (const f of [M, ...K]) { f.want = facing(f.p, me.v.mid); f.hop(f.p, 3, .4); yield .08; } wsfx('cheer', { v: 1 }); S.hud.bubble('h', 'heart', () => S.above(me), { t: 2.2 }); S.hop(me, 1.2); yield 2.2;
  },
  // a very big friend
  *stroke(S) { const c = S.cat, me = S.sess.me; me.eye = () => c.top; c.look(me.v.mid); c.set({ lid: .15, pup: .8 }); S.cam(BOX, [46, 9, -13], [12, 7, 1], 40, { e2: [42, 8, -11], d: 4 }); yield .6; S.honk(me, .4); yield .5; wsfx('mrrp', { v: .8, k: 1 }); for (const l of [1, .15]) { c.set({ lid: l }); yield .6; } c.set({ roll: .35 }); S.hud.bubble('c', 'heart', () => c.top.setY(c.top.y + 3), { t: 2 }); S.mood(me, 'warm'); yield 1.6; c.set({ roll: 0 }); },
};
