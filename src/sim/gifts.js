// The clowns' presents: when a box springs open, who gets what, and what each thing does to a car. No three.js in here, so it also runs in node; the looks live in gfx/gifts.js.
// Everybody in a race runs these same rules. The host (or you alone) hands out the presents; whoever drives a car decides what it throws and what happens to it, and tells the others.
import { V, add, sub, mul, dot, len, norm, basis, clamp, lerp, sat, rng } from './math.js';
import SPOTS from '../spots.json' with { type: 'json' };
export const ITEMS = {   // odds: out of a hundred, for 1st | 2nd and 3rd | 4th to 6th | 7th and 8th
  marbles: { name: 'Marbles', say: 'a dozen, right behind you', odds: [50, 25, 0, 0] }, bubble: { name: 'Soap bubble', say: 'blocks the next thing that hits you', odds: [50, 20, 0, 0] }, balloon: { name: 'Balloon', say: 'one big push', odds: [0, 25, 20, 0] },
  magnet: { name: 'Magnet', say: 'drags you up to the car ahead', odds: [0, 15, 20, 0] }, band: { name: 'Rubber band', say: 'flings you past the car ahead', odds: [0, 15, 20, 0] }, sock: { name: 'Sock', say: 'over the windscreen of everyone ahead', odds: [0, 0, 15, 15] },
  balloon3: { name: 'Three balloons', say: 'three big pushes', n: 3, odds: [0, 0, 20, 35] }, vacuum: { name: 'Robot vacuum', say: 'hunts whoever is first', odds: [0, 0, 5, 20] }, train: { name: 'Express train', say: 'all aboard', odds: [0, 0, 0, 30] },
  pigeon: { name: 'Homing pigeon', say: 'knows the way to the others', odds: [0, 0, 0, 0] },   // only where there is no second lap, and only for somebody far behind: see draw
};
export const GIFTS = Object.keys(ITEMS);
export const SHUT = [3.3, 4.4, 9.5], ROLL = .95, WIND = 4.6;                    // seconds from taken to out again (soon while most of the others have yet to come by, or only the leaders would ever get any), for the wrapping to come off, and of winding with a tune before it pops
export const REACH = { band: 45, magnet: 90 }, DROP = 1.3, VAC = 4.2, FLOAT = 10, BLIND = 4.2, RIDE_T = 5, LOST = 150;   // how far things reach; seconds from throwing the socks to all of them landing; the vacuum's radius; seconds a bubble, a sock and a train last; how far behind the next car somebody has to be for the pigeon
const SOLID = (1 << 16) | 4, LOOSE = (2 << 16) | 1, CARS = (2 << 16) | 0xffff, UP = .98;
export function column(pos, n) { if (pos <= 1) return 0; const p = n >= 8 ? pos : 1 + (pos - 1) / (n - 1) * 7; return p < 3.5 ? 1 : p < 6.5 || n < 4 && pos < n ? 2 : 3; }   // which odds: the last one always counts as the last of eight
export class Gifts {
  constructor(w, o = {}) {
    this.w = w; w.gifts = this; this.seed = o.seed || 1; this.r = rng(this.seed * 31 + 7); this.t = 0; this.ev = []; this.things = []; this.boxes = []; this.id = 0; this.still = false; this.auth = o.auth || (() => true); this.send = o.send || (() => { }); this.rank = [];
    const T = w.track; for (const [s, side] of SPOTS[T.name] || []) for (const g of side ? [side] : [1, -1]) { const a = T.at(s), zb = g * (a.w / 2 + (['plastic', 'card'].includes(a.st) ? 3.2 : 2.6)), b = { i: this.boxes.length, s, side: g, twin: !side, zb, zc: side ? 0 : g * Math.min(3.2, a.w / 2 - 2.6), a, round: 0, took: -99, pend: -99, by: -1 }; b.p = add(a.p, a.r, b.zc); b.y = this.floor(s, zb, 1.6); b.at = 2.5 + this.dice(b.i, 0) * 11; this.boxes.push(b); }
    for (const b of this.boxes) { b.hop = 0; b.room = this.space(b); const p = this.stand(b), B = b.body = w.w.createRigidBody(w.R.RigidBodyDesc.kinematicPositionBased().setTranslation(p.x, p.y, p.z).setRotation(basis(b.a.t, b.a.u))), c = w.w.createCollider(w.R.ColliderDesc.cylinder(1.75, 1.85).setFriction(0).setRestitution(.1).setCollisionGroups((4 << 16) | 0xffff), B); w.surf.set(c.handle, 'wood'); }
  }
  stand(b) { return add(add(b.a.p, b.a.r, b.zb + b.side * b.hop), b.a.u, b.y + 1.8); }
  // how far a box can hop away from the road: until something stands there, or the ground ends
  space(b) { const w = this.w, o = add(add(b.a.p, b.a.r, b.zb), b.a.u, b.y + .9), h = w.w.castRay(new w.R.Ray(o, mul(b.a.r, b.side)), 5, true, undefined, SOLID); let k = Math.min(2.1, h ? h.timeOfImpact - 2 : 9); for (let x = .4; x <= k; x += .4) if (Math.abs(this.floor(b.s, b.zb + b.side * (x + 1.5), 1.6) - b.y) > .3) { k = x - .4; break; } return Math.max(0, k); }
  // a car that runs wide does not crash into a clown: the box hops out of its way, and whoever comes in too deep gets a soft push back towards the road
  aside(dt) {
    for (const b of this.boxes) {
      let want = 0; const { p, t, r, u } = b.a; for (const c of this.w.cars) {
        if (!c.p || c.ride) continue; const d = sub(c.p, p), ds = -dot(d, t), sp = Math.max(8, dot(c.v || V(), t)); if (ds < -4.3 || ds > 4.4 + sp * .2 || Math.abs(dot(d, u)) > 3.5) continue; const vr = dot(c.v || V(), r) * b.side, far = b.zb * b.side, lat = dot(d, r) * b.side, in_ = lat + clamp(vr * Math.max(0, ds - 4) / sp, -1, 3) + 1.15 - (far - 1.85); if (in_ <= 0 || lat > far + 1) continue; want = Math.max(want, in_ + .1);
        if (in_ > b.room && !c.remote) c.push(mul(r, -b.side * clamp((in_ - b.room) * 7 + vr, 0, 110 * dt)));
      }
      const to = Math.min(want, b.room), was = b.hop; if (to > .35 && b.hop < .12) this.ev.push(['hop', b.i]); b.hop += (to - b.hop) * (1 - Math.exp(-dt * (to > b.hop ? 26 : 2.6))); if (Math.abs(b.hop - was) > 1e-5) b.body.setNextKinematicTranslation(this.stand(b));
    }
  }
  dice(i, n) { return rng(this.seed * 977 + i * 131 + n * 17)(); }
  // how high the ground is there, measured from the course
  floor(s, lat, up = 2.4) { const a = this.w.track.at(s), h = this.w.w.castRay(new this.w.R.Ray(add(add(a.p, a.r, lat), a.u, 5.4), mul(a.u, -1)), 5.4 + (up === 2.4 ? .3 : 2.5), true, undefined, SOLID); return h ? Math.min(up, 5.4 - h.timeOfImpact) : 0; }
  // ---- telling each other. emit: it happens here and everywhere. on: it happened somewhere else
  emit(...e) { this.apply(e); this.send(e); }
  on(e) { if (this['do_' + e[0]]) this.apply(e, true); }
  // the host hears from somebody: true if the others should hear it too. Whoever drives a car knows best what it holds: a word may get lost when the host leaves
  asked(e) {
    if (e[0] === 'grab') { const [, i, round, k] = e, b = this.boxes[i], c = this.car(k); if (b && c && b.round === round && this.t > b.at - .6) this.give(b, c); else this.send(['no', k]); return false; }
    if (e[0] === 'use') { const c = this.car(e[1]); if (!c || !ITEMS[e[2]]) return false; } if (!['use', 'hit', 'off', 'spit', 'have'].includes(e[0])) return false; this.apply(e, true); return true;
  }
  apply(e, far) { this['do_' + e[0]](e, far); this.ev.push(e); if (this.ev.length > 60) this.ev.shift(); }
  car(i) { return this.w.cars.find(c => c.id === i); }
  // for somebody who comes late
  snap() { return { t: this.t, b: this.boxes.map(b => [b.at, b.round, b.took]), g: this.w.cars.filter(c => c.gift).map(c => [c.id, c.gift.k, c.gift.n]), r: this.w.cars.filter(c => c.ride && !c.ride.by).map(c => [c.id, c.ride.k, c.ride.t, c.ride.id]), v: this.things.filter(o => o.k === 'vacuum').map(({ id, by, prog, lat, v, ph, to, t, y }) => ({ id, by, prog, lat, v, ph, to, t, y })) }; }
  load(o) { if (!o || !o.b) return; const d = this.t - o.t; o.b.forEach(([at, round, took], i) => { const b = this.boxes[i]; if (b) Object.assign(b, { at: at + d, round, took: took + d }); }); for (const [i, k, n] of o.g || []) { const c = this.car(i); if (c && ITEMS[k]) c.gift = { k, n, at: 0 }; } for (const v of o.v || []) if (!this.things.some(x => x.id === v.id)) this.things.push({ ...v, k: 'vacuum' }); for (const [i, k, t, id] of o.r || []) { const c = this.car(i); if (c && !c.ride && c.p) { this.board(c, k); c.ride.t = t; c.ride.id = id; } } }
  // a word can get lost, above all while the host leaves and nobody has noticed yet. So everybody says again now and then how it stands: a driver what the own car holds, the host all the rest
  tell(me) { if (this.auth()) this.send(['all', { ...this.snap(), r: [] }]); else if (me) this.send(['have', me.id, me.gift ? me.gift.k : '', me.gift ? me.gift.n : 0]); }
  do_all([, o]) {
    if (!o || !Array.isArray(o.b)) return; const d = this.t - o.t, H = new Map((o.g || []).map(g => [g[0], g])), V = o.v || [];
    o.b.forEach(([at, round, took], i) => { const b = this.boxes[i]; if (b && (b.round !== round || Math.abs(at + d - b.at) > .6)) Object.assign(b, { at: at + d, round, took: took + d }); });
    for (const c of this.w.cars) { if (!c.remote) continue; const g = H.get(c.id); if (!g || !ITEMS[g[1]]) c.gift = null; else if (!c.gift || c.gift.k !== g[1]) c.gift = { k: g[1], n: g[2], at: 0 }; else c.gift.n = g[2]; }
    for (const v of V) if (v.ph === 'hunt' && !this.things.some(x => x.id === v.id)) this.things.push({ ...v, k: 'vacuum' }); for (const x of this.things) if (x.k === 'vacuum' && x.ph === 'hunt' && x.t > 2 && !V.some(v => v.id === x.id)) { x.ph = 'gone'; x.t = 0; }
  }
  // ---- handing out
  place(c) { const i = this.rank.indexOf(c); return i < 0 ? this.rank.length : i + 1; }
  busy(k) { return this.w.cars.some(c => c.gift && c.gift.k === k || c.ride && c.ride.k === k) || this.things.some(o => o.k === k); }
  draw(c) { const q = column(this.place(c), this.rank.length); let sum = 0; const L = GIFTS.map(k => { const v = ['vacuum', 'train', 'pigeon', 'sock'].includes(k) && this.busy(k) ? 0 : k === 'pigeon' ? this.alone(c) > LOST ? 70 : 0 : ITEMS[k].odds[q]; sum += v; return v; }); let x = this.r() * sum; for (let i = 0; i < L.length; i++) if ((x -= L[i]) < 0) return GIFTS[i]; return 'balloon'; }
  // how far it is to the next car ahead, on the way without a second lap
  alone(c) { const T = this.w.track; if (!T.open) return 0; const i = this.rank.indexOf(c), j = i < 0 ? null : this.rank.slice(0, i).reverse().find(o => !o.done && !(o.ride && o.ride.k === 'pigeon')); return j ? j.prog - c.prog : 0; }
  give(b, c) { this.emit('give', b.i, b.round, c.id, this.draw(c), this.shut(b, c)); }
  shut(b, c) { const n = this.rank.length, p = this.place(c); return Math.round((SHUT[p <= n * .45 ? 0 : p <= n * .8 ? 1 : 2] + this.dice(b.i, b.round + 1) * 1.6) * 10) / 10; }
  out(b) { return this.t >= b.at && b.pend < this.t - 1.5; }
  do_give([, i, round, k, item, wait]) { const b = this.boxes[i], c = this.car(k); if (b) { b.round = round + 1; b.took = b.pend > this.t - 1.5 ? b.pend : this.t; b.pend = -99; b.at = this.t + wait; b.by = k; } if (c) { c.asked = 0; if (!c.done) c.gift = { k: item, n: ITEMS[item].n || 1, at: this.t + ROLL, b: i }; } }
  do_have([, i, k, n]) { const c = this.car(i); if (!k && c && c.gift && this.t < c.gift.at + 1) return; if (c && c.remote) c.gift = c.gift && c.gift.k === k ? { ...c.gift, n: n | 0 || 1 } : ITEMS[k] ? { k, n: n | 0 || 1, at: 0 } : null; }
  do_no([, k]) { const c = this.car(k); if (c) c.asked = 0; }
  grab(c) {
    if (c.gift || c.ride || c.done || c.asked > this.t || !c.p) return; for (const b of this.boxes) { if (!this.out(b)) continue; const d = sub(c.p, b.p); if (Math.abs(dot(d, b.a.t)) > 2.8 || Math.abs(dot(d, b.a.r)) > 1.85 || Math.abs(dot(d, b.a.u) - .8) > 2.4) continue;
      if (this.auth()) this.give(b, c); else { b.pend = this.t; c.asked = this.t + 1.5; this.send(['grab', b.i, b.round, c.id]); this.ev.push(['take', b.i, c.id]); } return; }
  }
  // ---- using it. It always goes off, whenever somebody wants: at a bad moment it is wasted, but it is never kept back
  ready(c) { return c && c.gift && this.t >= c.gift.at && !c.done && !(c.ride && !c.ride.by); }
  // the next car ahead in the race, if it is near enough
  ahead(c, reach) { for (let i = this.rank.indexOf(c) - 1; i >= 0; i--) { const o = this.rank[i], d = o.prog - c.prog; if (o.done || o.ride || !o.p) continue; return d > 0 && d < reach ? o : null; } return null; }
  // on the second way, past the point where it leaves the first: nothing that runs along the course can carry or catch a car there
  off(c) { return !!c.alt && c.alt.s > this.w.fork; }
  // everybody ahead who is still racing, however far away
  over(c) { return this.rank.slice(0, Math.max(0, this.rank.indexOf(c))).filter(o => !o.done && o.p); }
  use(c) {
    if (!this.ready(c) || c.limp > 0) return false; const k = c.gift.k, up = this.over(c);   // d below 0: wasted. -1: nobody there for it, -2: not while something carries the car
    let d = 0; if (REACH[k]) { const o = this.ahead(c, REACH[k]); d = o ? o.id : -1; } else if (k === 'sock') d = up.length ? up.map(o => o.id) : -1; else if ((k === 'train' || k === 'pigeon') && (c.ride || this.off(c))) d = -2; else if (k === 'vacuum' && !up.length || k === 'pigeon' && !(this.alone(c) > 0)) d = -1; else if (k === 'marbles') d = [Math.round(this.w.here(c).s * 10) / 10, Math.round(c.lat * 10) / 10, Math.round(c.speed), Math.floor(this.r() * 999), this.off(c) ? 1 : 0]; else if (k === 'vacuum') d = [Math.round((c.prog + 8) * 10) / 10, c.id * 1000 + ++this.id]; this.emit('use', c.id, k, d); return true;
  }
  do_use([, i, k, d], far) {
    const c = this.car(i); if (!c) return; const mine = !c.remote; if (c.gift) { c.gift.n--; c.gift.at = this.t + .35; if (c.gift.n < 1) c.gift = null; }
    if (k === 'balloon' || k === 'balloon3') { c.puff = 1.5; c.puffs = (c.puffs || 0) + 1; if (mine) { c.boost = 1.5; c.boostK = 1.3; c.push(mul(c.f, 8)); c.helped = true; } }
    if (k === 'bubble') c.bubble = FLOAT; if (k === 'magnet' || k === 'band') { c.pull = { k, to: d, t: 0 }; if (mine && d >= 0) c.helped = true; if (k === 'magnet') { const o = this.car(d); if (o) o.held = 2.6; } }
    if (k === 'sock' && d !== -1) [].concat(d).forEach((to, n, L) => this.things.push({ k, by: i, to, t: 0, T: DROP, side: L.length > 1 ? n / (L.length - 1) * 2 - 1 : 0 }));
    if (k === 'marbles') this.spill(c, d); if (k === 'vacuum') this.things.push({ k, id: d < 0 ? -1 - i : d[1], by: i, prog: d < 0 ? c.prog + 8 : d[0], lat: c.lat, v: 40, ph: d < 0 ? 'gone' : 'hunt', to: -1, t: 0, y: 0 });   // nobody to hunt: it runs off and is gone
    if ((k === 'train' || k === 'pigeon') && !(d < 0)) { this.board(c, k); if (mine) c.helped = true; }
  }
  // ---- being hit
  do_hit([, i, what, by, saved]) {
    const c = this.car(i); if (!c) return; if (saved === 1) c.bubble = 0; for (const o of this.things) if (o.k === what && (what === 'vacuum' ? o.id === by : what === 'sock' && o.to === i && o.by === by)) { if (what === 'sock') o.dead = true; else { o.to = i; o.ph = saved ? 'gone' : 'eat'; o.t = 0; } }
    if (saved) return; if (what === 'sock') { c.sock = BLIND; c.sockT = 0; } if (what === 'vacuum') { this.board(c, 'vacuum'); c.ride.id = by; }
  }
  do_off([, i, what]) { const c = this.car(i); if (!c) return; if (what === 'sock') c.sock = 0; if (what === 'ride') this.leave(c); }
  do_lock([, id, i]) { const o = this.things.find(o => o.id === id); if (o && o.ph === 'hunt') o.to = i; }
  do_at([, id, prog, v]) { const o = this.things.find(o => o.id === id); if (o && o.ph === 'hunt') { const e = prog - o.prog; o.prog += Math.abs(e) > 30 ? e : e * .35; } }
  do_spit([, id, i]) { const o = this.things.find(o => o.id === id), c = this.car(i); if (o) { o.ph = 'gone'; o.t = 0; } if (c) { this.leave(c); c.dusty = 4; } }
  // a car that got a shove, or a slide, is not at once held to the lines
  knock(c, side, spin, v = 0) { const e = this.w.here(c), r = e.T.R[e.i]; if (v) c.push(mul(r, side * v - dot(c.v, r))); if (spin) { c.slick = Math.max(c.slick || 0, spin); c.slip = .16; c.body.applyTorqueImpulse(mul(c.u, side * 3.1 * c.m), true); c.wind = c.level = 0; c.drift = 0; } c.hurt = Math.max(c.hurt || 0, 1.1); }
  // ---- marbles: a dozen, only here, and only for the cars that run into them
  spill(c, [s, lat, sp, seed, off]) {
    const w = this.w, R = w.R, T = off && w.alt ? w.alt : w.track, q = rng(seed + 5), a = T.at(s - 3), L = { k: 'marbles', by: c.id, t: 0, s: s - 5, lat, off: !!off, B: [], hit: new Map() }; for (let i = 0; i < 12; i++) { const z = (q() - .5) * 1.4, p = add(add(add(a.p, a.t, -q() * 1.6), a.r, lat + z), a.u, .7 + q() * 1.2), v = add(add(mul(a.t, sp * .16 + q() * 5 - 2), a.r, z * 4.5 + (q() - .5) * 3), a.u, 1 + q() * 3), b = w.w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(p.x, p.y, p.z).setLinvel(v.x, v.y, v.z).setLinearDamping(.55).setAngularDamping(.5)); w.w.createCollider(R.ColliderDesc.ball(.42).setMass(.03).setFriction(.5).setRestitution(.45).setCollisionGroups((2 << 16) | 4), b); L.B.push(b); }
    this.things.push(L); const M = this.things.filter(o => o.k === 'marbles'); if (M.length > 5) M[0].t = Math.max(M[0].t, 19);
  }
  marbles(o, dt) {
    if (o.t > 20.5) { o.dead = true; return; } if (this.mk & 1) return; const w = this.w; for (const b of o.B) { const p = b.translation(); if (p.y < -5) b.setTranslation({ x: p.x, y: 1, z: p.z }, false); for (const c of w.cars) { if (!c.p || c.ride) continue; const d = sub(p, c.p); if (dot(d, d) > 9) continue; const x = dot(d, c.f), z = dot(d, c.r), y = dot(d, c.u); if (Math.abs(x) > c.half + .5 || Math.abs(z) > 1.2 || Math.abs(y) > 1.3) continue;
      if (o.by === c.id && o.t < 1.2) continue; b.setLinvel(add(add(mul(c.v, .75), c.r, Math.sign(z || 1) * (3 + this.r() * 6)), V(0, 1, 0), 2 + this.r() * 3), true); if (c.remote || c.done || c.speed < 9 || this.t - (o.hit.get(c) ?? -9) < 1.6 || this.t - (c.slid || -9) < 1.4 || c.ghost > 0) continue; o.hit.set(c, this.t); c.slid = this.t; const saved = c.bubble > 0 ? 1 : 0; this.emit('hit', c.id, 'marbles', o.by, saved); if (!saved) { this.knock(c, z > 0 ? -1 : 1, .75); c.body.setLinvel(mul(c.body.linvel(), .80), true); } } }
  }
  // ---- the way something big takes by itself: the racing line, clear of what stands on the course, through what has to be gone through
  path() {
    const T = this.w.track, n = T.n, N = this.w.pieces.length; if (this.way && this.wayN === N) return this.way; this.wayN = N; const L = new Float32Array(n), lo = new Float32Array(n), hi = new Float32Array(n), BK = this.w.blocks(); for (let i = 0; i < n; i++) { hi[i] = Math.max(0, T.W[i] / 2 - 2.6); lo[i] = -hi[i]; if (BK[i]) for (const l of BK[i]) if (l > 0) hi[i] = Math.min(hi[i], l - 2.4); else lo[i] = Math.max(lo[i], l + 2.4); }
    for (const p of this.w.pieces) if (p.want) for (let k = -9; k <= 9; k++) { const i = T.idx(p.s + k); lo[i] = hi[i] = p.lat; } for (let i = 0; i < n; i++) L[i] = clamp(T.O[i] * .8, lo[i], hi[i]); for (let it = 0; it < 90; it++) for (let i = 0; i < n; i++) L[i] = clamp((L[(i + n - 2) % n] + L[(i + 2) % n]) / 2 * .8 + L[i] * .2, lo[i], hi[i]); return this.way = L;
  }
  lane(s) { return this.path()[this.w.track.idx(s)]; }
  // the frame of the course for a wagon, an engine or the vacuum: on the ground, and level with it
  seat(prog, lat, y, q = {}) { const a = this.w.track.at(prog); q.p = add(add(a.p, a.r, lat), a.u, y); q.t = a.t; q.u = a.u; q.r = a.r; q.st = a.st; return this.w.track.doors ? this.over_(prog, a, q) : q; }
  // behind an opening the road starts a little further on, and once a good way further down: whatever is carried along it gets there smoothly, instead of in one step
  over_(prog, a, q) {
    const T = this.w.track, k = T.G[a.i], D = T.doors[k - 1], x = (prog - T.segs[k].s0) / 44; if (!D || x > 1) return q; const g = this.gaps ||= []; if (!g[k]) { const e = T.segs[k - 1], h = T.segs[k]; g[k] = sub(D.move(T.at(e.s1 - .01, e.i1 - 1).p), T.at(h.s0 + .01, h.i0).p); }
    const f = 1 - x * x * (3 - 2 * x), v = -6 * x * (1 - x) / 44; q.p = add(q.p, g[k], f); q.t = norm(add(a.t, g[k], v)); return q;
  }
  easy(prog) { const T = this.w.track; for (let k = -4; k < 22; k += 3) if (['air', 'loop'].includes(T.at(prog + k).st)) return false; return true; }   // somewhere a car can be put down
  // how fast the bends of the next stretch can be taken
  most(prog, far) { const T = this.w.track; let c = .004; for (let k = 0; k < far; k += 3) c = Math.max(c, Math.abs(T.C[T.idx(prog + k)])); return Math.sqrt(58 / c); }
  // ---- riding: the car does not drive, it is carried
  board(c, k) {
    if (c.ride) this.leave(c); c.via = null; c.alt = null; const T = this.w.track; c.ride = { k, t: 0, prog: c.prog, v: Math.max(12, c.speed || 0), lat: c.lat, y: 0, from: c.p ? { p: { ...c.p }, q: { ...c.q } } : null, pos: this.rank.indexOf(c) }; c.gift = k === 'vacuum' ? null : c.gift; c.pull = null; c.boost = 0; c.drift = 0; c.wind = c.level = 0; c.sock = 0; c.limp = 0; for (const q of c.cols) q.setCollisionGroups(LOOSE);
    if (k === 'train') c.ride.plow = this.plow(c, 4.0, 1.5, 1.25);
  }
  leave(c) { const r = c.ride; if (!r) return; c.ride = null; for (const q of c.cols) q.setCollisionGroups(CARS); if (r.plow) this.w.w.removeRigidBody(r.plow); if (!c.remote && c.p) { const T = this.w.track, a = T.at(c.prog); c.hurt = 1; c.cut = null; c.out = c.offK = 0; c.lost = 0; c.air = 0; c.at = null; c.stuck = 0; if (r.k !== 'vacuum') { const v = this.most(c.prog, 50); c.body.setLinvel(mul(a.t, Math.min(r.v, 48, v)), true); if (v > 46) { c.boost = .7; c.boostK = 1.15; } c.ghost = Math.max(c.ghost, .8); } else { let s = c.prog - VAC - 1.6; const y = this.floor(s, 0), b = T.at(s); c.place(add(b.p, b.u, Math.max(0, y)), b.t, b.u); c.body.setLinvel(mul(b.t, 11), true); this.set(c, s); c.ghost = 1.8; } } }
  // it pushes loose toys out of its way
  plow(c, hx, hy, hz) { const R = this.w.R, b = this.w.w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(0, 90, 0)); this.w.w.createCollider(R.ColliderDesc.cuboid(hx, hy, hz).setTranslation(0, hy + .2, 0).setCollisionGroups(LOOSE), b); return b; }
  set(c, prog) { const T = this.w.track, L = T.len; c.prog = prog; c.s = ((prog % L) + L) % L; c.idx = T.idx(c.s); c.safe = prog; c.lost = 0; c.stuck = 0; c.at = null; c.cut = null; c.out = c.offK = 0; }
  // instead of Car.step, for a car of our own
  drive(c, dt) {
    const o = c.ride; o.t += dt; let q; if (o.k === 'train') { const stop = this.still && o.t > .5 ? 0 : 60; o.v += clamp(stop - o.v, -70 * dt, 55 * dt); if (!stop) o.t -= dt; o.prog += o.v * dt; o.lat += clamp(this.lane(o.prog) - o.lat, -16 * dt, 16 * dt); const y = this.floor(o.prog, o.lat); o.y = Math.max(y, o.y - 9 * dt); q = this.seat(o.prog, o.lat, o.y + UP); if (o.t > RIDE_T && this.easy(o.prog) && (o.t > RIDE_T + 1.5 || this.most(o.prog, 45) > 42) || o.t > RIDE_T + 5) { c.ride.done = true; } }
    else if (o.k === 'pigeon') q = this.fly(c, o, dt);
    else { const b = this.things.find(b => b.id === o.id); if (b) { o.prog = b.prog; o.lat = b.lat; o.y = b.y; o.v = b.v; } q = this.seat(o.prog, o.lat, o.y + .3); const now = this.rank.indexOf(c), need = Math.min(3, this.rank.filter(x => !x.done).length - 1); if (o.t > 1.5 && now - o.pos >= need && this.easy(o.prog - 6) || o.t > 3.1 && this.easy(o.prog - 6) || o.t > 6 || !b) c.ride.done = true; }
    const f = basis(q.t, q.u), p = add(q.p, q.u, .62), k = o.from ? sat(o.t / .3) : 1; let P = p, Q = f; if (k < 1) { const e = k * k * (3 - 2 * k), a = o.from.q, s = a.x * f.x + a.y * f.y + a.z * f.z + a.w * f.w < 0 ? -1 : 1; P = V(lerp(o.from.p.x + q.t.x * o.v * o.t, p.x, e), lerp(o.from.p.y, p.y, e) + Math.sin(k * Math.PI) * 1.2, lerp(o.from.p.z + q.t.z * o.v * o.t, p.z, e)); Q = { x: lerp(a.x, f.x * s, e), y: lerp(a.y, f.y * s, e), z: lerp(a.z, f.z * s, e), w: lerp(a.w, f.w * s, e) }; const l = Math.hypot(Q.x, Q.y, Q.z, Q.w) || 1; Q = { x: Q.x / l, y: Q.y / l, z: Q.z / l, w: Q.w / l }; }
    const B = c.body; B.setTranslation(P, true); B.setRotation(Q, true); B.setLinvel(mul(q.t, o.v), true); B.setAngvel(V(), true); c.read(); c.speed = o.v; c.ground = 4; c.air = 0; c.flip = 0; c.steer = lerp(c.steer, 0, .1); c.slipA = 0; c.boost = 0; c.surf = 'wood'; for (const w of c.wheels) { w.x = lerp(w.x, 0, .1); w.on = false; } this.set(c, o.prog); if (o.k === 'pigeon') c.ground = 0; c.lat = o.lat; c.w_ = this.w.track.W[c.idx]; if (o.done) { if (o.k !== 'vacuum') this.emit('off', c.id, 'ride'); else this.emit('spit', o.id, c.id); }
  }
  // by air: high over the road, or as high as the ceiling lets it, and down again a little way behind the others
  fly(c, o, dt) {
    const T = this.w.track, gap = Math.min(this.alone(c) - 24, T.goal - 110 - o.prog), g = this.floor(o.prog, 0); if (o.t > 1 && gap < o.v * .5 || o.t > 8) o.land = true; o.v += clamp((o.land ? 44 : clamp(gap * 1.1, 70, 180)) - o.v, -120 * dt, 110 * dt); o.prog += o.v * dt; o.lat += clamp((o.land ? this.lane(o.prog) : 0) - o.lat, -9 * dt, 9 * dt);
    let top = 10; for (const k of [0, .12, .24, .4]) { const a = T.at(o.prog + o.v * k), h = this.w.w.castRay(new this.w.R.Ray(add(a.p, a.u, 1.2), a.u), 22, true, undefined, SOLID); if (h) top = Math.min(top, h.timeOfImpact + 1.2 - 8.4); } 
    if (T.doors) { const k = T.G[T.idx(o.prog)]; for (const i of [k - 1, k]) if (T.doors[i]) { const D = T.doors[i], d = T.segs[i].s1 - o.prog; if (d > -14) top = Math.min(top, (D.box ? D.box[3] : D.c + D.r) - 8.4 + Math.max(0, d / o.v - .12) * 11); } }   // low enough in time for the opening into the next place
    o.room = clamp((top + 1) / 5, 0, 1); const down = o.land && this.easy(o.prog + o.v * .3), to = down ? g : Math.max(g + .8, top); o.y += clamp(to - o.y, -13 * dt, 15 * dt); o.y = Math.max(o.y, g); if (down && o.y < g + .12 || o.t > 13) o.done = true; return this.seat(o.prog, o.lat, o.y + UP);
  }
  // where the engine is: one car length and a half before the wagon
  engine(c, q) { const o = c.ride, s = c.prog + 6.9, i = this.lane(s); return this.seat(s, o.t < .6 ? lerp(c.lat, i, sat(o.t / .6)) : i, Math.max(0, this.floor(s, i)), q); }
  // ---- the vacuum
  vacuum(o, dt) {
    const w = this.w, T = w.track; if (o.ph === 'eat') { const c = this.car(o.to); if (!c || !c.ride) { o.ph = 'gone'; o.t = 0; } else { o.v += clamp(13 - o.v, -60 * dt, 30 * dt); if (c.remote) { const e = c.prog - o.prog; o.prog += o.v * dt + clamp(e, -4, 4) * 5 * dt; } else o.prog += o.v * dt; } }
    else if (o.ph === 'gone') { o.v += (85 - o.v) * dt * 2.2; o.prog += o.v * dt; if (o.t > 2.4) o.dead = true; }
    else {
      let c = o.to >= 0 ? this.car(o.to) : null; if (c && c.done) { o.ph = 'gone'; o.t = 0; return; } c = c || this.rank.find(x => !x.done && x.id !== o.by) || null; if (!c || o.t > 45) { o.ph = 'gone'; o.t = 0; return; } const gap = c.prog - o.prog; o.gap = gap; o.lead = c.id; const want = Math.max(18, c.speed || 0) + clamp(gap * .35, 14, 90); o.v += clamp(want - o.v, -160 * dt, 90 * dt); o.prog += o.v * dt;
      if (this.auth() && o.t > .8) { if (o.to < 0 && gap < 75 && !c.ride) this.emit('lock', o.id, c.id); if ((o.told = (o.told || 0) + dt) > .4) { o.told = 0; this.send(['at', o.id, Math.round(o.prog * 10) / 10]); } }
      if (o.to >= 0 && !c.remote && !c.ride && !this.off(c) && gap < 4.4 && gap > -14) this.emit('hit', c.id, 'vacuum', o.id, c.bubble > 0 ? 1 : 0); else if (gap < -30) { o.ph = 'gone'; o.t = 0; }
    }
    // around the cars it is not after
    const a = T.at(o.prog), lim = Math.max(0, a.w / 2 - VAC - .1), c = this.car(o.to); let want = clamp(this.lane(o.prog) * .5, -lim, lim); if (c && c.p && Math.abs(c.prog - o.prog) < 26) want = clamp(c.lat, -lim, lim); else for (const x of w.cars) { const ds = x.prog - o.prog; if (x.p && !x.ride && ds > -3 && ds < 22) { want = (x.lat >= 0 ? -1 : 1) * lim; break; } }
    o.lat += clamp(want - o.lat, -14 * dt, 14 * dt); const y = this.floor(o.prog, o.lat); o.y = Math.max(y, o.y - 9 * dt); if (!o.plow) o.plow = this.plow(null, VAC * .8, 1.1, VAC * .8); const q = this.seat(o.prog, o.lat, o.y); o.plow.setNextKinematicTranslation(q.p); o.plow.setNextKinematicRotation(basis(q.t, q.u));
    this.shove(o.prog, o.lat, VAC * .85, 24, VAC, 'vacuum', o.to, 0);
  }
  // whoever is in the way of something big goes to the side. back and front: how long it is, half: how wide
  shove(prog, lat, back, front, half, k, not, spin, by = -1) {
    const L = this.w.track.len; for (const c of this.w.cars) {
      if (c.remote || !c.p || c.ride || c.id === not || c.id === by || this.off(c)) continue; let ds = (c.prog - prog) % L; if (ds > L / 2) ds -= L; if (ds < -L / 2) ds += L; const dl = c.lat - lat, gap = half + 1.1 - Math.abs(dl); if (ds < -back || ds > front || gap < 0 || Math.abs(c.p.y - this.w.track.P[c.idx].y) > 5) continue; const h = c.w_ / 2 - 1.1; let g = dl >= 0 ? 1 : -1; if (lat + g * (half + 1.1) > h && g > 0 && lat - half - 1.1 >= -h) g = -1; else if (lat + g * (half + 1.1) < -h && g < 0 && lat + half + 1.1 <= h) g = 1; const r = this.w.track.R[c.idx], v = dot(c.v, r); c.push(mul(r, clamp(g * 15 - v, -3, 3) * .12)); c.hurt = Math.max(c.hurt || 0, .8);
      if (ds < front * .55 && this.t - (c.shoved || -9) > 1.5) { c.shoved = this.t; const saved = c.bubble > 0 && spin ? 1 : 0; this.emit('hit', c.id, k === 'train' ? 'train' : 'push', by, saved); if (!saved) this.knock(c, g, spin, 13); }
    }
  }
  // ---- magnet and rubber band. With nobody to catch (or once that car got away) they give no push at all: wasted
  haul(c, dt) {
    const o = c.pull; o.t += dt; const j = this.car(o.to), { T, i: at, s: s0 } = this.w.here(c), side = j && !c.via && !c.alt === !j.alt, end = o.to < 0 ? .85 : o.k === 'band' ? 1.25 : 2.8; o.gap = j && j.p ? j.prog - c.prog : 30; const near = j && !j.ride && !j.done; if (o.idle = !near) { if (o.t > end) { c.pull = null; this.ev.push(['slack', c.id]); } return; } if (c.remote) { if (o.t > end + .1 || o.gap < (o.k === 'band' ? 3.4 : -1)) { c.pull = null; } return; }
    let cv = .004; for (let k = 2; k < 30; k += 4) cv = Math.max(cv, Math.abs(T.C[T.idx(s0 + k)])); const most = Math.sqrt(66 / cv), t = c.via ? c.f : T.T[at], v = c.speed, i = Math.sign(c.lat - j.lat) || 1; if (o.k === 'band') { const k = sat((o.t - .22) / .7), fast = Math.min(most, j.speed + 26); if (o.t > .22 && v < fast && c.ground) c.push(mul(t, (18 + 62 * k) * dt)); if (side && o.gap < 13 && Math.abs(c.lat - j.lat) < 2.3) c.push(mul(T.R[at], i * 26 * dt)); if (o.t > end || o.gap < 3.4) { c.pull = null; c.boost = Math.max(c.boost, 1.15); c.boostK = 1.25; c.push(mul(c.f, 8)); this.ev.push(['twang', c.id]); c.events.push(['boost', 3]); } }
    else { if (o.gap > 5.2 && v < Math.min(most, j.speed + clamp(o.gap * .55, 7, 32)) && c.ground) c.push(mul(t, 44 * dt)); if (o.t > end || o.gap < 1) c.pull = null; }
  }
  // ---- before every step of the world
  tick(dt, clock) {
    this.t = clock; this.mk = (this.mk | 0) + 1; const w = this.w; this.rank = [...w.cars].sort((a, b) => a.done && b.done ? a.done - b.done : a.done ? -1 : b.done ? 1 : b.prog - a.prog); if (this.still) for (const b of this.boxes) if (this.t < b.at && this.t > b.at - WIND) b.at += dt;
    this.aside(dt); for (const o of this.things) { o.t += dt; if (o.k === 'marbles') this.marbles(o, dt); else if (o.k === 'vacuum') this.vacuum(o, dt); else if (o.k === 'sock') this.sock(o, dt); }
    if (this.things.some(o => o.dead)) { for (const o of this.things) if (o.dead) this.drop(o); this.things = this.things.filter(o => !o.dead); }
    for (const c of w.cars) {
      if (c.done && c.gift) c.gift = null; if (this.still && c.pull) c.pull = null; if (c.puff > 0) c.puff -= dt; if (c.bubble > 0 && (c.bubble -= dt) <= 0) { c.bubble = 0; this.ev.push(['pop', c.id]); } if (c.dusty > 0) c.dusty -= dt; if (c.held > 0) c.held -= dt; if (c.pull) this.haul(c, dt); if (c.ride && c.remote && !c.ride.by) { const o = c.ride; o.t += dt; o.lat = c.lat; o.prog = c.prog; if (o.t > RIDE_T + (o.k === 'pigeon' ? 10 : 7)) this.leave(c); }
      if (c.ride && c.ride.k === 'train' && c.p) { const e = this.engine(c, c.ride.e || (c.ride.e = {})); c.ride.plow.setNextKinematicTranslation(e.p); c.ride.plow.setNextKinematicRotation(basis(e.t, e.u)); this.shove(c.prog, c.lat, 3, 22, 1.35, 'train', -1, .5, c.id); }
      if (c.remote) { if (c.sock > 0) c.sock = Math.max(.05, c.sock - dt); if (c.sock > 0 && (c.sockT += dt) > BLIND + 1) c.sock = 0; continue; }
      if (c.hurt > 0) c.hurt -= dt; c.pace = (c.held > 0 ? .86 : 1) * (c.pull && !c.pull.idle ? 1.35 : 1); if (c.held > 0 && c.speed > 14) c.push(mul(c.f, -5 * dt)); this.grab(c);
      if (c.sock > 0) { const s = c.input.steer; c.sock -= dt; c.sockT += dt; if (c.ai) { this.grope(c); c.sock -= dt * .3; } else if (c.sockT > .5) c.sock -= Math.abs(s - (c.wag ?? s)) * .33; c.wag = s; if (c.sock <= 0) { c.sock = 0; this.emit('off', c.id, 'sock'); } }
      if (c.ai && c.gift) this.plan(c, dt);
    }
  }
  // a computer driver with a sock over its eyes: slower, and weaving, but it stays on the road. In bends, at the edge and before a jump it feels its way
  grope(c) {
    const { T, i: at, s } = this.w.here(c), near = k => T.idx(s + k); for (let k = -4; k < 48; k += 4) if (['air', 'loop', 'bowl'].includes(T.St[near(k)])) return; let bend = 0; for (let k = 0; k < 28; k += 4) bend = Math.max(bend, Math.abs(T.C[near(k)]));
    const room = sat((T.W[at] / 2 - 2.4 - Math.abs(c.lat)) / 1.5), k = room * (1 - sat((bend - .006) / .012)); c.input.steer = clamp(c.input.steer + Math.sin(this.t * 5 + c.id * 2) * .42 * k, -1, 1); if (c.speed > 26) c.input.gas = 0;
  }
  sock(o) { const c = this.car(o.to); if (!c || o.t > o.T + 1.5) { o.dead = true; return; } if (o.t < o.T || o.land) return; o.land = true; if (!c.remote) this.emit('hit', c.id, 'sock', o.by, c.ride || c.done ? 2 : c.bubble > 0 ? 1 : 0); }
  drop(o) { if (o.B) for (const b of o.B) this.w.w.removeRigidBody(b); if (o.plow) this.w.w.removeRigidBody(o.plow); }
  // ---- the other drivers
  plan(c, dt) {
    const g = c.gift, { T, s: s0 } = this.w.here(c); if (!this.ready(c) || c.ride) { g.w = undefined; return; } if (g.w === undefined) { g.w = .5 + this.r() * 3.5; g.age = 0; } g.age += dt; if ((g.w -= dt) > 0 && !(g.k === 'bubble' && this.things.some(o => o.to === c.id && (o.k === 'sock' || o.gap < 24)))) return; if (c.limp > 0 || c.ground < 3) return; let ok = true; const st = i => T.St[T.idx(s0 + i)];
    if (g.k === 'balloon' || g.k === 'balloon3' || g.k === 'band') { const far = g.k === 'band' ? 45 : 75; for (let i = 0; i < far; i += 5) if (Math.abs(T.C[T.idx(s0 + i)]) > (i < 40 ? .022 : .034) || ['air', 'loop', 'bowl'].includes(st(i))) ok = false; if (g.age > 14) { ok = true; for (let i = 0; i < 40; i += 5) if (Math.abs(T.C[T.idx(s0 + i)]) > .03 || ['air', 'loop', 'bowl'].includes(st(i))) ok = false; } } if (REACH[g.k] && !this.ahead(c, REACH[g.k] * .8)) ok = false; if (['sock', 'vacuum', 'pigeon'].includes(g.k)) { const n = this.over(c).length; if (g.k === 'sock' && n < 3 && g.age < 7 || !n && g.age < 12) ok = false; } if (g.k === 'bubble' && g.age < 9) ok = false;
    if (g.k === 'marbles') { const i = this.rank.indexOf(c), b = this.rank[i + 1]; ok = !!b && c.prog - b.prog < 32 && c.prog - b.prog > 6 || g.age > 18; if (st(0) === 'air' || st(0) === 'loop') ok = false; } if (g.k === 'train' && !this.easy(c.prog) || (g.k === 'train' || g.k === 'pigeon') && this.off(c)) ok = false; if (g.k === 'pigeon' && g.age < 18 && this.alone(c) < 60) ok = false; if (ok && this.use(c)) g.w = g.k === 'balloon3' ? 1.6 + this.r() * 2 : 1; else g.w = .2;
  }
  // where a driver would like to be: at an open present, and not among the marbles. at: the place on the racing line, now: how far off it they want to be
  lure(c, at, now) {
    const L = this.w.track.len, far = c.alt ? this.w.fork : 1e9, to = s => { let d = (s - c.s) % L; if (d < 0) d += L; return d; }; if (!c.gift && !c.ride && !(c.asked > this.t)) { let best = null, bd = 48; for (const b of this.boxes) { const d = to(b.s); if (b.s > far || d < 3 || d > bd + (best ? 1 : 0) || this.t + d / 40 < b.at - .1 || this.dice(b.i * 9 + c.id, b.round) > .8) continue; if (!best || Math.abs(b.zc - c.lat) < Math.abs(best.zc - c.lat)) { best = b; bd = d; } } if (best) return best.zc - at; }
    for (const o of this.things) if (o.k === 'marbles' && o.t > .8 && (o.off ? !!c.alt : o.s < far)) { const d = to(o.s); if (d < 4 || d > 36 || this.dice(c.id, Math.floor(o.s)) > .7) continue; const dl = o.lat - (at + now); if (Math.abs(dl) < 3) return now + (dl > 0 ? -1 : 1) * (3.2 - Math.abs(dl)); } return now;
  }
  dispose() { for (const o of this.things) this.drop(o); this.things = []; for (const b of this.boxes) this.w.w.removeRigidBody(b.body); this.boxes = []; }
}
