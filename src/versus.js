// A round of a party game: the same cars, pictures and cameras as a race, other rules (src/sim/versus.js). What the glass shows is in versusui.js.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { Session } from './session.js'; import { Versus, VS, tints } from './sim/versus.js'; import { VersusBot } from './sim/versusbot.js'; import { V } from './sim/math.js'; import { VersusView } from './gfx/versus.js'; import { hud } from './versusui.js'; import { sfx } from './audio.js'; import { gsfx } from './giftsound.js'; import { vsfx } from './versussound.js'; import { rumble } from './input.js'; import { net } from './net.js'; import { save } from './save.js';
const v3 = v => new T.Vector3(v.x, v.y, v.z), EX = { ptable: 1.6, ptown: 2.3, ppaint: 1.9 }, clamp = (x, a, b) => Math.min(b, Math.max(a, x)); export const ORDER = ['sumo', 'potato', 'paint'], NEED = 3; let king = null;   // who won the last party keeps the crown on in the next one
export class VersusSession extends Session {
  constructor(core, kit, room, assets, o) {   // o.vs: { game, need, fresh }, o.wins: candles by id
    super(core, kit, room, assets, { ...o, free: true, hasKey: true, laps: 1, ghost: null, record: false, pieces: [] }); this.hud = hud; this.wins = { ...o.wins }; this.need = o.vs.need; this.introT = o.vs.fresh ? 5.6 : 2.6; this.tint = tints(this.cars.map(c => c.e.kind)); this.camB = [[8.0, 3.9, 5.2, .7], [5.6, 2.3, 5, .8], [-.6, .55, 9, .5]];
    this.P = new Versus(this.w, o.vs.game, this.cars.map(c => c.c), { seed: o.seed, auth: o.auth, tell: o.tell, idle: () => !this.cars.some(q => !q.e.bot && !q.c.v_.out) }); this.vv = new VersusView(this); this.cars.forEach((c, i) => { if (c.bot) c.bot = this.driver(c, i); }); this.warm(); this.order(); { const k = this.cars.find(q => q.e.id === o.vs.king); if (k) this.vv.crown(k); }
  }
  driver(o, i) { return new VersusBot(o.c, this.P, o.e.skill ?? .95, (this.o.seed || 1) * 31 + i); }
  takeover(o) { super.takeover(o); o.bot = this.driver(o, o.idx); }
  recv(o, m, lat) { o.c.nv = V(m[7], m[8], m[9]); super.recv(o, m, lat); }
  warm() { if (!this.P) return super.warm(); this.P.line(); for (const o of this.cars) { const c = o.c; c.read(); o.p0 = v3(c.p); o.p1 = null; o.q0 = { ...c.q }; o.v.pose(o.p0, o.q0, null, 0); } }
  order() { if (!this.P) return super.order(); this.rank = this.P.rank().map(c => this.of(c)); this.rank.forEach((o, i) => o.pos = i + 1); }
  of(c) { return this.cars[c.id]; } laps_() { } hallSim() { this.hall = 0; } finish() { }
  // a guest may only speak for their own car
  owns(id, e) { if (!Array.isArray(e)) return false; const me = i => { const o = this.cars[i]; return !!o && o.e.id === id; }; return e[0] === 'ram' || e[0] === 'touch' ? me(e[1]) || me(e[2]) : e[0] === 'fell' || e[0] === 'shove' ? me(e[1]) : false; }
  asked(e) { if (e[0] === 'touch') { this.P.asked(e); return false; } this.P.heard(e); return true; }
  result() { const win = this.P.over.win.map(i => this.cars[i].e.id), pts = { ...this.wins }; for (const id of win) pts[id] = (pts[id] || 0) + 1; const last = Math.max(0, ...Object.values(pts)) >= this.need; if (last) king = win[0]; return { L: this.P.rank().map(c => ({ i: c.id })), win, pts, last }; }
  sim(dt, inp) {
    super.sim(dt, inp); const P = this.P; if (this.phase === 'race' && !this.begun) { this.begun = true; if (!P.over) P.start(); } for (const e of P.ev.splice(0)) this.happened(e);
    if (P.kind === 'potato' && P.on && !this.mute) for (const q of P.timers) { const b = Math.floor(q.t * (q.t < 5 ? 4 : 2)); if (b !== q.b) { q.b = b; const s = this.near(this.of(q.c).v.mid); sfx('tick', { ...s, v: Math.min(1, s.v * (q.c === (this.me && this.me.c) ? 1.6 : 1)), k: q.t < 5 ? 2 : b % 2 }); } }
    if (P.kind === 'paint' && P.on) { const l = Math.ceil(P.g.time - P.t); if (l <= 5 && l > 0 && l !== this.tl) { this.tl = l; sfx('count', { k: 1, v: .5 }); } }
  }
  happened([k, a, b, c]) {
    const o = a && a.v_ ? this.of(a) : null, p = b && b.v_ ? this.of(b) : null, me = this.me, at = (w, x = {}) => ({ ...this.near(w.v.mid), ...x });
    if (k === 'ram' && c > 7) {
      const m = o.v.mid.clone().lerp(p.v.mid, .5), n = this.core.qn === 'low' ? .5 : 1; for (let i = 0; i < (10 + c * 2) * n; i++) this.dust.add(m.x, m.y, m.z, (Math.random() - .5) * 26, 3 + Math.random() * 11, (Math.random() - .5) * 26, .06, .55, [6, 3.4, 1.1], 1, 1).floor = m.y - .6; for (let i = 0; i < 8; i++) { const t = i / 8 * 6.28; this.dust.add(m.x, m.y - .5, m.z, Math.cos(t) * 8, 1, Math.sin(t) * 8, .8, .6, this.dustC(p), .4, 0, 1.8); }
      if (o === me || p === me) { this.shake = Math.max(this.shake, Math.min(1, c / 18)); rumble(.8, 160); } sfx('thud', at(p, { k: Math.min(1, c / 14) })); if (this.P.kind === 'paint') vsfx('splat', at(p));
    }
    if (k === 'fell') { gsfx('spit', at(o)); this.say('vs', o === me ? ['Over the edge!', p ? `${p.e.name} pushed you` : ''] : p === me ? ['Off you go!', `You pushed ${o.e.name} off the table`] : ['', p ? `${p.e.name} pushed ${o.e.name} off the table` : `${o.e.name} drove off the table`]); this.gone(o, p); }
    if (k === 'pass' || k === 'timer') { const h = k === 'pass' ? p : o; if (k === 'pass') { gsfx('slip', at(p)); sfx('click', at(p, { k: 3 })); } if (h === me) { this.say('vs', ['You\u2019ve got it!', 'Touch somebody to get rid of it']); this.shake = .6; rumble(.8, 200); } else if (k === 'pass' && o === me) this.say('vs', ['Gone!', `${p.e.name} has it now`]); }
    if (k === 'ring') { vsfx('ring', at(o)); sfx('strike', at(o)); this.boom(o); this.say('vs', o === me ? ['Rrring!', 'You are out'] : ['', `Rrring! ${o.e.name} is out`]); this.gone(o, null); }
    if (k === 'over') { const w = a.map(c => this.of(c)), mine = w.includes(me); this.vv.bare(); for (const o of w) { this.vv.crown(o); this.confetti(o); } this.say('vs', [mine ? 'You win!' : w[0] ? `${w[0].e.name} wins!` : 'Nobody left!', '', 1]); sfx(mine ? 'win' : 'lap'); this.cut = null; if (w[0]) { this.follow = w[0]; this.shot = this.praise(w[0]); } }
  }
  // out: watch yourself go, then look at the whole field from above
  gone(o, by) { o.done = true; if (o === this.me) { rumble(1, 260); this.cut = this.t + 1.7; } else if (o === this.follow && !this.shot) { this.follow = by && !by.c.v_.out ? by : this.rank.find(q => !q.c.v_.out) || o; this.cam.init = false; } }
  boom(o) { const p = o.v.mid, n = this.core.qn === 'low' ? .5 : 1; for (let i = 0; i < 70 * n; i++) this.dust.add(p.x, p.y + 1, p.z, (Math.random() - .5) * 30, 4 + Math.random() * 16, (Math.random() - .5) * 30, .07, .8, [6, 3.2, .8], 1, 1).floor = p.y - .6; for (let i = 0; i < 50 * n; i++) this.dust.add(p.x, p.y + 1, p.z, (Math.random() - .5) * 18, 5 + Math.random() * 12, (Math.random() - .5) * 18, .2, 2, [[.9, .2, .12], [.95, .75, .2], [.95, .9, .8]][i % 3], 1, 2); for (let i = 0; i < 16; i++) { const t = i / 16 * 6.28; this.dust.add(p.x, p.y, p.z, Math.cos(t) * 12, 2, Math.sin(t) * 12, 1.2, .8, this.dustC(o), .5, 0, 2.2); } this.shake = Math.max(this.shake, Math.min(1, this.near(p).v * 2)); }
  frame(dt, inp, paused) { if (this.cut && this.t > this.cut) { this.cut = null; if (!this.shot) this.shot = this.above(); } super.frame(dt, inp, paused); if (this.vv && !paused) this.vv.frame(Math.min(dt, .1)); if (this.P) for (const o of this.cars) if (o.c.v_.out) o.done = true; }
  lights() { const L = super.lights(); return this.vv && this.vv.lamps.length ? [L[0], ...this.vv.lamps, ...L.slice(1)] : L; }
  draw(x = {}) { super.draw({ ex: EX[this.room], ...x }); }
  // ---- cameras: the field before the round, everybody from above for whoever watches, and round the winner
  look(C, K, eye, at, fov) { C.up.set(0, 1, 0); C.position.copy(eye); C.lookAt(at); C.fov = fov; C.updateProjectionMatrix(); C.updateMatrixWorld(); K.foc = eye.distanceTo(at); }
  intro(len) { let t = 0; const g = this.P.g, [cx, y, cz] = g.c, r = Math.max(...g.h), at = new T.Vector3(cx, y, cz), eye = new T.Vector3(); return (dt, C, K) => { t += dt; const k = Math.min(1, t / len), a = -2.1 + k * .9, e = Math.min(r * 1.05, 58); eye.set(cx + Math.cos(a) * e, y + r * .62 * (1 - k * .4), cz + Math.sin(a) * Math.min(e, g.h[1] + 14)); this.look(C, K, eye, at, 52); }; }
  above() {
    const g = this.P.g, [cx, y, cz] = g.c, [hx, hz] = g.h, m = new T.Vector3(cx, y, cz), eye = new T.Vector3(); let a = Math.atan2(this.cam.p.z - cz, this.cam.p.x - cx), r = 30, first = true;
    return (dt, C, K) => { const L = this.cars.filter(o => !o.c.v_.out), q = new T.Vector3(); for (const o of L) q.addScaledVector(o.v.mid, 1 / L.length); let R_ = 8; for (const o of L) R_ = Math.max(R_, o.v.mid.distanceTo(q)); if (!L.length) q.copy(m); const s = first ? 1 : 1 - Math.exp(-dt * 1.6); first = false; m.lerp(q, s); r += (R_ - r) * s; a += dt * .06; const d = clamp(r * 1.2 + 13, 24, 60); eye.set(clamp(m.x + Math.cos(a) * d * .78, cx - hx - 8, cx + hx + 8), y + d * .66, clamp(m.z + Math.sin(a) * d * .78, cz - hz - 12, cz + hz + 12)); this.look(C, K, eye, m, 50); };
  }
  trackside() { return this.above(); }
  praise(o) { let a = Math.atan2(this.cam.p.z - o.v.mid.z, this.cam.p.x - o.v.mid.x), t = 0; const m = o.v.mid.clone(), eye = new T.Vector3(), d = new T.Vector3(); return (dt, C, K) => { t += dt; a += dt * .32; m.lerp(o.v.mid, 1 - Math.exp(-dt * 7)); d.set(Math.cos(a), .42, Math.sin(a)).normalize(); const h = this.w.w.castRay(new R.Ray(m, d), 11, true, undefined, (1 << 16) | 4), l = Math.max(4.6, Math.min(9.4 - Math.min(1, t / 3) * 1.4, h ? h.timeOfImpact - .6 : 99)); eye.copy(m).addScaledVector(d, l); this.look(C, K, eye, new T.Vector3(m.x, m.y + 1.7, m.z), 46); }; }
  dispose() { hud.close(); this.vv && this.vv.dispose(); super.dispose(); }
}
// ---- the host's side: who plays the next round, and what
export function nextRound(m, KINDS, NAMES, SKILL) {
  const n = m.n + 1, set = m.set; if (!n) { m.vsBots = []; m.vsSeen = new Set(); } const hum = [{ id: m.myId, name: save.name, kind: save.car }]; if (m.online) for (const p of [...net.peers.values()].sort((a, b) => a.ord - b.ord)) hum.push({ id: p.id, name: p.name, kind: p.car }); hum.length = Math.min(8, hum.length);
  const used = new Set(hum.map(h => h.kind)), size = Math.min(8, Math.max(hum.length, set.cars || 8, 2)) - hum.length, B = m.vsBots.filter(b => !used.has(b.kind)).slice(0, size); for (const b of B) used.add(b.kind); const left = KINDS.filter(k => !used.has(k)).sort(() => Math.random() - .5); while (B.length < size) { const k = left.shift() || KINDS[Math.floor(Math.random() * 8)]; B.push({ id: 'b-' + k + (used.has(k) ? B.length : ''), name: NAMES[k], kind: k, bot: 1, skill: SKILL[set.skill ?? 1] * (.955 + Math.random() * .065) }); used.add(k); } m.vsBots = B.map(b => ({ ...b }));   // the same computer drivers all evening, for they collect candles too
  const ents = [...hum, ...B].sort(() => Math.random() - .5).map((e, i) => ({ ...e, slot: i })), game = VS[set.game] ? set.game : ORDER[n % ORDER.length], fresh = !m.vsSeen.has(game); m.vsSeen.add(game);
  return { n, room: VS[game].room, laps: 1, ents, seed: 1 + Math.floor(Math.random() * 1e6), pieces: [], pts: m.pts, deal: {}, box: false, champ: null, last: false, vs: { game, need: set.need || NEED, fresh, king } };
}
