// The moving parts of the four places in town: the classroom, the library, the bakery and the swimming pool. Like the others they follow the race clock and nothing else.
import { V, add, sub, mul, dot, len, norm, cross, clamp, sat, lerp } from './math.js'; import { Machine, KINDS, UNSEEN, knock, hash } from './machines.js';
const G_ = 26, TAU = Math.PI * 2, mod = (a, n) => ((a % n) + n) % n, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const spot = (T, p, r = 4) => { let b = 0, bd = 1e9; for (let i = 0; i < T.n; i++) { const d = Math.hypot(T.P[i].x - p[0], T.P[i].z - p[2]) + Math.abs(T.P[i].y - p[1]) * 2; if (d < bd) { bd = d; b = i; } } return bd < r * 3 ? T.S[b] : null; };   // how far along the course a place is
const ahead = (T, a, b) => { let d = (b - a) % T.len; if (d > T.len / 2) d -= T.len; if (d < -T.len / 2) d += T.len; return d; };
// ---- the classroom: its walls hold a car (world.hug); over the blackboard goes a sponge
class School extends Machine {
  constructor(w, M) {
    super(w, M); const T = w.track, e = M.erase; this.er = this.body(this.R.ColliderDesc.roundCuboid(M.box[0] / 2 - .4, M.box[2] / 2 - .4, M.box[1] / 2 - .4, .4), { g: UNSEEN | 2 }); this.se = spot(T, [e.x, e.y, e.z], 20);
  }
  sponge(t) { const e = this.M.erase, a = t * TAU / e.per; return { p: V(e.x, e.y + Math.sin(a) * e.a, e.z + this.M.box[1] / 2), v: V(0, Math.cos(a) * e.a * TAU / e.per, 0) }; }
  tick(dt, t) {
    this.bt = t; const q = this.sponge(t); this.move(this.er, q.p, null, dt);
    this.cars(c => {
      if (Math.abs(c.p.z - q.p.z) < 5 && Math.abs(c.p.x - q.p.x) < 7 && Math.abs(c.p.y - q.p.y) < 6 && knock(c, V(q.p.x, q.p.y, c.p.z), q.v, 3.0, dt, { max: 24, e: .5 }) > 4) this.say('puff', q.p, .8);
    });
  }
  busy(p) { const e = this.M.erase; return Math.abs(p.x - e.x) < 12 && Math.abs(p.z - e.z) < 9 && p.y > 40; }
  hums() { return []; }
  mind(c, b) { const T = this.w.track, d = ahead(T, c.s, this.se), v = Math.max(9, c.speed); if (d < -3 || d > 42) return null; const q = this.sponge((this.bt || 0) + Math.max(0, d) / v), i = T.idx(this.se); return { lat: dot(sub(q.p, T.P[i]), T.R[i]), r: 4.2 }; }
}
KINDS.school = School;
