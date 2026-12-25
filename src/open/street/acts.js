// The scenes of the first street. Nobody speaks. Places are given like in the bake: x along the street, y to the north.
import { MOOD, V, clamp, lerp, facing, rel, ease, turn } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { gsfx } from '../../giftsound.js'; import { sfx } from '../../audio.js'; import { PAWS } from './squirrel.js'; import { P, HOLE, OAK, DRIP, DEN, FLEE, LEAD } from './day.js'; import { SHRINE } from './gnomes.js'; import { POST } from './corner.js'; import * as T from 'three';
const PI = Math.PI, H = PI / 2, Q = (y, p = 0, r = 0) => { const q = new T.Quaternion().setFromEuler(new T.Euler(r, y, p, 'YZX')); return { x: q.x, y: q.y, z: q.z, w: q.w }; };
const W = (x, y, z = 0) => V(x, z, -y);
const lamps = S => [0, 1, 2].map(i => () => { const o = S.sess.me; o.a.set({ ['p' + i]: 1 }).hit({ bob: .5 }); S.W = i + 1; tsfx('lamp', { k: i, v: .8 }); S.hud.light(i + 1); }), dim = S => { S.W = 0; S.sess.me.a.set({ p0: 0, p1: 0, p2: 0 }); };
// a camera that stands at one place and looks at another, both on the street
const shot = (S, e, a, f = 40, o = {}) => { const at = q => [q[0], q[2], -q[1]]; S.cam({ x: 0, y: 0, z: 0, yaw: 0 }, at(e), at(a), f, { ...o, e2: o.e2 && at(o.e2), a2: o.a2 && at(o.a2) }); };
const dead = S => { const o = S.sess.me; S.mood(o, 'asleep'); o.a.set({ glow: .25, gx: 0, gy: 0 }); };   // just a toy that somebody has left here
const near = (S, o, a, s) => { const v = o.v, y = Math.atan2(-v.f.z, v.f.x), c = Math.cos(y), n = Math.sin(y); return V(v.mid.x + a * c + s * n, v.mid.y, v.mid.z - a * n + s * c); };
export const ACT = {
  // the door stands open. Wound for the first time today, and out there is everything
  *door(S) {
    const me = S.sess.me, h = S.mum, q = S.sq; dim(S); S.put(me, h.spot(5, 1.5)); S.mood(me, 'tired'); me.eye = null; me.a.set({ gx: 0, gy: .05 }); h.up_('rest', { fx: 1.6 }); q.on = false; S.cam(h.at, [27, 2.3, -8.6], [3.4, 3.2, 0], 33, { e2: [18.6, 2.6, -6.2], d: 6.2, ease: 'l' }); yield* S.light(1.3); yield .7; yield* S.wind(h, me, 6, lamps(S), { per: .50, d: .30 }); S.mood(me, 'happy'); S.hop(me, 1.1); S.honk(me, .6); yield .7;
    // out there. Wet tracks run over the sill, and they are not yours
    h.on = null; h.live = null; h.pose('ahead'); h.say('huh', { v: .6 }); S.mood(me, 'curious'); me.eye = W(4, 380, 27); S.cam(h.at, [-10, 9.6, 6.4], [26, 2.6, -1], 50, { e2: [2, 7.4, 4.6], a2: [60, 1.0, -1], d: 4.6 }); yield 1.9; S.hud.bubble('a', 'friend', () => S.above(me), { t: 1.8 }); yield 1.7;
    // somebody looks in
    q.on = true; q.p.set(23, 26, -379); q.dir = q.want = PI * .74; q.a.snap({ up: 1, lean: .2 }); q.go([[13, -397]], 44); shot(S, [-11, 491, 32.4], [7, 420, 31.4], 40, { e2: [-9.6, 487.5, 31.8], d: 3.4 }); yield () => !q.busy; q.face(me.v.mid); me.eye = () => q.top; q.set({ lean: 1, hr: .45, ear: -.2 }); yield .55; S.mood(me, 'startled'); me.a.hit({ bob: 1.4 }); S.sniff(q); q.look(me.v.mid); yield .4; S.sniff(q); q.set({ hr: -.4 }); yield .55; S.honk(me, 1); yield .12; q.jump(9, 9); q.hit({ flick: 10 }); yield .5; q.go([[40, -372], [64, -330], [110, -232]], 74); yield .6;
    // the street
    me.eye = null; S.mood(me, 'awake'); shot(S, [-26, 392, 44], [34, 250, 8], 52, { e2: [-10, 352, 58], a2: [90, 120, 2], d: 5.2 }); yield 3.6; shot(S, [10.5, 459, 28.3], [-1.2, 481, 29.7], 38, { e2: [9.2, 461.5, 28], d: 3 }); S.mood(me, 'firm'); me.a.set({ gx: 0, gy: 0 }); h.on = me; h.pose('wave'); yield .9; S.honk(me, .7); S.hop(me, .6); yield .9;
  },
  // something that belongs to your friend lies in a puddle. And there is somebody who likes shiny things
  *snatch(S) {
    const me = S.sess.me, q = S.sq, c = S.cap.t.m.position, g = { x: c.x, y: c.y, z: c.z, yaw: facing(c, me.v.mid) }; q.stop(); S.mood(me, 'curious'); me.eye = V(c.x, c.y, c.z); const a = Math.atan2(me.v.mid.z - c.z, me.v.mid.x - c.x); S.go(me, [[c.x + Math.cos(a) * 5.4, c.z + Math.sin(a) * 5.4]], 8); S.cam(g, [-7.5, 1.0, 3.6], [2.6, .6, 0], 40, { e2: [-6.4, .9, 2.6], d: 4 }); S.glint(c.clone(), [2.2, 3, 2.8], 6); tsfx('found', { v: .7 }); yield 1.5; S.mood(me, 'warm'); S.hud.bubble('a', 'friend', () => S.above(me), { t: 1.7 }); S.honk(me, .5); yield 1.8;
    // a shadow, and then a tail
    const b = rel(g, -14, 0, -9); q.p.set(b.x, S.turf.y(b.x, b.z), b.z); q.want = q.dir = facing(b, c); q.go([[c.x + (b.x - c.x) * .33, c.z + (b.z - c.z) * .33]], 40); S.cam(g, [3.4, 4.8, 28], [-2.4, 6.6, -1], 42, { e2: [2.4, 4.4, 25.5], d: 5 }); yield () => !q.busy; S.mood(me, 'startled'); me.a.hit({ bob: 1.6 }); me.eye = () => q.top; q.face(c); q.set({ hp: -.9, hy: 0, lean: .9, ...PAWS.reach }); yield .45; S.sniff(q); yield .4; S.sniff(q); yield .35;
    S.cap.to(() => [q.hold, S.flat(q.dir + H, 1.1), 1.35], .3); sfx('tin', { v: .35 }); q.set({ ...PAWS.hold, lean: 0, hp: .1 }); yield .6; q.set({ tw: .6, hr: .4, py: 9.4 }); sfx('tick', { v: .5 }); yield .55; q.set({ tw: -.6, hr: -.4 }); yield .5; q.look(me.v.mid); q.set({ hr: 0, tw: 0, ear: -.2 }); q.hit({ flick: 8 }); yield .7; S.honk(me, 1, true); S.mood(me, 'cross'); q.hit({ up: 3 }); yield .55; q.go([FLEE[1], FLEE[2]], 74); yield .75;
  },
  // home. It sits by its tree, turns the thing over and over, and is not going to give it back for nothing
  *wish(S) {
    const me = S.sess.me, q = S.sq, d = { x: q.p.x, y: q.p.y, z: q.p.z, yaw: facing(q.p, me.v.mid) }; yield () => !q.hop; q.stop(); q.face(me.v.mid); q.set({ up: 1, ...PAWS.hold }); S.go(me, [rel(d, 17, 0, 1.5)], 12); S.cam(d, [36, 5.0, -13], [7, 5.0, 0], 42, { e2: [32.5, 4.5, -11.4], d: 5 }); me.eye = () => q.hold; yield 1.2; S.mood(me, 'firm'); S.honk(me, .8); yield .6; q.look(me.v.mid);
    for (let i = 0; i < 3; i++) { q.set({ hr: i % 2 ? .5 : -.5 }); yield .22; } q.set({ hr: 0, ...PAWS.beg }); S.cap.to(() => [q.at('chest', V(2.6, -1.6, 0)), S.flat(q.dir + H, 1.4), 1.35], .3); yield .5; q.pat = 0; S.hud.bubble('w', 'acorn', () => q.top.setY(q.top.y + 3), { t: 2.6 }); q.hit({ up: 2, flick: 6 }); yield 1.5;
    // over there
    const s = SHRINE; q.want = facing(q.p, s); q.set({ hy: 0, hp: .1, ...PAWS.beg }); yield .7; S.gnomes.pose_(0); shot(S, [s.x + 64, -s.z - 68, 28], [s.x, -s.z, 10], 36, { e2: [s.x + 52, -s.z - 56, 24], d: 2.4 }); tsfx('answer', { v: .5 }); yield 1.9; S.cam(d, [13, 1.8, 6], [18, 1.2, 1.4], 34, { d: 2 }); S.mood(me, 'curious'); me.eye = () => V(s.x, 10, s.z); yield .8; S.gnomes.pose_(1); shot(S, [s.x + 30, -s.z - 30, 14], [s.x, -s.z, 7], 40, { e2: [s.x + 26, -s.z - 26, 12.5], d: 2.4 }); sfx('tin', { v: .3 }); yield 1.6; S.mood(me, 'startled'); S.cam(d, [13, 1.8, 6], [18, 1.2, 1.4], 34, { d: 2 }); yield .7; S.mood(me, 'firm'); S.hop(me, .6); yield .7;
  },
  // a fair exchange
  *trade(S) {
    const me = S.sess.me, q = S.sq, d = { x: q.p.x, y: q.p.y, z: q.p.z, yaw: facing(q.p, me.v.mid) }; q.stop(); q.face(me.v.mid); q.set({ up: 1.05, ear: -.25, ...PAWS.beg }); q.hit({ up: 4 }); me.eye = () => q.top; S.go(me, [rel(d, 12.5, 0, 0)], 11); S.cam(d, [31, 5.0, -18], [6, 5.4, 0], 41, { e2: [28, 4.6, -16], d: 6 }); yield 1.1; S.mood(me, 'happy'); S.honk(me, .6); yield .3; q.look(me.v.mid); q.set({ lean: 1, ...PAWS.reach, py: 6 }); yield .35; S.lose('acorn'); S.nut.to(() => [q.hold.setY(q.hold.y - 1.5), S.flat(q.dir), 1], .5); tsfx('found', { v: .6 }); yield .6; q.set({ lean: 0, ...PAWS.hold, hy: 0, hp: -.1, curl: .3 }); q.hit({ flick: 9 }); yield .6; for (let i = 0; i < 2; i++) { q.jump(5); yield () => !q.hop; yield .08; } q.nib = 1; sfx('scratch', { v: .3 }); yield 1.2; q.nib = 0;
    // and because it is honest
    q.look(me.v.mid); yield .5; S.cap.to(me, .8); yield .8; sfx('tin', { v: .5 }); me.a.hit({ sq: .9, bob: -.5 }); S.mood(me, 'warm'); S.gain('cap'); yield .8; S.hud.bubble('a', 'friend', () => S.above(me), { t: 1.7 }); yield 1.2; q.set({ hr: .4 }); yield .5; q.set({ hr: 0 }); q.want = facing(q.p, P(300, -40)); q.hit({ up: 3 }); yield .5; me.eye = W(300, -40, 6);
    // that way: the tracks go on
    shot(S, [120, -190, 46], [330, -72, 0], 46, { e2: [250, -150, 40], a2: [520, -20, 0], d: 4.2 }); S.glints(1); yield 3.4; S.cam(d, [28, 4.6, -16], [6, 5.4, 0], 41, { d: 2 }); q.jump(6); S.mood(me, 'firm'); S.hop(me); yield .9;
  },
  // a nut with wheels: into the ground with it, for the winter
  *plant(S) {
    const me = S.sess.me, q = S.sq, y0 = S.turf.y(HOLE.x, HOLE.z); S.mood(me, 'startled'); me.eye = null; q.stop(); q.set({ up: 1, ...PAWS.hold, py: 8.6, ear: -.2 }); S.held = () => { const h = q.hold; return [V(h.x, h.y - .7, h.z), Q(q.dir + H + q.a.v.tw * .8, 0, .2 + q.a.v.tw * .4)]; }; tsfx('boing', { v: .6 }); S.honk(me, 1); const b = () => ({ x: q.p.x, y: q.p.y, z: q.p.z, yaw: q.dir }); S.cam(b, [27, 7.4, 11], [2, 8.4, 0], 38, { e2: [22, 7.8, 7], d: 3, smooth: 9 }); yield .7;
    q.set({ tw: .7, hr: .4, hp: .1 }); sfx('scratch', { v: .3 }); yield .55; q.set({ tw: -.7, hr: -.4 }); yield .5; q.set({ tw: 0, hr: 0, py: 9.4 }); for (let i = 0; i < 2; i++) { q.a.hit({ hp: -5 }); sfx('tin', { v: .6 }); me.a.hit({ roll: 2 }); me.a.set({ up: .7 }); yield .3; me.a.set({ up: -.2 }); } q.hit({ flick: 9 }); yield .45;
    // it knows a good place
    q.set({ py: 8 }); const s = V(HOLE.x + 7.6, y0, HOLE.z + 1.4); shot(S, [HOLE.x - 21, -HOLE.z - 24, y0 + 7.5], [HOLE.x + 2.4, -HOLE.z, y0 + 5], 40, { e2: [HOLE.x - 15.4, -HOLE.z - 18, y0 + 6.6], a2: [HOLE.x + 2, -HOLE.z, y0 + 4.6], d: 6 }); const e = V(HOLE.x + 34, 0, HOLE.z + 26); if (Math.hypot(q.p.x - s.x, q.p.z - s.z) > 60) q.p.set(e.x, S.turf.y(e.x, e.z), e.z); q.go([[s.x, s.z]], 74); yield () => !q.busy; q.face(HOLE); q.set({ lean: 1, hp: -.8, ...PAWS.reach, py: 5 }); yield .4;
    const p0 = V(me.c.p.x, me.c.p.y, me.c.p.z), p1 = V(HOLE.x, y0 + .95, HOLE.z), a = q.dir + PI; S.held = null; yield* S.tween(.45, k => { const e = ease(k); S.carry(me, p0.clone().lerp(p1, e).setY(lerp(p0.y, p1.y, e) + Math.sin(k * PI) * 1.4), Q(a, -1.12 * e)); }, true); S.down = a; sfx('thud', { v: .5 }); S.puff(p1.clone(), 14, 1); q.dig = 1; q.set({ up: .5, lean: 0, hp: -.5 }); for (let i = 0; i < 7; i++) { S.soil(p1, 5); sfx('scratch', { v: .28 }); yield .17; } q.dig = 0; q.set({ up: .75 }); q.pat = 1; for (let i = 0; i < 3; i++) { tsfx('pat', { v: .5 }); me.a.hit({ sq: .5 }); yield .28; } q.pat = 0; q.set({ up: 1, ...PAWS.beg, hp: -.3 }); q.hit({ flick: 9 }); yield .7; q.set({ hp: .2, hr: .3 }); yield .5; q.go([[s.x + 24, s.z + 12], [S.yard.x, S.yard.z]], 56); yield .7;
  },
  // steps, heavy ones. Whoever is a toy plays dead now
  *post(S) {
    const me = S.sess.me, m = me.v.mid.clone(), b = S.post, yaw = b.to > 0 ? 0 : PI, f = { x: m.x, y: m.y, z: m.z, yaw }; S.mood(me, 'curious'); yield* S.spin(me, yaw, .5); S.cam(f, [10.5, .7, 3.4], [-3, 2.4, -.6], 40, { e2: [9.6, .6, 3.1], d: 6 }); me.a.set({ gx: 0, gy: .2 }); yield 1.3; S.mood(me, 'startled'); yield 1.0; me.a.set({ gx: .5 }); yield .35; me.a.set({ gx: -.5 }); yield .35; me.a.set({ gx: 0 });
    // and out
    dead(S); tsfx('lampoff', { v: .5 }); yield () => b.dist() < 46;
  },
  // toys that move are toys that somebody has lost
  *lifted(S) {
    const me = S.sess.me, b = S.post, a = b.a, m = me.v.mid.clone(), side = Math.sign(b.p.x - m.x) || 1; a.set({ go: 0, card: .55, hp: -.9 }); S.mood(me, 'startled'); me.eye = null; yield* S.spin(me, facing(m, b.p), .3); const f0 = { x: m.x, y: m.y, z: m.z, yaw: facing(m, b.p) }; S.cam(f0, [-9, .9, 3.6], [16, 15, 0], 50, { e2: [-8, .8, 3], a2: [16, 22, 0], d: 2.4 }); me.a.set({ gy: .5 }); tsfx('huh', { slow: 2.2, v: .5 }); yield .9;
    const at = V(m.x + side * 17, 6, m.z), y0 = b.yaw, y1 = b.yaw + turn(facing(at, m) - b.yaw), p0 = b.p.clone(); yield* S.tween(.7, k => { const e = ease(k); b.p.lerpVectors(p0, at, e); b.yaw = lerp(y0, y1, e); }, true); S.mood(me, 'startled'); dead(S); S.cam({ x: m.x, y: m.y, z: m.z, yaw: facing(m, at) }, [-15, 2.0, 27], [8.5, 13, 0], 50, { e2: [-13, 2.4, 24], a2: [8.5, 21, 0], d: 3 }); a.set({ hy: -25, cp: .72, hp: -.35, hd: 0 }); yield .55; b.grab(m.clone().setY(m.y + 5.4)); yield .75; sfx('tin', { v: .5 }); S.held = () => [b.hand.add(V(0, -1.4, 0)), Q(b.yaw + H + a.v.hx * .3, 0, 0)]; a.set({ hy: 0, cp: .02, hp: -.12, card: .2 }); a.set({ rx: 15, ry: 72, rz: 2, reach: 1 }); yield 1.1;
    // well, look at that
    const g = () => ({ x: b.p.x, y: 6, z: b.p.z, yaw: b.yaw }); S.cam(g, [47, 71, 16], [7, 80, 1.5], 36, { e2: [41, 72, 13], d: 4 }); yield .8; S.mood(me, 'awake'); me.a.set({ gx: .5 }); yield .35; me.a.set({ gx: -.4 }); yield .3; dead(S); a.set({ hd: .22 }); tsfx('huh', { slow: 1.8, v: .35 }); a.set({ hx: 1.6 }); yield .7; a.set({ hx: -1.2, hd: -.2 }); yield .7; a.set({ hx: 0, hd: .7, hp: -.05 }); yield .6; yield* S.black(.25);
    // it knows where such things belong
    const B = S.boxAt(m), c = { x: B.x, y: 6, z: B.z, yaw: 0 }; b.p.set(B.x + 21, 6, B.z + 4); b.yaw = PI; a.snap({ hy: 0, cp: .1, hp: -.6, hd: 0, go: 0, card: .2, rx: 18, ry: 82, rz: 2, reach: 1, hx: 0 }); S.cam(c, [-37, 84, -36], [5, 77, 2], 40, { e2: [-31, 82, -31], d: 6 }); S.fadeTo = 0; S.fadeV = 5; yield .5; a.set({ rx: 21, ry: 77.6, rz: 4, cp: .16 }); yield .7; S.held = null; S.onto(B); sfx('tin', { v: .6 }); me.a.hit({ sq: .6 }); a.set({ ry: 84 }); yield .35; for (let i = 0; i < 2; i++) { a.set({ ry: 79.6 }); yield .16; tsfx('pat', { v: .6 }); me.a.hit({ sq: .5, bob: -.4 }); a.set({ ry: 83 }); yield .2; } a.set({ reach: 0, card: 1, hp: -.42, hd: -.1, cp: .05 }); yield .5; yield* S.tween(.5, k => { b.yaw = lerp(PI, b.to > 0 ? 0 : PI, k); b.p.z = B.z + 4 + 20 * k; }, true); a.set({ go: 1 }); yield 1.1;
    // from up here one sees everything
    S.mood(me, 'awake'); me.a.set({ gx: .4 }); yield .4; me.a.set({ gx: -.4 }); yield .4; S.mood(me, 'curious'); S.cam(c, [-20, 86, -26], [5, 71, 24], 50, { e2: [-15, 90, -31], a2: [44, 34, 120], d: 4 }); tsfx('call', { v: .4 }); S.map.high(B.x, -B.z, 330); yield 2.4; S.mood(me, 'happy'); S.hop(me, .6); yield .7;
  },
  // over. The street behind you, and in front of you everything else
  *over(S) {
    const me = S.sess.me, p = me.v.mid.clone(), q = S.sq; me.eye = null; S.mood(me, 'happy'); S.go(me, [[916, -150]], 14); const b = { x: 916, y: 6, z: -150, yaw: 0 }; S.cam(b, [15, 1.6, 5.4], [0, 1.3, 0], 38, { e2: [13.4, 1.4, 4.2], d: 4 }); yield () => me.pi.done; yield* S.spin(me, 0, .4); S.hop(me, 1); S.honk(me, .8); yield .8; S.mood(me, 'curious'); me.a.set({ gx: .3, gy: .12 }); yield .9;
    // the one who pressed the button stays on its side
    me.eye = () => q.top; S.mood(me, 'warm'); q.face(me.v.mid); q.a.set({ ...PAWS.cheeks }); S.cam({ x: q.p.x, y: 6, z: q.p.z, yaw: 0 }, [31, 6, 15], [0, 7, 0], 34, { e2: [29, 5.6, 13], d: 3 }); q.hit({ flick: 10, up: 3 }); yield .5; q.jump(7); S.honk(me, .6); yield 1.0; me.eye = null; S.map.high(916, 150, 420);
    // the tracks go on: round the corner, past the sign with the toad on it and down under the road
    S.go(me, [[916, -158]], 6); shot(S, [908, 137, 13], [917, 178, 7], 50, { e2: [913, 196, 30], a2: [926, 300, 8], d: 3.4 }); me.eye = () => V(918, 7, -220); yield 3.3; tsfx('call', { v: .6 }); shot(S, [944, 366, 17], [964, 296, 24], 46, { e2: [950, 337, 12], a2: [950, 226, -9], d: 4.6 }); S.map.high(944, 262, 210); yield 2.2; sfx('gust', { v: .3 }); yield 2.0; me.eye = null; S.mood(me, 'firm');
  },
};
