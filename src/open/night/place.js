// Home, at night. The bus lets you off at the corner, and from there it is one street. Everything here is a secret from the user: no word of it in chat or commits.
import * as T from 'three'; import { Place, flat } from '../place.js'; import { V, clamp, lerp, turn, rel, facing } from '../../tale/stage.js'; import { spring } from '../../tale/props.js'; import { tsfx, song } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { Item } from '../things.js'; import { nsfx } from '../site/sound.js';
import { NIGHT, P, KH, START, FRIEND, STOP, HOME, SILL, PUMP, DOOR as MAT } from './day.js'; import { ACT, nail } from './acts.js'; import { Ride, Door, Pumpkin, Bare } from './parts.js'; import { Dwarfs, Folk } from './folk.js'; import { Corner } from '../street/corner.js'; import { Lid, gardenGate } from '../street/shut.js'; import { BILLS } from '../street/day.js'; import { found } from '../locks.js';
const PI = Math.PI, H = PI / 2, SKY = [.05, .05, .13, .025, .05, .05], LEAN = new T.Quaternion().setFromAxisAngle(V(0, 0, 1), -.52), E = new T.Euler();
// how far you are. 0: on the bus. 1: on your way home. 2: you have found your friend. 3: somebody has carried you both to the steps. 4: both are wound up. 5: everybody has come. 6: it is over, and the street is yours
export class Night extends Place {
  static id = 'night'; static D = NIGHT; static ACT = ACT; static bodies = ['button_squirrel', 'park_duck', 'park_soldiers', 'square_crow', 'under_croc', 'under_teddy', 'site_dog', 'site_bus42'];
  *live_() {
    const k = this.k, S = this.sess, rv = S.rv; this.stage = 2; this.far_ = 1e4; this.hand = this.old_ = null; this.bus = new Ride(this, this.shapes.bus42); this.extra.push(this.bus); yield; this.door = new Door(this); this.pump = new Pumpkin(this, { ...PUMP, y: this.turf.y(PUMP.x, PUMP.z) - .2 }, 13, -2.6); yield; this.gnomes = new Dwarfs(this, 'still'); yield* this.gnomes.raise(); this.gnomes.home(); this.extra.push(this.door, this.pump, this.gnomes); yield;
    this.corner = new Corner(this); for (const o of this.corner.cars) o.v.dispose(); this.corner.cars = []; this.extra.push(this.corner); yield;
    // what you have opened by day is open at night, and the same bills hang there
    { const lid = new Lid(this); if (found('penguin')) lid.off(1); this.extra.push(lid); if (S.J.meta.garden) this.extra.push(gardenGate(this, found('mouse'))); for (const b of BILLS) this.poster(...b); } yield; this.folk = new Folk(this); this.extra.push(this.folk); yield* this.folk.raise();
    const g = this.pal = this.shade('biscuit', { ...FRIEND }); g.at = { ...FRIEND }; g.keyAt = .7; this.sleep(g); g.a.snap(); const s = g.spr = spring(this, 0, 0, 0, 1.08, true); s.gain = 1.4; s.on = g; this.cap = new Item(this, 'cap', { x: 0, y: -90, z: 0 }); this.bare = new Bare(this, g, 0); this.bare.hub = () => { const [p, q] = this.bare.at; return [p, q.clone().multiply(new T.Quaternion().setFromAxisAngle(V(1, 0, 0), H * this.pal.v.wheels[0].dir)), .52]; }; this.nut = new Item(this, 'acorn', { x: 0, y: -90, z: 0 }); this.ball = new Item(this, 'ball', { x: 0, y: -90, z: 0 }); this.extra.push(s, this.cap, this.bare, this.nut, this.ball); if (k < 4 && !this.have('cap')) this.gain('cap'); yield;
    this.clown.away(); this.wait_(); if (k > 2) this.set_(k); if (k > 3) this.done_(); if (k > 5) this.party_();
  }
  spawn() { const k = this.k; return k < 2 ? START : k === 2 ? this.behind() : k < 6 ? this.clown.spot(5, 1.5) : P(8, 246, KH, -H); }
  get full_() { return this.k < 2 ? 1.6 : this.k === 2 ? .2 : 3; }
  start(on) { const k = this.k, f = { 0: 'off', 3: 'both', 4: 'all', 5: 'dawn' }[k]; if (!f) return false; this.put(this.sess.me, this.spawn()); this.settle_(); this.scene(ACT[f](this), f); return true; }
  arrive() { const k = this.k, f = { 0: 'off', 3: 'both', 4: 'all', 5: 'dawn' }[k]; if (f) this.scene(ACT[f](this), f); }
  next() { return ['button']; }
  winders() { return this.k > 5 ? [this.clown] : []; }
  shy() { return true; }
  outside(p) { return p.z > -396; }
  // ---- who is where
  // looking out for you, only the wrong way
  wait_() { const h = this.clown; Object.assign(h.at, SILL); h.k.g.visible = true; h.up_('chin', { up: 5.8 }); h.live = null; h.on = V(-460, 40, -130); }
  behind() { const v = this.pal.a.v, p = rel({ x: v.x, y: KH, z: v.z, yaw: v.yaw }, -4.9, 0, 0); return { x: p.x, y: KH, z: p.z, yaw: v.yaw }; }
  roof_(o) { const v = o.v; return v.mid.clone().addScaledVector(v.u, .98).addScaledVector(v.f, .1); }
  // the lid of the pumpkin, worn as a hat
  hat_(h) { const v = h.a.v, q = new T.Quaternion().setFromEuler(E.set(v.hr, h.at.yaw + v.hy, v.hp * .45 + .36, 'YZX')); return [h.head.add(V(-.9, 1.0, 0).applyQuaternion(q)), q]; }
  // both at the foot of the steps, and somebody behind them
  set_(k = 3) {
    const h = this.clown, me = this.sess.me, g = this.pal; Object.assign(h.at, HOME); h.k.g.visible = true; h.up_('rest'); h.a.set({ fill: .3 }); h.live = null; h.on = null; this.pump.look(false, true).light(false, true); this.pump.free = false; this.pump.wear(() => this.hat_(h)); this.put(me, h.spot(5, 1.5)); this.sleep(me); me.a.set({ p0: 0, p1: 0, p2: 0, p3: 0 }); const q = h.spot(5, -1.5); g.eye = null; g.keyAt = undefined; nail(g, { x: q.x, y: q.y, z: q.z, yaw: q.yaw, gp: 0 }); this.gnomes.home(); this.bus.on = false; if (k < 4) { this.sleep(g); g.spr.on = g; g.spr.m.visible = true; g.spr.m.scale.setScalar(1); }
  }
  // the picture of all of them, as it stays
  party_() { const F = this.folk, y = KH; F.all(); this.gnomes.steps(); if (F.is.squirrel) this.nut.lie(-3, y, -274.6); if (F.is.dog) { this.ball.lie(7, y, -271); F.o.dog.a.set({ pant: .6, wag: .6 }); } }
  // wound up for good, the new spring in, the cap where it belongs
  done_() { const me = this.sess.me, g = this.pal; if (this.have('cap')) this.lose('cap'); this.flag('spring', 1); g.spr.on = null; g.spr.m.visible = false; this.hand = null; this.cap.from = null; this.cap.on = () => this.bare.hub(); this.cap.t.m.visible = true; this.bare.t.m.visible = false; this.W = 3; this.wake(me, 'happy'); this.wake(g, 'happy'); me.a.set({ p0: 1, p1: 1, p2: 1, p3: 1 }); me.keyAt = g.keyAt = undefined; me.eye = g; g.eye = me; this.hud.light(3); }
  // ---- what the scenes leave behind
  after_off() { const b = this.bus; this.held = null; this.sess.me.c.ride = null; this.put(this.sess.me, START); b.on = false; this.W = Math.min(this.W, 1.6); this.wait_(); this.to(1); this.roam(); }
  after_met() { const me = this.sess.me, g = this.pal; this.to(2); g.eye = null; nail(g, { ...FRIEND, gp: 0 }); g.keyAt = .7; this.sleep(g); this.wait_(); this.W = .2; this.put(me, this.behind()); this.mood(me, 'firm'); this.roam(); }
  after_late() { this.to(3); this.scene(ACT.both(this), 'both'); }
  after_both() { this.set_(4); this.done_(); if (this.old_) this.old_.m.position.copy(rel(this.clown.at, 9.6, .28, 4.4)); if (!song.on) song.start({ v: 'CBLl', speed: 3.3, g: .8, rest: 0 }); this.to(4); this.scene(ACT.all(this), 'all'); }
  after_all() { this.party_(); this.to(5); this.scene(ACT.dawn(this), 'dawn'); }
  after_dawn() { const t = this.trip, r = this.ready; song.stop(); this.fade = this.fadeTo = 1; if (r && !r()) return this.scene((function* () { yield () => r(); })(), 'dawn'); this.to(6); this.flag('home', 1); t.land('dawn'); }
  // ---- small sounds of others
  tap(p, what, k) { const n = this.near(p); sfx(what === 'fall' ? 'tin' : 'tick', { ...n, v: (n.v ?? .5) * (what === 'step' ? .22 : .4) * k * 2 }); }
  thump(p, run) { const n = this.near(p); nsfx('paw', { ...n, v: (n.v ?? .5) * (run ? 1 : .6) }); if (n.v > .3) this.sess.shake = Math.max(this.sess.shake || 0, .12 * n.v); }
  // ---- the last stretch: as long as the way to the lamp
  drain(dt) {
    const o = this.sess.me, k = this.k, was = Math.ceil(this.W); if (k > 2) return; if (k === 1) { this.far_ = Math.min(this.far_, o.v.mid.x); this.W = Math.min(this.W, lerp(.3, 1.6, clamp((this.far_ - 330) / 320, 0, 1))); if (Math.ceil(this.W) !== was) { tsfx('lampoff', { v: .6 }); this.lamps_(); o.a.hit({ sq: 1, bob: -.8 }); } else if (this.W < .5) this.lamps_(); o.c.pace = .5 + .5 * clamp(this.W / .5, 0, 1); } this.trip.W = this.W;
  }
  shots(s) { return this.k === 2 ? [s, -s].map(q => [[2.0, 1.1, 11.5 * q], [2.1, .5, 0], [4.6, 1.6, 10.5 * q]]) : super.shots(s); }   // both of you
  // you are behind, it is in front, and what is left of your winding has to do for two
  shove(dt) {
    const me = this.sess.me, c = me.c, g = this.pal, m = g.a.v, { mid: p, f, r } = me.v, dx = m.x - p.x, dz = m.z - p.z, a = dx * f.x + dz * f.z, l = dx * r.x + dz * r.z, d = Math.hypot(dx, dz); let on = false; if (a > 0 && a < 4.3 && Math.abs(l) < 2.6) { const k = 4.3 - a, q = l * (1 - Math.exp(-dt * 2.4)), y = Math.atan2(-f.z, f.x), x = clamp(m.x + f.x * k - r.x * q, STOP - 2, 334), z = clamp(m.z + f.z * k - r.z * q, -183, -119); nail(g, { x, y: this.turf.y(x, z), z, yaw: m.yaw + turn(y - m.yaw) * (1 - Math.exp(-dt * 6)) }); g.dist += k; on = true; }
    else if (d < 4.4) c.push({ x: -dx / d * dt * 60, y: 0, z: -dz / d * dt * 60 }); if (on && !this.touch) { tsfx('bump', { v: .4 }); g.a.hit({ pitch: .5, bob: .4 }); } this.touch = on; const k = clamp((FRIEND.x - m.x) / (FRIEND.x - STOP), 0, 1); this.W = lerp(.2, .004, k); c.pace = lerp(.46, .17, k * k); this.lamps_(); this.trip.W = this.W; if (k >= 1) return this.scene(ACT.late(this), 'late'); if (d > 60 && this.fadeTo === 0) { this.fade = 1; this.fadeV = 2; this.put(me, this.behind()); }
  }
  // the gnomes come along on the grass, whenever you do not look
  creep(dt) { const G = this.gnomes, p = this.sess.me.v.mid; for (const g of G.L) { if (G.seen(g)) { g.cd = .3; continue; } if ((g.cd -= dt) > 0) continue; g.cd = .5; const x = p.x + 34 + g.k * 13, z = -206 - (g.k % 2) * 12; if (Math.abs(g.p.x - x) < 16) continue; G.set(g, clamp(g.p.x + Math.sign(x - g.p.x) * 26, x - 1e3, x + 1e3), z); G.turn(g, facing(g.p, p)); } }
  think(dt) {
    const me = this.sess.me, p = me.v.mid, k = this.k, can = []; if (k === 1 && flat(p, FRIEND) < 25) return this.scene(ACT.met(this), 'met'); if (k === 2) { this.creep(dt); this.shove(dt); if (this.mode !== 'roam') return; }
    if (k > 5 && flat(p, MAT) < 26 && p.y > KH + 12) return this.scene(ACT.dawn(this), 'dawn'); super.think(dt, can);
  }
  marks() { const k = this.k; return k === 1 || k === 2 || k > 5 ? [['home', MAT.x, MAT.z]] : []; }
  live(dt) {
    if (this.paused) return; const me = this.sess.me, g = this.pal; this.bus.tick(dt, me); this.pump.tick(dt); this.folk.act(dt); this.corner.tick(dt); if (this.mode === 'roam') this.gnomes.tick(dt); this.bare.tick(); this.cap.tick(dt); this.nut.tick(dt); this.ball.tick(dt); const s = g.spr;
    for (const o of [me, g]) o.v.amb.forEach((a, i) => { const f = SKY[i]; a.x += f * .8; a.y += f * .86; a.z += f; });   // the night sky, a little more of it than there is
    if (this.hand) { const v = this.clown.a.v; s.m.position.copy(rel(this.clown.at, v.rx, v.ry - 1.1, v.rz)); s.m.rotation.set(0, 0, 0); s.light(); } else if (s.on) { s.m.position.copy(this.roof_(g)); s.m.quaternion.copy(g.v.obj.quaternion).multiply(LEAN); s.light(); }
  }
}
