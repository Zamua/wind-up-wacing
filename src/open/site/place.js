// The way home. Out of the pipe into the creek, up to a building site with somebody who guards it, and then the last bus. Everything here is a secret from the user: no word of it in chat or commits.
import { Place, flat } from '../place.js'; import { V, clamp, facing } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js';
import { NIGHT, HOST, TOPBALL, DROP, SPLASH, LOO, CORNER, GX, COOP, LOOP, OFF } from './day.js'; import { ACT } from './acts.js'; import { P, KH, BED, G, FENCE, SLAB, SHELTER, free } from './ground.js'; import { Dog } from './dog.js'; import { Guard, LIES, OUT } from './guard.js'; import { Ball } from './ball.js'; import { Gate } from './gate.js'; import { Bus, Light, STOP } from './bus.js'; import { Tracks } from './tracks.js'; import { nsfx } from './sound.js'; import { Lost } from './lost.js'; import { Glide } from '../glide.js'; import { qstill } from '../square/sound.js';
const PI = Math.PI, H = PI / 2, SLABM = P((SLAB[0] + SLAB[1]) / 2, (SLAB[2] + SLAB[3]) / 2);
// how far you are. 0: still in the pipe. 1: out of the water. 2: you have met the dog. 3: you know what it wishes for. 4: you have it. 5: the gate is open. 6: after the bus. 7: you have been home, and everything here is as you left it
export class Site extends Place {
  static id = 'site'; static D = NIGHT; static ACT = ACT; static bodies = ['site_dog', 'site_bus42', 'bird_pigeon']; static again = { 6: 5 };
  *live_() {
    const k = this.k, rv = this.sess.rv; this.stage = 2; this.t0 = 0; this.dog = new Dog(this.core, rv, this.shapes.dog, G, { ...LIES }); yield; this.guard = new Guard(this, this.dog); this.bus = new Bus(this, this.shapes.bus42); yield; this.stop_l = new Light(this); this.gate = new Gate(this, k > 4); yield; this.tracks = new Tracks(this); yield; this.ball = new Ball(this, TOPBALL); this.extra.push(this.dog, this.bus, this.stop_l, this.gate, this.tracks, this.ball);
    if (k === 4) { this.ball.hide(); if (!this.have('ball')) this.gain('ball'); } else if (this.have('ball')) this.lose('ball'); if (k > 4) this.outside_(); else this.guard.mode(k > 1 ? 'watch' : 'nap'); if (k > 1 && k < 5) this.dog.pose('lie', true); this.dog.act(0); yield;
    this.glide = new Glide(this); this.lost = new Lost(this); this.extra.push(this.glide, this.lost); this.perch({ id: 'site', at: P(...COOP, this.ground(COOP[0], -COOP[1])), yaw: PI, loop: LOOP, off: OFF }); this.poster('dachs', P(-440, 403.2, 32), H, 11); this.poster('chute', P(-600, 402, 34), -H, 12);
  }
  // it has its ball, the gate stands open, and it lies where the light of the street falls on it
  outside_(walk) { const d = this.dog; this.biteBall(); this.guard.mode('out'); if (walk) return d.go([P(-790, 446), OUT], 24, () => { d.want = -.5; d.a.in(.7, () => this.guard.m === 'out' && d.pose('lie')); }); d.put_(OUT.x, OUT.z, -.5); d.pose('lie', true); }
  biteBall() { const d = this.dog; this.ball.held(() => [d.at('head', V(19.2, -3.4, 0)), d.b.head.q]); d.a.set({ jaw: .32 }); }
  spawn() { const k = this.k; return k < 2 ? SPLASH : k < 5 ? DROP : P(-700, 384, KH, H); }
  start(on) { if (this.k || on) return false; this.put(this.sess.me, this.D.start()); this.settle_(); this.scene(ACT.out(this), 'out'); return true; }
  arrive() { if (!this.k) this.scene(ACT.out(this), 'out'); }
  next() { return [this.k < 7 ? 'night' : 'button']; }
  safe() { return flat(this.sess.me.v.mid, HOST) < 30; }
  // which way the little lights run
  lead_() { const k = this.k, p = this.sess.me.v.mid; return k < 1 ? -1 : k === 1 ? 0 : k === 2 ? 1 : k === 3 ? p.y < 70 ? 2 : p.y < 140 ? 3 : 4 : k === 4 ? p.y > 60 ? -1 : 5 : k < 7 ? 6 : -1; }
  // ---- what the scenes leave behind
  after_out(snap) { if (snap || this.sess.me.v.mid.y > BED + 12) this.put(this.sess.me, SPLASH); this.W = Math.min(this.W, 2); this.guard.mode('nap'); this.to(1); this.roam(); }
  after_woof() { for (const B of this.birds.L) B.b.on = true; const d = this.dog, m = this.sess.me.v.mid; if (flat(d.p, m) > 60 || d.m === 'nap') { const q = [2.6, -2.6, PI, 1.6, -1.6].map(a => ({ x: m.x + Math.cos(a) * 48, z: m.z - Math.sin(a) * 48 })).find(q => free(q.x, -q.z)) || LIES; d.put_(q.x, q.z, facing(q, m)); } d.a.set({ jaw: 0, nk: 0, cp: 0, brow: 0, pant: 0 }); this.to(2); this.guard.mode('notice', { slow: 1.5 }); this.t0 = this.sess.t + 2; this.roam(); this.mood(this.sess.me, 'startled'); this.later(1.6, () => this.mood(this.sess.me, 'awake')); }
  after_fetch() { this.held = null; this.sess.me.c.ride = null; this.put(this.sess.me, DROP); this.guard.lie(); this.guard.calm = 9; this.t0 = this.sess.t + 3; this.flag('fetched', 1); if (this.k < 3) this.to(3); this.roam(); this.mood(this.sess.me, 'awake'); }
  after_wish() { const g = this.guard; if (this.k < 3) this.to(3); this.dog.a.set({ jaw: 0, brow: 0 }); g.mode('tired'); this.roam(); this.mood(this.sess.me, 'awake'); }
  after_hello() { const h = this.clown; this.W = 2; this.sess.me.keyAt = undefined; this.flag('met_site', 1); this.put(this.sess.me, this.after_()); h.up_().mood('friend'); this.guard.lie(); this.guard.calm = 4; this.roam(); }
  after_gate(snap) { const me = this.sess.me; if (this.have('ball')) this.lose('ball'); if (snap || !this.gate.on) this.gate.set(true); this.outside_(!snap); this.flag('dog', 1); this.to(5); if (flat(me.v.mid, P(GX, 360)) > 110) this.put(me, P(GX, 356, KH, H)); this.roam(); this.mood(me, 'happy'); this.later(1.4, () => this.mood(me, 'awake')); }
  after_miss(snap) { const me = this.sess.me, b = this.bus; if (snap || flat(me.v.mid, P(-664, 484)) > 60) this.put(me, P(-664, 484, 0, 0)); if (b.st === 'stand') b.go('off'); b.open = b.want = 0; this.stop_l.set('red'); this.guard.mode('road'); this.W0 = Math.max(1.6, this.W); this.far_ = -664; this.to(6); this.roam(); this.mood(me, 'firm'); }
  after_hop() { const t = this.trip, ready = this.ready; this.held = null; this.sess.me.c.ride = null; if (!t.made('night')) { this.to(7); this.bus.at(-455, { open: 1, want: 1 }); this.outside_(); this.stop_l.set('green'); this.put(this.sess.me, P(-520, 436, KH, 0)); this.W = 2; return this.roam(); } if (!ready()) { this.fade = this.fadeTo = 1; return this.scene((function* () { yield () => ready(); })(), 'hop'); } this.to(7); t.land('bus'); }
  // the bus back is there again for the next time
  after_home() { const ready = this.ready; this.held = null; this.sess.me.c.ride = null; if (!ready()) { this.fade = this.fadeTo = 1; return this.scene((function* () { yield () => ready(); })(), 'home'); } this.bus.at(STOP, { open: 1, want: 1 }); this.outside_(); const t = this.trip; t.land('bus', CORNER); t.cur.settle_(); t.cur.roam(); }
  // the next place gets ready while one is still on the way there
  ride(to = 'night') { const t = this.trip; return this.ready = t.made(to) ? t.travel(to) : () => true; }
  // ---- things that happen
  caught() { this.free(); this.scene(ACT.fetch(this), 'fetch'); }
  dodged(n) { const me = this.sess.me; this.mood(me, n > 1 ? 'happy' : 'startled'); me.a.hit({ roll: 2 }); this.later(.9, () => this.mode === 'roam' && this.mood(me, 'awake')); tsfx('hop', { v: .5 }); }
  tired() { const me = this.sess.me; this.mood(me, 'happy'); this.honk(me, .6); this.later(1, () => this.mood(me, 'awake')); if (this.k === 2) this.later(1.5, () => { if (this.mode === 'roam' && this.k === 2 && this.guard.m === 'tired') { this.free(); this.scene(ACT.wish(this), 'wish'); } }); }
  sniffed() { const me = this.sess.me; if (this.sn > this.sess.t) return; this.sn = this.sess.t + 5; this.mood(me, 'startled'); me.eye = null; this.later(1.3, () => this.mode === 'roam' && this.mood(me, 'awake')); }
  wish() { if (this.k === 3) this.hud.bubble('w', 'ball', () => this.dog.at('head', V(0, 13, 0)), { t: 2.2 }); }
  // the ball goes ahead of you, as far as a toy car can throw. Near the gate it goes through the gap
  toss() {
    const me = this.sess.me, p = me.v.mid, f = me.v.f, to = P(GX, FENCE), l = flat(p, to), a = (to.x - p.x) * f.x + (to.z - p.z) * f.z, high = p.y - G(p.x, p.z) > 16; if (!high && -p.z < FENCE && l < 150 && (a > l * .35 || l < 46)) return this.scene(ACT.gate(this), 'gate');
    const v = high ? V(f.x * 16, 16, 30) : V(f.x * 40 + me.c.v.x * .5, 23, f.z * 40 + me.c.v.z * .5); this.lose('ball'); this.ball.fly(p.clone().setY(p.y + 3.4), v, { wall: !high }); this.ball.told = this.sess.t; tsfx('hop', { v: .7 }); this.hop(me, 1); this.guard.mode('after'); this.guard.bark(); me.eye = this.ball.p; this.later(1.2, () => { me.eye = null; });
  }
  given() { const me = this.sess.me; this.ball.arc(() => me.v.obj.position.clone().addScaledVector(me.v.u, me.v.d.roof + 1.2), .6, () => { this.ball.hide(); this.gain('ball'); me.a.hit({ sq: .8, bob: -.6 }); tsfx('pat', { v: .5 }); }); }
  // whoever is in there would like to be left alone
  loo() { const n = this.near(P(LOO.x, -LOO.z, 50)), q = this.looN = (this.looN || 0) + 1, v = Math.min(1, (n.v ?? 0) * 3); this.later(.8, () => nsfx('knock', { ...n, v })); if (q % 3 === 0) this.later(1.7, () => nsfx('flush', { ...n, v })); }
  // ---- the last stretch. The spring lasts exactly as long as the road does
  drain(dt) {
    if (this.k !== 6) return super.drain(dt); const o = this.sess.me, p = o.v.mid, was = Math.ceil(this.W); this.far_ = Math.max(this.far_, p.x); const left = clamp((34 - this.far_) / 640, 0, 1); this.W = Math.min(this.W, this.W0 * left); if (Math.ceil(this.W) !== was) { tsfx('lampoff', { v: .6 }); this.lamps_(); o.a.hit({ sq: 1, bob: -.8 }); } else if (this.W < .5) this.lamps_(); o.c.pace = .46 + .54 * clamp(this.W / .5, 0, 1); this.trip.W = this.W;
  }
  think(dt) {
    const S = this.sess, me = S.me, p = me.v.mid, y = -p.z, k = this.k, can = [], g = this.guard, b = this.ball; g.tick(dt);
    if (this.mode !== 'roam') return; if (k === 1 && p.y > 0 && (flat(p, SLABM) < 92 || y > 20 || p.x < -575)) return this.scene(ACT.woof(this), 'woof');
    if (!this.flag('met_site') && k > 1 && flat(p, HOST) < 27 && Math.abs(p.y - KH) < 5 && g.m !== 'pounce') return this.scene(ACT.hello(this), 'hello');
    if (k > 0 && k < 4 && b.is === 'lie' && flat(p, b.p) < 7 && Math.abs(p.y - b.p.y) < 6) { b.arc(() => me.v.obj.position.clone().addScaledVector(me.v.u, me.v.d.roof + 1.2), .5, () => { b.hide(); this.gain('ball'); me.a.hit({ sq: .8 }); }); tsfx('found', { v: .7 }); this.hop(me, 1); this.mood(me, 'happy'); this.later(1.2, () => this.mood(me, 'awake')); this.to(4); this.map.high(p.x, y, 620); this.guard.bark(true); }
    if (k === 4 && this.have('ball')) can.push(['toss', 'ball', null, 5, () => this.toss()]); if (k === 4 && !this.have('ball') && b.is === 'fly' && S.t > b.told + 9 && g.m === 'after') { this.biteBall(); g.mode('bring'); this.dog.a.set({ jaw: .32 }); }   // it has always found it so far
    if (k === 5 && y > 414) return this.scene(ACT.miss(this), 'miss'); if (k === 6) { const u = this.bus, d = u.rear - p.x; if (u.st === 'red' && d < 34 && Math.abs(p.z - u.z) < 60) return this.scene(ACT.hop(this), 'hop'); }
    if (k > 6 && this.bus.st === 'stand') { const u = this.bus, d = u.rear - p.x; if (d > -4 && d < 34 && Math.abs(p.z - u.z) < 30) return this.scene(ACT.home(this), 'home'); }
    super.think(dt, can);
  }
  toot() { const S = this.sess, c = this.can; if (this.mode === 'roam' && !(S.hornT > S.t - .35)) { if (!c) this.guard.toot(); if (flat(S.me.v.mid, LOO) < 48 && !c) this.loo(); } super.toot(); }
  marks() { const L = [], k = this.k, a = (n, p) => L.push([n, p.x, p.z]); if (k === 1) a('friend', SLABM); if (k === 2 || k === 4) a('bus', P(GX, FENCE - 10)); if (k === 3) a('ball', this.ball.p); if (k === 5) a('bus', SHELTER); if (k > 5) a('bus', { x: this.bus.rear, z: this.bus.z }); return L; }
  // nothing moves then, so nobody would tell the wind under the umbrella to be quiet
  pause() { super.pause(); qstill(this.paused); }
  big(at) { const r = super.big(at); qstill(this.paused); return r; }
  away_() { super.away_(); qstill(true); }
  stop_() { qstill(true); super.stop_(); }
  live(dt) { if (this.paused) return; qstill(this.mode === 'away'); const me = this.sess.me; this.dog.act(dt); this.ball.tick(dt); this.gate.tick(dt); this.bus.tick(dt, me); if (this.mode !== 'away') this.tracks.tick(me); this.glide.tick(dt); this.lost.tick(dt); }
}
