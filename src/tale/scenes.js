// The scenes that every chapter shares. Places are given as seen from the clown's box: [ahead, to its right].
import { MOOD, V, clamp, lerp, facing, rel } from './stage.js'; import { tsfx } from './sound.js'; import { sfx } from '../audio.js';
const PI = Math.PI;
const cast = S => ({ me: S.sess.me, lead: S.lead, crew: S.crew, rest: S.crew.filter(o => o !== S.lead), h: S.host, D: S.D, m: S.D.mir || 1, at: (a, s, y = 0) => S.host.spot(a, s * (S.D.mir || 1), y * (S.D.mir || 1)), cam: (e, a, f, o = {}) => { const m = S.D.mir || 1, x = p => p && [p[0], p[1], p[2] * m]; S.cam(S.host.at, x(e), x(a), f, { ...o, e2: x(o.e2), a2: x(o.a2) }); } });
const lamps = S => { const o = S.sess.me; return [0, 1, 2].slice(0, S.D.full || 3).map(i => () => { o.a.set({ ['p' + i]: 1 }).hit({ bob: .5 }); S.W = i + 1; tsfx('lamp', { k: i, v: .8 }); S.hud.light(i + 1); }); };
const dim = S => { S.W = 0; S.sess.me.a.set({ p0: 0, p1: 0, p2: 0 }); };
export const SC = {
  // a new room: from the way in, then what your friend left on the floor
  *arrive(S) {
    const { me } = cast(S), D = S.D, A = D.arrive || {}, st = D.start(S.sess); S.put(me, A.from || st); if (D.first) yield* D.first(S); if (A.cam) S.cam(A.b || st, ...A.cam); else S.cam(st, [11, 1.2, 4.6], [1, .7, 0], 36, { e2: [9.5, 1.0, 3.2], d: 4 }); S.mood(me, 'curious'); if (A.from) S.go(me, [st], A.v || 11); yield* S.light(.8); yield () => me.pi.done; yield .3; me.a.set({ gx: .7 }); yield .7; me.a.set({ gx: -.7, gy: .1 }); yield .8; me.a.set({ gx: 0 }); S.hop(me, .7); if (D.sees) yield* D.sees(S);
  },
  // they don't know you, and why should they wind a stranger?
  *meet(S) {
    const { me, lead, rest, h, D, at, cam } = cast(S); yield* S.black(.35); S.tidy(); S.put(me, at(22, -.8, PI)); S.mood(me, S.W < 1 ? 'tired' : 'curious'); me.eye = h; cam([1.6, 5.0, -6.4], [14, .8, .2], 38, { e2: [2.4, 4.4, -5.8], d: 4 }); S.go(me, [at(12.8, -.6)], 9); yield* S.light(.4); yield 1.3;
    for (const o of [...rest, lead]) if (o.mum) { S.wake(o, o === lead ? 'cross' : 'awake'); o.eye = me; tsfx('lamp', { ...S.near(o.v.mid), k: o.idx % 3, v: .35 }); yield .24; } else { o.eye = me; if (o === lead) S.mood(o, 'cross'); } yield () => me.pi.done; yield .35;
    cam([17.6, 1.9, -4.6], [7.5, 1.7, .9], 40, { e2: [17.0, 1.8, -4.0], d: 6 }); me.eye = lead; S.mood(me, 'happy'); S.honk(me, .8); yield .8; if (D.hello) yield* D.hello(S); else { S.honk(lead, .8); yield .7; }
    // it turns round and shows its key: would you?
    me.eye = null; yield* S.spin(me, h.at.yaw, .5); S.mood(me, 'warm'); me.a.set({ gx: 0 }); yield .25; S.hop(me, .6); yield .3; const up = D.rise || 0; cam([20.2, 2.2 + up, 1.6], [6.5, 3.2 + up * 1.4, -.2], 40, { e2: [19.4, 2.1 + up, 1.2], d: 7 }); if (h.a.g.show < .5) { h.say('rev', { v: 0 }); h.a.set({ lidA: 0 }); h.pop({ pose: 'rest' }); yield .9; } h.on = me; h.live = null; yield* (SC.no[D.no] || SC.no.fold)(S, h);
    if (D.unmoved) return yield* D.unmoved(S);
    // somebody has to earn it
    me.a.hit({ sq: 1.2 }); S.mood(me, 'startled'); yield .5; S.mood(me, 'lonely'); yield .7; cam([4.6, 2.6, 7.6], [11, 1.2, -1.4], 40, { e2: [5.0, 2.3, 6.9], d: 5 }); yield* S.spin(me, h.at.yaw + PI, .45); lead.eye = me; yield .2; S.honk(lead, 1, true); tsfx('rev', S.near(lead.v.mid)); lead.a.hit({ pitch: 1.4 }).set({ vib: 1 }); yield .5; S.hud.bubble('dare', 'flag', () => S.above(lead), { t: 2.2 }); yield .9; me.eye = lead; S.mood(me, 'firm'); S.honk(me, .7); yield 1.1; lead.a.set({ vib: 0 });
  },
  no: {
    *fold(S, h) { const { lead } = cast(S); h.pose('rest', { rx: 3.2, ry: 4.6, rz: 1.4, ra: 0, fx: 1.4, mo: .5, smile: .5 }).hands('open'); yield .9; S.honk(lead, .9, true); lead.eye = h; h.on = lead; yield .7; h.pose('fold'); h.say('hmpf'); h.a.hit({ up: 6 }); yield .5; h.on = null; for (let i = 0; i < 3; i++) { h.a.set({ hy: i % 2 ? .45 : -.45, hp: .05 }); yield .22; } h.a.set({ hy: .7, hp: .12, lid: .7, gx: .4 }); yield .5; },
    *palm(S, h) { h.pose('palm'); h.say('huh'); yield 1.0; for (let i = 0; i < 2; i++) { h.a.hit({ ry: -5 }); h.say('pat', { k: .6 }); yield .32; } S.hud.bubble('coin', 'coin', () => { const q = h.head; q.y += 2.4; return q; }, { t: 1.8 }); yield 1.1; h.pose('fold'); h.say('hmpf'); yield .7; },
    *away(S, h) { h.on = null; h.pose('rest', { smile: -.2, lid: .62, bl: .5 }); yield .4; h.a.set({ hy: 1.0, hp: .22 }); h.say('hmpf', { v: .6 }); yield .6; h.a.set({ rx: 1.3, ry: 6.6, rz: 1.5, ra: 1.3 }); h.hands('open'); for (let i = 0; i < 2; i++) { h.a.hit({ rz: 4 }); h.say('pat', { k: .3 }); yield .3; } yield .5; },
    *chin(S, h) { h.pose('chin'); h.say('huh'); yield 1.2; h.a.set({ hy: -.35 }); yield .5; h.a.set({ hy: .35 }); yield .5; },
  },
  *dare(S) { const { me, lead, h } = cast(S); S.fadeV = 4; me.eye = lead; lead.eye = me; const b = () => { const p = me.v.mid, q = lead.v.mid, y = facing(p, q); return { x: (p.x + q.x) / 2, y: p.y, z: (p.z + q.z) / 2, yaw: y }; }, l = Math.max(9, me.v.mid.distanceTo(lead.v.mid)), far = k => { const q = rel(b(), 0, 0, 9 * k); return Math.hypot(q.x - h.at.x, q.z - h.at.z); }, m = h && far(-1) > far(1) ? -1 : 1;   // from the side where no clown stands in the picture
    S.cam(b(), [-.1 * l, 1.6, .72 * l * m + 2.4 * m], [0, .4, 0], 38, { e2: [-.05 * l, 1.4, .62 * l * m + 2 * m], d: 2 }); S.mood(me, 'firm'); S.mood(lead, 'cross'); yield .35; S.honk(lead, .9); tsfx('rev', S.near(lead.v.mid)); yield .75; yield* S.black(.35); },
  // beaten fairly. The hand comes down on your key after all
  *won(S) {
    const { me, lead, rest, h, D, at, cam } = cast(S); S.seats(); S.put(me, at(14.5, -.8, PI)); me.eye = h; S.mood(me, 'happy'); S.mood(lead, 'ashamed'); lead.eye = me; for (const o of rest) { S.mood(o, 'awake'); o.eye = me; } h.up_('fold'); h.on = me; h.live = null; cam([18.6, 1.7, 3.4], [6, 2.4, -.2], 42, { e2: [17.6, 1.9, 3.0], d: 5 }); yield* S.light(.5); yield .6;
    yield* S.nod(lead); S.mood(lead, 'warm'); S.honk(lead, .7); yield .5; S.honk(me, .7); yield .4; h.pose('rest', { bl: .8, brow: .2, lid: .03, smile: .1 }); yield .5; h.claps(4); yield 1.4; if (rest[0]) S.hop(rest[0]); if (rest[1]) S.hop(rest[1], .7); if (D.gives) yield* D.gives(S);
    yield* S.black(.25); S.put(me, at(5, 1.5)); S.mood(me, 'warm'); me.eye = null; me.a.set({ gx: 0, gy: .05 }); lead.eye = me; dim(S); h.up_('rest', { fx: 1.6 }); cam([16.6, 2.9, -4.4], [3.6, 3.2, -.4], 38, { e2: [15.4, 2.7, -3.6], d: 7 }); yield* S.light(.3); yield* S.wind(h, me, D.turns || 6, lamps(S), { per: .56 }); S.mood(me, 'happy'); S.hop(me, 1.2); tsfx('won', { v: .7 }); yield .6;
    // three little lamps
    cam([10.4, 1.7, 2.6], [6.6, .75, 1.4], 30, { e2: [10.0, 1.55, 2.2], d: 3 }); if (D.full === 2) yield* D.dud(S); else yield 1.3; h.a.set({ hy: 0, hp: -.5, smile: .2, brow: .35, gy: -.7 }); yield .8;
    // and that way
    const X = S.ways[1] && S.ways[1][Math.min(30, S.ways[1].length - 1)], a = X ? Math.atan2(-(X[1] - h.at.z), X[0] - h.at.x) - h.at.yaw : 0, s = Math.sin(a) > 0 ? 'left' : 'right'; cam([17.8, 3.4, s === 'left' ? 2.2 : -2.2], [3.5, 3.2, 0], 42, { e2: [18.4, 3.6, s === 'left' ? 2.6 : -2.6], d: 4 }); h.on = null; h.pose(Math.abs(Math.cos(a)) > .8 && Math.cos(a) > 0 ? 'ahead' : s, { bl: .5, smile: .7 }); h.say('huh', { v: .6 }); if (X) { const P = () => V(X[0], .5, X[1]); me.eye = lead.eye = P; for (const o of rest) o.eye = P; } S.honk(lead, .6); yield 1.4; if (D.after) yield* D.after(S);
  },
  *lost(S) {
    const { me, lead, rest, h, D, at, cam } = cast(S); S.seats(); S.put(me, at(13.2, -.6, PI)); S.mood(me, 'ashamed'); me.eye = null; me.a.set({ gy: -.5, gx: 0 }); for (const o of S.crew) { S.mood(o, o === lead ? 'sly' : 'happy'); o.eye = me; } h.up_(D.no === 'fold' ? 'fold' : 'rest'); h.live = null; h.on = me; cam([19.0, 2.0, -4.6], [7.2, 2.9, .6], 44, { e2: [18.2, 1.9, -4.0], d: 5 }); yield* S.light(.4); yield .4; for (let i = 0; i < 4; i++) { const o = S.crew[i % S.crew.length]; S.hop(o, .8); if (i % 2 === 0) S.honk(o, .5); yield .17; } tsfx('sad', { v: .5 }); for (let i = 0; i < 3; i++) { h.a.set({ hy: i % 2 ? .4 : -.4 }); yield .2; } yield .5;
    me.eye = lead; me.a.set({ gy: 0 }); lead.a.hit({ pitch: 1.2 }); S.honk(lead, .8, true); S.hud.bubble('dare', 'flag', () => S.above(lead), { t: 2 }); yield .7; S.mood(me, 'firm'); yield .8;
  },
  // once more, only for the fun of it
  *fun(S) { const { me, lead, h, at, cam } = cast(S); S.seats(); S.put(me, at(13.2, -.6, PI)); for (const o of S.crew) { S.mood(o, 'happy'); o.eye = me; } S.mood(me, 'happy'); me.eye = lead; h.up_('cheer'); h.on = me; h.mood('cheer'); cam([19.0, 2.0, -4.6], [7.2, 2.9, .6], 44, { e2: [18.2, 1.9, -4.0], d: 4 }); yield* S.light(.4); yield .3; S.honk(lead, .8); yield .4; S.honk(me, .7); for (const o of S.crew) { S.hop(o); yield .15; } yield .7; },
  // a clown who likes you
  *refill(S) { const { me, h, at, cam, D } = cast(S); yield* S.black(.22); S.put(me, at(5, 1.5)); S.mood(me, 'warm'); me.eye = null; me.a.set({ gx: 0 }); dim(S); h.up_('rest', { fx: 1.6 }); cam([16.2, 2.8, -4.4], [3.6, 3.1, -.4], 38, { e2: [15.4, 2.7, -4.0], d: 4 }); yield* S.light(.25); yield* S.wind(h, me, 4, lamps(S), { per: .44, d: .28 }); S.mood(me, 'happy'); S.hop(me, 1.1); S.honk(me, .6); yield .5; },
  // off, through the door
  *leave(S) { const { me, D, h } = cast(S), O = D.out(S); me.eye = null; S.mood(me, 'awake'); me.a.set({ gx: 0 }); if (O.put) { yield* S.black(.3); S.put(me, O.b); S.fadeTo = 0; } S.cam(O.b, ...O.cam); // a room's walls and floor end in the doorway, the way out doesn't
    const w = S.sess.w, [a, z] = O.p.slice(-2), l = Math.hypot(z[0] - a[0], z[1] - a[1]); for (const q of w.walls) q.setEnabled(false); for (const q of me.c.cols) q.setCollisionGroups(2 << 16); w.fixed(w.R.ColliderDesc.cuboid(48, 1, 48).setTranslation(z[0], (O.b.y || 0) - 1.02, z[1]), 'wood');
    S.go(me, [...O.p, [z[0] + (z[0] - a[0]) / l * 34, z[1] + (z[1] - a[1]) / l * 34]], O.v || 13, { through: true }); if (O.wave && h) h.mood('friend'); yield 1.4; tsfx('call', { v: .5 }); yield O.t || 1.4; yield* S.black(.7); yield .2; },
  // what your friend did here, some nights ago: a mint shimmer that drives away from you
  *memory(S, q, path, o = {}) { const { me } = cast(S); tsfx('answer', { v: .7 }); const P = path, a = P[0], y = o.y || 0, g = S.shade('biscuit', { x: a[0], z: a[1], y, yaw: facing({ x: P[0][0], z: P[0][1] }, { x: P[1][0], z: P[1][1] }) }, { fade: .55, shine: .22 }); g.fade = 0; me.eye = () => g.mid.clone(); S.mood(me, 'startled'); yield .5; S.mood(me, 'happy'); if (o.act) yield* o.act(g); yield* g.drive(P, o.d || 2.6, o); g.fd = 0; me.eye = null; S.mood(me, 'lonely'); yield .5; },
  after: {
    arrive(S) { const { me, D } = cast(S); if (D.settle) D.settle(S); S.roam(); }, meet(S, snap) { const { me, h, at, D } = cast(S); S.stage = Math.max(1, S.stage); S.mark(S.n * 10 + S.stage); for (const o of S.crew) { if (o.mum) S.wake(o); o.eye = null; o.a.set({ vib: 0 }); } S.mood(S.lead, 'cross'); if (snap || Math.cos(Math.atan2(-me.v.f.z, me.v.f.x) - h.at.yaw) > -.8) S.put(me, at(12.8, -.6, PI)); if (h.a.g.show < .5) h.up_(); h.mood(D.grim || (D.no === 'palm' ? 'palm' : 'fold')); S.roam(); },
    dare(S) { S.fade = 1; S.fadeTo = 0; S.fadeV = 2.4; S.race(); }, won(S) { const { me, h, at } = cast(S); S.W = S.D.full || 3; me.keyAt = undefined; S.seats(); for (const o of S.crew) S.mood(o, 'warm'); S.put(me, S.after_()); h.up_(); h.mood('friend'); if (S.D.opened) S.D.opened(S); S.roam(); }, lost(S) { const { me, h, at, D } = cast(S); for (const o of S.crew) S.mood(o, 'awake'); S.mood(S.lead, 'cross'); S.put(me, at(12.8, -.6, PI)); h.up_(); h.mood(D.grim || (D.no === 'palm' ? 'palm' : 'fold')); S.roam(); }, fun(S) { const { me, h } = cast(S); for (const o of S.crew) S.mood(o, 'warm'); h.mood('friend'); S.roam(); }, refill(S) { const { me, h, at } = cast(S); S.W = S.D.full || 3; me.keyAt = undefined; S.put(me, S.after_()); h.up_(); h.mood('friend'); S.roam(); }, go(S) { S.next(); },
  },
};
for (const k of ['block']) SC.after[k] = S => S.roam();
