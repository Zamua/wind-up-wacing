// The prizes in the claw machine. They are part of the room, so their heads are looked up among its corners and turned there.
import { V, clamp, turn } from './stage.js';
const N = 14.0, UP = N + 7.5;   // the floor of the machine, and the second row
const SIT = [[-49, 3, N, -1.4, 'bear', 1], [-57, 3.4, N, -1.6, 'bunny', 1], [-65, 2.6, N, -1.3, 'frog', 1.05], [-73, 3.4, N, -1.5, 'bear', .95], [-81, 1.5, N, -1.0, 'duck', 1.1], [-82.5, -6, N, -.4, 'bunny', .95], [-45, -27, N, 1.9, 'bunny', .8], [-53, -27.4, N, 1.6, 'duck', .85], [-61.5, -27.2, N, 1.2, 'bear', .85], [-53, 5, UP, -1.5, 'frog', .8], [-61.4, 5, UP, -1.5, 'duck', .8], [-69.4, 5, UP, -1.5, 'bear', .8], [-77.5, 4, UP, -1.5, 'bunny', .8]];   // as in bake/arcade.py
const HEAD = { all: [[.2, 0, 6.6, 2.3]], bear: [[2.1, 0, 6.1, 1.05], [-.1, 1.7, 8.5, .85], [-.1, -1.7, 8.5, .85]], bunny: [[2.0, 0, 6.0, .9], [-.2, .95, 10.2, .75, 1, 1, 2.6], [-.2, -.95, 10.2, .75, 1, 1, 2.6]], duck: [[2.5, 0, 6.1, .9, 1.3, 1.2, .5]], frog: [[2.2, 0, 5.9, 1.3, 1, 1.3, .8], [1.3, 1, 8.5, .72], [1.3, -1, 8.5, .72], [1.9, 1, 8.6, .32], [1.9, -1, 8.6, .32]] };
const parts = k => [...HEAD.all, ...HEAD[k], ...(k === 'duck' ? [] : [[k === 'frog' ? 2.6 : 3.0, 0, 6.4, .34]]), ...(k === 'frog' ? [] : [[2.05, .85, 7.3, .32], [2.05, -.85, 7.3, .32]])];
export class Prizes {
  constructor(S) {
    this.S = S; this.L = SIT.map(([x, y, z, yaw, k, s]) => ({ x, y: z, z: -y, yaw, a: 0, b: 0, to: 0, at: V(x + .2 * Math.cos(yaw) * s, z + 6.6 * s, -y - .2 * Math.sin(yaw) * s), balls: parts(k).map(([a, b, c, r, sx = 1, sy = 1, sz = 1]) => [x + (a * Math.cos(yaw) - b * Math.sin(yaw)) * s, z + c * s, -(y + (a * Math.sin(yaw) + b * Math.cos(yaw)) * s), r * s * sx, r * s * sz, r * s * sy]), v: [] }));
    for (const m of S.sess.rv.g.children) {
      const P = m.geometry && m.geometry.attributes.position, B = m.geometry && m.geometry.boundingBox; if (!P || !B || !P.data || B.max.x < -9000 || B.min.x > -3800 || B.max.y < 1800 || B.min.z > 3200 || B.max.z < -1000) continue; const A = P.data.array, n4 = m.geometry.attributes.normal.data.array;
      for (let i = 0; i < P.count; i++) { const x = A[i * 4] / 100, y = A[i * 4 + 1] / 100, z = A[i * 4 + 2] / 100; if (y < 17.5 || x < -88 || x > -40 || z < -10 || z > 32) continue; for (const o of this.L) { if (Math.abs(x - o.at.x) > 5 || Math.abs(z - o.at.z) > 5) continue; if (o.balls.some(b => { const d = Math.hypot((x - b[0]) / b[3], (y - b[1]) / b[4], (z - b[2]) / b[5]); return d > .93 && d < 1.07; })) { o.v.push([m.geometry, i, x - o.at.x, y, z - o.at.z, n4[i * 4], n4[i * 4 + 1], n4[i * 4 + 2], A[i * 4], A[i * 4 + 2]]); break; } } }
    }
    this.t = 0;
  }
  // everybody looks at somebody (or straight ahead again)
  look(q, only) { for (const [i, o] of this.L.entries()) if (only === undefined || only === i) o.eye = q; }
  tick(dt) {
    this.t += dt; const S = this.S, slow = this.t < .05; const dirty = new Set(); for (const o of this.L) { if (o.eye) { const p = S.point(o.eye); if (p) o.to = clamp(turn(Math.atan2(-(p.z - o.at.z), p.x - o.at.x) - o.yaw), -1.5, 1.5); } else if (o.eye === null) o.to = 0; o.a += (o.to - o.a) * (1 - Math.exp(-dt * 7)); if (slow || Math.abs(o.a - o.b) < .012) continue; o.b = o.a; const c = Math.cos(o.a), n = Math.sin(o.a);
      for (const [g, i, x, , z, nx, , nz] of o.v) { const A = g.attributes.position.data.array, B = g.attributes.normal.data.array; A[i * 4] = Math.round((o.at.x + x * c + z * n) * 100); A[i * 4 + 2] = Math.round((o.at.z - x * n + z * c) * 100); B[i * 4] = Math.round(nx * c + nz * n); B[i * 4 + 2] = Math.round(-nx * n + nz * c); dirty.add(g); } }
    if (!slow) this.t = 0; for (const g of dirty) { g.attributes.position.data.needsUpdate = true; g.attributes.normal.data.needsUpdate = true; }
  }
  dispose() { for (const o of this.L) for (const [g, i, , , , nx, , nz, X, Z] of o.v) { const A = g.attributes.position.data.array, B = g.attributes.normal.data.array; A[i * 4] = X; A[i * 4 + 2] = Z; B[i * 4] = nx; B[i * 4 + 2] = nz; } }
}
