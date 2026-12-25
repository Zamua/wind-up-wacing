// The town behind the arch. What it is, who lives here and what happens: README.md (spoilers)
import { Place, flat } from '../place.js'; import { V, clamp, lerp, facing } from '../../tale/stage.js'; import { SC } from '../../tale/scenes.js'; import { tsfx } from '../../tale/sound.js';
import { DAY, P, NAP, BOX, MARKET, TOYS, ROOST, LOOP, OFF, INTO, STANDS } from './day.js'; import { ACT } from './acts.js'; import { Cat } from './cat.js'; import { Course, wag } from './course.js'; import { Power } from './lamps.js'; import { Wool } from './wool.js'; import { Local, MASTER, wait, town } from './folk.js'; import { Traffic, Tram } from './traffic.js'; import { Wheel } from './wheel.js'; import { Line } from './line.js'; import { Things, say } from './race.js'; import { Glide } from '../glide.js'; import { lost } from './lost.js'; import { wsfx, wloop, wstill } from './sound.js';
const PI = Math.PI, H = PI / 2;
// how far you are. 0: it is dark and nobody can go anywhere. 1: there is one thing that would help. 2: you have it on a line behind you. 3: run. 4: light
export class Town extends Place {
  static id = 'town'; static D = DAY; static ACT = ACT; static bodies = ['bird_pigeon', 'town_cat'];
  *live_() {
    const S = this.sess, w = S.w, k = this.k, on = k > 3; if (k > 1 && this.stage < 2) { this.stage = 2; this.flag('won_town', 1); this.host.mood('friend'); for (const o of this.crew) { this.wake(o); this.mood(o, 'warm'); } this.seats(); } this.alive = on; this.purr = true; this.rattle = 0; w.mach = this.mach = new Course(w); this.mach.calm = true; this.mach.awake = on; S.noises = M => say(this, M);
    this.power = new Power(this, on); { const f = S.rv.light.bind(S.rv); S.rv.light = (p, h, out) => f(p, this.power.glow, out); S.hallSim = () => { S.hall = this.power.glow; }; S.hall = this.power.glow; } this.glow_(); if (S.glows) S.glows.mat.vertexShader = S.glows.mat.vertexShader.replace('vS=iK.x;', 'vS=iK.x; vC.a*=smoothstep(s*.25,s*1.1,d);'), S.glows.mat.fragmentShader = S.glows.mat.fragmentShader.replace('smoothstep(.17,.13,r)*vS', 'smoothstep(.13,.02,r)*vS*.45').replace('*.22', '*.34'); yield;   // lamps in the haze, not discs
    this.cat = new Cat(this.core, S.rv, this.shapes.cat, (x, z, y) => this.ground(x, z, y), NAP); this.cat.tread = (run, v) => { const n = this.near(this.cat.p); wsfx('pad', { ...n, v: Math.min(1, (n.v ?? .5) * (run ? 1.4 : .6)) }); }; this.extra.push(this.cat); yield;
    this.block = w.fixed(w.R.ColliderDesc.cuboid(6, 5, 13.5).setTranslation(0, 5, NAP.z), 'prop'); this.wool = new Wool(this, this.clown.spot(2.2, -5.6)); this.extra.push(this.wool); yield;
    this.traffic = new Traffic(this); this.traffic.run = on; this.extra.push(this.traffic); yield; this.tram = new Tram(this); this.extra.push(this.tram); yield; this.line = this.train = new Line(this, on); this.extra.push(this.line); yield; this.wheel = new Wheel(this); this.extra.push(this.wheel); yield; this.things = new Things(this); this.extra.push(this.things); yield;
    this.folk = []; const say_ = ([f, at, o]) => { const l = new Local(this, f, at, o); this.folk.push(l); this.extra.push(l); return l; }; this.master = say_(MASTER); yield; this.wait = []; if (!this.flag('town_off')) for (const q of wait) { this.wait.push(say_(q)); yield; } for (const q of town) { say_(q); yield; }
    this.glide = new Glide(this); this.extra.push(this.glide); yield; lost(this); yield; this.perch({ id: 'town', at: ROOST, yaw: ROOST.yaw, loop: LOOP, off: OFF, into: INTO }); if (this.flag('home')) this.friend = this.shade('biscuit', P(-31, -243, .3, .5)); if (on) this.settled();
  }
  // ---- light
  get ex() { return lerp(1.75, 1.3, this.power ? this.power.k : this.k > 3 ? 1 : 0); }
  glow_() { this.look_ = { ex: this.ex }; } paint(o, dt) { super.paint({ ...o, ...(this.look_ || {}) }, dt); }
  // the cat has moved, for good
  settled() { const c = this.cat; c.led = undefined; c.beat = null; c.put_(BOX.x, BOX.z, 0, .1).pose('loaf', true).set({ lid: .62, pup: .4 }); this.purr = true; this.block.setTranslation({ x: BOX.x + 1, y: 5.2, z: BOX.z }); this.block.setRotation({ x: 0, y: Math.sin(H / 2), z: 0, w: Math.cos(H / 2) }); this.block.setEnabled(true); this.wool.lie(-164, 0, 334); this.wool.on = false; this.mach.awake = true; c.act(.001); }
  asleep_() { const c = this.cat; c.led = undefined; c.beat = null; c.put_(NAP.x, NAP.z, NAP.yaw, 0).pose('sleep', true).set({ lid: 1, pup: .3, jaw: 0, ear: 0, yaw: 0, pit: -.1, bum: 0, sway: 0 }); this.purr = true; this.block.setTranslation({ x: 0, y: 5, z: NAP.z }); this.block.setRotation({ x: 0, y: 0, z: 0, w: 1 }); this.block.setEnabled(true); c.act(.001); }
  spawn() { const k = this.k; return k < 1 ? P(0, -34, 0, -H) : k === 1 ? P(0, -66, 0, -H) : k === 2 ? P(50, -338, 0, PI) : k === 3 ? STANDS[0] : P(-6, -180, 0, H); }
  open_(on) { super.open_(on); if (this.k === 2) this.wool.tie(true); if (this.k === 3) this.flee(0); }
  arrive(by) { if (this.k === 2) this.wool.tie(true); if (this.k === 3) { this.later(.1, () => { this.fade = 1; this.fadeTo = 0; this.fadeV = 2; this.put(this.sess.me, STANDS[0]); this.flee(0); }); } }
  shy() { return this.k < 1 || this.k > 1 && this.k < 4; }
  winders() { return this.k === 3 ? [] : super.winders(); }
  drain(dt) { super.drain(dt); if ((this.stage < 2 || this.k === 3) && this.W < .6) { this.W = .6; this.lamps_(); } }
  // ---- the race. At first somebody's tail lies across the course, later somebody with a cart is late
  race(quick) { const c = this.cat; if (this.k < 4) c.pose('sleep'); this.wool.show(false); this.line.show(false); super.race(quick); }
  afterRace() { super.afterRace(); this.cat.beat = null; this.wool.show(true); if (this.k > 3) { this.line.show(this.line.st !== 'out'); } }
  wonScene() { return SC.won(this); }
  *gives_() { if (this.k !== 1) return; const w = this.wool, me = this.sess.me, h = this.clown; this.cam(h.at, [23, 4.4, 6], [8, 2, -1], 44, { e2: [21, 3.8, 5], d: 4 }); h.pose('ahead'); yield .4; const p = me.v.mid; w.bat((p.x - w.p.x) * 1.1, (p.z - w.p.z) * 1.1, 15); wsfx('peep', { v: .3 }); yield .75; this.mood(me, 'startled'); w.tie(); tsfx('found', { v: .7 }); me.a.hit({ sq: 1 }); yield .5; this.mood(me, 'happy'); this.hop(me, 1); yield .9; }
  // ---- it has seen you
  // from the stand i on, with some way between you
  flee(i) { const s = STANDS[i], c = this.cat, d = 46, x = s.x - Math.cos(s.yaw) * d, z = s.z + Math.sin(s.yaw) * d; this.cp = i; this.way_ = []; for (let u = 0; u <= d; u += 1.5) { const px = lerp(x, s.x, u / d), pz = lerp(z, s.z, u / d); this.way_.push({ x: px, z: pz, y: this.ground(px, pz, 3), s: u }); } this.cs = 0; this.cv = 0; this.wT = i ? .9 : .5; this.sT = 0; this.block.setEnabled(false); this.purr = false; c.put_(x, z, s.yaw, 0).pose('crouch', true).set({ lid: 0, pup: 1.1, bum: .8, ear: .3, jaw: 0, yaw: 0, pit: 0, sway: .5 }); this.wool.tie(true); this.mood(this.sess.me, 'startled'); }
  chase(dt, p) {
    const c = this.cat, A = this.way_; if (!A) return; const l = A[A.length - 1], m = Math.hypot(p.x - l.x, p.z - l.z); if (m > 1.2) A.push({ x: p.x, z: p.z, y: this.ground(p.x, p.z, p.y), s: l.s + m }); while (A.length > 3 && A[1].s < this.cs) A.shift(); const gap = this.gap = A[A.length - 1].s - this.cs + (m > 1.2 ? 0 : m); if (gap < 36 && !this.caught) this.sess.shake = Math.max(this.sess.shake || 0, (36 - gap) / 36);
    STANDS.forEach((q, i) => { if (i > this.cp && flat(p, q) < 18) this.cp = i; }); if ((this.wT -= dt) > 0) { c.act_ = 0; return; } if (c.is !== 'stand') { c.pose('stand').set({ bum: 0, sway: .2, tail: .3 }); wsfx('meow', { v: .8, k: .6 }); } if (this.caught) return this.pounce(dt);
    const v = clamp(32 + (gap - 32) * .55, 15, 56); this.cv += clamp(v - this.cv, -70 * dt, 60 * dt); this.cs = Math.min(this.cs + this.cv * dt, A[A.length - 1].s); let i = 1; while (i < A.length - 1 && A[i].s < this.cs) i++; const a = A[i - 1], b = A[i], k = clamp((this.cs - a.s) / Math.max(1e-5, b.s - a.s), 0, 1), x = lerp(a.x, b.x, k), z = lerp(a.z, b.z, k), g = A[Math.min(A.length - 1, i + 4)], air = Math.abs(b.y - a.y) > 6; c.lead(x, lerp(c.p.y, air ? b.y : lerp(a.y, b.y, k), 1 - Math.exp(-dt * 14)), z, Math.atan2(-(g.z - z), g.x - x), this.cv, dt); c.look(this.wool.p, .8);
    if (gap < 38 && (this.sT -= dt) < 0) { this.sT = 1.3; c.set({ swR: 1 }); this.later(.22, () => { c.set({ swR: 0 }); if (this.k === 3 && this.mode === 'roam') { this.wool.bat((Math.random() - .5) * 26, (Math.random() - .5) * 26, 12); wsfx('swat', { ...this.near(c.p) }); } }); }
    if (gap < 30) this.got();
  }
  // the last leap, seen from in front of the car: up it goes, and a paw comes down, not very hard
  pounce(dt) {
    const c = this.cat, me = this.sess.me, g = this.leap; if (!g || g.t > .5) return; const p = me.v.mid; g.t += dt; const k = clamp(g.t / .5, 0, 1), yaw = Math.atan2(-(p.z - g.z), p.x - g.x), x = p.x - Math.cos(yaw) * 11.5, z = p.z + Math.sin(yaw) * 11.5; c.lead(lerp(g.x, x, k), lerp(g.y, this.ground(x, z, p.y), k) + 5 * Math.sin(k * PI), lerp(g.z, z, k), yaw, 34 * (1 - k), dt); c.look(p, .7);
    if (k > .55 && !g.up) { g.up = true; c.set({ swR: 1 }); } if (k < 1) return; c.v = 0; c.pose('crouch').set({ swR: 0 }); wsfx('swat', { v: 1 }); wsfx('mrrp', { v: .8 }); tsfx('sad', { v: .3 }); me.c.push({ x: 0, y: 6, z: 0 }); me.a.hit({ sq: 1.6 }); this.mood(me, 'startled');
    this.later(.7, () => { this.fadeTo = 1; this.fadeV = 3.4; }); this.later(1.05, () => { this.caught = false; this.leap = null; this.free(); if (this.mode !== 'roam' || this.k !== 3) return; this.put(me, STANDS[this.cp]); this.flee(this.cp); this.fadeTo = 0; this.fadeV = 2.4; });
  }
  got() { const c = this.cat, me = this.sess.me, y = Math.atan2(-me.v.f.z, me.v.f.x); this.caught = true; this.leap = { t: 0, x: c.p.x, y: c.p.y, z: c.p.z }; wsfx('meow', { v: .7, k: .8 }); this.cam(() => { const p = me.v.mid; return { x: p.x, y: p.y, z: p.z, yaw: y }; }, [21, 1.3, 6], [-5, 9, 0], 62, { e2: [18.5, 1.1, 5.4], d: 1.4, ease: 'l' }); }
  // ---- who comes and goes with the train
  board() { this.wait.forEach((f, i) => { const s = this.line.seat(i < 3 ? 0 : 1, (i % 3 - 1) * 2.7), [p] = s(); f.o.busy = true; this.later(i * .5, () => { f.path = []; f.yaw = f.want = 0; f.hop({ x: -8, y: 0, z: f.p.z }, 2.4, .4); this.later(.5, () => { const [q] = s(); f.hop(q, 5, .55); wsfx('board', this.near(q)); this.later(.56, () => { f.ride = s; f.sv = -4; }); }); }); }); }
  gone() { if (!this.wait.length || !this.wait[0].ride) return; for (const f of this.wait) { f.ride = null; f.show(false); } this.folk = this.folk.filter(f => !this.wait.includes(f)); this.wait = []; this.flag('town_off', 1); }
  // ---- what the scenes leave behind
  after_dark() { const M = this.master, c = this.cat; c.beat = null; M.still = false; M.q = null; M.path = []; M.p.set(M.home.x, M.home.y, M.home.z); M.want = M.home.yaw; this.clown.on = 'me'; if (this.k < 1) this.to(1); this.put(this.sess.me, P(0, -66, 0, -H)); this.roam(); this.mood(this.sess.me, 'awake'); }
  after_won(snap) { SC.after.won(this, snap); if (this.k === 1) this.to(2); if (this.k === 2) this.wool.tie(true); }
  after_wake() { const me = this.sess.me; this.to(3); this.put(me, STANDS[0]); this.roam(); this.flee(0); }
  after_fits(snap) { this.hud.bubble('b', null); this.way_ = null; this.settled(); if (snap) this.after_runs(); else this.scene(ACT.runs(this), 'runs'); }
  after_runs() { const L = this.line; L.goal = null; L.show(true); L.s = L.end; L.next('run'); L.lay(); this.alive = this.traffic.run = true; this.settled(); this.power.snap(true); this.spinning = 0; this.to(4); if (this.stage < 2) { this.stage = 2; this.flag('won_town', 1); } for (const f of this.folk) { f.still = false; f.q = null; f.p.set(f.o.walk ? f.p.x : f.home.x, f.o.walk ? f.p.y : f.home.y, f.o.walk ? f.p.z : f.home.z); f.want = f.home.yaw ?? f.yaw; } this.put(this.sess.me, P(4, -168, 0, 2.2)); this.mood(this.sess.me, 'happy'); this.roam(); this.later(1.6, () => this.mode === 'roam' && this.mood(this.sess.me, 'awake')); }
  after_stroke() { this.cat.set({ roll: 0, lid: .62 }); this.stT = this.sess.t + 5; this.roam(); this.mood(this.sess.me, 'awake'); }
  // ---- driving about
  think(dt, can = []) {
    const me = this.sess.me, p = me.v.mid, k = this.k; if (k === 0 && p.z > 56) return this.scene(ACT.dark(this), 'dark'); if (k === 2 && flat(p, NAP) < 35 && p.y < 6) return this.scene(ACT.wake(this), 'wake');
    if (k === 3) { this.drain(dt); this.hud.act(null); if (p.x < -166 && Math.abs(p.z - BOX.z) < 14 && p.y < 9 && !this.caught) return this.scene(ACT.fits(this), 'fits'); this.hud.bubble('b', flat(p, BOX) < 170 && p.y < 12 ? 'box' : null, () => V(-172, 26, 340)); this.chase(dt, p); this.path(dt); return; }
    if (k > 3 && flat(p, BOX) < 34 && !(this.stT > this.sess.t)) can.push(['stroke', 'heart', () => this.cat.top.setY(this.cat.top.y + 3), 20, () => this.scene(ACT.stroke(this), 'stroke')]); super.think(dt, can);
  }
  live(dt) {
    const S = this.sess, me = S.me, p = me.v.mid, c = this.cat, race = this.mode === 'race', off = this.paused || !dt; wstill(this.mode === 'away' || this.paused); this.power.tick(off ? 0 : dt); this.glow_();
    S.tall = this.wool.on && this.mode === 'roam' ? 2.3 : 0;   // from a little further back, for there is something behind you
    // the cat, wherever it is
    if (!off) { if (race && this.k < 4) c.beat = -wag(this.mach.bt); if (this.k > 3 && this.mode === 'roam') { const d = flat(p, BOX); if (d < 60) { c.look(me.v.mid); c.set({ lid: d < 40 ? .3 : .55 }); } else c.look(null), c.set({ lid: .8 }); } if (this.far(c.p) < 2 || this.k === 3 || this.mode === 'scene') c.act(dt); const n = this.near(c.p); wloop('purr', this.purr ? Math.min(.5, (n.v ?? 0) * .7) : 0, n.pan); }
    if (!off) { this.wool.tick(dt); this.line.tick(dt); this.traffic.tick(dt); this.tram.tick(dt); this.wheel.tick(dt); this.things.tick(dt); for (const f of this.folk) f.tick(dt); this.glide.tick(dt);
      const all = this.mode === 'scene' || this.sess.shot; for (const f of this.folk) f.t.m.visible = f.on !== false && (all || flat(p, f.p) < 150); c.m.visible = all || this.k < 4 || flat(p, c.p) < 230; }   // nobody sees them from further away, but a phone has to draw them
  }
  face(o, dt) { super.face(o, dt); o.v.lamps = Math.max(o.v.lamps, this.mode === 'scene' ? .2 : .5); }
  marks() { const k = this.k, a = (i, q) => [[i, q.x, q.z]]; return k === 0 ? [] : k === 1 ? a('flag', TOYS) : k === 2 ? a('puss', NAP) : k === 3 ? a('box', { x: -168, z: 340 }) : []; }
  away_() { super.away_(); wstill(true); } pause() { super.pause(); wstill(this.paused); } big(e) { const r = super.big(e); wstill(this.paused); return r; } stop_() { wstill(true); super.stop_(); }
}
