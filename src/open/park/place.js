// The park at noon: an oak, a picnic nobody watches, a pond with a duck in it, and beyond the creek the sandbox with those who guard it. What it is about: README.md (spoilers)
import { log } from '../log.js'; import { Place, flat } from '../place.js'; import { V, facing, turn, clamp, lerp, rel } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { Thing } from '../../tale/props.js'; import { Item } from '../things.js'; import { Water } from '../../gfx/water.js'; import R from '@dimforge/rapier3d-compat'; import * as T from 'three';
import { DAY, P, JETTY, DOCK, SHORE, STONES, BREAD, GATE, BRIDGE, SAND, PERCH, LOOP, OFF, INTO, APRONS } from './day.js'; import { Aprons } from '../apron.js'; import { ACT } from './acts.js'; import { Door, padlock } from '../padlock.js'; import { Duck } from './duck.js'; import { Paddle } from './paddle.js'; import { Squad } from './soldiers.js'; import { Child } from './child.js'; import { Bridge, Skirts, Barrier, Swings, Seesaw, Bath } from './things.js'; import { Glide } from '../glide.js';
const PI = Math.PI, H = PI / 2, END = JETTY[1], ISLE = P(1790, -700);
// how far you are. 0: tracks that end in the water. 1: the duck wants bread. 2: you have some. 3: she carries you wherever you like. 4: over there, among soldiers. 5: they are friends, the bridge is down and the gate is open
export class Park extends Place {
  static id = 'park'; static D = DAY; static ACT = ACT; static bodies = ['park_duck', 'park_soldiers', 'park_kid', 'bird_pigeon'];
  *live_() {
    const S = this.sess, k = this.k; this.done_ = false; this.rides = false; this.land = this.turf.land; this.dry = null; this.dunk_ = 0;
    this.water = new Water(this.core, S.J, this.land, S.rv.tex, { flow: S.J.meta.creek, boat: 26 }); yield; const at = k < 1 ? { x: 1668, z: 752, yaw: 2 } : k < 4 ? DOCK : SHORE;
    this.duck = new Duck(this.core, S.rv, this.shapes.duck, { x: at.x, y: this.land.wl, z: at.z, yaw: at.yaw }); this.duck.swim(0); this.pad = new Paddle(this, this.duck); if (k && k < 5) this.pad.m = 'wait'; yield; this.bread = new Item(this, 'bread', { x: BREAD.x, y: this.turf.y(BREAD.x, BREAD.z) + .46, z: BREAD.z }); if (this.have('bread')) this.bread.to(S.me); yield;
    this.bridge = new Bridge(this, k > 4); this.bar = new Barrier(this, k > 4); this.skirts = new Skirts(this); this.aprons = new Aprons(this, APRONS); yield; this.swings = new Swings(this); this.saw = new Seesaw(this); yield; this.bath = new Bath(this); this.extra.push(this.skirts, this.aprons, this.water, this.duck, this.bread, this.bridge, this.bar, this.swings, this.saw, this.bath);
    this.muster(); this.extra.push(this.squad); yield; this.child = new Child(this, this.shapes.kid); this.extra.push(this.child); yield; this.perch({ id: 'park', at: { ...PERCH, y: this.ground(PERCH.x, PERCH.z) }, yaw: PERCH.yaw, loop: LOOP, off: OFF, into: INTO }); yield;
    const hol = S.J.meta.hollow, sh = S.J.meta.shed; this.door = new Door(this, ...sh); this.extra.push(this.door); this.lock({ id: 'oak', at: P(hol[0], hol[1], hol[2]), item: 'candle', toy: 'owl', near: 20, up: 24 }); this.lock({ id: 'shed', at: P(sh[0], sh[1] + 8, sh[2]), from: P(sh[0], sh[1] + 3, sh[2]), item: 'key', toy: 'hen', near: 26, up: 38, home: [[sh[0] - 24, 1050], [1890, 990], [1790, 930]], open: padlock(this.door), was: S => S.door.done() }); this.lock({ id: 'isle', at: P(1790, -690, 8), item: 'umbrella', toy: 'frog', near: 14, see: 170, up: 14 }); const b = S.J.meta.board; this.poster('mouse', { x: b[0], y: b[2], z: -b[1] }, b[3], 13); const f = S.J.meta.stake; if (f) this.poster('fish', P(f[0], f[1], f[2]), f[3], 10); this.poster('robot', P(1092, -204.2, 23), -H, 12); this.poster('ape', P(1212, -204.2, 22), -H, 12);
    this.glide = new Glide(this); this.glide.trees = S.J.meta.bare.filter(q => q[2] > 9).map(q => P(q[0], q[1])); this.extra.push(this.glide);
  }
  // those who guard the south: at the gate, by the plank, on the rim of the sandbox, one with a mine sweeper who never finds anything, and five who wait in the grass where one comes ashore
  muster() {
    const k = this.k, G = (x, z) => this.ground(x, z), g = (x, y, up = 0) => G(x, -y) + up, L = [['aim', 1136, -238, -H], ['kneel', 1164, -238, -H], ['radio', 1172, -738, H], ['look', 1212, -738, H], ['aim', 1062, -889, H, 17.4], ['kneel', 1176, -889, H, 17.4], ['look', 1012, -889, H + .5, 19.2], ['lie', 1206, -889, H, 17.4], ['mine', 1200, -790, 0], ['officer', 1160, -944, H], ['officer', 1500, -930, 0], ['aim', 1494, -924, 0], ['aim', 1494, -936, 0], ['kneel', 1488, -920, 0], ['kneel', 1488, -940, 0]].map(([n, x, y, a, z]) => [n, x, z ?? g(x, y), -y, a]);
    const Q = this.squad = new Squad(this.core, this.sess.rv, this.shapes.soldiers, L, { ground: G }), m = Q.L; this.men = { gate: m.slice(0, 2), bridge: m.slice(2, 4), rim: m.slice(4, 8), mine: m[8], boss: m[9], shore: m.slice(10) }; this.men.guard = [...m.slice(4, 8), m[9], ...(k > 3 ? m.slice(10) : [])]; if (k < 4) for (const s of this.men.shore) s.on = false; else this.men.shore.forEach((s, i) => { const b = rel(this.clown.at, 30 + (i % 2) * 6, 0, (i - 2) * 7); s.p.set(b.x, G(b.x, b.z), b.z); s.dir = this.clown.at.yaw; }); Q.told = (s, n, v) => { const q = this.near(s.p); if (q.v > .04) sfx(n === 'step' ? 'tick' : 'wood', { ...q, v: q.v * (n === 'step' ? .22 : .4) * Math.min(1, v || 1) }); };
  }
  // they look where you are, the one with the mine sweeper goes up and down the path
  patrol(dt) {
    const me = this.sess.me.v.mid, k = this.k; if ((this.pT = (this.pT || 0) - dt) > 0) return; this.pT = .5; const M = this.men, q = M.mine; if (!q.busy && this.mode !== 'race') q.march(q.p.x > 1160 ? [[1060, 792]] : [[1240, 782]], 5); if (this.mode !== 'roam') return;
    for (const s of [...M.gate, ...M.bridge, ...M.rim, M.boss]) { const d = flat(s.p, me); if (d < 60 && !s.busy) { s.face(me); if (k < 5 && d < 15 && M.gate.includes(s) && !(s.no > this.sess.t)) { s.no = this.sess.t + 3; s.shake(2); } else if (k > 4 && d < 26 && !(s.hi > this.sess.t)) { s.hi = this.sess.t + 24; s.salute(); } } }
  }
  spawn() { const k = this.k; return k < 1 ? DAY.start() : k < 4 ? P(1470, -562, 8, -.5) : k < 5 ? P(1590, -884, 6, -H) : P(1116, -826, 8, H - .3); }
  outside(p) { return p.y > -5; }
  arrive(by) { if (by === 'toad' && !this.k) this.later(2.4, () => this.mode === 'roam' && this.hud.bubble('a', 'friend', () => this.above(this.sess.me), { t: 1.8 })); }
  // ---- what the scenes leave behind
  after_wish() { this.to(Math.max(this.k, 1)); this.pad.come(DOCK); this.duck.look(null); this.put(this.sess.me, this.back_(PI)); this.roam(); }
  after_feed() { this.flag('duck', 1); this.to(3); this.pad.come(DOCK); this.duck.set({ beak: 0, dab: 0, preen: 0 }); this.duck.look(null); this.put(this.sess.me, this.back_()); this.roam(); }
  after_aboard() { this.fade = Math.min(this.fade, 1); this.fadeTo = 0; this.ride_(true); }
  after_ashore() { const d = this.duck, south = this.south; this.ride_(false); const me = this.sess.me; if (south) { this.put(me, P(1624, -872, 7, -H)); d.p.set(SHORE.x, this.land.wl, SHORE.z); d.dir = SHORE.yaw; } else { this.put(me, this.back_(PI)); d.p.set(DOCK.x, this.land.wl, DOCK.z); d.dir = DOCK.yaw; } d.set({ ramp: 0, low: 0 }).swim(0); this.pad.m = 'wait'; if (south && this.k < 4) this.to(4); this.roam(); }
  after_dunk() { const g = { ...(this.dry || this.spawn()) }; { let m = -1e9; for (let i = 0; i < 12; i++) { const a = i * PI / 6, h = this.land.y(g.x + Math.cos(a) * 14, g.z - Math.sin(a) * 14); if (h > m) { m = h; g.yaw = a; } } }   // away from the water
    this.dunk_ = 0; this.fadeTo = 0; this.fadeV = 3; this.put(this.sess.me, g); this.roam(); const me = this.sess.me; this.mood(me, 'cross'); this.hop(me, .5); for (let i = 0; i < 12; i++) this.later(.12 * i, () => this.drip(me.v.mid)); this.later(1.6, () => this.mood(me, 'awake')); }
  after_picked() { const g = this.lift(); this.held = null; this.fade = Math.min(this.fade, 1); this.fadeTo = 0; this.fadeV = 4; this.put(this.sess.me, g); this.child.back(); this.roam(); this.mood(this.sess.me, 'happy'); this.later(1.6, () => this.mode === 'roam' && this.mood(this.sess.me, 'awake')); }
  // where the child thinks a car like you should be
  lift() { return this.k > 4 ? P(1150, -262, 8, H) : this.k > 3 ? P(1196, -912, 12, -2.5) : this.k < 1 || this.have('bread') ? P(1470, -562, 8, -.5) : P(1556, -444, 6, 1.2); }
  after_gate() { this.bridge.lower(true); this.bar.lift(true); this.flag('soldiers', 1); this.to(5); this.put(this.sess.me, this.after_()); this.roam(); }
  back_(t = 0) { return P(1549, -601.8, 6.5, -.44 + t); }
  freed() { if (this.k < 5) this.next_ = 'gate'; }
  // ---- on her back
  ride_(on) { const me = this.sess.me; this.rides = on; this.held = on ? () => this.duck.seat() : null; if (on) { this.pad.m = 'ride'; this.pad.v = 3; me.c.wantBack = null; this.roam(); this.view_(); this.mood(me, 'happy'); this.later(2, () => this.mood(me, 'awake')); this.since = this.sess.t; } else { me.c.ride = null; this.duck.set({ ahead: 0, roll: 0 }); } }
  view_() { const d = this.duck, G = this.gaze; this.cam(() => ({ x: d.p.x, y: this.land.wl + 9, z: d.p.z, yaw: d.dir - G.x }), [-44, 17, 0], [16, 1.5, 0], 54, { smooth: 4 }); }
  splash(p, k = 1) { const D = this.sess.dust, W = this.water; W.ring(p.x, p.z, .9 * k); this.later(.22, () => W.ring(p.x, p.z, .55 * k)); for (let i = 0; i < 26 * k; i++) { const a = Math.random() * 6.28, v = 3 + Math.random() * 8; D.add(p.x + Math.cos(a) * 1.2, this.land.wl + .1, p.z + Math.sin(a) * 1.2, Math.cos(a) * v, 8 + Math.random() * 12 * k, Math.sin(a) * v, .12 + Math.random() * .20, .9, [1.2, 1.42, 1.4], .8, 1); } sfx('splash', { ...this.near(p), v: .7 * k }); }
  drip(p) { this.sess.dust.add(p.x + (Math.random() - .5) * 2.6, p.y - .1, p.z + (Math.random() - .5) * 2.6, 0, -1, 0, .09, .5, [1.2, 1.42, 1.4], .8, 1); }
  // ---- driving about
  think(dt) {
    const S = this.sess, me = S.me, p = me.v.mid, k = this.k, can = [], d = this.duck, m = this.pad.m; if (this.rides) return this.afloat(dt);
    if (this.next_) { const n = this.next_; this.next_ = null; return this.scene(ACT[n](this), n); } if (this.wet(dt, p)) return;
    if (!this.have('bread') && flat(p, BREAD) < 6 && !this.bread.flies) { this.bread.to(me, .4); this.gain('bread'); tsfx('found', { v: .7 }); this.hop(me, 1); this.mood(me, 'happy'); this.later(1.2, () => this.mood(me, 'awake')); if (k === 1) this.to(2); }
    const jet = Math.hypot(p.x - END.x, p.z - END.z); if (k < 3) { if (jet < 62) { if (m === 'round') this.pad.come(DOCK); if (this.have('bread')) this.wants('bread'); } if (m === 'wait' && jet < 24) return this.have('bread') ? this.scene(ACT.feed(this), 'feed') : k < 1 ? this.scene(ACT.wish(this), 'wish') : this.hungry(); if (k === 1 && m === 'wait' && jet > 150 && this.duck.dir) this.pad.round(); }
    else { const s = flat(p, STONES), to = jet < s ? DOCK : SHORE, near = Math.min(jet, s) < 70; if (near && (m === 'round' || (m === 'wait' || m === 'come') && this.pad.to && this.pad.to !== to)) this.pad.come(to); else if (!near && m === 'wait' && Math.min(jet, s) > 190) this.pad.round(); if (m === 'wait' && (to === DOCK ? jet < 26 : s < 40)) can.push(['duck', 'duck', () => d.at('head').setY(d.at('head').y + 6), 4, () => this.scene(ACT.aboard(this, to === SHORE), 'aboard')]); }
    if (k > 4 && p.z < 206 && Math.abs(p.x - GATE.x) < 26 && !this.trip.gates(this.id).some(g => g[0].id === 'gate')) return this.done_ || this.big({ x: 1150, z: 150 }), this.done_ = true; if (p.z > 236) this.done_ = false; super.think(dt, can);
  }
  // she has asked already
  hungry() { const S = this.sess, d = this.duck; if (this.hT > S.t) return; this.hT = S.t + 5; d.quack(); this.quack_(); this.hud.bubble('d', 'bread', () => d.at('head').setY(d.at('head').y + 6), { t: 2.4 }); }
  quack_(k = 1) { sfx('quack', { ...this.near(this.duck.p), v: .7 * k }); }
  // on the water: the wheel and the pedals are hers now
  afloat(dt) {
    const S = this.sess, me = S.me, d = this.duck, t = S.t - this.since; this.idle = 0; this.hud.act(null); const s = Math.hypot(d.p.x - SHORE.x, d.p.z - SHORE.z), j = Math.hypot(d.p.x - DOCK.x, d.p.z - DOCK.z), I = me.c.input; me.a.set({ gx: clamp(-I.steer * .5, -.5, .5) }); if (t > 2.5 && (s < 34 && !this.from_ || j < 26 && this.from_ || t > 14 && (s < 34 || j < 26))) { this.south = s < 40; return this.scene(ACT.ashore(this), 'ashore'); } this.bath.meet(d, dt); }
  // toys don't swim
  wet(dt, p) {
    if (p.y < this.land.y(p.x, p.z) - 5) { this.put(this.sess.me, this.dry || this.spawn()); return true; }   // nobody gets under the lawn
    const L = this.land, w = L.deep(p.x, p.z), c = this.sess.me.c; if (w > 1.6 && p.y < L.wl - .1) { if ((this.dunk_ += dt) > .05) { this.splash(p); this.scene(ACT.dunk(this), 'dunk'); return true; } } else this.dunk_ = 0;
    if (w > .15 && p.y < L.wl + 1.2) { const v = Math.abs(c.speed); if (v > 5 && !(this.spT > this.sess.t)) { this.spT = this.sess.t + .13; this.water.ring(p.x, p.z, .3); for (let i = 0; i < 5; i++) this.sess.dust.add(p.x, L.wl + .1, p.z, (Math.random() - .5) * 12, 4 + Math.random() * 6, (Math.random() - .5) * 12, .14, .6, [1.2, 1.42, 1.4], .7, 1); sfx('splash', { v: .10 }); } }
    if ((this.dT = (this.dT || 0) - dt) < 0) { this.dT = .25; if (c.air < .1 && !this.isle(p) && p.y > L.wl + 1.5 && c.u.y > .8) { const f = c.f, a = 9; if (![[0, 0], [a, 0], [-a, 0], [0, a], [0, -a]].some(([x, z]) => L.deep(p.x + x, p.z + z) > 0)) this.dry = { x: p.x, y: p.y, z: p.z, yaw: Math.atan2(-f.z, f.x) }; } } return false;
  }
  isle(p) { return Math.hypot((p.x - ISLE.x) / 1.35, p.z - ISLE.z) < 84; }     // who falls in the water is put back where the lawn was dry last, and that is never the island: no way off it but this
  marks() { const L = [], a = (k, p) => L.push([k, p.x, p.z]), k = this.k; if (k < 1) a('friend', JETTY[0]); if (k === 1) a('bread', BREAD); if (k === 2) a('duck', END); if (k === 3) a('duck', END); if (k === 4) a('flag', this.stage === 1 ? this.lead.v.mid : this.clown.at); if (k > 4 && __ASSETS['data/farm.json'] && !(log().k.farm >= 0)) a('what', { x: 1640, z: 1290 }); return L; }
  live(dt) { if (this.paused) dt = 0; else this.glide.tick(dt); this.pad.tick(dt); this.duck.act(dt); this.water.tick(dt); this.bread.tick(dt); this.bridge.tick(dt); this.bar.tick(dt); this.swings.tick(dt); this.saw.tick(dt); this.bath.tick(dt); this.child.tick(dt); if (dt) this.patrol(dt); this.squad.act(dt); }
}
