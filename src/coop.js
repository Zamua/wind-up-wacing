// One night of getting the surprise party ready, for one to four toys. The world, the picture and the cars are those of a race (session.js); what is asked of them is not.
import * as T from 'three'; import { Session } from './session.js'; import { Roam } from './sim/roam.js'; import { Party, PLACES, furnish } from './sim/party.js'; import { Mate, Ways } from './sim/mate.js'; import { gsfx } from './giftsound.js'; import { PartyView } from './gfx/party.js'; import { V, clamp } from './sim/math.js'; import { sfx } from './audio.js'; import { DT } from './sim/world.js';
const v3 = p => new T.Vector3(p.x, p.y, p.z), SONG = [1, 2, 4, 4];   // how many lines of the birthday song the box still has in it, by stars
const HELPERS = ['biscuit', 'picnic', 'sundae', 'zip', 'nickel', 'dozer', 'midnight', 'captain'], NAME = { captain: 'Captain', biscuit: 'Biscuit', midnight: 'Midnight', picnic: 'Picnic', dozer: 'Dozer', sundae: 'Sundae', zip: 'Zip', nickel: 'Nickel' };
// who comes along: everybody in the lobby, and toys to make it three
export function night(n, hum, seed) { const L = HELPERS.filter(k => !hum.some(h => h.kind === k)), ents = [...hum]; for (let i = 0; ents.length < 3; i++) { const k = L.splice((seed + i * 5) % L.length, 1)[0]; ents.push({ id: 'b-' + k, name: NAME[k], kind: k, bot: 1, skill: .62 }); } return { mode: 'surprise', n, room: 'kitchen', laps: 1, ents: ents.map((e, i) => ({ ...e, slot: i })), seed, pieces: [], pts: {}, deal: {}, box: false, last: true }; }
export class Coop extends Session {
  constructor(core, kit, room, assets, o) { super(core, kit, room, assets, { ...o, free: true, hasKey: true, ghost: null, pieces: [], record: false }); this.tex_ = assets.tex; this.begin(); }
  begin() {
    const o = this.o, P0 = PLACES[this.room], w = this.w; furnish(w, this.room); this.roam = new Roam(w, { from: P0.from.map(p => V(...p)), off: P0.off }); this.party = new Party(w, { room: this.room, seed: o.seed, team: this.cars.length, auth: o.auth ? o.auth() : true, send: q => o.wish && o.wish(q) }); this.roam.ticks.push(dt => this.party.tick(dt)); this.ways = new Ways(this.roam.ground); for (const k in P0.src) this.ways.to(P0.src[k].n); this.ways.to(this.party.goal); this.ways.all();
    for (const c of this.cars) if (c.e.bot && !c.e.remote) this.helper(c); this.warm(); this.gv = new PartyView(this, this.tex_); this.aimT = 0;
  }
  helper(o) { o.bot = o.c.mate = new Mate(o.c, this.party, this.ways, this.o.seed || 1, o.e.skill ?? .7); }
  enter(e, i) { const b = e.bot; e.bot = 0; const o = super.enter(e, i); e.bot = b; return o; }
  warm() { if (!this.party) return super.warm(); const S = PLACES[this.room].start; for (const o of this.cars) { const s = S[o.slot % S.length]; o.c.place(V(s[0], s[1], s[2]), V(s[3], 0, s[4])); o.c.idx = -1; o.c.on_ = 99; o.c.home1 = o.c.home2 = { p: V(s[0], s[1], s[2]), f: V(s[3], 0, s[4]) }; o.p0 = v3(o.c.p); o.q0 = { ...o.c.q }; o.p1 = v3(o.c.p); o.q1 = { ...o.c.q }; o.v.pose(o.p0, o.q0, null, 0); } }
  takeover(o) { super.takeover(o); this.helper(o); }
  giveback(o) { super.giveback(o); o.c.mate = null; }
  order() { this.rank = this.cars; } laps_() { }
  sim(dt, inp) { if (this.phase === 'race' && !this.told) { this.told = true; if (this.party.auth && this.party.phase === 'wait') this.party.begin(); } this.party.auth = this.o.auth ? this.o.auth() : true; this.ways.tick(); super.sim(dt, inp); }
  // toys must not be seen moving: when the door opens everybody stands still
  use() { if (!this.me || this.phase !== 'race' || this.party.phase !== 'go') return; const c = this.me.c; if (!this.party.has(c)) return; this.party.throw(c); }
  horn() { if (this.me && this.party) this.party.ask(['horn', this.me.c.id]); }
  // whom would a throw reach right now? Asked a few times a second, for the mark over their head
  frame(dt, inp, paused) {
    { const it = this.follow && this.party.has(this.follow.c); this.tall = it ? { cake: 1, cups: 1.15, gift: .9, balloon: .3 }[it.k] : 0; }
    if (!paused && this.me && (this.aimT -= dt) < 0) { this.aimT = .12; const c = this.me.c; this.aim = c.p && this.party.phase === 'go' && this.party.has(c) ? this.party.aim(c) : null; } super.frame(dt, inp, paused); if (!paused) this.ending(dt);
  }
  ending(dt) {
    const P = this.party; if (P.phase !== 'end') return; const t = P.t - P.tEnd; if (!this.last_) { this.last_ = true; this.shot = this.outro(); this.stepN = 0; } const S = [[2.2, 'step', .4], [2.8, 'step', .6], [3.4, 'step', .8], [3.9, 'creak', .9], [4.3, 'switch', 1], [4.9, 'bday', .9]]; while (this.stepN < S.length && t > S[this.stepN][0]) { const [, n, v] = S[this.stepN++]; if (!this.mute) n === 'bday' ? gsfx(n, { v, wet: .45, lines: SONG[P.stars || 0] }) : sfx(n, { v, wet: .5 }); if (n === 'creak') this.gv.frozen = true; }
    this.hall += ((t > 4.3 ? 1 : 0) - this.hall) * (1 - Math.exp(-dt * 5)); if (t > 3.2) for (const o of this.cars) if (!o.e.remote) { o.c.input.gas = 0; const v = o.c.body.linvel(); if (o.c.ground > 1) o.c.body.setLinvel({ x: v.x * .94, y: v.y, z: v.z * .94 }, true); }
  }
  hallSim() { }
  // round the tray while the door opens. Once the last page is up the tray stands to the right of it, and the camera only sways
  outro() { let t = 0, q = 0; const at = this.gv.at.clone().setY(this.gv.at.y + 4.6), to = v3(at), L = this.long(); return (dt, C, K) => { t += dt; q += ((t > L ? 1 : 0) - q) * (1 - Math.exp(-dt * 2)); const k = Math.min(1, t / 9), a = .55 + .4 * Math.cos(t * .16), r = 27 - k * 5 + q * 5, x = Math.cos(a), z = Math.sin(a); C.position.set(at.x + x * r, at.y + 6.5 - k * 2.4 + q * 2, at.z + z * r); C.up.set(0, 1, 0); to.set(at.x - z * 6 * q, at.y - 3.4 * q, at.z + x * 6 * q); C.lookAt(to); C.fov = 48; C.updateProjectionMatrix(); C.updateMatrixWorld(); K.foc = r; }; }
  // before the night: the tray on the table with only a clown on it, then you
  intro(len) {
    let t = 0; const at = v3(PLACES[this.room].party), me = (this.me || this.cars[0]).c, p = v3(me.p), f = v3(me.f); return (dt, C, K) => { t += dt; C.up.set(0, 1, 0); if (t < len * .55) { const k = t / (len * .55), a = -.5 + k * .45, r = 34 - k * 12; C.position.set(at.x + Math.cos(a) * r, at.y + 13 - k * 6, at.z + Math.sin(a) * r); C.lookAt(at.x, at.y + 3.5, at.z); C.fov = 50; K.foc = r; } else { const k = clamp((t - len * .55) / (len * .45), 0, 1), q = k * k * (3 - 2 * k); C.position.copy(p).addScaledVector(f, 9 - q * 15.4); C.position.y += 2.2 + Math.sin(q * 3.14) * 4; C.position.addScaledVector(new T.Vector3(-f.z, 0, f.x), Math.sin(q * 3.14) * 6); C.lookAt(p.x + f.x * q * 4, p.y + 1, p.z + f.z * q * 4); C.fov = 56; K.foc = 9; } C.updateProjectionMatrix(); C.updateMatrixWorld(); };
  }
  // ---- between the machines
  wish(id, q) { if (!Array.isArray(q)) return; const by = q[1] === 'ram' || q[1] === 'horn' ? q[2] : q[3], o = this.cars.find(c => c.c.id === by); if (o && o.e.id === id) this.party.told(id, q); }   // a player speaks for their own car only
  spread(net) {
    const P = this.party, k = P.phase + P.wave + P.list().map(i => `${i.id}.${i.st}.${i.by}.${i.n}`).join() + Object.values(P.last).join(), ch = k !== this.sk; this.sk = k; this.sn = (this.sn | 0) + 1; for (const [id, p] of net.peers) { const m = () => ['cs', P.snap(P.last[id] || 0)]; if (ch || this.sn % 40 === 0 || !p.st && this.sn % 5 === 0) net.send(id, m()); else if (p.st && this.sn % 2 === 0) net.state_(id, m()); }
  }
  heat() { const P = this.party; return P.phase !== 'go' ? 0 : P.left() < 35 ? .85 : .15 + .15 * Math.max(0, P.wave); }
  over() { const P = this.party; return P.phase === 'end' && P.t - P.tEnd > this.long(); }
  long() { return Math.max(8.5, 5.6 + SONG[this.party.stars || 0] * 1.8); }
  result() { const P = this.party, by = this.cars.map(() => []); for (const i of P.list()) if (i.st === 4 && !i.part) { const j = this.cars.findIndex(c => c.c.id === i.by); if (j >= 0) by[j].push(['cake', 'cups', 'gift', 'balloon'].indexOf(i.k)); } return { coop: 1, last: true, stars: P.stars, got: P.got(), total: P.total, by }; }
}
void DT;
