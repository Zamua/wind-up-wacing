// Where one place of a long way ends the next one begins, and in between is an opening: the end of a pipe, a door, a letter box. The places lie far apart in the world, so whatever goes through is set down again behind the same opening on the other side, turned about the upright axis and otherwise untouched.
// a: a point on the ground in the middle of the opening, n: which way the course goes through it (level); b and m: the same in the next place. d: how far behind the opening a car changes over. r and c: a round opening, how wide and how high its middle is; or box: [left, right, bottom, top], seen the way one drives.
import { V, qmul } from './math.js';
export class Door {
  constructor(o) { Object.assign(this, o); const [nx, nz] = o.n, [mx, mz] = o.m; this.co = nx * mx + nz * mz; this.si = nz * mx - nx * mz; const h = Math.atan2(this.si, this.co) / 2; this.q = { x: 0, y: Math.sin(h), z: 0, w: Math.cos(h) }; this.iq = { x: 0, y: -Math.sin(h), z: 0, w: Math.cos(h) }; }
  // a direction, a point and a turn, on into the next place (w = 1) or back into this one (w = -1)
  turn(v, w = 1) { const s = this.si * w, c = this.co; return V(v.x * c + v.z * s, v.y, -v.x * s + v.z * c); }
  move(p, w = 1) { const A = w > 0 ? this.a : this.b, B = w > 0 ? this.b : this.a, e = this.turn({ x: p.x - A[0], y: p.y - A[1], z: p.z - A[2] }, w); return V(e.x + B[0], e.y + B[1], e.z + B[2]); }
  spin(q, w = 1) { return qmul(w > 0 ? this.q : this.iq, q); }
  // how far past the opening a point is. w: 1, seen from this place, -1, seen from the next
  past(p, w = 1) { const A = w > 0 ? this.a : this.b, N = w > 0 ? this.n : this.m; return (p.x - A[0]) * N[0] + (p.z - A[2]) * N[1]; }
  // where in the opening: to the right and up from the middle of its ground
  spot(p, w = 1) { const A = w > 0 ? this.a : this.b, N = w > 0 ? this.n : this.m; return [(p.z - A[2]) * N[0] - (p.x - A[0]) * N[1], p.y - A[1]]; }
  // does a point lie within it, at least e from the edge
  within(p, e = 0, w = 1) { const [x, y] = this.spot(p, w), B = this.box; return B ? x > B[0] + e && x < B[1] - e && y > B[2] + e && y < B[3] - e : Math.hypot(x, y - this.c) < this.r - e; }
}
