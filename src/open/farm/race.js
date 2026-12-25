// What comes across the course in the fields' race: straw rolling out of the harvester and down the last straight, hens who have to get to the other side, a sheep who has all the time in the world, and the straw on the hoist in the barn. All of it follows the race clock.
import { Machine, knock } from '../../sim/machines.js'; import { V, clamp } from '../../sim/math.js';
const mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = clamp((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k); }, PI = Math.PI;
const ROLL = 4.4, VR = 46, RB = 13;
export class Fields extends Machine {
  constructor(w) {
    super(w, {}); const T = w.track, s = (x, y) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - x, T.P[i].z + y); if (d < bd) { bd = d; b = i; } } return T.S[b]; }; this.T = T; this.s1 = s(2392, -1822); this.s0 = s(2438, -2030); this.L = (this.s1 - this.s0) / VR + 1.1; this.hen = [s(1738, -1966), s(1752, -1964), s(1768, -1964)]; this.ewe = s(1240, -2071); this.hoist = s(1994, -1900); this.t = 0;
  }
  at(s, lat, up = 0) { const T = this.T, i = this.i_(s), P = T.P[i], R = T.R[i]; return V(P.x + R.x * lat, P.y + up, P.z + R.z * lat); }
  i_(s) { const T = this.T; let a = 0, b = T.n - 1; s = mod(s, T.len); while (b - a > 1) { const m = (a + b) >> 1; T.S[m] <= s ? a = m : b = m; } return a; }
  // the rolls that are on their way at t: [number, how long already, where]
  rolls(t) { const L = []; for (let n = Math.max(0, Math.ceil((t - this.L) / ROLL)); n * ROLL <= t; n++) { const u = t - n * ROLL, lat = [8.5, -8, 0, -9.5, 7][n % 5], s = this.s1 - Math.max(0, u - 1.1) * VR; let p = this.at(s, lat); if (u < 1.1) { const k = u / 1.1; p = V(2400 + (p.x - 2400) * k, p.y + (1 - k) * 6, 1752 + (p.z - 1752) * k); } L.push({ n, u, p, s, lat, on: u >= 1.1 }); } return L; }
  bird(i, t) { const u = mod(t + i * .5, 9.5), k = ss(.2, 2.3, u) - ss(4.9, 7.0, u); return { lat: -31 + 62 * k, go: u > .2 && u < 2.3 ? 1 : u > 4.9 && u < 7 ? -1 : 0 }; }
  sheep(t) { const u = mod(t + 3, 17), k = ss(.5, 7, u) - ss(8.5, 15, u); return { lat: -27 + 54 * k, go: u > .5 && u < 7 ? 1 : u > 8.5 && u < 15 ? -1 : 0 }; }
  swing(t) { return 14.5 * Math.sin(t * 2 * PI / 3.6); }
  tick(dt, t) {
    this.t = t; if (this.w.roam) return; const R0 = this.rolls(t), R1 = this.rolls(t - dt); this.cars(c => {
      const p = c.p; for (const q of R0) { if (Math.abs(p.x - q.p.x) > 30 || Math.abs(p.z - q.p.z) > 30) continue; const a = R1.find(o => o.n === q.n), v = a ? V((q.p.x - a.p.x) / dt, 0, (q.p.z - a.p.z) / dt) : V(); const i = this.i_(q.s), r = this.T.R[i]; for (const e of [-8, 0, 8]) knock(c, V(q.p.x + r.x * e, p.y + .4, q.p.z + r.z * e), v, 9.5, dt, { max: 26, e: .8, up: .16 }); }
      this.hen.forEach((s, i) => { const b = this.bird(i, t), q = this.at(s, b.lat); if (Math.hypot(p.x - q.x, p.z - q.z) < 5.4) this.once('h' + i + c.id, Math.floor(t / 1.4), () => this.say('hen', i)); });
      { const b = this.sheep(t), q = this.at(this.ewe, b.lat); if (Math.hypot(p.x - q.x, p.z - q.z) < 40) { const r = this.T.R[this.i_(this.ewe)]; for (const e of [-9, 0, 9]) knock(c, V(q.x + r.x * e, p.y + .4, q.z + r.z * e), V(r.x * b.go * 9, 0, r.z * b.go * 9), 9, dt, { max: 14, e: .5, up: .06 }); } }
      { const l = this.swing(t), q = this.at(this.hoist, l), v = (l - this.swing(t - dt)) / dt, r = this.T.R[this.i_(this.hoist)]; if (Math.abs(p.x - q.x) < 24 && Math.abs(p.z - q.z) < 30) knock(c, V(q.x, p.y + .5, q.z), V(r.x * v, 0, r.z * v), 8.6, dt, { max: 22, e: .8, up: .12 }); }
    });
  }
  busy() { return false; } hums() { return []; }
  mind(c) {
    const L = this.T.len, to = s => { const d = mod(s - c.s, L); return d > L / 2 ? d - L : d; }, v = Math.max(14, c.speed); let d = to(this.ewe); if (d > -8 && d < 60) return { lat: this.sheep(this.t + Math.max(0, d) / v).lat, r: 17 }; d = to(this.hoist); if (d > -4 && d < 46) return { lat: this.swing(this.t + Math.max(0, d) / v), r: 9.5 };
    let b = null, m = 1e9; for (const q of this.rolls(this.t)) { const d = to(q.s); if (d > -6 && d < 110 && d < m) { m = d; b = q; } } return b ? { lat: b.lat, r: 14 } : null;
  }
}
export { RB };
