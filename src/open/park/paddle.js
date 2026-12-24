// The duck at large: round the island when nobody wants anything, to one of the two landings when somebody does, and where you want to go once you sit on her back.
import { V, clamp, turn, facing, lerp } from '../../tale/stage.js'; import { sfx } from '../../audio.js'; import { ROUND } from './day.js';
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), ISLE = { x: 1812, z: 706, r: 66 };
export class Paddle {
  constructor(S, duck) { this.S = S; this.d = duck; this.m = 'round'; this.i = 0; this.v = 0; this.rT = 0; this.nap = 4; this.mind = 0; }
  // how far one can swim in that direction before it gets shallow or there is the island
  open(x, z) { return Math.min(this.S.turf.land.deep(x, z) - 4.4, (Math.hypot(x - ISLE.x, z - ISLE.z) - ISLE.r) * .2); }
  // to: { x, z, yaw }, there she waits
  come(to) { this.m = 'come'; this.to = to; this.path = this.way(to); } round() { this.m = 'round'; this.nap = 3; } still() { this.m = 'still'; this.v = 0; }
  // round the island, never over it
  way(to) { const p = this.d.p, L = [], hit = (a, b) => { const dx = b.x - a.x, dz = b.z - a.z, k = clamp(((ISLE.x - a.x) * dx + (ISLE.z - a.z) * dz) / (dx * dx + dz * dz + 1), 0, 1); return Math.hypot(a.x + dx * k - ISLE.x, a.z + dz * k - ISLE.z) < ISLE.r + 6; }; if (hit(p, to)) { const a = Math.atan2(p.z - ISLE.z, p.x - ISLE.x), b = Math.atan2(to.z - ISLE.z, to.x - ISLE.x), t = turn(b - a), n = Math.ceil(Math.abs(t) / .7); for (let i = 1; i < n; i++) { const q = a + t * i / n; L.push({ x: ISLE.x + Math.cos(q) * (ISLE.r + 34), z: ISLE.z + Math.sin(q) * (ISLE.r + 34) }); } } L.push(to); return L; }
  toward(g, v, dt) { const d = this.d, w = turn(facing(d.p, g) - d.dir); d.dir += clamp(w, -1.5 * dt, 1.5 * dt); this.v += (v * clamp(1.25 - Math.abs(w), .15, 1) - this.v) * (1 - Math.exp(-dt * 1.6)); this.slide(dt); }
  slide(dt) { const d = this.d, x = d.p.x + Math.cos(d.dir) * this.v * dt, z = d.p.z - Math.sin(d.dir) * this.v * dt, a = this.open(x, z); if (a > 0 || a > this.open(d.p.x, d.p.z)) { d.p.x = x; d.p.z = z; } else { const e = 3, gx = this.open(d.p.x + e, d.p.z) - this.open(d.p.x - e, d.p.z), gz = this.open(d.p.x, d.p.z + e) - this.open(d.p.x, d.p.z - e), l = Math.hypot(gx, gz) || 1; d.p.x += gx / l * 6 * dt; d.p.z += gz / l * 6 * dt; this.v *= Math.exp(-dt * 3); const w = turn(Math.atan2(-gz, gx) - d.dir); if (this.m === 'ride') d.dir += clamp(w, -.8 * dt, .8 * dt); } }
  tick(dt) {
    const S = this.S, d = this.d, W = S.water, wl = S.turf.land.wl; if (d.wet === false) { W.boat(null); return; } if (this.m === 'round') {
      if ((this.nap -= dt) < 0) { this.nap = 5 + Math.random() * 7; const k = Math.random(); if (k < .35) { d.set({ dab: 1 }); d.a.in(1.9, { dab: 0 }); W.ring(d.p.x, d.p.z, .5); } else if (k < .6) { d.set({ preen: 1 }); d.a.in(2.2, { preen: 0 }); } else if (k < .8) d.flap(1); else d.shake(.6); }
      const g = ROUND[this.i]; if (flat(d.p, g) < 26) this.i = (this.i + 1) % ROUND.length; this.toward(g, d.a.v.dab > .3 ? 1 : 7.5, dt);
    } else if (this.m === 'come') { const g = this.path[0], e = flat(d.p, g); if (this.path.length > 1) { if (e < 22) this.path.shift(); this.toward(g, 24, dt); } else if (e < 1.6) { this.v *= Math.exp(-dt * 5); const w = turn((g.yaw ?? d.dir) - d.dir); d.dir += clamp(w, -1.2 * dt, 1.2 * dt); if (Math.abs(w) < .04) { this.m = 'wait'; this.v = 0; } } else { const w = turn(facing(d.p, g) - d.dir); d.dir += clamp(w, -2.2 * dt, 2.2 * dt); const v = Math.min(22, 2.5 + e * .7) * clamp(1.2 - Math.abs(w), .1, 1); this.v += (v - this.v) * (1 - Math.exp(-dt * 3)); d.p.x += Math.cos(d.dir) * this.v * dt; d.p.z -= Math.sin(d.dir) * this.v * dt; } }
    else if (this.m === 'ride') { const I = S.sess.me.c.input, v = I.gas > .1 ? 31 * Math.max(I.gas, .6) : I.brake > .1 ? -8 : 0; this.v += (v - this.v) * (1 - Math.exp(-dt * (v ? .9 : .5))); this.sw = (this.sw || 0) + (I.steer - (this.sw || 0)) * (1 - Math.exp(-dt * 4)); d.dir -= this.sw * (.5 + .7 * clamp(Math.abs(this.v) / 14, 0, 1)) * (this.v < -1 ? -1 : 1) * dt; this.slide(dt); d.set({ roll: this.sw * .5, ahead: clamp((this.v - 16) / 30, 0, .5) }); }
    if (this.m !== 'still') d.swim(Math.abs(this.v)); W.boat(d.p, d.dir, Math.abs(this.v)); d.p.y = wl + Math.sin(S.sess.t * 1.3) * .12;
    if ((this.rT -= dt) < 0) { this.rT = Math.abs(this.v) > 4 ? .5 : 1.6; W.ring(d.p.x - Math.cos(d.dir) * 6, d.p.z + Math.sin(d.dir) * 6, Math.abs(this.v) > 4 ? .22 : .14); if (this.m === 'ride' && Math.abs(this.v) > 8) sfx('splash', { ...S.near(d.p), v: .10 }); }
  }
}
