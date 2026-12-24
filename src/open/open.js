// The open story: one street without loading, and whoever lives on it goes about its own business. It stands on the same stage as the story in rooms (tale/), so cars, clowns, scenes and races work the same.
import * as T from 'three'; import { Tale } from '../tale/tale.js'; import { Host, V, facing, clamp, lerp } from '../tale/stage.js'; import { SC } from '../tale/scenes.js'; import { save, keep } from '../save.js'; import { tsfx } from '../tale/sound.js'; import { sfx, hush } from '../audio.js';
import { DAY, P, HOLE, DEN, DRIP, FLEE, LEAD } from './day.js'; import { ACT } from './acts.js'; import { Turf } from './turf.js'; import { beast } from './beast.js'; import { Squirrel, PAWS } from './squirrel.js'; import { Nosy } from './nosy.js'; import { Item } from './things.js'; import { Gnomes, SHRINE } from './gnomes.js'; import { Corner, POST, X_IN, X_OUT } from './corner.js'; import { Map_ } from './map.js'; import { Leaves } from './leaves.js'; import { Postie, BOX, TOP } from './postie.js';
const PI = Math.PI, H = PI / 2, flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), YARD = P(112, 232), E = new T.Euler();
// how far you are. 0: wind me up. 1: tracks lead away from the door. 2: the squirrel has your friend's hubcap. 3: it wants an acorn. 4: you have one. 5: the hubcap is yours, and the tracks go on. 6: across the road
export class Open extends Tale {
  static ACT = ACT;   // for the tests
  get book() { return [DAY]; }
  async begin(at) { this.k = at === 2 ? 1 : at === 4 ? 3 : at; this.shapes = {}; await Promise.all(['squirrel', 'post'].map(async n => { this.shapes[n] = await beast(n); })); if (this.phase !== 'over') await this.chapter(1, 0); }
  mark() { if (this.k !== undefined) { save.hood = this.k; save.hoodWon = this.stage === 2 ? 1 : save.hoodWon || 0; keep(); } }
  to(k) { this.k = k; this.mark(); }
  scene(gen, name) { if (name === 'arrive') return this.live_(); super.scene(gen, name); }
  // everybody takes their place
  live_() {
    const S = this.sess, k = this.k, w = S.w, me = S.me; this.clown = this.host; this.stuck = this.held = null; this.done_ = false; this.turf = new Turf(this.core, S.rv, S.J, S.rv.buf, S.rv.tex); this.mum = new Host(this, 'home', P(0, 484, 26, -H)); this.hosts.push(this.mum); this.mum.up_().mood('friend');
    const at = k < 2 ? YARD : k > 5 ? POST : DEN; this.sq = new Squirrel(this.core, S.rv, this.shapes.squirrel, w, { x: at.x, y: this.turf.y(at.x, at.z), z: at.z, yaw: -2 }); this.nosy = new Nosy(this, this.sq, YARD); this.yard = YARD; this.gnomes = new Gnomes(this, k > 4 ? 'follow' : 'calm'); this.corner = new Corner(this); this.cap = new Item(this, 'cap', { ...DRIP, y: 6.06 }); this.nut = new Item(this, 'acorn', { ...SHRINE, y: this.turf.y(SHRINE.x, SHRINE.z) }); this.map = new Map_(this.hud, () => this.big()); this.post = new Postie(this, this.shapes.post);
    this.leaves = new Leaves(this.core, this.turf, S.rv.tex); this.extra.push(this.leaves, this.turf, this.sq, this.gnomes, this.corner, this.cap, this.nut, this.map, this.post); if (k === 3 || k === 4) this.cap.to(() => [this.sq.at('chest', V(2.6, -1.6, 0)), this.flat(this.sq.dir + H, 1.4), 1.35]); if (k > 4) { this.cap.to(me); this.carry_('cap'); this.nut.lie(DEN.x + 5, this.turf.y(DEN.x + 5, DEN.z - 5), DEN.z - 5); } this.nut.spin = k < 4 ? .8 : 0;
    this.nosy.mode(k < 2 ? 'nosy' : k === 5 ? 'lead' : 'sit', { route: LEAD }); if (save.hoodWon) { this.stage = 2; for (const o of this.crew) { this.wake(o); this.mood(o, 'warm'); } this.clown.up_().mood('friend'); this.seats(); } else this.clown.up_().mood('fold');
    if (k) { this.put(me, k < 2 ? P(0, 446, 26, -H) : k > 5 ? P(610, 150, 6, PI) : P(-392, -240, 6, PI + .4)); this.W = 3; this.lamps_(); this.settle_(); this.ready_(); this.roam(); } else { this.settle_(); this.ready_(); super.scene(ACT.door(this), 'door'); }
  }
  settle_() { const c = this.core.cam, p = this.sess.me.v.mid; c.position.set(p.x, p.y + 4, p.z + 8); this.turf.tick(true); this.fade = 1; this.fadeTo = 0; this.fadeV = 1.6; }
  ready_() { const away = this.turf.both(); this.compile(this.sess); away(); }   // what has been added since the room was drawn once
  flat(yaw, tilt = 0) { return new T.Quaternion().setFromEuler(E.set(0, yaw, tilt, 'YZX')); }
  carry_(k) { this.map.carry(k); }
  // your spring. With something on the roof it stands still and you are as fast as ever: carrying costs nothing (asked for by the user). Without, you are told what is wrong the moment you get slow, for it is easy to blame it on something else
  drain(dt) { const W = this.W; if (this.map.has) { if (W < .5) { this.W = .5; this.lamps_(); } dt = 0; } super.drain(dt); if (W >= .5 && this.W < .5 || W > 0 && !this.W) this.hud.bubble('me', 'key', () => this.above(this.sess.me), { t: 2.6 }); }
  // ---- what the scenes leave behind
  end_(snap) { const f = this['after_' + this.name]; if (f) { this.tws = []; f.call(this, snap); } else super.end_(snap); this.host = this.clown; }
  after_door(snap) { const q = this.sq; this.W = 3; this.sess.me.keyAt = undefined; q.on = true; if (snap || flat(q.p, YARD) > 90) q.p.set(YARD.x, this.turf.y(YARD.x, YARD.z), YARD.z); this.nosy.mode('nosy'); this.nosy.calm = this.sess.t + 3; this.nosy.go_('sit'); this.mum.up_().mood('friend'); this.put(this.sess.me, P(0, 452, 26, -H)); this.to(1); this.roam(); }
  after_snatch() { const q = this.sq; this.cap.to(() => [q.hop ? q.nose : q.hold, this.flat(q.dir + H, 1.1), 1.35]); if (flat(q.p, DRIP) < 4) q.p.set(FLEE[1][0], 6, FLEE[1][1]); const me = this.sess.me, m = me.v.mid; this.put(me, { x: m.x, y: m.y, z: m.z, yaw: facing(m, { x: FLEE[2][0], z: FLEE[2][1] }) }); this.nosy.mode('flee', { route: FLEE, end: () => this.nosy.mode('sit') }); this.to(2); this.roam(); }
  after_wish() { const q = this.sq; this.cap.to(() => [q.at('chest', V(2.6, -1.6, 0)), this.flat(q.dir + H, 1.4), 1.35]); this.nosy.mode('sit'); this.gnomes.pose_(1); this.to(3); this.roam(); }
  after_trade() { const q = this.sq; this.cap.to(this.sess.me); this.carry_('cap'); this.nut.lie(DEN.x + 5, this.turf.y(DEN.x + 5, DEN.z - 5), DEN.z - 5); this.nut.spin = 0; q.nib = 0; const me = this.sess.me, m = me.v.mid; this.put(me, { x: m.x, y: m.y, z: m.z, yaw: facing(m, { x: LEAD[1][0], z: LEAD[1][1] }) }); this.nosy.mode('lead', { route: LEAD }); this.gnomes.mode = 'follow'; this.to(5); this.roam(); }
  after_plant() { const me = this.sess.me, y = this.turf.y(HOLE.x, HOLE.z); this.held = null; const a = this.down ?? 2.4; this.stuck = { n: 0, a, w: 0, s: 0, y }; this.pose_(0); const q = this.sq; this.nosy.mode('nosy'); this.nosy.go_('bored', 14); this.nosy.calm = this.sess.t + 26; if (flat(q.p, HOLE) < 12) q.go([[YARD.x + 20, YARD.z]], 50); this.roam(); this.mood(me, 'cross'); this.cam({ x: HOLE.x, y, z: HOLE.z, yaw: a }, [-10, 5.6, 9], [0, 1.9, 0], 38, { e2: [-8.4, 4.6, 7.8], d: 9 }); }
  after_post() { this.since = this.sess.t; this.roam(); this.mood(this.sess.me, 'asleep'); this.dead = true; }
  after_lifted() { const b = this.post, B = this.boxAt(this.sess.me.v.mid); this.held = null; this.fade = Math.min(this.fade, 1); this.fadeTo = 0; this.fadeV = 5; this.perch(B); b.p.set(B.x + b.to * 60, 6, B.z + 20); b.yaw = b.to > 0 ? 0 : Math.PI; b.a.set({ go: 1, card: 1, reach: 0, hy: 0, cp: .05, hp: -.42, hd: -.1 }); b.done = 1; save.hoodPost = 1; this.map.high(B.x, -B.z, 330); this.roam(); this.mood(this.sess.me, 'awake'); }
  // the end of what there is so far: the map, with the tracks going on off the paper
  after_over() { this.to(6); this.put(this.sess.me, P(610, 150, 6, PI)); this.roam(); this.big(true); }
  // ---- things that happen
  boxAt(p) { return BOX.reduce((a, b) => Math.abs(b.x - p.x) < Math.abs(a.x - p.x) ? b : a); }
  perch(B) { this.put(this.sess.me, { x: B.x, y: 6 + TOP - 5.6, z: B.z, yaw: -H }); }
  // somebody is about: whoever moves in front of their eyes is found
  guard(dt) {
    const b = this.post, S = this.sess, me = S.me, p = me.v.mid, v = Math.abs(me.c.speed), d = b.dist(); if (!b.on) { if (!save.hoodPost && (this.k === 3 || this.k === 4) && p.z < -118 && p.z > -196 && p.x < -120 && p.x > -470 && me.v.f.x < .1 && !this.gnomes.close) { b.start(p.x + 190, -660); this.scene(ACT.post(this), 'post'); return true; } return false; }
    if (this.dead && v > 3) { this.dead = false; this.mood(me, 'awake'); } const past = (p.x - b.p.x) * b.to < -20; b.saw = d < 95 && !past && v > 5 ? b.saw + dt : Math.max(0, b.saw - dt); if (b.saw > .7 && !b.done && S.t > this.since + .8) { this.scene(ACT.lifted(this), 'lifted'); return true; }
    if (past && d > 72 && !b.done) { b.done = 1; save.hoodPost = 1; keep(); if (this.dead) { this.dead = false; this.mood(me, 'warm'); this.hop(me, .7); tsfx('found', { v: .5 }); this.later(1.3, () => this.mood(me, 'awake')); } } return false;
  }
  sniff(q) { const n = this.near(q.nose); sfx('scratch', { ...n, v: (n.v ?? .5) * .22 }); q.a.hit({ hp: -1.4 }); }
  soil(p, n = 6) { const D = this.sess.dust; for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, v = 3 + Math.random() * 6; D.add(p.x, p.y + .3, p.z, Math.cos(a) * v, 5 + Math.random() * 7, Math.sin(a) * v, .10 + Math.random() * .16, 1.1, [.10, .055, .03], .95, 20, .4); } }
  caught() { this.free(); this.scene(ACT.plant(this), 'plant'); }
  dodged(n) { const me = this.sess.me; this.mood(me, n > 2 ? 'happy' : 'startled'); this.later(1, () => this.mood(me, 'awake')); tsfx('hop', { v: .5 }); }
  dull() { const me = this.sess.me; me.a.hit({ bob: .5 }); this.mood(me, 'warm'); this.later(1.6, () => this.mood(me, 'awake')); }
  knocked() { const me = this.sess.me; this.mood(me, 'startled'); this.later(1.5, () => { if (this.mode !== 'roam') return; this.fade = 1; this.fadeTo = 0; this.fadeV = 2.2; this.put(me, P(628, 150, 6, 0)); this.later(1.2, () => this.mood(me, 'awake')); }); }
  shiver(g) { const me = this.sess.me; if (this.sv > this.sess.t) return; this.sv = this.sess.t + 1.4; this.mood(me, 'startled'); me.a.hit({ sq: .4 }); sfx('tin', { ...this.near(g.p), v: .3 }); this.later(1.2, () => this.k === 4 && this.mood(me, 'awake')); }
  robbed(g) { const me = this.sess.me; if (this.k !== 4) return; this.lost_ = this.sess.t; this.to(3); this.gnomes.mode = 'calm'; this.gnomes.tries = (this.gnomes.tries || 0) + 1; this.carry_(null); this.nut.toss({ ...SHRINE, y: this.turf.y(SHRINE.x, SHRINE.z) }, 12, 1.0, () => { this.nut.spin = .8; sfx('wood', { ...this.near(SHRINE), v: .5 }); }); sfx('tin', { v: .9 }); this.mood(me, 'startled'); me.a.hit({ bob: 1.5, sq: .7 }); this.hud.bubble('g', 'oh', () => this.above(me), { t: 1.3 }); this.later(1.4, () => this.mood(me, 'awake')); }
  // nose down in a hole. Steering this way and that gets you out, and so does patience
  pose_(k) { const s = this.stuck, q = new T.Quaternion().setFromEuler(E.set(Math.sin(k * 21) * .22 * s.w, s.a + Math.sin(k * 13) * .10 * s.w, -1.12 + .05 * Math.min(5, s.n) + Math.sin(k * 17) * .09 * s.w, 'YZX')); this.carry(this.sess.me, { x: HOLE.x, y: s.y + .95 + .12 * Math.min(5, s.n), z: HOLE.z }, { x: q.x, y: q.y, z: q.z, w: q.w }); }
  wriggle(dt) {
    const s = this.stuck, me = this.sess.me, I = me.c.input, d = Math.abs(I.steer) > .4 ? Math.sign(I.steer) : 0, g = I.gas > .5 || I.brake > .5; let n = 0; if (d && d !== s.s) { s.s = d; n = 1; } if (g && !s.g) n = 1; s.g = g; s.n += dt * .28; s.w = Math.max(n ? 1 : 0, s.w - dt * 2.4); if (!n && (s.t = (s.t || 0) + dt) > 1.7) { s.t = 0; s.w = Math.max(s.w, .5); sfx('scratch', { v: .12 }); }
    if (n) { s.n += 1; s.t = 0; this.soil({ x: HOLE.x, y: s.y + .6, z: HOLE.z }, 7); sfx('scratch', { v: .3 }); me.a.hit({ sq: .5 }); } for (const w of me.c.wheels) w.spin += dt * (g ? 34 : 6); this.pose_(this.sess.t); if (s.n < 5) return;
    this.stuck = null; me.c.ride = null; const f = V(Math.cos(s.a), 0, -Math.sin(s.a)); this.put(me, { x: HOLE.x - f.x * 6.5, y: s.y + 2, z: HOLE.z - f.z * 6.5, yaw: s.a }); me.c.push({ x: -f.x * 9, y: 9, z: -f.z * 9 }); this.soil({ x: HOLE.x, y: s.y + .6, z: HOLE.z }, 26); sfx('boing', { v: .5 }); this.free(); this.mood(me, 'happy'); this.hop(me, 1); this.later(1.6, () => this.mood(me, 'awake'));
  }
  glints(i) { const L = this.ways[i], n = Math.min(L.length, 200); for (let j = 0; j < n; j += 5) this.later(j * .014, () => this.glint(V(L[j][0], .4, L[j][1]), [.9, 2.6, 2.1], 3)); }
  // ---- driving about
  think(dt) {
    const S = this.sess, me = S.me, p = me.v.mid, H_ = this.hud, k = this.k, can = [], dh = flat(p, this.clown.at), dl = flat(p, this.lead.v.mid), st = this.stage, q = this.sq; this.host = this.clown; if (this.stuck) { H_.act(null); return this.wriggle(dt); } this.drain(dt); if (this.guard(dt)) return;
    if (st === 0 && dh < 23 && k !== 2 && k > 0) return this.scene(SC.meet(this), 'meet'); if (k === 1 && flat(p, DRIP) < 15 && p.y < 12) return this.scene(ACT.snatch(this), 'snatch'); if (k === 2 && this.nosy.m === 'sit' && flat(p, q.p) < 36) return this.scene(ACT.wish(this), 'wish'); if (k === 4 && flat(p, q.p) < 27) return this.scene(ACT.trade(this), 'trade');
    if (k === 3 && flat(p, SHRINE) < 5.8 && !this.nut.air && !(this.lost_ > S.t - 1.2)) { this.nut.to(me, .45); this.nut.spin = 0; this.carry_('acorn'); this.gnomes.hunt(); tsfx('found', { v: .7 }); this.hop(me, 1); this.mood(me, 'happy'); this.later(1.2, () => this.mood(me, 'awake')); this.to(4); }
    if (k >= 5) { const wait = p.x > 596 && p.x < X_IN + 14 && Math.abs(p.z - POST.z) < 62; if (k === 5 && p.x > X_OUT + 6) return this.scene(ACT.over(this), 'over'); if (wait && this.corner.st === 'cars' && this.corner.t > 1 && !q.busy) { const far = flat(q.p, POST); if (far > 9.2) { this.nosy.mode('press'); if (far > 260) q.p.set(500, 6, -160); q.go([[POST.x - 7.4, POST.z]], far > 60 ? 84 : 50); } else { this.nosy.mode('press'); this.corner.t = -2; q.face(POST); q.set({ up: 1.05, lean: .7, hy: 0, hp: .3, ...PAWS.reach, px: 4.6, py: 11 }); this.later(.5, () => { q.a.hit({ px: 14 }); this.corner.press(); }); this.later(1.3, () => { q.set({ lean: 0, ...PAWS.rest }); this.nosy.mode('sit'); }); } } }
    if (dh < 13 && st === 2 && !this.full) can.push(['wind', 'key', () => this.over_(this.clown), -1, this.clown]); if (flat(p, this.mum.at) < 13 && !this.full) can.push(['wind', 'key', () => this.over_(this.mum), -1, this.mum]); const ask = st === 1; if (ask ? dl < 24 || dh < 26 : st > 1 && dl < 13) can.push(['race', 'flag', () => this.above(this.lead), dl]);
    const ds = flat(p, q.p), N = this.nosy; if (N.m === 'nosy' && ['perk', 'chase', 'crouch', 'sniff'].includes(N.st) && ds < 36) can.push(['boo', 'horn', null, 50]);
    can.sort((a, b) => a[3] - b[3]); const c = this.can = can[0] || null; H_.bubble('lead', c && c[0] === 'race' ? 'flag' : null, () => this.above(this.lead), { call: true }); H_.bubble('host', c && c[0] === 'wind' ? 'key' : null, () => c[2](), { call: true }); H_.act(c ? c[1] : null); if (ask && c && c[0] === 'race') this.dares(dt, dl);
    for (const o of this.crew) { const d = flat(p, o.v.mid); if (!o.mum) o.eye = d < 30 ? 'me' : null; if (!o.eye) o.a.set({ gx: 0, gy: 0 }); } this.path(dt); this.rest(dt, p);
  }
  over_(h) { const q = h.head; q.y += 2.4; return q; }
  toot() { const S = this.sess, c = this.can; if (this.mode === 'roam' && !(S.hornT > S.t - .35)) { if (this.stuck) this.stuck.n += .5; if (!c || c[0] === 'boo') this.nosy.fright(); if (c && c[0] === 'wind') { S.hornT = S.t; this.honk(S.me); this.host = c[4]; return this.scene(SC.refill(this), 'refill'); } } super.toot(); }
  // what is worth finding, as it is drawn on the map
  marks() { const L = [], a = (k, p) => L.push([k, p.x, p.z]), k = this.k; if (k === 1) a('friend', DRIP); if (k === 2 || k === 4) a('sq', this.sq.p); if (k === 3) a('acorn', SHRINE); if (k === 5) a('walk', POST); if (this.stage === 1) a('flag', this.lead.v.mid); if (this.W < 1) a('key', this.stage === 2 ? this.clown.at : this.mum.at); return L; }
  // before each picture is drawn
  // ---- the whole map: the world waits while somebody looks at it. A tap anywhere, the button, M or Esc folds it up again
  big(end) {
    if (this.mode !== 'roam' || this.paused || this.busy || this.ui.cur) return; this.paused = true; this.bigT = performance.now(); hush(); sfx('paper'); document.body.classList.add('bigMap'); document.querySelector('#thumbs').classList.remove('on'); const me = this.sess.me, r = this.map.e.getBoundingClientRect(), at = end ? { x: 916, z: -150 } : me.v.mid;
    const el = this.ui.screen('hood', `<div class="hoodS"><canvas></canvas></div>${end ? '<div class="row"><h2>To be continued</h2><button class="btn sm" id="quit">Back to the menu</button><button class="btn red sm" id="shut">Explore the street</button></div>' : '<button class="btn red sm" id="shut">Keep driving</button>'}`, 'dim mid'), s = el.firstElementChild, q = s.getBoundingClientRect();
    this.map.sheet(s, at, end ? 0 : Math.atan2(-me.v.f.z, me.v.f.x), end ? [] : this.marks(), end); if (r.width) s.animate([{ transform: `translate(${r.x + r.width / 2 - q.x - q.width / 2}px,${r.y + r.height / 2 - q.y - q.height / 2}px) rotate(-1.6deg) scale(${r.width / q.width})`, opacity: .6 }, { transform: 'rotate(-.6deg)', opacity: 1 }], { duration: 260, easing: 'cubic-bezier(.2,.9,.3,1)' });
    el.addEventListener('click', e => { if (e.target.id === 'quit') return this.app.home(); if (e.target.id === 'shut' || !end && performance.now() - this.bigT > 350) this.resume(); });
  }
  resume() { document.body.classList.remove('bigMap'); super.resume(); }
  press(k) { if (k === 'map') return this.big(); super.press(k); }
  far(at) { if (this.mode !== 'roam') return 0; const C = this.core.cam, v = V(at.x, at.y + 4, at.z).applyMatrix4(C.matrixWorldInverse), d = -v.z, w = Math.tan(C.fov * Math.PI / 360) * C.aspect; return d < -14 || Math.abs(v.x) > w * Math.max(0, d) + 14 ? 2 : d > 120 ? 1 : 0; }   // 2: out of sight, 1: far away
  live(dt) {
    const S = this.sess, me = S.me, roam = this.mode === 'roam'; this.turf.tick(); if (!this.paused) this.leaves.tick(dt, me, -me.v.mid.z < 396); if (roam) this.nosy.tick(dt); this.sq.act(dt); if (this.held) this.carry(me, ...this.held()); if (!this.paused) { this.post.tick(dt); this.post.act(dt); } this.cap.tick(dt); this.nut.tick(dt); if (roam) this.gnomes.tick(dt); this.corner.tick(dt); if (roam) this.map.tick(dt, me.v.mid, Math.atan2(-me.v.f.z, me.v.f.x), this.marks());
  }
  face(o, dt) { super.face(o, dt); o.v.lamps = 0; }
  look(dt, C, K) { super.look(dt, C, K); const g = this.turf ? this.turf.y(C.position.x, C.position.z) + .7 : 0; if (C.position.y < g) { C.position.y = g; C.updateMatrixWorld(); } }
}
