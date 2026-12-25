// A place of the open story. It stands on the same stage as the story in rooms (tale/), so cars, clowns, scenes and races work the same, and it has a scene, a physics and actors of its own. trip.js puts one place beside the next. How a place is made: README.md
import * as T from 'three'; import { Tale } from '../tale/tale.js'; import { Session } from '../session.js'; import { Host, V, clamp, lerp, rel } from '../tale/stage.js'; import { SC } from '../tale/scenes.js'; import { curve } from '../tale/props.js'; import { music, hush, sfx } from '../audio.js'; import { song } from '../tale/sound.js'; import { input } from '../input.js'; import { ROOMS } from '../rooms.js'; import { save } from '../save.js';
import R from '@dimforge/rapier3d-compat'; import { World } from '../sim/world.js'; import { Track } from '../sim/track.js'; import { RoomView } from '../gfx/room.js'; import { Wander } from '../tale/wander.js'; import { beast } from './beast.js'; import { Turf } from './turf.js'; import { Leaves } from './leaves.js'; import { Top } from './things.js'; import { Acorns } from './acorns.js'; import { Cogs } from './cogs.js'; import { tune, page } from './tune.js'; import { log, note } from './log.js'; import { Birds } from './birds.js'; import { Locks } from './locks.js'; import { qsfx } from './square/sound.js'; import { Life, lifeBodies } from './life/life.js';
export const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z); const E = new T.Euler(), LAPS = 2, v3 = p => V(p.x, p.y, p.z);
export class Place extends Tale {
  static id = ''; static D = null; static ACT = {};
  static bodies = [];   // soft bodies with bones (beast.js) that must be there before anybody takes their place, afterwards in this.shapes. 'park_duck' is data/park_duck.json and .bin, this.shapes.duck
  static again = {};    // steps nobody can start at: { 4: 3 } goes back to 3
  constructor(trip) { const { app, core, kit, ui } = trip; super(app, core, kit, ui, trip); this.trip = trip; this.id = this.constructor.id; this.stage_ = new T.Scene(); this.stage_.matrixWorldAutoUpdate = false; this.shapes = {}; this.W = trip.W; this.mode = 'away'; }
  get book() { return [this.constructor.D]; } get map() { return this.trip.map; } get ex() { return (this.constructor.D.look_ || {}).ex || 1.6; }
  // ---- what is remembered. k: how far you are here. A flag is anybody's business: S.flag('duck') reads, S.flag('duck', 1) writes
  mark() { if (this.k === undefined) return; const L = log(); L.k[this.id] = this.k; if (this.stage === 2) L.f['won_' + this.id] = 1; note(); }
  to(k) { this.k = k; this.mark(); }
  flag(n, v) { const f = log().f; if (v !== undefined && f[n] !== v) { f[n] = v; note(); } return f[n] || 0; }
  have(k) { return log().have.includes(k); }
  gain(k) { const L = log(), had = this.have(k); L.have = [...L.have.filter(q => q !== k), k]; note(); this.map.carry(k); if (!had) this.map.pock.came(k, this.seen_); }   // it is yours and lies on your roof
  lose(k) { const L = log(), had = this.have(k); if (had) { L.have = L.have.filter(q => q !== k); note(); } if (had) this.map.pock.gone(k, this.seen_); this.map.carry(L.have.at(-1) || null); }
  get seen_() { return !this.busy && (this.mode === 'roam' || this.mode === 'scene') && this.trip.cur === this; }
  // something you own goes on the roof. Where the candle has to be there (roof_), it stays
  pick(k) { if (this.roof_ || this.paused || this.mode !== 'roam' || !this.have(k)) return false; this.gain(k); this.top.pop(); this.sess.me.a.hit({ sq: .5 }); return true; }
  // somebody near you wants this: if you have it, it hops onto the roof by itself. Once for each visit, so that you may still choose something else
  wants(k) { const t = this.sess.t, A = this.near_ ||= {}, was = A[k]; A[k] = t; if (was > t - 3 || this.map.has === k || !this.pick(k)) return; this.map.pock.show(1800); this.hop(this.sess.me, .5); sfx('tick', { v: .5 }); }
  // ---- into being
  // whatever makes, moves or takes away something that is drawn does so with the place's own scene in front, and with the camera it is seen by
  in_(f, cam) { const c = this.core, was = [c.scene, c.cam, c.near, c.lm, c.cut, c.dark]; c.scene = this.stage_; c.dark = !!this.constructor.D.candle; if (cam) c.cam = cam; try { return f(); } finally { [c.scene, c.cam, c.near, c.lm, c.cut, c.dark] = was; } }
  need() { return Promise.all([...new Set([...this.constructor.bodies, ...lifeBodies(this.id)])].map(async n => { const k = n.split('_').pop(); this.shapes[k] ||= await beast(n); })); }
  // the first place, behind the loading picture. on: go on where you were
  async begin(k, on) {
    const g = ++this.gen, D = this.D = this.constructor.D; this.k = k; this.n = 1; this.busy = true; hush(); song.stop(); music(null); this.hud.clear(); this.hud.mode('film'); this.ui.hud(false); const [A] = await Promise.all([this.load(D.room, !!ROOMS[D.room]), this.need()]); if (!A || g !== this.gen) return; await new Promise(r => setTimeout(r, 30)); if (g !== this.gen) return;
    this.core.scene = this.stage_; for (const _ of this.raise(A)); this.map.go(this.id); this.goods(); this.ready_(); this.ui.race(this); this.open_(on); this.song_();
  }
  // everything that is here, step by step, so that it can also come into being while you drive about next door. slow: its shapes are taken in little by little
  *raise(A, slow) {
    const D = this.D = this.constructor.D, crew = D.crew.map(([kind, paint, skill], i) => ({ id: 'c' + i, name: '', kind, paint, bot: 0, skill, slot: i })); this.k = this.constructor.again[this.k] ?? this.k; this.n = 1; this.spec = { room: D.room, n: 0 }; this.lost = 0; this.seen = {}; this.goT = 0; this.can = null; this.noT = 0; this.stuck = this.held = null;
    let w, rv; if (slow) { const track = new Track(A.J, A.buf, true); yield; yield* track.pull(); w = new World(R, A.J, A.buf, { slow, track }); yield; rv = new RoomView(this.core, A.J, A.buf, A.tex, A.mats, slow); yield; }
    const S = this.sess = new Session(this.core, this.kit, D.room, A, { w, rv, laps: D.laps || LAPS, free: true, hasKey: true, seed: 8, cam: save.cam === 2 ? 0 : save.cam, entrants: [{ id: 'me', name: save.name, kind: 'captain', me: true, slot: crew.length }, ...crew], view: e => this.actor(e), onFinish: o => this.home_(o) }); yield; while (!S.w.feed()) yield; while (!S.rv.feed(A.buf)) yield;
    S.w.climbs = true; S.w.roam = this.free_ = new Wander(S.w); S.phase = 'race'; S.clock = 0; if (S.w.mach) S.w.mach.calm = true; for (const o of S.cars) { o.e.bot = 0; this.dress(o); o.c.roam = o === S.me ? null : this.free_; } S.face = (o, dt) => this.face(o, dt); S.others = () => this.lights([]); this.lead = S.cars[1]; this.crew = S.cars.slice(1);
    if (S.J.meta.hills || S.J.meta.land) { this.turf = new Turf(this.core, S.rv, S.J, S.rv.buf, S.rv.tex); this.leaves = new Leaves(this.core, this.turf, S.rv.tex); this.extra.push(this.leaves, this.turf); } yield; if (S.J.meta.acorns) { this.acorns = new Acorns(this); this.extra.push(this.acorns); yield; }
    if (Cogs.has(this.id)) { this.cogs = new Cogs(this); this.extra.push(this.cogs); yield; } tune(S.me);
    const won = this.flag('won_' + this.id), at = D.clown && D.clown(this); this.stage = won ? 2 : 0; this.clown = this.host = at ? new Host(this, D.look, at, D.host) : null; if (this.host) this.hosts.push(this.host); this.ways = (D.ways ? D.ways(this) : []).map(P => curve(P, 1)); this.trails = D.trails ? D.trails(this) : []; this.extra.push(...this.trails); yield;
    this.top = new Top(this); this.locks = new Locks(this); this.birds = new Birds(this); this.extra.push(this.top, this.locks, this.birds); yield;
    this.roomy(); this.seats(true); this.put(S.me, D.start(S)); S.me.c.base_ = this.spotOf(D.start(S)); for (const o of this.crew) o.c.base_ = this.spotOf(o.seat || D.start(S)); if (this.host) this.host.up_().mood(won ? 'friend' : D.grim || (D.no === 'palm' ? 'palm' : D.no ? 'fold' : 'friend')); if (won) for (const o of this.crew) { this.wake(o); this.mood(o, 'warm'); } yield;
    const r = this.live_(); if (r && r.next) yield* r; if (Life.has(this.id)) { this.life = new Life(this); this.extra.push(this.life); yield* this.life.raise(); } if (!slow) return; for (let i = 0; i < 40; i++) { S.w.step(); if (i % 4 === 3) yield; } S.w.hits.length = 0; for (const o of S.cars) { o.c.read(); o.p0 = v3(o.c.p); o.p1 = o.p0.clone(); o.q0 = o.q1 = { ...o.c.q }; o.c.events.length = 0; }   // everybody has come to rest
  }
  live_() { }
  spawn() { return this.D.start(this.sess); }   // where you stand when you start here
  // the first picture: the grass, the haze and the light are there, the picture comes up out of black
  settle_() { const c = this.core.cam, p = this.sess.me.v.mid; c.position.set(p.x, p.y + 4, p.z + 8); this.turf && this.turf.tick(true); this.fade = 1; this.fadeTo = 0; this.fadeV = 1.6; }
  ready_() { this.settle_(); this.sess.frame(1 / 60, input, false); this.top.tick(0); const away = this.turf && this.turf.both(); this.compile(this.sess); away && away(); }   // what has been added since the room was drawn once
  open_(on) { this.busy = false; this.trip.here(this); if (this.start(on)) return; const p = on && this.trip.last(this.id); this.put(this.sess.me, p || this.spawn()); this.W = this.full_; this.lamps_(); this.settle_(); this.roam(); }
  get full_() { return this.D.full || 3; }
  start() { }                                   // true: it begins in its own way
  next() { return []; }                         // places one gets to from here in another way than through an opening, so that their files lie ready
  arrive() { }                                  // you came in by an opening, a pigeon or the bus. by: its name
  goods() { this.map.carry(log().have.at(-1) || null); }
  // ---- from one place to the next (trip.js)
  away_() { this.free(); this.hud.clear(); this.can = null; this.mode = 'away'; this.mark(); }
  come_(by) { this.W = this.trip.W; this.busy = this.paused = false; this.fade = this.fadeTo = 0; this.mode = 'roam'; const me = this.sess.me; tune(me); me.auto = false; me.eye = null; this.sh = null; this.sess.shot = null; this.lazy = false; this.idle = 0; this.since = this.sess.t; this.dareT = 2.5; this.lit = undefined; this.due = null; this.lamps_(); for (const o of this.crew) o.pi.halt(); this.mark(); this.arrive(by); }
  // one picture's worth of life while you are next door and look in, or can be heard. D: the opening between, w: which way you would come through it, o: you, as you are over there
  beside(dt, C, D, w, o) {
    const S = this.sess, me = S.me, v = me.v, c = me.c, a = o.v, q = o.c, turn = p => v3(D.turn(p, w)); S.t += dt; S.cam.p.copy(C.position); S.cam.right = V(1, 0, 0).applyQuaternion(C.quaternion);
    c.p = D.move(q.p, w); c.v = D.turn(q.v, w); c.f = D.turn(q.f, w); c.u = D.turn(q.u, w); c.r = D.turn(q.r, w); for (const k of ['speed', 'air', 'ground', 'steer', 'surf']) c[k] = q[k]; Object.assign(c.input, q.input);
    v.pose(D.move(a.obj.position.clone().addScaledVector(a.u, .62), w), D.spin(a.obj.quaternion, w), q, 0); v.tilt.position.copy(a.tilt.position); v.tilt.rotation.copy(a.tilt.rotation); v.tilt.scale.copy(a.tilt.scale); v.lod(a.far); v.keyA = a.keyA; v.set({ lamps: a.lamps, boost: a.boost, brake: a.brake, fade: a.fade }); v.look(o.a.v, o.a.blink); v.mat.uniforms.uGlow.value.copy(a.mat.uniforms.uGlow.value); v.w.copy(turn(a.w)); v.obj.visible = a.obj.visible; v.obj.updateMatrixWorld(true);
    for (const k of this.crew) { const d = k.p1.distanceTo(C.position); k.v.lod(d > 48 ? 2 : d > 16 ? 1 : 0); k.v.pose(k.p1, k.q1, k.c, dt); S.rv.light(k.v.mid, S.hall, k.v.amb); k.v.set({ lamps: 1 }); this.face(k, dt); }
    S.rv.tick(S.t, dt, S.hall, 0); S.dust.tick(dt); S.pv.tick(dt, S.hall); for (const h of this.hosts) h.tick(dt); for (const s of this.shades) s.tick(dt); this.live_all(dt);
  }
  // in a race the others keep to the course as you do
  race(quick) { for (const o of this.crew) o.c.roam = null; super.race(quick); }
  afterRace() { super.afterRace(); for (const o of this.crew) o.c.roam = this.free_; }
  // ---- small things
  // how high the ground is there, below somebody at that height
  ground(x, z, y) { return this.turf && this.turf.land.wl !== undefined && y === undefined ? this.turf.land.top(x, z) : Tale.under(this.sess.w, x, (y ?? 6) + 3, z, 40) ?? (this.turf ? this.turf.y(x, z) : 0); }
  // under an umbrella (glide.js): off an edge, into warm air, through a tree
  flies(on, down) { if (on) return; const me = this.sess.me; this.mood(me, down ? 'happy' : 'startled'); this.later(1.2, () => this.mode === 'roam' && !this.glide.on && this.mood(me, 'awake')); }
  warm() { const me = this.sess.me; me.a.hit({ bob: 1.2 }); this.mood(me, 'startled'); this.later(.8, () => this.mood(me, 'happy')); }
  unrolled() { return [this.glide, this.shut && this.shut.brolly, this.shut && this.shut.top].some(u => u && u.k > .05); }     // the umbrella is open, so it doesn't lie on the roof
  leafy(p, n = 3) { const D = this.sess.dust, C = [[.62, .22, .05], [.70, .40, .06], [.45, .10, .04]]; for (let i = 0; i < n; i++) D.add(p.x + (Math.random() - .5) * 8, p.y + (Math.random() - .3) * 6, p.z + (Math.random() - .5) * 8, (Math.random() - .5) * 16, 4 + Math.random() * 8, (Math.random() - .5) * 16, .5 + Math.random() * .5, 1.8, C[Math.random() * 3 | 0], .95, 2, .9); if (!(this.lfT > this.sess.t)) { this.lfT = this.sess.t + .16; qsfx('leaf', { ...this.near(p), v: .5 }); } }
  lock(o) { return this.locks.add(o); }                           // a locked spot (locks.js)
  poster(toy, at, yaw, w) { return this.locks.poster(toy, at, yaw, w); }
  perch(o) { return this.birds.add(o); }                          // where a pigeon sits (birds.js)
  flat(yaw, tilt = 0) { return new T.Quaternion().setFromEuler(E.set(0, yaw, tilt, 'YZX')); }
  over_(h) { const q = h.head; q.y += 2.4; return q; }
  // your spring. With something on the roof it stands still and you are as fast as ever: carrying costs nothing (asked for by the user). Without, you are told what is wrong the moment you get slow, for it is easy to blame it on something else
  // with the flag `spring` your winding lasts for good, and the fourth lamp burns
  lamps_() { super.lamps_(); if (this.flag('spring')) { this.sess.me.a.set({ p3: 1 }); this.hud.fourth(); this.hud.light(Math.ceil(this.W) + 1); } }
  drain(dt) { if (this.flag('spring')) { if (this.W < 3) { this.W = 3; this.lamps_(); } dt = 0; } const W = this.W; if (this.map.has) { if (W < .5) { this.W = .5; this.lamps_(); } dt = 0; } super.drain(dt); if (W >= .5 && this.W < .5 || W > 0 && !this.W) this.hud.bubble('me', 'key', () => this.above(this.sess.me), { t: 2.6 }); this.trip.W = this.W; }
  // whoever drives into a scene stops there and then, within a car's length, and is not carried on into somebody or over an edge while it plays. Once the scene itself drives or carries the car, it is free again
  scene(gen, name) { this.stops = this.mode === 'roam' && !this.rides ? 1.2 : 0; super.scene(gen, name); if (this.stops) this.brake_(0); }
  brake_(dt) { const me = this.sess.me, c = me.c; if (this.mode !== 'scene' || !me.pi.done || this.held || this.rides || c.ride) { this.stops = 0; return; } this.stops = Math.max(0, this.stops - dt); const b = c.body, l = b.linvel(), w = b.angvel(), k = Math.exp(-dt * 16); b.setLinvel({ x: l.x * k, y: Math.min(l.y, 4), z: l.z * k }, true); b.setAngvel({ x: w.x * k, y: w.y * k, z: w.z * k }, true); c.boost = c.drift = c.wind = c.level = 0; c.hop = null; }
  end_(snap) { const f = this['after_' + this.name]; if (f) { this.tws = []; f.call(this, snap); } else super.end_(snap); this.host = this.clown; }
  // ---- driving about. can: what the horn would do here, each [what, picture, over whom, how urgent, who or a function that does it]
  think(dt, can = []) {
    const S = this.sess, me = S.me, p = me.v.mid, H_ = this.hud, st = this.stage, h = this.host = this.clown, dh = h ? flat(p, h.at) : 1e9, dl = this.lead ? flat(p, this.lead.v.mid) : 1e9; this.drain(dt); this.locks.think(can); this.birds.think(can); if (st === 0 && h && dh < (this.D.near || 23) && !this.shy()) return this.scene(SC.meet(this), 'meet');
    if (!this.full) for (const q of this.winders()) if (flat(p, q.at) < 13) can.push(['wind', 'key', () => this.over_(q), -1, q]); const ask = st === 1 && !!this.lead; if (ask ? dl < 24 || dh < 26 : st > 1 && dl < 13) can.push(['race', 'flag', () => this.above(this.lead), dl]);
    can.sort((a, b) => a[3] - b[3]); const c = this.can = can[0] || null; if (this.lead) H_.bubble('lead', c && c[0] === 'race' ? 'flag' : null, () => this.above(this.lead), { call: true }); H_.bubble('host', c && c[2] && c[0] !== 'race' ? c[1] : null, () => c[2](), { call: true }); H_.act(c ? c[1] : null); if (ask && c && c[0] === 'race') this.dares(dt, dl);
    for (const o of this.crew) { const d = flat(p, o.v.mid); if (!o.mum) o.eye = d < 30 ? 'me' : null; if (!o.eye) o.a.set({ gx: 0, gy: 0 }); } this.path(dt); this.rest(dt, p);
  }
  honk(o, k, long) { super.honk(o, k, long); if (this.life && o === this.sess.me && this.mode === 'roam') this.life.honk(o.v.mid); }   // who lives here hears you too (life/)
  shy() { return false; }                                                          // the clown doesn't want to meet you now
  winders() { return this.stage === 2 && this.clown ? [this.clown] : []; }         // who winds you
  toot() { const S = this.sess, c = this.can; if (this.mode === 'roam' && !(S.hornT > S.t - .35) && c) { if (c[0] === 'wind') { S.hornT = S.t; this.honk(S.me); this.host = c[4]; return this.scene(SC.refill(this), 'refill'); } if (typeof c[4] === 'function') { S.hornT = S.t; this.honk(S.me); return c[4](); } } super.toot(); }
  rest(dt, p) { if (this.trip.near(this, 40)) { this.idle = 0; if (this.lazy) { this.lazy = false; this.free(); } } super.rest(dt, p); }   // in an opening the camera stays behind the car
  // you stand still for a while and it looks at you from in front, from beside if a wall or a car is there, or not at all. shots: [from, to look at, glides to], each [ahead, up, right]
  shots(s) { return [[[5.4, .5, 2.6 * s], [.6, .15, 0], [5.0, .9, -1.6 * s]], ...[s, -s].map(q => [[1.2, .7, 5.8 * q], [.4, .3, 0], [3.6, 1.0, 5.0 * q]])]; }
  admire(b, s) { const at = b(), q = this.shots(s).find(([e, , e2]) => [0, .5, 1].every(k => this.sees(at, e.map((v, i) => lerp(v, e2[i], k))))); if (q) this.cam(b, q[0], q[1], 34, { e2: q[2], d: 14, ease: 'l' }); return !!q; }
  sees(at, q) { const m = rel(at, 0, .6, 0), d = rel(at, ...q).sub(m), L = d.length(); d.divideScalar(L); return this.sess.sight(m, d, L + .8) > L + .7 && !this.crew.some(o => { const c = o.v.mid.clone().sub(m), t = clamp(c.dot(d), 0, L); return c.addScaledVector(d, -t).length() < 3; }); }
  // ---- the drawn map
  after_lock(snap) { this.tidy(); this.locks.done(snap); }
  tidy() { const f = this.junk; this.junk = null; f && f(); }     // S.junk: what a scene has made and has to take away again, also when it is skipped
  after_perch(snap) { this.birds.done(snap); }
  marks() { return []; }   // what is worth finding, each [picture, x, z]
  marks_() { const L = [...this.marks(), ...this.locks.marks(), ...this.birds.marks()]; if (this.W < 1 && !this.map.has) { const p = this.sess.me.v.mid, w = this.winders().sort((a, b) => flat(p, a.at) - flat(p, b.at))[0]; if (w) L.push(['key', w.at.x, w.at.z]); } return L; }
  // the whole sheet: the world waits while somebody looks at it. A tap anywhere, the button, M or Esc folds it up again. end: that was all there is so far, the tracks go on from there off the paper
  big(end) {
    if (this.mode !== 'roam' || this.paused || this.busy || this.ui.cur) return; this.paused = true; this.bigT = performance.now(); hush(); sfx('paper'); document.body.classList.add('bigMap'); document.querySelector('#thumbs').classList.remove('on'); const me = this.sess.me, r = this.map.e.getBoundingClientRect(), at = end || me.v.mid;
    const el = this.ui.screen('hood', `<div class="hoodS"><canvas></canvas></div>${end ? `<div class="row"><h2>${end.fin ? 'The end' : 'To be continued'}</h2><button class="btn sm" id="quit">Back to the menu</button><button class="btn red sm" id="shut">Keep exploring</button></div>` : '<button class="btn red sm" id="shut">Keep driving</button>'}`, 'dim mid'), s = el.firstElementChild;
    this.map.sheet(s, at, end ? end.yaw || 0 : Math.atan2(-me.v.f.z, me.v.f.x), end ? [] : [...this.marks_(), ...this.cogs ? this.cogs.marks() : []], end); const q = s.getBoundingClientRect(); if (r.width) s.animate([{ transform: `translate(${r.x + r.width / 2 - q.x - q.width / 2}px,${r.y + r.height / 2 - q.y - q.height / 2}px) rotate(-1.6deg) scale(${r.width / q.width})`, opacity: .6 }, { transform: 'rotate(-.6deg)', opacity: 1 }], { duration: 260, easing: 'cubic-bezier(.2,.9,.3,1)' });
    el.addEventListener('click', e => { if (e.target.id === 'quit') return this.app.home(); if (e.target.id === 'shut' || !end && performance.now() - this.bigT > 350) this.resume(); });
  }
  // all the sheets together, to choose where a pigeon takes you. The world waits here too
  world(L, pick) {
    if (this.mode !== 'roam' || this.paused || this.busy || this.ui.cur) return; this.paused = true; hush(); sfx('paper'); document.body.classList.add('bigMap'); document.querySelector('#thumbs').classList.remove('on'); const me = this.sess.me, el = this.ui.screen('hood', '<div class="hoodS"></div><button class="btn red sm" id="shut">Keep driving</button>', 'dim mid');
    this.map.world(el.firstElementChild, L, me.v.mid, Math.atan2(-me.v.f.z, me.v.f.x), q => { this.resume(); pick(q); }); el.addEventListener('click', e => { if (e.target.id === 'shut') this.resume(); });
  }
  // the page on which your cogs make your car better
  tune_() { if (this.mode !== 'roam' || this.paused || this.busy || this.ui.cur) return; this.paused = true; hush(); document.body.classList.add('bigMap'); document.querySelector('#thumbs').classList.remove('on'); page(this); }
  resume() { document.body.classList.remove('bigMap'); super.resume(); }
  press(k) { if (k === 'map') return this.big(); if (k === 'tune') return this.tune_(); if (this.mode === 'roam' && !this.paused && !this.busy) { if (k === 'pock') return this.map.pock.isOpen ? this.map.pock.fold() : this.map.pock.show(); if (k >= '1' && k <= '6') return this.map.pock.num(+k); } super.press(k); }
  far(at) { if (this.mode === 'scene' || this.mode === 'race') return 0; const C = this.core.cam, v = V(at.x, at.y + 4, at.z).applyMatrix4(C.matrixWorldInverse), d = -v.z, w = Math.tan(C.fov * Math.PI / 360) * C.aspect; return d < -14 || Math.abs(v.x) > w * Math.max(0, d) + 14 ? 2 : d > 120 ? 1 : 0; }   // 2: out of sight, 1: far away
  // ---- every picture
  // once everybody is where they are, and before it is drawn (D.tick in the rooms)
  live_all(dt) { const me = this.sess.me; if (this.stops && !this.paused) this.brake_(dt); if (this.turf) this.turf.tick(); if (!this.paused && this.leaves) this.leaves.tick(dt, me, this.outside(me.v.mid)); if (this.acorns) this.acorns.tick(this.paused ? 0 : dt); if (this.cogs) this.cogs.tick(this.paused ? 0 : dt); this.live(dt); this.locks.tick(this.paused ? 0 : dt); this.birds.tick(this.paused ? 0 : dt); if (this.life) this.life.tick(this.paused ? 0 : dt); me.aboard = !!this.held; me.swims = !!this.rides; if (this.held) this.carry(me, ...this.held()); this.top.tick(dt); if (this.mode === 'roam') this.map.tick(dt, me.v.mid, Math.atan2(-me.v.f.z, me.v.f.x), this.marks_()); }
  live() { }
  outside() { return true; }   // where leaves fall
  face(o, dt) { super.face(o, dt); if (!this.D.dark) o.v.lamps = this.trip.inside(this, o.v.mid) ? 1 : 0; }   // D.dark: a place where one needs lamps
  look(dt, C, K) { super.look(dt, C, K); if (!this.turf) return; const q = this.turf.land, g = this.turf.y(C.position.x, C.position.z) + .7 + (q.wl === undefined ? 0 : 2.5 * Math.min(1, Math.max(0, q.free(C.position.x, -C.position.z) / 4))); if (C.position.y < g) { C.position.y = g; C.updateMatrixWorld(); } }
  paint(o, dt) { this.trip.paint(this, o, dt); }
  // ---- and away again
  stop_() { this.gen++; this.busy = true; this.phase = 'over'; this.in_(() => this.clear()); }
  end() { this.trip.end(); }
}
