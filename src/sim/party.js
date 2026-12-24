// The surprise party: what there is to fetch, who has it, how it rides, and what the night still wants. No three.js in here, so it also runs in node.
// Nothing here pushes on two machines at once. A thing is at its clown, on a car, in the air, on the ground, at the party or in the vacuum, and only the host moves it from one to the other. Whoever wants something says so (cmd) and already sees it done; if the host decides otherwise, the host's word replaces it.
import { V, add, sub, mul, dot, len, norm, lerp, clamp, rng } from './math.js'; import { G } from './car.js'; import { Span } from './span.js';
export const HOME = 0, CAR = 1, FLY = 2, LOOSE = 3, IN = 4, VAC = 5, GONE = 6, PARTY = -2, SOLID = (1 << 16) | 4;
export const KINDS = ['cake', 'cups', 'gift', 'balloon'], VR = 4.2;   // VR: how wide the vacuum is
// how a car drives with it: engine, top speed, turning, and how soon it is lost
export const CARGO = { cake: { acc: 1, top: .97, turn: 1, hit: 6.5 }, cups: { acc: .95, top: .93, turn: 1, hit: 11, n: 4 }, gift: { acc: .56, top: .80, turn: .84, hit: 15, heavy: 1 }, balloon: { acc: .92, top: .90, turn: .96, hit: 99, up: 1 } };
// where things are in each room. h: the place on the ground under the clown's hands, t: which way a car drives through, s: on which side the box stands
export const TRAY = { r: 9.4, h: 1.0 }, REACH = 15;   // the tray the party stands on, and how near a car has to come
// the clown boxes stand on the ground like furniture, and so does the tray. Before the ground is looked at, see roam.js
export function furnish(w, room = 'kitchen') {
  const P = PLACES[room], R = w.R, fix = (d, p) => w.fixed(d.setTranslation(p.x, p.y, p.z), 'prop'), S = { x: 0 }; void S;
  fix(R.ColliderDesc.cylinder(TRAY.h / 2, TRAY.r), add(P.party, V(0, TRAY.h / 2, 0))); fix(R.ColliderDesc.cylinder(5, 5.6), add(P.party, V(0, 5, 0)));
  for (const b of boxes(room)) fix(R.ColliderDesc.cuboid(1.85, 1.8, 1.85).setRotation({ x: 0, y: Math.sin(b.yaw / 2), z: 0, w: Math.cos(b.yaw / 2) }), add(b.at, V(0, 1.8, 0))); w.span = P.span ? new Span(w, P.span) : null; w.w.step();
}
export const ARM = 7.4;   // from the box of a clown to the thing it holds out over the way
export function boxes(room) { const P = PLACES[room], L = []; for (const k of KINDS) { const s = P.src[k], t = s.t, r = V(-t.z, 0, t.x); L.push({ k, at: add(s.h, r, s.s * ARM), yaw: Math.atan2(-t.z, t.x), t, r, s: s.s, h: s.h }); } if (P.guide) { const g = P.guide, r = V(-g.t.z, 0, g.t.x); L.push({ k: 'guide', at: g.p, yaw: Math.atan2(-g.t.z, g.t.x), t: g.t, r, s: 1, h: add(g.p, r, -1.5) }); } return L; }
export const PLACES = {
  kitchen: { night: 240, party: V(-33, 39, 15), start: [[-17, 39, 23, 1, 0], [-17, 39, 9, 1, 0], [-50, 39, 23, -1, 0], [-50, 39, 9, -1, 0], [-17, 39, 16, 1, 0], [-50, 39, 16, -1, 0], [-10, 39, 19.5, 1, 0], [-10, 39, 12.5, 1, 0]], base: [58, 0, 77], off: [[-12.5, 38, 9]], park: [[0, 39, 8], [-66, 39, 28], [2, 39, 20], [-66, 39, 2]], guide: { p: V(18.5, 0, -53), t: V(1, 0, 0) }, span: { at: V(16.4, 39, 12), h: -.07, legs: [[26, 0], [31.4, 1.64], [20, 0]] }, from: [[58, 0, 77], [-33, 39, 26], [60, 47, -66]],
    src: { cake: { h: V(-88, 0, -49), t: V(1, 0, 0), s: -1 }, cups: { h: V(-42, 0, 66), t: V(1, 0, 0), s: 1 }, gift: { h: V(88, 0, 72), t: V(-1, 0, 0), s: -1 }, balloon: { h: V(68, 47, -68), t: V(1, 0, 0), s: -1 } } },
};
const r1 = x => Math.round(x * 10) / 10, r2 = x => Math.round(x * 100) / 100, pv = p => [r1(p.x), r1(p.y), r1(p.z)], vp = (a, i = 0) => V(a[i], a[i + 1], a[i + 2]), hd = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), clone = o => ({ ...o });
export class Party {
  // me(car): is this car driven here? team: how many cars there are
  constructor(w, { room = 'kitchen', seed = 1, auth = true, team = 1, me = () => true, send = () => { } } = {}) {
    this.w = w; this.P = PLACES[room]; this.ground = w.roam.ground; this.auth = auth; this.team = team; this.mine = me; this.send = send; this.r = rng(seed * 7 + 3); this.t = 0; this.items = new Map(); this.seen = new Map(); this.ev = []; this.wave = -1; this.phase = 'wait'; this.nid = 1; this.next = 0; this.bag = []; this.waves = [team + 1, team + 1, team + 2]; this.total = this.waves.reduce((a, b) => a + b, 0); this.night = this.P.night; this.vac = null; this.todo = []; this.out = []; this.seq = 0; this.last = {}; this.load = new Map(); this.stars = 0; this.span = w.span || null; this.opened = 0;   // opened: when the tower under the loose piece of track went
    for (const k of KINDS) { const s = this.P.src[k]; s.k = k; s.n = this.ground.near(s.h); } { const g = this.ground; this.goal = []; for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, n = g.near(add(this.P.party, V(Math.cos(a) * 12.6, 0, Math.sin(a) * 12.6)), 1.5, 0); if (n >= 0 && g.room[n] >= 2 && !this.goal.includes(n)) this.goal.push(n); } this.gate = this.goal[0]; }
  }
  // ---- what is asked for
  begin(t = this.t) { this.phase = 'go'; this.t0 = t; this.wave = -1; this.next = t + .4; }
  left() { return this.phase === 'go' ? Math.max(0, this.night - (this.t - this.t0)) : this.phase === 'end' ? 0 : this.night; }
  pick(w) { if (!this.bag.length) { this.bag = w === 0 ? ['cake', 'cups', 'gift'] : [...KINDS]; for (let i = this.bag.length - 1; i > 0; i--) { const j = Math.floor(this.r() * (i + 1)); [this.bag[i], this.bag[j]] = [this.bag[j], this.bag[i]]; } if (w === 1 && !this.floated) { this.floated = 1; this.bag = this.bag.filter(k => k !== 'balloon'); this.bag.push('balloon'); } } return this.bag.pop(); }
  spawn(k, at) { const s = this.P.src[k], it = { id: this.nid++, k, n: CARGO[k].n || 1, st: HOME, by: -1, p: s.h, at, w: this.wave, slot: -1, f: null }; this.items.set(it.id, it); return it; }
  of(st) { return [...this.items.values()].filter(i => i.st === st); }
  list() { return [...this.items.values()]; }
  // what one clown holds out at the moment
  offer(k) { let b = null; for (const i of this.items.values()) if (i.st === HOME && i.k === k && (!b || i.id < b.id)) b = i; return b && this.t >= b.at ? b : null; }
  has(c) { for (const i of this.items.values()) if (i.st === CAR && i.by === c.id) return i; return null; }
  got() { let n = 0; for (const i of this.items.values()) if (i.st === IN && !i.part) n++; return n; }
  // ---- things in the air
  at(it, t = this.t) { const f = it.f; if (!f) return it.p; const s = clamp(t - f.t, 0, f.T), k = s / f.T, y = (f.b.y - f.a.y) / f.T + G / 2 * f.T; return V(lerp(f.a.x, f.b.x, k), f.a.y + y * s - G / 2 * s * s, lerp(f.a.z, f.b.z, k)); }
  hit(a, b) { const R = this.w.R, d = sub(b, a), l = len(d); if (l < 1e-4) return null; const h = this.w.w.castRayAndGetNormal(new R.Ray(a, mul(d, 1 / l)), l, true, undefined, SOLID); return h ? { p: add(a, d, h.timeOfImpact / l), n: h.normal } : null; }
  free(f) { let p = f.a; const n = 12; for (let i = 1; i <= n; i++) { const q = this.at({ f }, f.t + f.T * i / n); if (i === n) q.y += .5; if (this.hit(p, q)) return false; p = q; } return true; }
  // where something ends up that leaves a car with this speed
  fall(p, v) { let q = p; const h = .04; for (let i = 0; i < 110; i++) { const n = add(q, v, h), x = this.hit(q, n); v = V(v.x, v.y - G * h, v.z); if (x) { if (x.n.y > .6) return { b: x.p, T: Math.max(.2, i * h) }; v = V(x.n.x * 3, Math.min(v.y, 0), x.n.z * 3); } else q = n; } return { b: q, T: 4 }; }
  // to where a car could get it: the nearest such place, and it rolls there
  rest(b) { const g = this.ground; let a = g.near(b, 3, 5); if (a < 0) a = g.near(V(b.x, 0, b.z), 3, 14); if (a < 0) a = g.near(this.P.src.gift.h); let best = a; if (g.room[a] < 3) for (const o of g.around(a, 3)) if (g.room[o] > g.room[best]) best = o; const p = g.pos(best); return g.room[a] >= 3 && Math.abs(b.y - g.Y[a]) < 1.5 ? V(b.x, b.y, b.z) : p; }
  arc(a, b, T) { return { a, b, t: this.t, T }; }
  // to whom would this car throw? Friends without a load, and the party itself. Best is near and in front
  aim(c) {
    const it = this.has(c); if (!it) return null; const a = add(c.p, c.u, 1.6), vf = V(c.f.x, 0, c.f.z), out = [], try_ = (to, p, r, bias) => { const d = hd(a, p), dy = p.y - a.y; if (d < 4 && dy < 8 || d > r) return; if (dy > 46 || dy > 9 && d > 44) return; const T = Math.max(.5 + d / 58, dy > 2 ? Math.sqrt(2 * (dy + 4) / G) + .35 : 0), q = this.lead(to, p, T), f = this.arc(a, q, T), cs = d > .1 ? ((q.x - a.x) * vf.x + (q.z - a.z) * vf.z) / Math.max(.1, hd(a, q)) : 1; out.push({ to, f, s: d * (cs > .3 ? 1 : 1.8) + bias }); };
    for (const o of this.w.cars) if (o !== c && o.p && !this.has(o) && !(o.limp > 0)) try_(o.id, add(o.p, V(0, 1, 0)), 62, 0); try_(PARTY, add(this.P.party, V(0, 3, 0)), 34, 6);
    out.sort((x, y) => x.s - y.s); for (const o of out) if (this.free(o.f)) return o; return null;
  }
  lead(to, p, T) { const o = to >= 0 && this.w.cars.find(q => q.id === to); if (!o || !o.v) return p; const q = add(p, V(o.v.x, 0, o.v.z), T * .85), g = this.ground.near(V(q.x, p.y - 1, q.z), 4, 1); return g < 0 ? p : V(q.x, lerp(p.y, this.ground.Y[g] + 1.6, .8), q.z); }
  // ---- what people want. Said to the host, and done here at once
  ask(m) { if (this.auth) return this.do(m, true); const q = [++this.seq, ...m]; this.out.push(q); this.do(m, false); this.send(q); return true; }
  do(m, host) {
    const [k, id, by, ...x] = m, it = this.items.get(id), T = this.t; switch (k) {
      case 'take': { if (!it || ![HOME, FLY, LOOSE].includes(it.st)) return false; const h = this.has({ id: by }); if (h) { if (h.k !== 'cups' || it.k !== 'cups' || h.n + it.n > 4) return false; h.n += it.n; it.st = GONE; it.f = null; return true; } const src = it.st === HOME; this.put(it, { st: CAR, by, f: null }); if (src && host) for (const o of this.items.values()) if (o.st === HOME && o.k === it.k) o.at = Math.max(o.at, T + 2.4); return true; }
      case 'fly': { if (!it || it.st !== CAR || it.by !== by) return false; const f = { a: vp(x, 0), b: vp(x, 3), T: x[6], t: host ? clamp(x[8], T - .5, T) : x[8] }; this.put(it, { st: FLY, by, to: x[7], f, p: f.b }); return true; }
      case 'cup': { if (!it || it.st !== CAR || it.by !== by || it.n < 2 || this.items.has(x[9])) return false; it.n--; const f = { a: vp(x, 0), b: vp(x, 3), T: x[6], t: host ? clamp(x[8], T - .5, T) : x[8] }; this.items.set(x[9], { id: x[9], k: 'cups', n: 1, st: FLY, by, to: -1, f, p: f.b, at: 0, w: it.w, slot: -1, part: 1 }); return true; }
      case 'in': { if (!it || it.st !== CAR || it.by !== by) return false; this.home(it); return true; }
      case 'vac': { if (!it || it.st !== CAR || it.by !== by) return false; this.put(it, { st: VAC, by, f: null }); if (host && this.vac) this.vac.full = T; return true; }
      case 'ram': { if (!host || !this.vac || this.vac.st !== 'go' || T - (this.vac.hit || -9) < 1.5) return false; this.spit(id); return true; }
      case 'open': if (this.opened || !this.span) return false; this.opened = clamp(x[0] ?? T, T - 2, T); return true;
      case 'horn': if (host && this.vac && this.vac.st === 'go') { const c = this.w.cars.find(q => q.id === id); if (c && c.p && c.p.y < 6 && hd(c.p, this.vac) < 75) { this.vac.lure = id; this.vac.lureT = T + 7; } } return true;
    } return false;
  }
  put(it, o) { Object.assign(it, o); }
  // it is at the party. A tower that arrives without all its cups still counts, and the lost ones can follow
  home(it) { const same = [...this.items.values()].filter(o => o.st === IN && o.k === it.k); it.slot = same.length; it.st = IN; it.f = null; it.at = this.t; }
  spit(by) { const v = this.vac, n = this.of(VAC); v.hit = this.t; v.dizzy = this.t + 3.2; v.full = 0; n.forEach((it, i) => { const a = v.h + Math.PI + (i - (n.length - 1) / 2) * .7, f = this.fall(V(v.x, 3, v.z), V(Math.cos(a) * 13, 9, -Math.sin(a) * 13)); this.put(it, { st: FLY, by: -1, to: -1, f: this.arc(V(v.x, 3, v.z), this.rest(f.b), Math.max(.6, f.T)), p: f.b }); it.p = it.f.b; }); }
  // ---- one step of the world
  tick(dt) {
    this.t += dt; const t = this.t; for (const c of this.w.cars) if (c.p && !c.remote && this.mine(c)) this.ride(c, dt);
    for (const it of this.items.values()) if (it.st === FLY && t > it.f.t + it.f.T) { if (it.to === PARTY) this.home(it); else if (this.auth || t > it.f.t + it.f.T + 1.5 || true) this.put(it, { st: LOOSE, p: it.f.b, f: null }); }
    if (this.auth && this.phase === 'go') this.host(dt); this.sweep(dt); if (this.span) this.prop(dt); this.look();
  }
  // whoever knocks the tower over opens the way for all. If it was somebody else's car, their word usually comes first
  prop() { const S = this.span; if (this.opened) { S.drop(this.t - this.opened); S.tick(); return; } const near = this.w.cars.find(c => c.p && !c.remote && this.mine(c) && hd(c.p, S.tower) < 7 && c.p.y < 8); if (near) { this.by_ = near.id; this.byT = this.t; } if (this.t < (this.chk || 0)) return; this.chk = this.t + .1; if (!S.fallen()) return; this.brk ??= this.t; const mine = this.byT > this.brk - 2.5; if (mine || this.auth && this.t > this.brk + 1.5 || this.t > this.brk + 3) this.ask(['open', 0, mine ? this.by_ : -1, r2(this.t)]); }
  host(dt) {
    const t = this.t, L = this.items; if (t - this.t0 > this.night) { this.end(); return; }
    const last = this.wave >= this.waves.length - 1, open = [...L.values()].filter(i => !i.part && i.st !== IN && i.st !== GONE); if (last && !open.length) { this.done = true; this.end(); return; } if (!last && (this.wave < 0 || open.length <= Math.floor(this.team / 2) && open.every(i => i.st === CAR || i.st === FLY))) { if (!this.next) this.next = t + 1.2; if (t >= this.next) { this.next = 0; this.wave++; const at = {}; for (let i = 0; i < this.waves[this.wave]; i++) { const k = this.pick(this.wave); this.spawn(k, at[k] = Math.max(at[k] || 0, t + .6 + i * .8)); } if (this.wave === 1) this.vac = { x: this.P.base[0], z: this.P.base[2], h: Math.PI, st: 'go', v: 0, wake: t + 2.5, turn: 0 }; } }
  }
  end() { this.phase = 'end'; this.tEnd = this.t; const g = this.got(), k = g / this.total; this.stars = g >= this.total ? 3 : k >= .66 ? 2 : k >= .33 ? 1 : 0; }
  // ---- the vacuum goes straight until something stops it, like all of them, but it knows a full car when it sees one
  sweep(dt) {
    const v = this.vac; if (!v) return; if (!this.body) { const R = this.w.R; this.body = this.w.w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(v.x, 1.35, v.z)); const c = this.w.w.createCollider(R.ColliderDesc.cylinder(1.0, VR - .1).setCollisionGroups((8 << 16) | 2).setFriction(.2), this.body); this.w.surf.set(c.handle, 'vac'); }
    if (this.auth) {
      const t = this.t, g = this.ground, stop = t < v.wake || t < (v.dizzy || 0) || this.phase !== 'go'; let want = v.dir ?? v.h, sp = stop ? 0 : 15; v.tgt = -1;
      if (!stop) {
        let best = null, bs = 1e9; if (v.lure !== undefined && t < v.lureT) best = this.w.cars.find(c => c.id === v.lure); if (best && (!best.p || best.p.y > 6)) best = null; if (!best) { for (const c of this.w.cars) if (c.p && c.p.y < 6 && this.has(c)) { const d = hd(c.p, v); if (d < bs && d < 85) { bs = d; best = c; } } } let q = best && best.p; if (!best) for (const i of this.items.values()) if (i.st === LOOSE && i.p.y < 5) { const d = hd(i.p, v); if (d < bs && d < 60) { bs = d; q = i.p; } } if (best) v.tgt = best.id;
        v.stuck = (v.stuck || 0) - dt; if (q && v.stuck <= 0) { want = Math.atan2(-(q.z - v.z), q.x - v.x); sp = best ? 19 : 16; } const go = a => { const x = v.x + Math.cos(a) * (VR + 1.6), z = v.z - Math.sin(a) * (VR + 1.6); for (const s of [-1, 0, 1]) { const px = x - Math.sin(a) * s * (VR - .8), pz = z - Math.cos(a) * s * (VR - .8), n = g.near(V(px, 0, pz), 1.5, 0); if (n < 0 || g.room[n] < 2.5 || g.gate && g.gate.has(n)) return false; } return true; };
        if (!go(v.h)) { sp = 0; if (!(v.stuck > 0)) { v.stuck = 1.4 + this.r(); let b = null; const s0 = this.r() < .5 ? 1 : -1; for (let i = 1; i < 12 && b === null; i++) for (const s of [s0, -s0]) if (go(v.h + s * i * .27)) { b = v.h + s * (i * .27 + .12); break; } v.dir = b ?? v.h + Math.PI; } want = v.dir; } else if (v.stuck > 0) want = v.dir ?? v.h; else v.dir = want;
        for (const i of this.items.values()) if (i.st === LOOSE && i.p.y < 5 && hd(i.p, v) < VR + .6) { this.put(i, { st: VAC, by: -1, f: null }); v.full = t; }
      }
      let d = want - v.h; d = Math.atan2(Math.sin(d), Math.cos(d)); const tr = clamp(d * 4, -2.6, 2.6); if (t < (v.dizzy || 0)) v.h += 7 * dt * clamp((v.dizzy - t) / 1.5, 0, 1); else if (!stop) v.h += tr * dt; v.v += (sp * clamp(1.2 - Math.abs(d), .1, 1) - v.v) * (1 - Math.exp(-dt * 4)); v.x += Math.cos(v.h) * v.v * dt; v.z -= Math.sin(v.h) * v.v * dt;
    } else if (v.nx !== undefined) { const k = 1 - Math.exp(-dt * 9); v.age += dt; const px = v.nx + Math.cos(v.nh) * v.v * v.age, pz = v.nz - Math.sin(v.nh) * v.v * v.age; v.x += (px - v.x) * k; v.z += (pz - v.z) * k; const d = v.nh - v.h; v.h += Math.atan2(Math.sin(d), Math.cos(d)) * k; }
    this.body.setNextKinematicTranslation(V(v.x, 1.35, v.z));
    // it takes what is on a car in front of it, and gives everything back to whoever rams it from elsewhere
    if (this.t > v.wake && this.t > (v.dizzy || 0)) for (const c of this.w.cars) if (c.p && !c.remote && this.mine(c) && c.p.y < 4) { const d = sub(c.p, V(v.x, c.p.y, v.z)), l = len(d); if (l > VR + 3.4) continue; const front = (d.x * Math.cos(v.h) - d.z * Math.sin(v.h)) / (l || 1), it = this.has(c), into = -dot(c.v, d) / (l || 1); if (into > 13 && front < .45 && !(c.ram_ > this.t - 2)) { c.ram_ = this.t; this.ask(['ram', c.id]); } else if (it && front > .55 && l < VR + 2.6) this.ask(['vac', it.id, c.id]); }
  }
  // ---- what a load does to its car, and the car to its load
  ride(c, dt) {
    let L = this.load.get(c); if (!L) this.load.set(c, L = { x: 0, z: 0, vx: 0, vz: 0, a: V(), v: null, id: 0, h0: { ...c.h }, free: 0 }); const it = this.has(c), K = it && CARGO[it.k], v = c.v, n = c.n; if ((it ? it.id : 0) !== L.id) { L.id = it ? it.id : 0; L.x = L.z = L.vx = L.vz = 0; L.hold = .6; L.age = 0; L.free = it ? 0 : .5; L.max = 0; }
    c.h.acc = L.h0.acc * (K ? K.acc : 1); c.h.top = L.h0.top * (K ? K.top : 1); c.h.turn = L.h0.turn * (K ? K.turn : 1); L.hold = Math.max(0, (L.hold || 0) - dt); L.free = Math.max(0, L.free - dt);
    const was = L.v || v, dv = sub(v, was); L.v = v; if (c.events.some(e => e[0] === 'rescue')) { L.hold = 1; L.a = V(); return; } const jolt = len(V(dv.x, dv.y + G * dt, dv.z)); if (jolt > 40) { L.hold = .5; return; } const k = 1 - Math.exp(-dt * 22); L.a = V(lerp(L.a.x, dv.x / dt, k), lerp(L.a.y, dv.y / dt, k), lerp(L.a.z, dv.z / dt, k)); L.j = Math.max((L.j || 0) * Math.exp(-dt * 14), 0) + jolt; const ar = dot(L.a, c.r), af = dot(L.a, c.f), T = this.t;
    if (!it) { if (L.free <= 0 && this.phase === 'go' && !(c.limp > 0)) this.grab(c); return; }
    if (it.k === 'cups' && L.free <= 0) this.grab(c, it);
    if (K.heavy) { if (c.input.brake > .1 && c.speed > 3 && c.ground) c.push(mul(c.f, 15 * dt)); }   // it pushes from behind
    if (K.up) { if (c.air > .06) c.push(V(0, 17.5 * dt, 0)); else c.push(V(0, 4 * dt, 0)); if (c.air > .06) c.push(mul(V(c.v.x, 0, c.v.z), -.10 * dt)); }
    // it leans against every turn. w: how stiff, g: how much of a push it feels
    L.age += dt; const N = it.n, g = Math.min(1, L.age / 1.3) * (it.k === 'cups' ? .30 + .17 * N : it.k === 'balloon' ? .8 : .28), w2 = it.k === 'balloon' ? 22 : 46, dm = it.k === 'balloon' ? 3 : 5.4; L.vx += (-w2 * L.x - dm * L.vx - g * af) * dt; L.vz += (-w2 * L.z - dm * L.vz - g * ar) * dt; L.x += L.vx * dt; L.z += L.vz * dt; const lean = Math.hypot(L.x, L.z), cap = it.k === 'cups' ? 1.25 : it.k === 'balloon' ? 1.1 : .6; L.max = Math.max(L.max, lean); if (lean > cap) { L.x *= cap / lean; L.z *= cap / lean; }
    if (hd(c.p, this.P.party) < REACH && Math.abs(c.p.y - this.P.party.y) < 5) { this.ask(['in', it.id, c.id]); return; }
    if (L.hold > 0) return; const top = add(c.p, c.u, 1.8), roll = c.u.y < .35;
    if (it.k === 'cups' && N > 1 && (lean > 1.12 || L.j > K.hit)) { const s = norm(add(mul(c.f, L.x), c.r, L.z)); L.hold = .45; L.x *= .3; L.z *= .3; L.vx = L.vz = 0; L.j = 0; this.lose(c, it, add(c.p, c.u, 1.4 + N * 1.2), add(mul(v, .75), V(s.x * 7, 6, s.z * 7)), true); return; }
    if (L.j > K.hit || roll) { L.j = 0; this.lose(c, it, top, add(mul(v, .6), V((this.r() - .5) * 6, 8, (this.r() - .5) * 6))); }
  }
  lose(c, it, a, v, cup) { const f = this.fall(a, v), b = this.rest(f.b), T = Math.max(.35, f.T), id = 1000 + c.id * 200 + ((this.cn = (this.cn || 0) + 1) % 200); this.ask([cup ? 'cup' : 'fly', it.id, c.id, ...pv(a), ...pv(b), r2(T), -1, r2(this.t), ...(cup ? [id] : [])]); }
  // drive through what a clown holds out, over what lies about, or under what comes flying
  grab(c, cups) {
    for (const it of this.items.values()) {
      if (cups && (it.k !== 'cups' || !it.part || cups.n + it.n > 4 || it.id === cups.id)) continue; if (it.st === HOME) { if (this.offer(it.k) !== it) continue; const h = this.P.src[it.k].h; if (hd(c.p, h) < 2.9 && Math.abs(c.p.y - h.y) < 3) return this.ask(['take', it.id, c.id]); }
      else if (it.st === LOOSE) { if (hd(c.p, it.p) < 2.7 && Math.abs(c.p.y - it.p.y) < 3) return this.ask(['take', it.id, c.id]); }
      else if (it.st === FLY && this.t - it.f.t > .25) { const p = this.at(it), d = hd(p, c.p), dy = p.y - c.p.y, near = it.to === c.id && this.t > it.f.t + it.f.T - .07; if (d < 2.8 && dy < 3 && dy > -2 || near && d < 9.5 && Math.abs(dy) < 7) return this.ask(['take', it.id, c.id]); }
    }
  }
  // E: to a friend if there is one, else gently down in front
  throw(c) { const it = this.has(c); if (!it) return null; const q = this.aim(c); if (q) { const f = q.f; this.ask(['fly', it.id, c.id, ...pv(f.a), ...pv(f.b), r2(f.T), q.to, r2(this.t)]); return q; } this.lose(c, it, add(c.p, c.u, 1.8), add(mul(c.v, .7), V(c.f.x * 13, 7, c.f.z * 13))); return { to: -1 }; }
  // ---- what the others get to hear, and what is made of it
  snap(ack) { const S = [r2(this.t), this.phase, this.wave, r2(this.t0 || 0), r2(this.tEnd || 0), this.stars, this.team, this.done ? 1 : 0, r2(this.opened)], v = this.vac; return { s: S, i: this.list().filter(i => i.st !== GONE).map(i => { const a = [i.id, KINDS.indexOf(i.k), i.n, i.st, i.by, i.w, i.part ? 1 : 0]; if (i.st === IN) a.push(i.slot, r2(i.at)); else if (i.st === HOME) a.push(r2(i.at)); else if (i.st === FLY) a.push(i.to, ...pv(i.f.a), ...pv(i.f.b), r2(i.f.T), r2(i.f.t)); else if (i.st === LOOSE) a.push(...pv(i.p)); return a; }), v: v ? [r1(v.x), r1(v.z), r2(v.h), r1(v.v), v.tgt, r2(v.wake), r2(v.dizzy || 0), r2(v.hit || 0), v.full ? 1 : 0] : 0, a: ack }; }
  hear(m, ack, now) {   // now: seconds on this machine
    const [t, phase, wave, t0, tEnd, stars, team, done, opened] = m.s; if (t < (this.heard ?? -1)) return; const fresh = t > (this.heard ?? -1); this.heard = t; if (fresh) { const o = t - now; this.offs = this.offs || []; this.offs.push(o); if (this.offs.length > 40) this.offs.shift(); const best = Math.max(...this.offs), mine = this.t - now; this.t = now + (Math.abs(best - mine) > .5 ? best : mine + (best - mine) * .1); } Object.assign(this, { phase, wave, t0, tEnd, stars, done: !!done, opened: opened || 0 }); if (team !== this.team) { this.team = team; this.waves = [team + 1, team + 1, team + 2]; this.total = this.waves.reduce((a, b) => a + b, 0); }
    const old = this.items; this.items = new Map(); for (const a of m.i) { const [id, k, n, st, by, w, part] = a, it = { id, k: KINDS[k], n, st, by, w, part, f: null, at: 0, slot: -1, p: this.P.src[KINDS[k]].h, to: -1 }; if (st === IN) { it.slot = a[7]; it.at = a[8]; } else if (st === HOME) it.at = a[7]; else if (st === FLY) { it.to = a[7]; it.f = { a: vp(a, 8), b: vp(a, 11), T: a[14], t: a[15] }; it.p = it.f.b; } else if (st === LOOSE) it.p = vp(a, 7); this.items.set(id, it); }
    this.out = this.out.filter(q => q[0] > ack); for (const q of this.out) this.do(q.slice(1), false); void old;
    if (m.v) { const [x, z, h, s, tgt, wake, dizzy, hit, full] = m.v; if (!this.vac) this.vac = { x, z, h, v: s }; Object.assign(this.vac, { nx: x, nz: z, nh: h, v: s, tgt, wake, dizzy, hit, full, age: 0, st: 'go' }); }
  }
  // told by somebody else: each wish once, in order
  told(who, q) { if (q[0] <= (this.last[who] || 0)) return; this.last[who] = q[0]; this.do(q.slice(1), true); }
  // the host has left and this machine decides from now on
  promote() { this.nid = Math.max(0, ...[...this.items.keys()].filter(i => i < 1000)) + 1; this.next = 0; this.out = []; if (this.vac) { this.vac.st = 'go'; this.vac.turn = 0; } }
  gone(id) { for (const it of this.items.values()) if (it.st === CAR && it.by === id) { const c = this.w.cars.find(q => q.id === id), p = c && c.p ? this.rest(sub(c.p, V(0, .6, 0))) : this.P.src[it.k].h; this.put(it, { st: LOOSE, p, by: -1 }); } }
  // ---- what changed since the last look, for eyes and ears
  look() {
    const S = this.seen; for (const it of this.items.values()) { const o = S.get(it.id), sh = it.st === HOME && this.t >= it.at && this.offer(it.k) === it; if (!o || o.st !== it.st || o.by !== it.by || o.n !== it.n || o.sh !== sh) { if (o && it.st === CAR && o.st !== CAR) this.ev.push(['take', it, o.st, o.to]); else if (o && it.st === CAR && it.n < o.n) this.ev.push(['cup', it]); else if (o && it.st === CAR && it.n > o.n) this.ev.push(['stack', it]); else if (it.st === FLY && (!o || o.st !== FLY)) this.ev.push([it.to === -1 ? 'drop' : 'throw', it, o ? o.st : CAR]); else if (o && it.st === LOOSE && o.st !== LOOSE) this.ev.push(['land', it]); else if (it.st === IN && (!o || o.st !== IN)) this.ev.push(['in', it, o ? o.st : IN]); else if (it.st === VAC && (!o || o.st !== VAC)) this.ev.push(['gulp', it, o ? o.st : 0]); else if (sh && !(o && o.sh)) this.ev.push(['pop', it]); S.set(it.id, { st: it.st, by: it.by, n: it.n, to: it.to, sh }); } }
    for (const id of S.keys()) if (!this.items.has(id)) S.delete(id); if (this.wave !== this.w_) { this.w_ = this.wave; if (this.wave >= 0) this.ev.push(['wave', this.wave]); } if (this.phase !== this.ph_) { this.ph_ = this.phase; this.ev.push(['phase', this.phase]); } if (this.opened && !this.op_) { this.op_ = 1; this.ev.push(['open', this.t - this.opened]); } const v = this.vac; if (v) { if (v.hit !== this.vh_) { this.vh_ = v.hit; if (v.hit) this.ev.push(['ram']); } if (this.t > v.wake && !this.vw_) { this.vw_ = 1; this.ev.push(['wake']); } if (v.tgt !== this.vt_) { this.vt_ = v.tgt; if (v.tgt >= 0) this.ev.push(['hunt', v.tgt]); } }
  }
  dispose() { if (this.body) this.w.w.removeRigidBody(this.body); }
}
void clone;
