// What happens on the course: marbles that roll over the quay, a tail that sweeps the avenue (and once its owner has moved, somebody who is late with a hand cart), a turntable that pushes everybody sideways, and a row of dominoes that falls into the street on the last lap. Follows the race clock like the machines of the other courses.
import { Machine, knock, hash } from '../../sim/machines.js'; import { V, clamp } from '../../sim/math.js';
const mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = clamp((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k); }, TAU = Math.PI * 2;
export const MARB = [{ x: 44, P: 5.2, o: 0 }, { x: 36, P: 5.2, o: 2.6 }, { x: -4, P: 6.1, o: 1.2 }], MR = 1.75, N0 = 325, N1 = 354.6;
// where the marble i is at t: down over the quay, against the edge, and back up again
export const marble = (i, t) => { const q = MARB[i], u = mod(t + q.o, q.P) / q.P * 2, k = u < 1 ? u ** 1.5 : 1 - ss(0, 1, u - 1); return { x: q.x + 3.2 * Math.sin(u * Math.PI), z: N0 + (N1 - N0) * k }; };
// the tail: from its root straight up the avenue, and to both sides
export const ROOT = { x: 0, z: 98.4 }, TAIL = 22.5, wag = t => .86 * Math.sin(t * TAU / 4.6) + .14 * Math.sin(t * TAU / 2.3 + 1);
export const DISC = { x: 130, z: 181, r: 8.6 }, SPIN = 1.25;
export const CART = t => { const u = mod(t, 15) / 15; return u < .5 ? 58 + 96 * ss(0, 1, u * 2) : 154 - 96 * ss(0, 1, u * 2 - 1); };
export const TILES = Array.from({ length: 14 }, (_, i) => ({ x: 219.9, z: 224 + i * 4.5 })), TH = 9.4, TW = 3.7, FALL = .55, STEP = .13;
export class Course extends Machine {
  constructor(w) {
    super(w, {}); const T = w.track, near = (x, z) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - x, T.P[i].z - z) + Math.abs(T.P[i].y) * 3; if (d < bd) { bd = d; b = i; } } return b; }, lat = (i, x, z) => (x - T.P[i].x) * T.R[i].x + (z - T.P[i].z) * T.R[i].z; this.T = T;
    this.M_ = MARB.map(q => { const i = near(q.x, 338); return { s: T.S[i], lat: z => lat(i, q.x, z) }; }); const j = near(0, 84); this.tail = { s: T.S[j], at: x => { const k = near(x, 84); return [T.S[k], lat(k, x, 84)]; } }; const a = near(212, TILES[0].z), b = near(212, TILES[13].z); this.row = [T.S[a], T.S[b], Math.sign(lat(a, 219, TILES[0].z)) || 1]; this.bt = 0; this.awake = false; this.t0 = null;
    this.tiles = TILES.map(() => this.body(w.R.ColliderDesc.cuboid(TH / 2, .55, TW / 2), { g: (4 << 16) | 0xffff, f: .8 }));
  }
  reset() { this.t0 = null; for (const k of this.tiles) this.move(k, null); }
  // how far the tile i has fallen, 0 to 1
  down(i, t = this.bt) { if (this.t0 === null) return 0; const u = (t - this.t0 - i * STEP) / FALL; return u <= 0 ? 0 : u >= 1 ? 1 : u * u; }
  tick(dt, t) {
    this.bt = t; const racing = !this.w.roam; this.cars(c => { const dx = c.p.x - DISC.x, dz = c.p.z - DISC.z, on = (racing || this.awake) && dx * dx + dz * dz < DISC.r * DISC.r && c.p.y < 3.4 && c.ground; if (on) { c.belt = V(-SPIN * -dz, 0, -SPIN * dx); c.plat = true; } else if (c.plat) { c.belt = null; c.plat = false; } });
    if (!racing) { if (this.t0 !== null) this.reset(); return; } const L = this.T.len;
    if (this.t0 === null && this.w.cars.some(c => c.prog > L + this.row[0] - 74 && c.prog < L * 2)) { this.t0 = t; this.say('tiles', V(214, 4, 230)); }
    TILES.forEach((q, i) => { const k = this.down(i, t), a = k * Math.PI / 2, R = TH / 2; if (!k) return this.move(this.tiles[i], null); if (k < 1) this.fell = i; if (k >= 1) this.move(this.tiles[i], V(q.x - R, .56, q.z), { x: 0, y: 0, z: 0, w: 1 }, dt); else { this.move(this.tiles[i], null); this.cars(c => { if (Math.abs(c.p.z - q.z) < TW / 2 + 1.6 && c.p.y < 6) for (const r of [TH * .92, TH * .6]) knock(c, V(q.x - Math.sin(a) * r, Math.cos(a) * r + .5, q.z), V(-Math.cos(a) * 22, 0, 0), 1.7, dt, { max: 20, e: .8, up: .05 }); }); } });
    this.cars(c => {
      const p = c.p; if (p.y > 6) return;
      if (p.z > 318 && p.z < 358) MARB.forEach((q, i) => { if (Math.abs(p.x - q.x) > 12) return; const a = marble(i, t), b = marble(i, t - dt); if (knock(c, V(a.x, MR, a.z), V((a.x - b.x) / dt, 0, (a.z - b.z) / dt), MR + .1, dt, { max: 24, e: .7, up: .06 }) > 4) this.say('marble', V(a.x, 1, a.z)); });
      if (Math.abs(p.x) < 30 && p.z > 60 && p.z < 106) { if (!this.awake) { const a = wag(t), b = wag(t - dt); for (let r = 8; r <= TAIL; r += 2.4) { const x = ROOT.x + Math.sin(a) * r, z = ROOT.z - Math.cos(a) * r; if (Math.abs(x - p.x) + Math.abs(z - p.z) > 9) continue; if (knock(c, V(x, 1.2, z), V((Math.sin(a) - Math.sin(b)) * r / dt, 0, -(Math.cos(a) - Math.cos(b)) * r / dt), 1.35, dt, { max: 24, e: .75, up: .10 }) > 5) { this.say('tail', V(x, 1, z)); break; } } } else { const z = CART(t), v = (z - CART(t - dt)) / dt; if (knock(c, V(0, 2, z), V(0, 0, v), 3.1, dt, { max: 24, e: .8, up: .08 }) > 4) this.say('cart', V(0, 2, z)); } }
    });
  }
  busy() { return false; } hums() { return []; }
  // the others look ahead as far as a person does
  mind(c, b) {
    const L = this.T.len, to = s => { const d = mod(s - c.s, L); return d > L / 2 ? d - L : d; }, soon = d => this.bt + Math.max(0, d) / Math.max(12, c.speed) * .75;
    for (let i = 0; i < MARB.length; i++) { const q = this.M_[i], d = to(q.s); if (d > -5 && d < 36) return { lat: q.lat(marble(i, soon(d)).z), r: MR + 2.0 }; }
    const d = to(this.tail.s); if (d > -16 && d < 46) { if (this.awake) { const z = CART(soon(d)); if (d > -3 && z > 72 && z < 98) return { lat: this.tail.at(0)[1] + (z - 84), r: 5 }; } else return { aim: -Math.sign(this.latS ??= this.side()) * 6 * (hash(c.id, Math.floor(c.prog / L)) < .8 ? 1 : .2) }; }
    const e = to(this.row[0]), n = this.row[1] - this.row[0]; if (this.t0 !== null && e < 34 && e > -n - 6) return { aim: -this.row[2] * 4.4 }; return null;
  }
  side() { const T = this.T; let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x, T.P[i].z - 84) + Math.abs(T.P[i].y) * 3; if (d < bd) { bd = d; b = i; } } return T.R[b].z; }   // which side of the course the one with the tail lies on: +z
}
