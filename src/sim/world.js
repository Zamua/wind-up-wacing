// The physical room: what you drive on, what you bump into, and the loose things that fly.
import { V, add, sub, mul, dot, len, norm, basis, rot, qmul, qconj, clamp, lerp, sat } from './math.js';
import { Track } from './track.js'; import { Car, G, SURF } from './car.js';
export const DT = 1 / 120, LINE = .3;   // LINE: the middle of the car may stand this far outside the middle of the tape for nothing
export const PROPS = { // half sizes in units, mass, how it is drawn
  block: { box: [1.6, 1.6, 1.6], m: .16 }, domino: { box: [.22, 1.25, .62], m: .05 }, crayon: { cyl: [.44, 5.2], m: .10 }, marble: { ball: .85, m: .12 }, ball: { ball: 1.35, m: .05, r: .5 }, coin: { flat: [1.35, .11], m: .05 }, can: { cyl2: [1.9, 2.9], m: .4 }, cereal: { box: [.42, .16, .42], m: .01 }, cork: { cyl2: [.65, 1.2], m: .04 }, duck: { ball: 2.2, m: .1, r: .5 }, sock: { ball: 1.6, m: .06 },
};
export class World {
  constructor(R, J, buf, opt = {}) {
    this.R = R; this.J = J; const w = this.w = new R.World(V(0, -G, 0)); w.timestep = DT; w.integrationParameters.numSolverIterations = 4; this.surf = new Map(); this.track = new Track(J, buf); this.cars = []; this.props = []; this.pieces = []; this.q = new R.EventQueue(true); this.t = 0; this.hits = [];
    for (const c of J.cols) { const v = new Float32Array(buf.slice(c.p, c.p + c.v * 12)), x = new Uint32Array(buf.slice(c.x, c.x + c.i * 4)); this.fixed(R.ColliderDesc.trimesh(v, x, R.TriMeshFlags ? R.TriMeshFlags.FIX_INTERNAL_EDGES | R.TriMeshFlags.DELETE_DEGENERATE_TRIANGLES | R.TriMeshFlags.DELETE_DUPLICATE_TRIANGLES : undefined), c.s); }
    const b = J.bounds, h = b[4]; for (const [x, z, sx, sz] of [[b[0] - 6, 0, 5, 300], [b[1] + 6, 0, 5, 300], [0, -b[2] + 6, 300, 5], [0, -b[3] - 6, 300, 5]]) this.fixed(R.ColliderDesc.cuboid(sx, h * 2, sz).setTranslation(x, h, z), 'prop'); this.fixed(R.ColliderDesc.cuboid(300, 5, 300).setTranslation(0, -7, 0), 'wood');
    if (!opt.bare) for (const p of J.props) this.prop(p); w.step();   // without a first step no ray hits anything
    this.surfOf = c => this.surf.get(c.handle) || 'prop';
  }
  fixed(d, s) { const c = this.w.createCollider(d.setFriction(.5).setRestitution(.1).setCollisionGroups((4 << 16) | 0xffff)); this.surf.set(c.handle, s); return c; }
  prop(p) {
    const R = this.R, K = PROPS[p.k]; if (!K) return; const D = R.ColliderDesc; let d, y = 0, q = { x: 0, y: Math.sin(p.r / 2), z: 0, w: Math.cos(p.r / 2) };
    if (K.box) { d = D.cuboid(...K.box); y = K.box[1]; } else if (K.ball) { d = D.ball(K.ball); y = K.ball; } else if (K.cyl) { d = D.cylinder(K.cyl[1], K.cyl[0]).setRotation({ x: 0, y: 0, z: Math.SQRT1_2, w: Math.SQRT1_2 }); y = K.cyl[0]; } else if (K.cyl2) { d = D.cylinder(K.cyl2[1], K.cyl2[0]); y = K.cyl2[1]; } else { d = D.cylinder(K.flat[1], K.flat[0]); y = K.flat[1]; }
    const b = this.w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(p.p[0], p.p[1] + y + .02, p.p[2]).setRotation(q).setLinearDamping(.25).setAngularDamping(.6)); this.w.createCollider(d.setMass(K.m).setFriction(.5).setRestitution(K.r || .2).setCollisionGroups((1 << 16) | 0xffff), b); b.sleep(); const o = { k: p.k, b, home: { p: b.translation(), q: b.rotation() }, c: p.c || 0, id: this.props.length }; this.props.push(o); return o;
  }
  tidy() { for (const o of this.props) { o.b.setTranslation(o.home.p, false); o.b.setRotation(o.home.q, false); o.b.setLinvel(V(), false); o.b.setAngvel(V(), false); o.b.sleep(); } }
  add(kind, dims, id, opt = {}) { const c = new Car(this.R, this.w, kind, dims, id, { ...opt, surfOf: this.surfOf }); c.world_ = this; c.idx = -1; c.s = 0; c.prog = 0; c.lat = 0; c.lost = 0; c.off = 0; c.ghost = 0; for (const k of c.cols) this.surf.set(k.handle, 'car' + id); this.cars.push(c); return c; }
  remove(c) { this.cars = this.cars.filter(o => o !== c); this.w.removeRigidBody(c.body); }
  ground(p) { const h = this.w.castRay(new this.R.Ray(p, { x: 0, y: -1, z: 0 }), 7, true, undefined, (1 << 16) | 4); return h ? h.timeOfImpact : 9; }
  gate(i) { if (!this.gt) { const T = this.track, G = this.gt = new Uint8Array(T.n); for (let j = 0; j < T.n; j++) { const a = T.St[j], b = T.St[(j + 1) % T.n]; if ((a === 'tape' || a === 'ttape') && (b === 'plastic' || b === 'card')) { let d = 0; for (let k = j; d < 26; k = (k + T.n - 1) % T.n) { G[k] = 1; d += T.S[k + 1] - T.S[k]; } for (let k = j, m = 0; m < 14; m++, k = (k + 1) % T.n) G[k] = 1; } } } return this.gt[i]; }   // the mouth of a ramp gathers cars in
  blocks() { if (this.bk) return this.bk; const T = this.track, R = this.R, B = this.bk = new Array(T.n).fill(null); this.w.step(); for (let i = 0; i < T.n; i += 2) { const st = T.St[i]; if (st === 'air' || st === 'loop') continue; const w = T.W[i], u = T.U[i]; let L = null; const ex = st === 'plastic' || st === 'card' ? -.6 : 1.2; for (let l = -w / 2 - ex; l <= w / 2 + ex; l += .8) { const o = add(add(T.P[i], T.R[i], l), u, 2.6), h = this.w.castRay(new R.Ray(o, mul(u, -1)), 3, true, undefined, (1 << 16) | 4); if (h && h.timeOfImpact < 2.25) (L = L || []).push(l); } if (L && L.length < 14) B[i] = B[(i + 1) % T.n] = L; } return B; }   // furniture standing on the course
  // where on the grid: two abreast, staggered behind the line
  grid(k) { const s = -6 - k * 4.6, a = this.track.at(s); return { p: add(a.p, a.r, (k % 2 ? 1 : -1) * a.w * .23), t: a.t, u: a.u, s }; }
  put(c, k) { const g = this.grid(k); c.place(g.p, g.t, g.u); c.prog = g.s; c.idx = this.track.idx(g.s); c.s = (g.s + this.track.len) % this.track.len; c.lost = c.off = 0; c.stuck = 0; c.at = null; c.safe = g.s; c.out = c.offK = 0; c.cut = null; }
  locate(c, dt) {
    const T = this.track, f = T.find(c.p, c.idx), L = T.len; if (f.d < 26 && !(f.d > f.w / 2 + 9 && f.h < -5)) { let ds = f.s - c.s; if (ds > L / 2) ds -= L; if (ds < -L / 2) ds += L; if (Math.abs(ds) < 60) { c.prog += ds; c.s = f.s; c.idx = f.i; } } c.lat = f.lat; c.w_ = f.w;
    if (dt > 0 && (T.St[c.idx] === 'plastic' || T.St[c.idx] === 'loop') && f.h < 3 && f.h > -1 && Math.abs(f.lat) < f.w / 2 + 1.2) {   // moulded track holds on to its cars a little
      const U = T.U[f.i], over = Math.abs(f.lat) - (f.w / 2 - 1.9), k = c.ground >= 3 ? 9 : 24; c.push(mul(U, -k * dt)); if (over > 0) c.push(mul(T.R[f.i], -Math.sign(f.lat) * Math.min(over, 1.5) * 26 * dt)); if (c.speed > 6) { const j = (f.i + 2) % T.n, y = dot(sub(T.T[j], T.T[f.i]), T.R[f.i]) / 2 * c.speed; c.body.applyTorqueImpulse(mul(U, -(y * .5) * 2.2 * c.m * dt), true); }
    }
    if (dt > 0 && c.idx >= 0) {   // a little help over the gaps, and cushions along the narrow places high above the floor
      const S0 = T.St[c.idx], R_ = T.R[c.idx], lv = dot(c.v, R_); if (S0 === 'air' && c.speed > 12 && Math.abs(f.lat) < 14) c.push(mul(R_, (-f.lat * 3.2 - lv * 1.7) * dt)); else if ((S0 === 'soft' || S0 === 'card' && T.P[c.idx].y > 9 || this.gate(c.idx)) && f.h > -1.5 && f.h < 4) { let w = f.w; for (let k = 4; k < 22; k += 4) w = Math.min(w, T.W[(c.idx + k) % T.n]); const over = Math.abs(f.lat) - (w / 2 - 1.7), sg = Math.sign(f.lat); if (over > 0 && over < 6) c.push(mul(R_, -sg * (Math.min(over, 2.4) * 24 + Math.max(0, lv * sg) * 5) * dt)); }
    }
    const st = T.St[c.idx], air = st === 'air', under = f.h < -1.7 && (st === 'card' || st === 'plastic' || st === 'soft') && Math.abs(f.lat) < f.w / 2, low = f.h < -4.5 || under, wide = Math.abs(f.lat) > f.w / 2 + 11, bad = c.ground >= 2 && (low || wide) || f.d > 32; c.lost = bad ? c.lost + dt : Math.max(0, c.lost - dt * 2); if (!bad && c.ground >= 3 && !air && Math.abs(f.lat) < f.w / 2 + (['tape', 'ttape'].includes(st) ? LINE : -.5) && c.u.y > .3) c.safe = c.prog; c.wrong = c.speed > 6 && dot(c.f, T.T[c.idx]) < -.3 ? (c.wrong || 0) + dt : 0;
    if (c.hurt > 0) { c.cut = null; c.out = c.offK = 0; c.lost = Math.min(c.lost, .6); } else if (dt > 0) { const why = this.lines(c, f, dt, st, low); if (why) return this.rescue(c, why); }
    if (c.lost > (low ? .9 : 2.2) || c.flip > 1.1 || c.p.y < -4 || this.unstick(c, dt)) return this.rescue(c); return false;
  }
  // the lines count. A wheel on the tape is free; past it the car slows, more the further out it is. All four wheels outside for too long, or further along the course than it has driven out there, and it goes back to where it left
  lines(c, f, dt, st, low) {
    const T = this.track, on = st === 'tape' || st === 'ttape' || st === 'soft', out = on && !low && f.h < 3 ? Math.abs(f.lat) - f.w / 2 : -9, down = c.ground >= 2; if (down || out < 0) c.out = Math.max(0, out - LINE); c.offK = down ? sat(c.out / 3.6) ** .65 : 0;
    const gone = out > LINE + .9; if (!c.cut) { if (gone && down) { c.cut = { s: c.prog, d: 0, t: 0 }; c.events.push(['off']); } return null; }
    const q = c.cut; q.d += Math.abs(c.speed) * dt; if (down && gone) q.t += dt * (dot(c.v, T.R[c.idx]) * Math.sign(f.lat) < -3 ? .4 : 1); if (c.prog - q.s > q.d * 1.25 + 12) return 'cut'; if (q.t > 2.4) return 'out';
    if (!gone && (down || st === 'air')) { q.in = (q.in || 0) + dt; if (q.in > .25) c.cut = null; } else q.in = 0; return null;
  }
  // whoever has been trying for a while and is still in the same place gets a hand
  unstick(c, dt) { const I = c.input, a = c.at; if (this.held || c.limp > 0 || !a || (a.x - c.p.x) ** 2 + (a.y - c.p.y) ** 2 + (a.z - c.p.z) ** 2 > 25) { c.at = { x: c.p.x, y: c.p.y, z: c.p.z }; c.stuck = 0; return false; } if (I.gas > .3 || I.brake > .3) c.stuck += dt; return c.stuck > 2.8; }
  rescue(c, why) { let s = c.safe - 3; const T = this.track; for (let i = 0; i < 40 && ['air', 'loop'].includes(T.at(s).st); i++) s -= 3; let lat = null; for (const p of this.pieces) { let ds = (p.s - s) % T.len; if (ds < 0) ds += T.len; if (ds < 17 && p.rad > 0) { s -= 17 - ds; if (p.want) lat = p.lat; } } let v0 = 13; for (let q = 0; q < 34; q += 2) if (['air', 'loop'].includes(T.at(s + q).st)) { s += Math.min(0, q - 14); v0 = 33; break; }   // with a run-up, where there is something to jump or to loop
    const a = T.at(s); c.place(add(a.p, a.r, lat ?? a.o * .5), a.t, a.u); c.body.setLinvel(mul(a.t, v0), true); c.prog = s; c.s = ((s % T.len) + T.len) % T.len; c.idx = a.i; c.lost = 0; c.out = c.offK = 0; c.cut = null; c.stuck = 0; c.at = null; c.safe = s; c.ghost = 1.6; c.events.push(['rescue', why]); return true; }
  step() {
    const dt = DT; this.t += dt; for (const p of this.pieces) p.tick && p.tick(this, dt); if (this.gifts) this.gifts.tick(dt, this.clock ?? this.t); for (const c of this.cars) if (c.ride && !c.remote) (c.ride.by || this.gifts).drive(c, dt); else if (!c.remote) { c.step(dt); c.locate_ = this.locate(c, dt); if (c.ghost > 0) { c.ghost -= dt; } } else c.follow && c.follow(dt);
    if ((this.k_ = (this.k_ | 0) + 1) % 12 === 0) for (const c of this.cars) { if (c.remote || !c.p) continue; let tow = 0; for (const o of this.cars) if (o !== c && o.p) { const d = sub(o.p, c.p), x = dot(d, c.f); if (x > 3 && x < 15 && Math.abs(dot(d, c.r)) < 1.5 && Math.abs(d.y) < 3 && c.speed > 24) tow = 1; } c.tow = clamp((c.tow || 0) + (tow ? .12 : -.2), 0, 1); }
    this.w.step(this.q); this.q.drainContactForceEvents(e => { const f = e.totalForceMagnitude(); if (f < 90) return; const a = this.surf.get(e.collider1()), b = this.surf.get(e.collider2()); this.hits.push([f * dt, a, b, e]); if (this.hits.length > 24) this.hits.shift(); });
  }
}
