// A toy that helps: looks for something nobody is after, fetches it, brings it, catches what is thrown, and throws it on when a friend is much closer.
import { V, add, sub, dot, len, clamp, rng } from './math.js'; import { HOME, CAR, FLY, LOOSE, IN, VAC, PARTY } from './party.js';
const hd = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
// the ways through the room, worked out a bite at a time and kept
export class Ways {
  constructor(G) { this.G = G; this.ver = G.ver; this.F = new Map(); this.q = []; }
  to(node) { if (Array.isArray(node)) { node.key ??= 'g' + node.join(); } const key = node.key ?? node; let f = this.F.get(key); if (!f) { f = { D: null, n: node, g: this.G.fieldBit(node) }; this.F.set(key, f); this.q.push(f); if (this.F.size > 40) { for (const k of this.F.keys()) if (typeof k === 'number') { this.F.delete(k); break; } } } return f.D; }
  // the room has changed: every way is worked out anew, and the old one holds until then
  renew() { this.ver = this.G.ver; this.q = []; for (const [, f] of this.F) { f.g = this.G.fieldBit(f.n); this.q.push(f); } }
  tick() { if (this.G.ver !== this.ver) this.renew(); const f = this.q[0]; if (!f) return; const r = f.g.next(); if (r.done) { f.D = r.value; f.g = null; this.q.shift(); } }
  all() { while (this.q.length) this.tick(); }
}
export class Mate {
  constructor(c, party, ways, seed = 1, skill = 1) { Object.assign(this, { c, P: party, W: ways, G: party.ground, r: rng(seed * 91 + c.id * 17 + 5), skill }); this.pause = skill >= 1 ? 0 : 26 * (1 - skill) + 6 * this.r(); this.job = null; this.next = 0; this.back = 0; this.slow = 0; this.throwAt = 0; this.path = []; this.pt = 0; }
  // from: another mate's job must not be taken, and what a person is driving towards is left to them
  choose() {
    const { P, c, G } = this, me = G.near(c.p, 60, 3), has = P.has(c), others = P.w.cars.filter(o => o !== c && o.p); if (has) return { k: 'bring', n: P.goal, it: has };
    const inc = P.list().find(i => i.st === FLY && i.to === c.id); if (inc) return { k: 'catch', it: inc, n: G.near(inc.f.b, 4, 3) }; if (me < 0) return null;
    let best = null, bs = 1e9; const cost = n => { const D = this.W.to(n); return D ? D[me] : 700; }, rival = (n, p) => { let m = 0; for (const o of others) { if (P.has(o)) continue; const jb = o.mate && o.mate.job; if (jb && jb.n === n) m += 420; else if (!o.mate && o.p && hd(o.p, p) < 45 && o.v && dot(o.v, sub(p, o.p)) > 0) m += 300; } return m; };
    for (const i of P.list()) { let n, p, w = 0; if (i.st === HOME) { if (P.t < i.at - 3 || P.offer(i.k) && P.offer(i.k) !== i) continue; n = P.P.src[i.k].n; p = P.P.src[i.k].h; } else if (i.st === LOOSE) { p = i.p; n = G.near(p, 3, 3); w = i.part ? 160 : -60; } else continue; if (n < 0) continue; const s = cost(n) + rival(n, p) + w + (this.job && this.job.it === i ? -90 : 0); if (s < bs) { bs = s; best = { k: 'fetch', it: i, n, p }; } }
    const v = P.vac; if (v && v.full && P.t > v.wake) { const n = G.near(V(v.x, 0, v.z), 2, 4), s = 120 + (others.some(o => o.mate && o.mate.job && o.mate.job.k === 'ram') ? 900 : 0); if (n >= 0 && s < bs) return { k: 'ram', n, p: V(v.x, 0, v.z) }; }
    if (!best) { const o = others.find(q => P.has(q)); best = { k: 'wait', n: P.goal }; void o; } return best;
  }
  think(dt, go) {
    const { P, c, G } = this, I = c.input, t = P.t; I.steer = 0; I.drift = false; if (!go || P.phase !== 'go') { I.gas = 0; I.brake = Math.abs(c.speed) > 1 ? 1 : 0; return; }
    // after every round trip the spring is down: it stands by the tray while the clown winds it up again. So toys help, but they do not do the night's work for you
    const had = this.held_; this.held_ = P.has(c)?.id || 0; if (had && !this.held_ && P.items.get(had)?.st === IN) { this.rest = t + this.pause; const L = P.P.park; this.park = this.pause ? { k: 'park', n: G.near(V(...L[c.id % L.length]), 3, 3), p: V(...L[c.id % L.length]), t: t + 7 } : null; }
    if (this.rest > t && this.park && (t > this.park.t || hd(c.p, this.park.p) < 6)) this.park = null; if (this.rest > t && !this.park) { I.gas = 0; I.brake = c.speed > .5 ? 1 : 0; return; }
    const old = this.job && this.job.it; if (this.job && this.job.k === 'park' && !(this.park && this.rest > t)) { this.job = null; this.next = 0; } if (this.park && this.rest > t) this.job = this.park; else if (t >= this.next || old && (P.items.get(old.id) !== old || !{ fetch: [HOME, LOOSE], bring: [CAR], catch: [FLY] }[this.job.k].includes(old.st))) { this.next = t + .4 + this.r() * .3; this.job = this.choose(); } const j = this.job; if (!j) { I.gas = 0; return; }
    if (j.k === 'bring' && t > this.throwAt) { this.throwAt = t + .5; this.pass(); }
    if (this.back > 0) {   // backwards, the tail away from where it wants to go, until the nose points there
      this.back -= dt; I.gas = 0; I.brake = c.speed < -9 ? 0 : 1; I.steer = this.turn; const p = this.path[Math.min(3, this.path.length - 1)], q = p ? Math.atan2(dot(sub(p.p, c.p), c.r), dot(sub(p.p, c.p), c.f)) : 0; this.bt += dt; if (this.bt > .35 && Math.abs(q) < .4 || this.bt > .45 && c.speed > -1 && this.wall(-1)) this.back = 0; if (this.back <= 0) { I.brake = 0; this.wait_ = .9; } return;
    } this.wait_ = Math.max(0, (this.wait_ || 0) - dt); if (j.k === 'wait') { if (hd(c.p, P.P.party) < 30) { I.gas = 0; I.brake = c.speed > 1 ? 1 : 0; return; } }
    // over an edge: once it is lined up it goes through with it
    if (this.leap) { const L = this.leap, a = Math.atan2(dot(sub(L.p, c.p), c.r), dot(sub(L.p, c.p), c.f)); L.t -= dt; L.s = c.speed < 3 && c.ground > 1 ? L.s + dt : 0; if (L.s > .7) this.noleap = t + 4; if (L.t < 0 || L.s > .7 || c.p.y < L.p.y + 4 && c.ground > 1 || Math.abs(a) > 1.2 && c.ground > 1) this.leap = null; else { I.steer = clamp(a * 2.6, -1, 1); I.gas = c.speed < 30 ? 1 : .3; I.brake = 0; return; } }
    // the way, a few steps ahead
    this.pt -= dt; if (this.pt <= 0 || !this.path.length) { this.pt = .1; const D = this.W.to(j.n), a = G.near(c.p, 3, 3); if (!D) { I.gas = 0; I.brake = c.speed > 4 ? 1 : 0; return; } if (a >= 0) this.path = G.way(D, a, 60); } let W = this.path; if (!W.length) { if (j.p) W = [{ p: j.p }]; else { I.gas = .3; return; } }
    { const i = W.findIndex(q => q.hop); if (i >= 0 && i < 3) { const p = W[i].p, a = Math.atan2(dot(sub(p, c.p), c.r), dot(sub(p, c.p), c.f)); if (Math.abs(a) < .45 && !(this.noleap > t) && this.open(p)) this.leap = { p, t: 3, s: 0 }; } }
    const hop = W.findIndex(q => q.hop), upto = l => { let s = 0, b = c.p; for (const q of W) { s += hd(q.p, b); b = q.p; if (s >= l) return q.p; } return j.p && W.length && hd(W[W.length - 1].p, j.p) < 5 ? j.p : b; }, sp = Math.max(0, c.speed), ang = p => { const x = dot(sub(p, c.p), c.f), z = dot(sub(p, c.p), c.r); return Math.atan2(z, x); };
    const near = upto(6 + sp * .22), far = upto(16 + sp * .5), a1 = ang(near), a2 = ang(far), here = G.near(c.p, 3, 2), room = here >= 0 ? G.room[here] : 9; let v = 44 * this.skill - Math.max(Math.abs(a1) * 26, Math.abs(a2) * 21); if (room < 4) v = Math.min(v, 27); if (hop >= 0 && hop < 9) v = Math.min(v, Math.abs(a1) < .5 ? 24 : 11); const it = P.has(c); if (it && it.k === 'cups') v = Math.min(v, 34 - Math.abs(a2) * 14, 24 + 40 / it.n); if (j.k === 'ram') v = 44; if (j.k === 'fetch' && j.it.st === LOOSE && hd(c.p, j.it.p) < 14) v = Math.min(v, 16 + hd(c.p, j.it.p)); if (j.k === 'catch') { const d = hd(c.p, j.it.f.b); v = d < 5 ? 0 : Math.min(v, d * 2.2); } v = Math.max(v, j.k === 'catch' ? 0 : 9);
    let dodge = 0; for (const o of P.w.cars) if (o !== c && o.p) { const d = sub(o.p, c.p), x = dot(d, c.f), z = dot(d, c.r); if (x > 0 && x < 7 + sp * .3 && Math.abs(z) < 2.6 && Math.abs(d.y) < 2) { const face = o.f && dot(o.f, c.f) < 0, slow = dot(o.v, c.f) < sp - 2; if (slow) { dodge += face ? 1 : z > 0 ? -1 : 1; if (x < 5.5 && !face) v = Math.min(v, Math.max(6, dot(o.v, c.f) + 3)); } } }   // everybody keeps to the right of whoever comes the other way
    I.steer = clamp(a1 * 2.6 + clamp(dodge, -1, 1) * .55, -1, 1); const e = v - sp; I.gas = e > 0 ? clamp(e / 5 + .25, 0, 1) : 0; I.brake = e < -5 ? clamp(-e / 14, 0, 1) : 0; const dn = hd(near, c.p); if (this.wait_ > 0) { /* it has only just been backwards */ } else if (sp < 14 && Math.abs(a1) > .5 && dn < 13 && dn / (2 * Math.abs(Math.sin(Math.min(1.57, Math.abs(a1))))) < 6.2 || Math.abs(a1) > 2.3 && sp < 10) this.reverse(a1);   // too close to turn onto it: back off first
    // nothing moves: back a little and try again
    if (Math.abs(c.speed) < 2 && I.gas > .2) { this.slow += dt; if (this.slow > .35) { this.slow = 0; this.reverse(Math.abs(a1) > .3 ? a1 : this.r() - .5, 1.3); } } else if (sp < 12 && Math.abs(a1) > .5 && this.wall(1)) this.reverse(a1); else this.slow = Math.max(0, this.slow - dt * 2);
  }
  // nothing in the way between here and the edge, for the whole width of the car
  open(p) { const c = this.c, R = this.P.w.R, d = V(p.x - c.p.x, 0, p.z - c.p.z), l = Math.hypot(d.x, d.z) || 1, u = V(d.x / l, 0, d.z / l); for (const s of [-1.1, 0, 1.1]) for (const h of [-.1, .6]) if (this.P.w.w.castRay(new R.Ray(V(c.p.x - u.z * s, c.p.y + h, c.p.z + u.x * s), u), Math.min(l, 20), true, undefined, 0x10004)) return false; return true; }
  reverse(a, t = 1.5 + Math.max(0, Math.abs(a) - 1) * .6) { this.back = t; this.bt = 0; this.turn = -Math.sign(a || 1); if (this.P.t - (this.rv0 || -99) > 9) { this.rv0 = this.P.t; this.rvn = 0; } if (++this.rvn < 4) { this.c.at = null; this.c.stuck = 0; } }   // turning round takes a moment, and is not being stuck
  wall(s) { const c = this.c, R = this.P.w.R; return !!this.P.w.w.castRay(new R.Ray(add(c.p, c.f, s * 1.9), V(c.f.x * s, c.f.y * s + .1, c.f.z * s)), 1.6, true, undefined, 0x10004); }
  // is a friend with free hands so much nearer that throwing is worth it?
  pass() { const { P, c, G } = this, D = this.W.to(P.goal); if (!D) return; const q = P.aim(c); if (!q) return; const a = G.near(c.p, 3, 3); if (a < 0) return; if (q.to === PARTY) { if (D[a] > 30) P.throw(c); return; } const o = P.w.cars.find(k => k.id === q.to), b = o && o.p ? G.near(o.p, 3, 3) : -1; if (b < 0) return; if (o.mate && o.mate.job && o.mate.job.k === 'fetch' && D[a] - D[b] < 420) return; if (D[a] - D[b] > 210) P.throw(c); }
}
void add; void len; void IN; void VAC;
