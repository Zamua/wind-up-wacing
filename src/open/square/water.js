// The fountain: water runs over the edge of the bowl in eight strings that break into drops on the way down and splash into the basin.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { sweep } from '../../gfx/toys.js'; import { V, clamp } from '../../tale/stage.js'; import { qloop } from './sound.js';
const N = 8, R0 = 49.4, TOP = 91.6, LOW = 17.6, OUT = 13, GAP = 4.4, BLUE = '#b4d3db', turn = i => { const a = i / N * 6.2832 + .3; return [Math.cos(a), Math.sin(a)]; }, reach = t => R0 - 5 + (OUT + 5) * Math.min(1, t * 1.25) ** .8, fall = t => TOP - .6 - (TOP - LOW) * Math.max(0, t * 1.12 - .12) ** 2;
export class Water {
  constructor(S, at) {
    this.S = S; this.at = V(at.x, 0, at.z); this.t = 0; this.n = 0; const L = [], B = []; for (let i = 0; i < N; i++) {
      const [c, s] = turn(i); L.push(sweep((t, o) => { t *= .74; const r = reach(t); o.set(c * r, fall(t), s * r); }, t => t < .12 ? 1.9 - 4 * t : 1.42 - .95 * t + .14 * Math.sin(t * 24 + i * 2), BLUE, { n: 24, m: 8, ro: .04 })); for (const [q, y] of [[2.6, .12], [4.4, .05]]) L.push([new T.TorusGeometry(q, .13, 5, 26).rotateX(Math.PI / 2).scale(1, .4, 1).translate(c * (R0 + OUT), LOW + y, s * (R0 + OUT)), '#cfe2e6', .08]);
      for (let y = TOP - 24; y > LOW - 1; y -= GAP) { const r = reach(Math.min(1, (Math.sqrt((TOP - y) / (TOP - LOW)) + .12) / 1.12)), k = .30 + .24 * Math.abs(Math.sin(y * 3 + i)); B.push([new T.SphereGeometry(k, 7, 6).scale(1, 2.1, 1).translate(c * r + .25 * Math.sin(y * 5), y, s * r + .25 * Math.cos(y * 7)), BLUE, .04]); }
    }
    const mk = (l, gain) => new Thing(S.core, S.sess.rv, l, at.x, 0, at.z, 0, { lift: 60, gain }); this.g = mk(L, 1.15); this.b = mk(B, 1.15);
  }
  tick(dt) {
    const S = this.S, C = S.sess.cam.p, d = C.distanceTo(V(this.at.x, 30, this.at.z)); this.t += dt; this.g.m.scale.set(1 + .005 * Math.sin(this.t * 17), 1, 1 + .005 * Math.cos(this.t * 14)); this.b.m.position.y = -(this.t * 88 % GAP); const n = S.near(V(this.at.x, 20, this.at.z)); qloop('water', S.mode === 'away' ? 0 : clamp(1.1 - d / 330, 0, 1) ** 2 * .34, n.pan || 0, 1); if (d > 380 || S.paused) return;
    for (this.n += dt * 46; this.n > 1; this.n--) { const [c, s] = turn(Math.floor(Math.random() * N)), r = R0 + OUT + (Math.random() - .5) * 3, u = Math.random() * 6.28, v = 3 + Math.random() * 7; S.sess.dust.add(this.at.x + c * r, LOW + .3, this.at.z + s * r, Math.cos(u) * v, 9 + Math.random() * 13, Math.sin(u) * v, .22 + Math.random() * .3, .55 + Math.random() * .3, [.62, .72, .76], .55, 2, 0); }
  }
  dispose() { qloop('water'); this.g.dispose(); this.b.dispose(); }
}
