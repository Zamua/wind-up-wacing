// What one has to look out for in the race: whoever sits at a table stretches a leg out now and then, right across the way under it, and in front of the cinema the short way round leads through the wet. Follows the race clock like the machines of the other courses.
import { Machine, knock, hash } from '../../sim/machines.js'; import { V, clamp } from '../../sim/math.js';
const mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = clamp((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k); };
// where they sit (x, z), which way they look along z, how often a leg comes out, and when first
export const SEATS = [{ x: 1590, z: -646, d: 1, P: 6.6, o: 2.2 }, { x: 1470, z: -646, d: 1, P: 7.4, o: 5.0 }, { x: 1350, z: -554, d: -1, P: 5.9, o: 1.1 }], IN = 15, OUT = 29, SIDE = 4.2, TOE = 8.4, R = 4.6;
export const WET = { x: 1897, z: -386, a: 13, b: 9.5 };
// how far ahead of its owner a shoe stands at t: out quickly, a while there, and slowly back
export const shoe = (i, t) => { const u = mod(t + SEATS[i].o, SEATS[i].P); return IN + (OUT - IN) * (ss(0, .55, u) - ss(2.9, 3.8, u)); };
export class Dodge extends Machine {
  constructor(w) {
    super(w, {}); const T = w.track, near = (x, z) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - x, T.P[i].z - z) + Math.abs(T.P[i].y - 6) * 3; if (d < bd) { bd = d; b = i; } } return b; };
    const lat = (i, x, z) => (x - T.P[i].x) * T.R[i].x + (z - T.P[i].z) * T.R[i].z; this.S = SEATS.map(q => { const x = q.x - q.d * SIDE, i = near(x, q.z + q.d * 40); return { ...q, x, s: T.S[i], lat: X => lat(i, x, q.z + q.d * (X + TOE)) }; }); { const i = near(WET.x, WET.z); this.wet = { s: T.S[i], side: -Math.sign(lat(i, WET.x, WET.z)) || 1 }; } this.bt = 0;
  }
  tick(dt, t) {
    this.bt = t; if (this.w.roam) return;
    this.cars(c => {
      const p = c.p; if (p.y > 10) return; const a = (p.x - WET.x) / WET.a, b = (p.z - WET.z) / WET.b; if (a * a + b * b < 1 && c.ground) { if (!(c.slick > 0)) c.events.push(['slide']); c.slick = .25; c.slip = .42; }
      this.S.forEach((q, i) => { if (Math.abs(p.x - q.x) > 14 || Math.abs(p.z - q.z) > 60) return; const X = shoe(i, t), v = V(0, 0, q.d * (X - shoe(i, t - dt)) / dt); for (const e of [TOE, 0]) knock(c, V(q.x, 8, q.z + q.d * (X + e)), v, R, dt, { max: 20, e: .6, up: .08 }); });
    });
  }
  busy() { return false; } hums() { return []; }
  // they see what a person sees: a shoe that is out, or one that has just begun to move. And who likes a gamble takes the wet side
  mind(c, b) {
    const L = this.w.track.len, to = s => { const d = mod(s - c.s, L); return d > L / 2 ? d - L : d; }; for (let i = 0; i < this.S.length; i++) { const q = this.S[i], d = to(q.s); if (d < -6 || d > 46) continue; const X = shoe(i, this.bt + Math.max(0, d) / Math.max(12, c.speed) * .7); if (X > IN + 3) return { lat: q.lat(X), r: R + 2.2 }; }
    const d = to(this.wet.s); if (d > -14 && d < 40 && c.p.y < 12 && hash(b.ph * 0 + c.id, Math.floor(c.prog / L)) < .75) return { aim: this.wet.side * 5.5 }; return null;
  }
}
