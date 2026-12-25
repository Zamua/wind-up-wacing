// Pigeons, the one way to get anywhere fast. In most places one of them has its perch where one drives past. The first one wants bread, and then shows you the place from above. From then on every pigeon you have come across takes you to every other.
// this.perch({ id, at: { x, y, z }, yaw, loop }) in live_(), and 'bird_pigeon' among the place's bodies. at: where it struts about, open sky above and 14 of free ground around. loop: [[x, y, up], ...] the first flight, written as in the bake, where nothing is in the way; it begins and ends at the perch by itself. off: { place: [[x, y, up], ...] } the way to each other place, into: [[ahead, up, right], ...] the way in
import * as T from 'three'; import { Pigeon } from './pigeon.js'; import { Item } from './things.js'; import { log, note } from './log.js'; import { V, clamp, lerp, ease, rel, facing, turn } from '../tale/stage.js'; import { tsfx } from '../tale/sound.js'; import { sfx, hush } from '../audio.js';
const PI = Math.PI, flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), Y = V(0, 1, 0), rot = (y, p = 0) => new T.Quaternion().setFromEuler(new T.Euler(0, y, p, 'YZX'));
// what is remembered of each: [id, place, x, y, z, yaw]
export const known = () => log().birds, friends = () => known().length > 0;
export class Birds {
  static known = known;
  constructor(S) { this.S = S; this.L = []; this.goal = null; }
  add(o) {
    const S = this.S, b = new Pigeon(S.core, S.sess.rv, S.shapes.pigeon, { ...o.at, yaw: o.yaw }), B = { ...o, b, home: V(o.at.x, o.at.y, o.at.z), nap: 1 + Math.random() * 2, to: null, m: 'idle', no: 0 };
    b.told = (w, k = 1) => { const n = S.near(b.p); if (n.v < .03) return; const v = n.v * k; if (w === 'coo') sfx('coo', { ...n, v: v * .8 }); else if (w === 'beat' || w === 'clap' || w === 'fright') sfx('flap', { ...n, v: v * (w === 'beat' ? .35 : .7) }); else if (w === 'land') tsfx('pat', { ...n, v: v * .6 }); else sfx('tick', { ...n, v: v * (w === 'peck' ? .3 : .08) }); };
    b.ground = (x, z) => this.floor(B, x, z); this.L.push(B); return B;   // its shadow stays down there
  }
  over(B) { return B.b.at('head').setY(B.b.at('head').y + 4.4); }
  knows(B) { return known().some(q => q[0] === B.id); }
  // where a car stands beside it
  spot(B) { const g = rel({ ...B.home, yaw: B.yaw }, 10, 0, -9); return { x: g.x, y: this.floor(B, g.x, g.z) + .8, z: g.z, yaw: B.yaw }; }
  floor(B, x, z) { return this.S.turf && this.S.turf.land.wl !== undefined ? this.S.ground(x, z) : B.home.y; }
  learn(B) { if (!this.knows(B)) { known().push([B.id, this.S.id, ...[B.home.x, B.home.y, B.home.z, B.yaw].map(v => Math.round(v * 100) / 100)]); note(); return true; } return false; }
  // what the horn would do here
  think(can) {
    const S = this.S, p = S.sess.me.v.mid; for (const B of this.L) {
      const d = flat(p, B.b.p), lv = Math.abs(p.y - B.b.p.y) < 14, near = d < 25 && lv, over = () => this.over(B); if (!friends()) { const has = S.have('bread'); S.hud.bubble('p' + B.id, d < 48 && lv && !(has && near) ? 'bread' : null, over); if (d < 48 && lv) { B.met = 1; if (has) S.wants('bread'); } if (has && near) can.push(['perch', 'bread', over, 2, () => S.scene(this.meet(B), 'perch')]); continue; }
      if (d < 48 && lv && this.learn(B)) { B.b.coo(); this.stop(B); S.hud.bubble('p' + B.id, 'heart', over, { t: 1.8 }); tsfx('found', { v: .5 }); } if (near) can.push(['perch', 'bird', over, 2, () => this.ask(B)]);
    }
  }
  // it lies down for you: where to?
  ask(B) { const S = this.S, L = known().filter(q => q[0] !== B.id && S.trip.constructor.PLACES[q[1]]); if (!L.length) return S.scene(this.round(B), 'perch'); this.stop(B); B.b.look(S.sess.me.v.mid); S.world(L.map(q => ({ id: q[0], place: q[1], x: q[2], y: q[3], z: q[4], yaw: q[5] })), q => this.go(B, q)); }
  go(B, q) { const S = this.S; this.goal = q; if (q.place !== S.id) this.ready = S.trip.travel(q.place); S.scene(this.leave(B, q), 'perch'); }
  marks() { return this.L.filter(B => this.knows(B) || B.met).map(B => ['bird', B.home.x, B.home.z, 1]); }
  // ---- by itself: a few steps, a look about, a crumb, a bow
  stop(B) { B.to = null; B.nap = 4; B.b.walk(0); }
  idle(B, dt) {
    const S = this.S, b = B.b, me = S.sess.me, p = me.v.mid, d = flat(p, b.p); B.no -= dt; if (d < 9 && me.c.speed > 24 && B.no < 0) { B.no = 4; b.startle(1); B.to = V(b.p.x + (b.p.x - p.x) * 1.3, 0, b.p.z + (b.p.z - p.z) * 1.3); if (flat(B.to, B.home) > 18) B.to = null; B.v = 26; return; }
    if (d < 30 && S.mode === 'roam') { if (B.to && !(B.v > 10)) this.stop(B); b.look(p); B.seen = 1; } else if (B.seen) { B.seen = 0; b.look(null); }
    if (B.to) { const e = flat(b.p, B.to), w = turn(facing(b.p, B.to) - b.dir); b.dir += clamp(w, -4 * dt, 4 * dt); const v = Math.abs(w) > .7 ? 1 : B.v; if (e < .7) { B.to = null; b.walk(0); B.nap = .8 + Math.random() * 2.5; const k = Math.random(); if (k < .5) b.peck(1 + (Math.random() * 3 | 0)); else if (k < .62) { b.coo(); B.nap = 4.5; } else if (k < .7) b.shake(.7); } else { b.walk(v); b.p.x += Math.cos(b.dir) * v * dt; b.p.z -= Math.sin(b.dir) * v * dt; } }
    else if ((B.nap -= dt) < 0 && d > 30) { const a = Math.random() * 6.28, r = 4 + Math.random() * 7; B.to = V(B.home.x + Math.cos(a) * r, 0, B.home.z + Math.sin(a) * r); B.v = 8; }
    b.p.y = this.floor(B, b.p.x, b.p.z);
  }
  tick(dt) { if (this.crust && dt) this.crust.tick(dt); for (const B of this.L) { if (dt && B.m === 'idle') this.idle(B, dt); if (!this.S.far || this.S.far(B.b.p) < 2 || B.m !== 'idle') B.b.act(dt); } }
  // ---- scenes. here: it stands on its perch and waits for you
  *here(B, me) { const S = this.S, b = B.b; B.m = 'scene'; B.to = null; const p0 = b.p.clone(), y0 = b.dir, w = turn(B.yaw - y0), g = B.home; if (flat(p0, g) > .5) { b.walk(8); yield* S.tween(.5, k => { b.p.set(lerp(p0.x, g.x, k), lerp(p0.y, g.y, k), lerp(p0.z, g.z, k)); b.dir = y0 + w * k; }, true); b.walk(0); } b.p.copy(g); b.dir = B.yaw; me.eye = () => b.at('head'); }
  *meet(B) {
    const S = this.S, me = S.sess.me, b = B.b, c = { ...B.home, yaw: B.yaw }; S.mood(me, 'curious'); S.cam(c, [31, 9, -30], [8.5, 5, 0], 44, { e2: [28, 8, -28], d: 5 }); S.go(me, [rel(c, 19, 0, -2), rel(c, 17, 0, 0)], 12, { through: true }); yield* this.here(B, me); b.look(me.v.mid); yield .9; yield* S.spin(me, B.yaw + PI, .4); S.honk(me, .5); yield .3; b.startle(.7); yield 1.2; b.look(me.v.mid); yield .4;
    // the crust goes from your roof to its feet
    const old = (S.items || []).find(i => i.kind === 'bread'), it = old || (this.crust = new Item(S, 'bread', me.v.obj.position)), f = rel(c, 9.6, 0, 0); if (!old) it.to(me); S.map.carry(null); S.map.pock.nib('bread'); S.mood(me, 'happy'); me.a.hit({ pitch: 1.2, sq: .6 }); it.toss({ x: f.x, y: this.floor(B, f.x, f.z) + .35, z: f.z }, 5, .6); sfx('tick', { v: .5 }); yield .8; b.look(null);
    S.cam(c, [30, 7, -27], [8.5, 5.2, 0], 44, { e2: [28, 6.4, -25], d: 6 }); for (let i = 0; i < 2; i++) { b.peck(2); yield .5; it.toss({ x: f.x + (Math.random() - .5), y: it.p.y, z: f.z + (Math.random() - .5) }, .8, .18); S.glint(b.bill, [2.2, 1.8, 1.0], 1); yield .55; } b.set({ up: 1.4 }); yield .5; S.hud.bubble('p' + B.id, 'heart', () => this.over(B), { t: 1.8 }); b.coo(); S.hop(me, .8); yield 2.7; it.to(me, .5); S.map.carry('bread'); yield .7; this.learn(B); yield* this.round(B, true);
  }
  // up its wing and onto its back
  *board(B) {
    const S = this.S, me = S.sess.me, b = B.b, c = { ...B.home, yaw: B.yaw }; S.mood(me, 'curious'); b.look(null); b.set({ low: 1, ramp: 1 }); S.cam(c, [17, 10, -33], [1, 4.5, -3], 42, { e2: [13, 11, -34], d: 5 }); yield .8; const { a, b: t } = b.plank(), out = V(a.x - t.x, 0, a.z - t.z).normalize(), far = V(a.x + out.x * 9, 0, a.z + out.z * 9), y1 = facing(a, t); S.go(me, [rel(c, 14, 0, -12), far], 16); const T0 = S.sess.t; yield () => flat(me.v.mid, far) < 3 || S.sess.t > T0 + 2.8;
    yield* S.spin(me, y1, .4); S.mood(me, 'firm'); const p0 = V(me.c.p.x, me.c.p.y, me.c.p.z), l1 = p0.distanceTo(a), l2 = a.distanceTo(t), pa = V(a.x, a.y + .62, a.z), pb = V(t.x, t.y + .62, t.z), up = Math.atan2(t.y - a.y, flat(a, t)); tsfx('rev', { v: .5 });
    yield* S.tween(1.0, k => { const e = ease(k), [q, r] = b.seat(), l3 = pb.distanceTo(q), s = e * (l1 + l2 + l3); if (s < l1) S.carry(me, p0.clone().lerp(pa, s / l1), rot(y1, up * clamp(s / l1 * 2 - 1, 0, 1))); else if (s < l1 + l2) S.carry(me, pa.clone().lerp(pb, (s - l1) / l2), rot(y1, up)); else { const j = (s - l1 - l2) / l3; S.carry(me, pb.clone().lerp(q, j), rot(y1, up).slerp(r, j)); } }, true);
    S.held = () => b.seat(); me.a.hit({ sq: .8 }); b.set({ ramp: 0 }); S.mood(me, 'happy'); yield .7;
  }
  // and down again, away from it
  *leaveIt(B) {
    const S = this.S, me = S.sess.me, b = B.b, c = { ...B.home, yaw: B.yaw }; S.cam(c, [17, 9, -33], [1, 4.5, -4], 42, { e2: [22, 9, -33], a2: [4, 4, -7], d: 4 }); b.set({ low: 1, ramp: 1 }); yield 1.1; const { a, b: t } = b.plank(), y1 = facing(t, a), [p0, q0] = b.seat(), pa = V(a.x, a.y + .62, a.z), pb = V(t.x, t.y + .62, t.z), dn = -Math.atan2(t.y - a.y, flat(a, t)), g = V(a.x + (a.x - t.x) * .8, 0, a.z + (a.z - t.z) * .8); S.held = null;
    yield* S.tween(.45, k => S.carry(me, p0.clone().lerp(pb, ease(k)), q0.clone().slerp(rot(y1, dn), ease(k))), true); yield* S.tween(.4, k => S.carry(me, pb.clone().lerp(pa, k * k), rot(y1, dn)), true); me.c.ride = null; S.put(me, { x: g.x, y: this.floor(B, g.x, g.z) + .6, z: g.z, yaw: y1 }); S.go(me, [rel(c, 10, 0, -14)], 12); S.mood(me, 'happy'); b.set({ low: 0, ramp: 0 }); yield .7; b.look(me.v.mid); b.coo(); S.honk(me, .5); yield 1.2;
  }
  // through these points, L of them in the world. v: how fast, a and z: how much of the way it takes to get going and to stop
  *wing(b, P, v, { a = 0, z = 0, on } = {}) {
    const S = this.S, C = new T.CatmullRomCurve3(P, false, 'centripetal'), l = C.getLength(), full = 1 - a / 2 - z / 2, pace = k => (k < a ? k * k / (2 * a) : k > 1 - z ? full - (1 - k) ** 2 / (2 * z) : k - a / 2) / full; C.arcLengthDivisions = 240; C.updateArcLengths(); let how = '', bank = 0, last = b.dir, t0 = 0;
    yield* S.tween(l / v / full, k => { const u = clamp(pace(k), 0, 1), p = C.getPointAt(u), t = C.getTangentAt(u), y = Math.atan2(-t.z, t.x), dt = Math.max(1e-3, S.sess.t - t0); t0 = S.sess.t; b.p.copy(p); if (Math.hypot(t.x, t.z) > .12) { const w = turn(y - b.dir); b.dir += clamp(w, -2.6 * dt, 2.6 * dt); bank += (clamp(-turn(b.dir - last) / dt * .7, -.7, .7) - bank) * Math.min(1, dt * 3); last = b.dir; } const n = z && k > 1 - .8 / (l / v / full) ? 'brake' : t.y > .04 || k < a ? 'flap' : 'glide'; if (n !== how) { how = n; n === 'flap' ? b.flap(.55 + clamp(t.y, 0, 1) * .6) : b[n](); } if (n !== 'brake') b.set({ bank, tilt: clamp(t.y * .55, -.35, .5) }); on && on(u, p); }, true);
  }
  // a look at everything from above, back to where it began. first: right after the bread
  *round(B, first) {
    const S = this.S, me = S.sess.me, b = B.b, c = { ...B.home, yaw: B.yaw }; if (!first) yield* this.here(B, me); this.up = B; yield* this.board(B); S.cam(c, [40, 7, -30], [6, 14, 0], 50, { e2: [44, 8, -26], a2: [30, 40, 6], d: 1.5 }); b.takeoff(); yield .24;
    const h = B.home, d = rel(c, 26, 13, 0), lp = B.loop ? B.loop.map(q => V(q[0], q[2], -q[1])) : [0, 1, 2, 3, 4, 5].map(i => { const a = B.yaw + .5 + i * 1.05; return V(h.x + Math.cos(a) * 210, h.y + 130 + (i < 1 ? -30 : 0), h.z - Math.sin(a) * 210); }), back = rel(c, -34, 17, 0); S.later(.9, () => { if (S.mode === 'scene' && this.up === B) S.cam(() => ({ x: b.p.x, y: b.p.y, z: b.p.z, yaw: b.dir }), [-40, 15, 0], [30, -4, 0], 60, { smooth: 2.6 }); }); let nT = 0; S.mood(me, 'startled'); S.later(1.6, () => S.mood(me, 'happy'));
    yield* this.wing(b, [h.clone(), V(d.x, d.y, d.z), ...lp, V(back.x, back.y, back.z), h.clone()], 86, { a: .10, z: .10, on: (u, p) => { if (u > .06 && u < .94 && S.sess.t > nT) { nT = S.sess.t + .9; S.map.high(p.x, -p.z, 260); } } });
    b.p.copy(h); b.dir = B.yaw; b.land(); this.up = null; yield* this.leaveIt(B);
  }
  // off to somewhere else: from down here one sees it go
  *leave(B, q) {
    const S = this.S, me = S.sess.me, b = B.b, h = B.home; yield* this.here(B, me); this.up = B; yield* this.board(B); const c = { ...h, yaw: B.yaw }, w = clamp(turn(facing(h, q) - B.yaw), -1.9, 1.9), t0 = S.sess.t + .1, at = (r, a, y) => { const e = B.yaw + a; return V(h.x + Math.cos(e) * r, h.y + y, h.z - Math.sin(e) * r); };
    S.cam(c, [40, 7, -30], [4, 11, 0], 50, { e2: [43, 7.5, -31], at: () => (S.sess.t < t0 ? B.home.clone().setY(h.y + 9) : b.p), smooth: 5, d: 5 }); b.takeoff(); yield .24; yield* this.wing(b, [h.clone(), ...(B.off && B.off[q.place] ? B.off[q.place].map(q => V(q[0], q[2], -q[1])) : [at(24, 0, 14), at(80, w * .3, 56), at(170, w * .7, 118), at(300, w, 190)])], 82, { a: .3 }); yield* S.black(.35);
  }
  // and here it comes
  *come(B) {
    const S = this.S, me = S.sess.me, b = B.b, h = B.home, c = { ...h, yaw: B.yaw }, at = (f, y, s) => { const g = rel(c, f, y, s); return V(g.x, g.y, g.z); }; B.m = 'scene'; B.to = null; this.up = B; b.dir = B.yaw; b.set({ low: 1 }).flap(.6); S.held = () => b.seat(); S.mood(me, 'happy'); S.cam(c, [36, 6, -26], [-40, 46, 14], 50, { e2: [30, 7, -28], a2: [2, 7, 0], d: 2.6, ease: 'o' }); S.fadeTo = 0; S.fadeV = 3; const P = (B.into || [[-210, 120, 30], [-120, 62, 14], [-46, 22, 2]]).map(q => at(...q)); b.p.copy(P[0]); yield* this.wing(b, [...P, h.clone()], 78, { z: .42 }); b.p.copy(h); b.dir = B.yaw; b.land(); this.up = null; yield .5; yield* this.leaveIt(B);
  }
  // the scene is over, or somebody has skipped it
  done(snap) {
    const S = this.S, me = S.sess.me, t = S.trip, q = this.goal, settle = B => { B.m = 'idle'; B.to = null; B.nap = 5; B.b.a.q = []; B.b.p.copy(B.home); B.b.dir = B.yaw; B.b.walk(0).set({ low: 0, ramp: 0, fly: 0, beat: 0, brake: 0, tilt: 0, bank: 0, fan: 0, up: 1 }); }; if (q && q.place !== S.id && !this.ready()) { S.fade = S.fadeTo = 1; const r = this.ready; return S.scene((function* () { yield () => r(); })(), 'perch'); }
    S.held = null; me.c.ride = null; this.up = null; const at = this.L.find(B => B.m === 'scene'); for (const B of this.L) if (B.m === 'scene') settle(B); this.goal = null; if (this.crust) { S.items.splice(S.items.indexOf(this.crust), 1); this.crust.dispose(); this.crust = null; }
    if (q && q.place !== S.id) { t.land('bird', { x: q.x, y: q.y + 2, z: q.z, yaw: q.yaw }); return t.cur.birds.arrive(q.id); }
    const B = q ? this.L.find(B => B.id === q.id) : at; if (snap && at && !friends()) this.learn(at); if (friends()) S.map.carry(log().have.at(-1) || null); if (B && (snap || q)) S.put(me, this.spot(B)); if (q && !snap) return this.arrive(q.id); S.roam(); S.mood(me, 'happy'); S.later(1.2, () => S.mode === 'roam' && S.mood(me, 'awake'));
  }
  arrive(id) { const S = this.S, B = this.L.find(B => B.id === id); if (!B) return S.roam(); S.fade = 1; S.scene(this.come(B), 'perch'); }
  dispose() { for (const B of this.L) B.b.dispose(); this.L = []; if (this.crust) this.crust.dispose(); this.crust = null; }
}
