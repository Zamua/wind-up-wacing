// The storm drain. Dark, wet and full of echoes, and the only light one has is a birthday candle on the roof. Full of spoilers.
import * as T from 'three'; import { Place, flat } from '../place.js'; import { V, facing, clamp, lerp } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import R from '@dimforge/rapier3d-compat';
import { Item, top } from '../things.js'; import { Flame } from '../flame.js'; import { DAY, P, SEAT, BED, RIM, WHEEL, GATE, onCamp } from './day.js'; import { ACT } from './acts.js'; import { Teas, Drips } from './lights.js'; import { Stalk, inHall } from './stalk.js'; import { Wheel } from './wheel.js'; import { Flood } from './flood.js'; import { Wax, Doll } from './small.js'; import { walls, usfx, loop, still } from './sound.js'; import { Croc } from '../croc.js'; import { Teddy } from '../teddy.js'; import { Sock, Knight, Duck } from './folk.js'; import { Shut, WARM } from './shut.js'; import { Glide } from '../glide.js';
const PI = Math.PI, H = PI / 2, CAST = { croc: Croc, teddy: Teddy, sock: Sock, knight: Knight, duck: Duck }, SMALL = ['teddy', 'sock', 'knight', 'duck'], FAR = V(0, -400, 0);
// the evening comes down the gully after whoever drives in, and the lamp outside shines into the end of the pipe, so that the car is as bright on this side of an opening as it is on the other
const SKY = [[.39, .26, .13], [.63, .43, .24], [.32, .21, .12], [.80, .55, .31], [.30, .20, .10], [.71, .49, .29]], LAMP = [[.27, .20, .13], [.59, .52, .50], [1.05, .82, .60], [.03, .03, .03], [.26, .21, .17], [.51, .46, .45]], add = (out, L, k) => { L.forEach((c, i) => { const o = out[i]; o.x += c[0] * k; o.y += c[1] * k; o.z += c[2] * k; }); return out; };
const dusk = (p, out) => p.x < -900 ? add(out, LAMP, Math.exp(-Math.max(0, p.x + 998) / 22)) : p.y < 6 || p.x < 384 || p.z < -64 ? out : add(out, SKY, Math.exp(Math.min(0, p.y - 80) / 26 - Math.max(0, 58 - p.z) / 42) * clamp((p.z + 64) / 60, 0, 1));
// how far you are. 0: down the chute. 1: wet, dark, no lamps. 2: the candle burns, and something is about. 3: it has a leak. 4: the wheel. 5: the gate is up. 6: through the pipe
export class Under extends Place {
  static id = 'under'; static D = DAY; static ACT = ACT; static bodies = ['croc', 'teddy', 'sock', 'knight', 'duck', 'rat'].map(n => 'under_' + n);
  spawn() { return DAY.stand[this.k] || DAY.stand[1]; }
  *live_() {
    const S = this.sess, me = S.me, M = S.J.meta, w = S.w; this.me_ = me; this.roof_ = true; this.beam = 1; this.hiss = 0; this.surf = null; this.plugged = 0; this.chase = 0; this.end_s = M.end; this.ti = -1; this.muffin = V(M.muffin[0], M.muffin[1], M.muffin[2]);
    { const f = S.rv.light.bind(S.rv); S.rv.light = (p, h, out) => dusk(p, f(p, this.teas ? this.teas.glow : 1, out)); S.hallSim = () => { S.hall = this.teas.glow; }; }
    this.candle = new Item(this, 'candle', { x: 0, y: 0, z: 0 }); this.cap = new Item(this, 'cap', { x: 0, y: 0, z: 0 }); this.key = new Item(this, 'key', { x: 0, y: -90, z: 0 }); this.flame = new Flame(this, this.candle); yield; this.teas = new Teas(this, M.tea); this.drips = new Drips(this, DAY.drips); yield; this.wheel = new Wheel(this, WHEEL, GATE); yield; this.flood = new Flood(this); this.doll = new Doll(this); yield;
    this.cast = {}; for (const n in CAST) { this.cast[n] = new CAST[n](this.core, S.rv, this.shapes[n], w, SEAT.camp[n] || P(0, 0)); yield; } this.wax = new Wax(this, this.cast.croc); this.stalk = new Stalk(this, this.cast.croc);
    this.blocks = [[14, 5, 9, 0, 5, 0], [10.5, 4, 5.4, 24.5, 5, 0], [10, 2, 3.6, -24, 2, 0], [2, 16, 16, 12, 9, 0]].map(([a, b, c, ...o]) => ({ o, c: w.fixed(R.ColliderDesc.cuboid(a, b, c).setTranslation(0, -200, 0), 'prop') })); this.extra.push(this.candle, this.cap, this.key, this.flame, this.teas, this.drips, this.wheel, this.flood, this.doll, this.wax, ...Object.values(this.cast)); this.state_(true); yield; this.shut = new Shut(this); this.extra.push(this.shut); yield; this.glide = new Glide(this); this.extra.push(this.glide); yield;
    for (const [a, b, c, x, y, z] of [[17, 2, 24, 418, 82, 94], [2, 9, 24, 403, 92, 94], [2, 9, 24, 433, 92, 94]]) w.fixed(R.ColliderDesc.cuboid(a, b, c).setTranslation(x, y, z), 'prop');   // the bit of the square's gully one still drives on after the opening, on the way back
    if (this.flame.can) { this.flame.can.set(V(0, 12, 0), .01); this.flame.can.shade(); this.flame.can.set(null, 0); }   // its shaders are ready before anybody comes
  }
  get me() { return this.sess && this.sess.me; }
  // everything as it is at this step, however one got there
  state_(fresh) {
    const k = this.k, c = this.cast.croc, F = this.flame, T_ = this.teas; this.held = null; this.gain_ = 1; this.surf = null; this.chase = 0; this.beam = k ? 0 : 1; this.flood.stop(); this.flood.far = 0; this.doll.off(); this.tip_ = 0; if (this.mode !== 'away') this.pack_();
    this.cap.to(k < 1 || k > 2 ? this.onRoof('cap') : () => [FAR, new T.Quaternion(), 1]); this.candle.to(this.onRoof('candle')); this.key.to(() => [FAR, new T.Quaternion(), 1]);
    if (fresh) { if (k > 1) F.light(true); T_.snap(1); if (k === 3) for (const q of T_.L) if (!onCamp(q, 2) && q.x < 330) { q.on = 0; q.v = 0; } } if (k > 3) T_.all(1, this.muffin, 90); this.wax.set(k > 3 ? 3 : 0, true); this.hiss = k === 3 ? 1 : 0; if (k > 4) this.wheel.up = 1; else if (k < 4) this.wheel.up = 0;
    this.sit_(k === 4 ? 'wheel' : k === 5 ? 'bye' : 'camp'); c.set({ jaw: .12, lid: .1, hp: 0, hy: 0, hr: 0, gx: 0, gy: 0, puff: 0, fill: k === 3 ? .46 : 1, lift: 0, pitch: 0, glow: .04 }); this.seen_('croc', k > 1); if (k === 2) this.stalk.home(); else if (k === 3 || k === 6 && !this.plugged) c.place(BED, BED.yaw); else if (k === 4) c.place(P(-134, -16), PI * .9); else if (k === 5) c.place(P(-160, -150), 2.75); if (fresh || k !== 6) c.a.snap(); this.last_ = this.last_ || T_.L[0]; this.block();
  }
  // what is on your roof here. Not while one only looks in from next door
  pack_() { const k = this.k, has = (q, on) => { if (on !== this.have(q)) on ? this.gain(q) : this.lose(q); }; has('cap', k < 1 || k > 2); if (k > 3) has('key', true); has('candle', true); this.map.carry('candle'); }
  sit_(how) { for (const n of SMALL) { const o = this.cast[n], s = SEAT[how][n]; o.place(s, s.yaw); o.set({ fall: 0, hy: 0, hp: 0, hr: 0, sq: 0, ...(n === 'teddy' ? { sit: how === 'camp' ? 1 : 0, lean: 0, lid: 0 } : { up: n === 'sock' ? 1 : 0 }) }); o.pose && o.pose('rest'); } }
  seen_(n, on) { const o = this.cast[n]; o.on = on; o.there = on; }
  // what one bumps into: the crocodile, where it lies still
  block() { const c = this.cast.croc, on = c.there && this.k > 2 && (!this.surf || this.plugged) && c.v < .5 && this.mode !== 'scene', y = on ? c.p.y : -200, C = Math.cos(c.dir), n = Math.sin(c.dir), q = { x: 0, y: Math.sin(c.dir / 2), z: 0, w: Math.cos(c.dir / 2) }, f = clamp(c.a.v.fill, .4, 1); for (const b of this.blocks) { if (b === this.blocks[3] && !this.plugged) { b.c.setTranslation({ x: 0, y: -260, z: 0 }); continue; } const [x, h, z] = b.o; b.c.setTranslation({ x: c.p.x + x * C + z * n, y: y + h * f + (on ? c.a.v.lift : 0), z: c.p.z - x * n + z * C }); b.c.setRotation(q); } }
  // on the roof, on the muffin
  onRoof(k) { return () => top(this.me, k, k === 'candle' && !(this.k === 1 || this.k === 2) ? .28 : 0); }
  get onMuffin() { return () => [this.muffin.clone().setY(this.muffin.y - .35), new T.Quaternion(), .98]; }
  // a place beside a tea light, looking away from it into the room
  nextTo(t) { const a = t.x > 340 ? PI : t.x > 244 ? (t.z > -60 ? -H : H) : t.x < -160 && t.z < -80 ? -H : Math.atan2(t.z, -t.x), y = Math.max(0, t.y - 3); for (const d of [0, .7, -.7, 1.5, -1.5, 2.4, -2.4, PI]) { const x = t.x + Math.cos(a + d) * 7, z = t.z - Math.sin(a + d) * 7, g = this.floor(x, y + 6, z); if (g !== null && Math.abs(g - this.floor(x + Math.cos(a + d) * 3, y + 6, z - Math.sin(a + d) * 3)) < 1) return { x, y: g + .3, z, yaw: a + d }; } return P(-160, 60, 0, 0); }
  floor(x, y, z) { const h = this.sess.w.w.castRay(new R.Ray({ x, y, z }, { x: 0, y: -1, z: 0 }), 20, true); return h ? y - h.timeOfImpact : null; }
  gush(p, n = 20, k = 1) { const D = this.sess.dust, l = .10 + .55 * (this.flame.k || 0) + (this.k < 1 ? .3 : 0); for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, v = (2 + Math.random() * 7) * k; D.add(p.x + Math.cos(a) * k, p.y, p.z + Math.sin(a) * k, Math.cos(a) * v, (4 + Math.random() * 11) * k, Math.sin(a) * v, (.05 + Math.random() * .09) * k, .9, [1.1 * l, 1.05 * l, l], .8, 1); for (let i = 0; i < n * .3; i++) { const a = Math.random() * 6.28; D.add(p.x + Math.cos(a) * 2 * k, p.y, p.z + Math.sin(a) * 2 * k, Math.cos(a) * 3 * k, 2 + Math.random() * 3, Math.sin(a) * 3 * k, .5 * k, .7, [.7 * l, .68 * l, .66 * l], .3, 0, 2.6); } } }
  drop_(a, b) { return this.wax.drop(a, b); }
  lamps_() { super.lamps_(); const k = this.k ? 0 : 1; this.sess.me.a.set({ p0: k, p1: k, p2: k, glow: k ? 1 : .55 }); this.hud.el.classList.toggle('unlit', this.mode !== 'away'); }   // the spring never runs down here, and the lamps are wet
  along() { const f = this.sess.w.track.find(this.me.c.p, this.ti, 60, 90); this.ti = f.d < 40 ? f.i : -1; return f.s; }
  get pit() { return { yaw: Math.atan2(-(-122 + 119), 392 - 322) }; }
  get cork() { return this.end_s - 96; }   // where the crocodile gets stuck
  surfAt(d = 0) { const q = this.flood.at((this.surf ? this.surf.s : this.cork) + d); return { x: q.p.x, y: q.p.y, z: q.p.z, yaw: Math.atan2(-q.t.z, q.t.x) }; }
  // ---- what the scenes leave behind
  after_splash() { this.to(1); this.state_(); const p = this.me.v.mid; if (p.y > 4 || p.x < 376 || -p.z < 70) this.put(this.me, P(418, 108, 0, PI - .3)); this.roam(); this.mood(this.me, 'tired', { glow: .3 }); }
  after_kindle() { this.to(2); this.state_(); this.flame.light(true); this.last_ = this.teas.near(this.me.v.mid)[0]; this.roam(); this.mood(this.me, 'awake'); }
  after_gulp(snap) { const b = this.nextTo(this.last_); if (snap || flat(this.me.v.mid, b) > 4) this.put(this.me, b); this.stalk.home(b.x > 0 ? 1 + 2 * 6 : 4 + 6); this.stalk.scare = 2; this.stalk.dk = 0; this.cast.croc.a.set({ hp: 0, jaw: .1, gy: 0 }); this.roam(); this.mood(this.me, 'awake'); }
  after_cake(snap) { this.to(3); this.state_(); if (snap) this.teas.snap(0); this.teas.L.forEach(q => { if (q.x > 330) { q.on = 1; q.at = 0; } }); this.flame.light(true); if (snap || !onCamp(this.me.v.mid)) this.put(this.me, P(-203, 95, RIM, -1.9)); this.roam(); this.mood(this.me, 'awake'); }
  after_wax() { this.flag('croc', 1); this.cast.croc.set({ fill: 1, puff: 0 }); this.hiss = 0; this.wax.set(3); this.held = null; this.me.c.ride = null; this.scene(ACT.play(this), 'play'); }
  after_play() { this.flag('teddy', 1); this.doll.off(); this.to(4); this.state_(); this.flame.light(true); this.put(this.me, P(-170, 100, 0, -H)); this.roam(); this.mood(this.me, 'awake'); }
  after_gate() { this.to(5); this.state_(); this.put(this.me, P(-214, -112, 0, PI)); this.roam(); this.mood(this.me, 'firm'); this.later(2, () => this.mood(this.me, 'awake')); }
  after_glug() { const s = this.along(); if (!this.flood.on || this.flood.s < s - 130) this.flood.start(s - 84, 34); this.flood.far = 0; this.chase = 1; this.roam(); this.mood(this.me, 'startled'); }
  after_wash() { this.surf = this.surf || { s: this.end_s - 250 }; this.scene(ACT.plug(this), 'plug'); }
  after_plug() { this.plugged = 1; this.surf = { s: this.cork, to: this.cork }; this.flood.hold(this.cork - 20); this.held = null; this.me.c.ride = null; this.chase = 0; this.to(6); const surf = this.surf, was = this.me.v.mid.clone(), a = this.flood.at(this.end_s - 34); this.teas.snap(1); this.sit_('camp'); this.surf = surf; this.seen_('croc', true); this.cast.croc.set({ puff: .9, lid: .1, jaw: .15 }); this.ride_(0); if (Math.hypot(was.x - a.p.x, was.z - a.p.z) > 24) this.put(this.me, { x: a.p.x, y: a.p.y + .3, z: a.p.z, yaw: Math.atan2(-a.t.z, a.t.x) }); this.roam(); this.mood(this.me, 'awake'); }
  // the crocodile on the foam
  ride_(dt) { const s = this.surf, c = this.cast.croc, F = this.flood; if (!s) return; if (dt) { s.s += (F.on ? F.v : 0) * dt; if (s.to && s.s > s.to) s.s = s.to; } const q = F.at(s.s); if (F.on) F.s = s.s - 44; c.floor = q.p.y; c.p.set(q.p.x, q.p.y, q.p.z); c.dir = c.want = Math.atan2(-q.t.z, q.t.x); c.v = 0; const t = this.sess.t; c.set({ lift: 5.2 + (F.on ? Math.sin(t * 4.1) * .7 : 0), pitch: Math.asin(clamp(q.t.y, -1, 1)) + (F.on ? .05 * Math.sin(t * 3.3) : 0), roll: F.on ? .06 * Math.sin(t * 2.3) : 0 }); if (!dt || F.on) for (const k of ['lift', 'pitch', 'roll']) { c.a.v[k] = c.a.g[k]; c.a.d[k] = 0; } }
  // ---- coming and going
  start() { this.pack_(); }   // begun right here: what one would have come with is on the roof
  arrive(by) { walls(true); this.pack_(); by === 'pipe' ? this.flame.light(true) : this.flame.out('', true); this.map.carry('candle'); }   // the drop down the gully puts the candle out. From the other end there would be no light for a long way
  away_() { super.away_(); this.hud.el.classList.remove('unlit'); this.gone = 0; walls(false); still(); }
  goods() { super.goods(); this.map.carry('candle'); }
  stop_() { this.hud.el.classList.remove('unlit'); walls(false); still(); super.stop_(); }
  pause() { super.pause(); still(); }
  drain() { const c = this.me.c; c.pace = c.heavy_ ? .36 : 1; }
  path() { this.goal = this.k === 5 && this.chase ? this.goal : null; }
  // ---- driving about
  think(dt) {
    const S = this.sess, me = S.me, p = me.v.mid, k = this.k, F = this.flame, T_ = this.teas, can = [], H_ = this.hud; if ((this.wT = (this.wT || 0) - dt) < 0) { this.wT = 1; walls(true); }
    if (k === 0 && p.y < 26 && -p.z > 60) return this.scene(ACT.splash(this), 'splash');
    // the flame: out under a drop, on again at any light, and light where one was out
    if (!F.lit) { const [q, d] = T_.near(p); if (q && d < 5.8 && k > 0) { if (k === 1) return this.scene(ACT.kindle(this), 'kindle'); F.light(true); usfx('light', { v: .7 }); this.last_ = q; this.mood(me, 'warm'); this.later(1, () => this.mood(me, 'awake')); } }
    else { if (this.drips.wet(F.tip)) { F.out('drop'); usfx('fizz', { v: .8 }); this.mood(me, 'startled'); me.a.hit({ bob: .8 }); this.later(1.2, () => this.mood(me, 'awake')); } else for (const q of T_.L) { const d = Math.hypot(q.x - p.x, q.z - p.z); if (d < 6.2 && Math.abs(q.y - p.y) < 6) { if (q.on) { if (k === 2) this.last_ = q; } else { q.on = 1; q.at = 0; usfx('light', { v: .5 }); } } } }
    if (k === 2) { if (onCamp(p, 3)) return this.scene(ACT.cake(this), 'cake'); if (this.stalk.tick(dt)) return this.scene(ACT.gulp(this), 'gulp'); }
    if (k === 3) { const c = this.cast.croc, d = Math.min(flat(p, c.leak), flat(p, c.snout) + 6, flat(p, c.p)); if (F.lit && d < 30) can.push(['wax', 'candle', () => c.leak.setY(c.leak.y + 5), 1, () => this.scene(ACT.wax(this), 'wax')]); H_.bubble('w', !F.lit || d >= 30 ? 'leak' : null, () => c.leak.setY(c.leak.y + 5), { edge: true }); }
    if (k === 4) { if (this.wheel.lift >= 1) return this.scene(ACT.gate(this), 'gate'); if (this.wheel.hot) this.pushed = 1; H_.bubble('w', this.pushed ? null : 'wheel', () => W_(WHEEL, 7), { edge: true }); }
    if (k === 5) { if (!this.chase) { if (p.x < -330) return this.scene(ACT.glug(this), 'glug'); } else { const s = this.along(), f = this.flood, gap = s - f.s - 13; f.v = clamp(33 + (gap - 42) * .22, 25, 45); if (gap < 9) return this.scene(ACT.wash(this), 'wash'); if (s > this.end_s - 96) return this.scene(ACT.plug(this), 'plug'); this.wet_(dt, gap, s); this.ahead_(dt, s); } }
    // the end, as long as there is nothing behind it: evening light, and the tracks go on off the paper
    if (k > 5 && p.x < -950) { if (!this.done_ && !this.trip.gates(this.id).some(g => g[0].id === 'pipe')) { this.done_ = true; return this.big({ x: -900, z: 22, yaw: PI, way: [[-880, -22], [-1000, -22], [-1120, -14]] }); } } else if (p.x > -900) this.done_ = false;
    if (k > 2) this.folk_(dt, p); super.think(dt, can);
  }
  // the closer it comes, the more of it is there already
  wet_(dt, gap, s) { const c = this.me.c, n = clamp(1.3 - gap / 60, 0, 1.2); if (Math.random() < dt * 30 * n) { const q = this.flood.at(s - 6 - Math.random() * 6), a = (Math.random() - .5) * 7; this.sess.dust.add(q.p.x + q.r.x * a, q.p.y + .6, q.p.z + q.r.z * a, q.t.x * 52, 3 + Math.random() * 4, q.t.z * 52, .06 + Math.random() * .08, .6, [.9, .74, .52], .8, 1); } if ((this.shT = (this.shT || 0) - dt) < 0 && gap < 46) { this.shT = .10; this.sess.cam.shake = Math.max(this.sess.cam.shake || 0, .10 * n); } if ((this.eyT = (this.eyT || 0) - dt) < 0) { this.eyT = 2.2; if (gap < 30) { this.honk(this.me, .7); this.mood(this.me, 'startled'); } } }
  ahead_(dt, s) { const T_ = this.sess.w.track, g = T_.at(s + 16).p; this.goal = [g.x, g.z]; if ((this.gT = (this.gT || 0) - dt) > 0) return; this.gT = .10; this.run = ((this.run || 0) + 2.2) % 34; const q = T_.at(s + 8 + this.run).p; this.glint(V(q.x, q.y + .3, q.z), [.9, 2.6, 2.1], 1); }
  // what the others do while you drive about
  folk_(dt, p) {
    const c = this.cast, k = this.k; for (const n of ['sock', 'duck', 'teddy', 'knight']) { const o = c[n], d = flat(o.p, p); if (d < 60 && o.look && Math.abs(o.look(V(p.x, p.y + 1, p.z), .8)) > 1.5) o.face(p); if (this.k > 5 && d < 40 && Math.random() < dt * .25) { o.jump ? o.jump(2) : o.hit({ sq: 4 }); usfx('peep', { ...this.near(o.p), v: .4 }); } }
    if (c.croc.there && !this.surf) { c.croc.watch(V(p.x, p.y + 1, p.z)); if (k === 6 && flat(c.croc.p, p) > 150 && c.croc.v < .1) c.croc.set({ lid: .6 }); else c.croc.set({ lid: k === 3 ? .42 : .1 }); }
  }
  toot() { const S = this.sess, c = this.cast.croc; if (this.mode === 'roam' && !(S.hornT > S.t - .35)) { const d = flat(c.p, this.me.v.mid); if (this.k === 2 && d < 100 && inHall(this.me.v.mid)) this.stalk.boo(); else if (!this.can && this.k > 3 && c.there && d < 60) this.later(.5, () => { c.hit({ sq: 5 }); c.wag = 1; usfx('squeak', { ...this.near(c.p), v: 1 }); }); } super.toot(); }
  marks() { const k = this.k, a = (n, p) => [n, p.x, p.z]; return k === 1 ? [a('candle', this.teas.L[0])] : k === 2 ? [a('what', P(-200, 127))] : k === 3 ? [a(this.flame.lit ? 'leak' : 'candle', this.flame.lit ? this.cast.croc.p : this.teas.near(P(-224, 94))[0] || this.teas.L[0])] : k === 4 ? [a('wheel', WHEEL)] : k > 4 ? [a('friend', GATE)] : []; }
  outside() { return false; }
  face(o, dt) { super.face(o, dt); if (o === this.me) o.v.lamps = this.k ? 0 : this.beam * (this.mode === 'away' ? .5 : 1); }
  // ---- every picture
  live(dt) {
    if (!this.cast || !this.cast.croc) return; if (this.paused) dt = 0; const k = this.k, S = this.sess, me = S.me, p = me.v.mid, c = this.cast.croc, U = this.core.U; for (const i of [this.candle, this.cap, this.key]) i.tick(dt); this.teas.tick(dt); this.drips.tick(dt, p, d => { const n = this.near(V(d.x, d.f, d.z)); usfx('plop', { ...n, v: (n.v ?? .5) * .16, k: 1, wet: .8 }); }); this.flame.tick(dt, this.gain_ || 1); this.wheel.tick(dt); U.uMist.value = .035; U.uHall.value = this.teas.glow;
    { const l = 1 - clamp(Math.max(this.teas.k * 3, this.flame.k, this.beam), 0, 1); this.eyes_ = lerp(this.eyes_ ?? l, l, 1 - Math.exp(-dt * (l > (this.eyes_ ?? 0) ? .9 : 5))); DAY.look_.ex = 1.25 * (1 + 1.5 * this.eyes_); }   // an eye gets used to the dark
    if (this.k === 4 && this.mode === 'roam') this.help_(dt); if (this.surf) this.ride_(dt); this.flood.tick(dt); for (const n in this.cast) { const o = this.cast[n]; if (o.there !== false) { const f = this.far(o.p); o.on = f < 2 || n === 'croc' && this.mode !== 'roam'; if (o.on || o.v > .1 || o.busy) o.act(dt); } } this.shut && this.shut.live(dt, p); if (this.glide && this.mode !== 'away') { const g = this.glide, no = !k || flat(p, WARM) < 44; if (no && g.on) g.shut(false); if (!no || g.k > 0) g.tick(dt); } this.wax.tick(dt); this.doll.tick(); if (dt) this.block();
    if (dt && this.k < 3 && this.mode === 'roam') this.peek_(p); if (this.mode === 'away' && this.plugged && (this.gone += dt) > 20 && flat(p, c.p) > 160) this.free_croc();
    // what one hears
    if (this.mode === 'away') return; const w = this.near(V(120, 10, 164)), l = this.near(c.leak); loop('hall', .5); loop('fall', clamp(w.v * 1.6, 0, .8), w.pan); loop('leak', this.hiss * clamp(l.v * 1.8, 0, 1), l.pan, 1 + .05 * Math.sin(S.t * 5)); if (this.hiss && Math.random() < dt * 22 * this.hiss) { const q = c.leak; S.dust.add(q.x, q.y, q.z, (Math.random() - .5) * .8, 3.5 + Math.random() * 3, (Math.random() - .5) * .8, .10, .5, [.30, .24, .17], .35, 0, 2.6); }
    if (dt && (this.dropT = (this.dropT ?? 3) - dt) < 0) { this.dropT = 2 + Math.random() * 6; sfx('drip', { v: .10 + Math.random() * .12, pan: Math.random() * 2 - 1, wet: 1 }); }
  }
  free_croc() { this.plugged = 0; this.surf = null; this.flood.stop(); const c = this.cast.croc; c.floor = 0; c.set({ lift: 0, pitch: 0, roll: 0, puff: 0 }); c.place(BED, BED.yaw); c.a.snap(); }
  // somebody small pushes at the bar across from yours
  help_(dt) { const t = this.cast.teddy, w = this.wheel, i = w.on === null ? 2 : (w.on + 2) % 4, q = w.spot(i, 15.5, (w.side || 1) * 3.4); t.floor = undefined; t.p.set(q.x, q.y, q.z); t.dir = t.want = q.yaw; t.stood = 1; if (w.hot || w.w > .1) { t.v = w.w * 17; t.pose('give', { ru: 1.5, lu: 1.5 }); t.set({ sit: 0, lean: .5 }); } else { t.v = 0; t.set({ sit: 0, lean: .1 }); t.pose('give', { ru: 1.5, lu: 1.5 }); } }
  // there comes a light
  peek_(p) { const c = this.cast, d = flat(p, SEAT.camp.teddy), a = d < 100 && this.flame.lit; if (a === this.pk) return; this.pk = a; c.teddy.pose(a ? 'eyes' : 'rest'); for (const n of SMALL) c[n].face(a ? p : this.muffin); }
}
const W_ = (p, h) => V(p.x, p.y + h, p.z);
