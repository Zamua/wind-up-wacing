// What the soft toys have in common (crocodile, teddy, and the small ones of the drain): a place on the floor, a way to go, a head that looks at things, and bones that hang on each other.
import { Body, V, lerp, clamp, PI, turn, T } from './beast.js'; import { under } from '../tale/props.js'; import { Act } from '../tale/act.js';
const E = new T.Euler(), Q = new T.Quaternion();
export class Soft extends Body {
  constructor(core, rv, shape, w, at, spr, base, o = {}) { super(core, rv, shape, o); this.w = w; this.a = new Act(spr, base); this.p = V(at.x, at.y || 0, at.z); this.dir = this.want = at.yaw || 0; this.todo = []; this.v = 0; this.max = 12; this.t = Math.random() * 9; this.quick = 5; this.m.userData.cast = 1; this.sh.material.depthWrite = false; }
  set(o) { this.a.set(o); return this; } hit(o) { this.a.hit(o); return this; } get busy() { return this.todo.length > 0; }
  place(p, yaw = this.dir) { this.p.set(p.x, p.y ?? this.p.y, p.z); this.dir = this.want = yaw; this.todo = []; this.v = 0; return this; }
  go(P, v = 12) { this.todo = P.map(p => p.x === undefined ? { x: p[0], z: p[1] } : p); this.max = v; return this; }
  stop() { this.todo = []; return this; }
  face(p) { this.want = typeof p === 'number' ? p : Math.atan2(-(p.z - this.p.z), p.x - this.p.x); return this; }
  // along its way, never sideways. near: how close is close enough
  walk(dt, near = 1.2, grip = 4) {
    const g = this.todo[0]; let to = 0; if (g) { const dx = g.x - this.p.x, dz = g.z - this.p.z, d = Math.hypot(dx, dz); if (d < (this.todo.length > 1 ? near * 2.2 : near)) this.todo.shift(); else { this.want = Math.atan2(-dz, dx); to = Math.min(this.max, this.todo.length > 1 ? 1e9 : 1.5 + d * 2.2) * clamp(1.15 - Math.abs(turn(this.want - this.dir)) * .8, .15, 1); } }
    this.v += (to - this.v) * (1 - Math.exp(-dt * grip)); if (!g && this.v < .05) this.v = 0; const dy = turn(this.want - this.dir), s = clamp(dy * (1 - Math.exp(-dt * this.quick)), -dt * 3.4, dt * 3.4); this.dir += s; this.bend = lerp(this.bend || 0, dt ? clamp(s / dt, -2, 2) : 0, 1 - Math.exp(-dt * 5)); this.p.x += Math.cos(this.dir) * this.v * dt; this.p.z -= Math.sin(this.dir) * this.v * dt; if (this.floor !== undefined) this.p.y = this.floor; else if (this.v > .1 || !this.stood) { this.stood = 1; const y = under(this.w, this.p.x, this.p.y + (this.high || 3), this.p.z, 9 + (this.high || 3)); if (y !== null) this.p.y += (y - this.p.y) * (dt ? 1 - Math.exp(-dt * 14) : 1); }
  }
  // turn the head to something. Returns how far round it is
  look(p, k = 1, n = this.b.head ? 'head' : this.b.s2 ? 's2' : 'body') { const h = this.at(n), dx = p.x - h.x, dz = p.z - h.z, y = turn(Math.atan2(-dz, dx) - this.dir), e = Math.atan2(p.y - h.y, Math.hypot(dx, dz)); this.a.set({ hy: clamp(y, -1.2, 1.2) * k, hp: clamp(e, -.8, .7) * k }); return y; }
  // a bone that hangs on another one, turned by itself
  hang(n, own, yaw = 0, pitch = 0, roll = 0) { const c = this.b[n], o = this.b[own]; c.p.copy(c.r).sub(o.r).multiply(o.s).applyQuaternion(o.q).add(o.p); c.q.copy(o.q); if (yaw || pitch || roll) c.q.multiply(Q.setFromEuler(E.set(roll, yaw, pitch, 'YZX'))); return c; }
}
export { V, lerp, clamp, PI, turn, T, under, Act };
