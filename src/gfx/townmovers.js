// What moves in the four places in town (the rules are in src/sim/town.js). Drawn from the race clock, like everything in movers.js.
import * as T from 'three'; import { Movers } from './movers.js'; import { box, cyl, ball } from './pieces.js';
const V = (x, y, z) => new T.Vector3(x, y, z), TAU = Math.PI * 2, clamp = (x, a, b) => Math.min(b, Math.max(a, x)), ss = (a, b, x) => { const k = clamp((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k); };
const lathe = (p, n = 32) => new T.LatheGeometry(p.map(a => new T.Vector2(...a)), n);
const M = Movers.prototype;
// a brick with round edges; what has none looks like cardboard
const soft = (w, h, d, r = .3, x = 0, y = 0, z = 0) => { const s = new T.Shape(), a = w / 2 - r, b = h / 2 - r; s.moveTo(-a, -b - r); s.lineTo(a, -b - r); s.absarc(a, -b, r, -Math.PI / 2, 0); s.lineTo(a + r, b); s.absarc(a, b, r, 0, Math.PI / 2); s.lineTo(-a, b + r); s.absarc(-a, b, r, Math.PI / 2, Math.PI); s.lineTo(-a - r, -b); s.absarc(-a, -b, r, Math.PI, Math.PI * 1.5); const e = Math.min(r, d / 4) * .8; return new T.ExtrudeGeometry(s, { depth: d - 2 * e, bevelEnabled: true, bevelThickness: e, bevelSize: .0001, bevelSegments: 2, curveSegments: 4 }).translate(x, y, z - d / 2 + e); };
// ---- the classroom: the sponge over the blackboard, a car somebody drew there, and the fish
M.school = function (B) {
  const [w, d, h] = B.M.box, S = this.mesh([[soft(w, h, d * .62, .5, 0, 0, -d * .19), '#30343f', .95], [soft(w + .3, h + .3, d * .42, .4, 0, 0, d * .28), '#c98d55', .5], [box(w * .5, .5, .1, 0, 0, d * .5), '#8a5a30', .6]]);
  // the car in chalk: thin lines a hair in front of the board
  const c = '#f2f3ec', p = '#ffb0c0', y = '#ffe88a', Z = .06, seg = (x0, y0, x1, y1, col = c, t = .28) => { const l = Math.hypot(x1 - x0, y1 - y0); return [new T.PlaneGeometry(l + t * .6, t).rotateZ(Math.atan2(y1 - y0, x1 - x0)).translate((x0 + x1) / 2, (y0 + y1) / 2, Z), col, 1]; }, poly = (P, col) => P.slice(1).map((q, i) => seg(...P[i], ...q, col)), ring = (x, y0, r, col, n = 14) => [new T.RingGeometry(r - .14, r + .14, n).translate(x, y0, Z), col, 1];
  const car = new T.Group(); this.g.add(car); const body = this.mesh([...poly([[-4, 1.0], [-4.1, 2.3], [-2.3, 2.6], [-1.3, 4.1], [1.1, 4.1], [2.2, 2.6], [3.9, 2.2], [4.0, 1.0], [-4, 1.0]], p), ...poly([[-1.7, 2.7], [-1.0, 3.7], [0, 3.7], [0, 2.7], [-1.7, 2.7]], c), ...poly([[-.6, 4.1], [-.6, 4.9]], y), ring(-1.0, 5.3, .45, y), ring(-.2, 5.3, .45, y)], car), wheels = [-2.3, 2.3].map(x => { const o = this.mesh([ring(0, 0, 1.0, c), ...[0, 1, 2].map(k => seg(Math.cos(k * TAU / 3) * .2, Math.sin(k * TAU / 3) * .2, Math.cos(k * TAU / 3) * .9, Math.sin(k * TAU / 3) * .9, c, .2))], car); o.position.set(x, .95, 0); return o; }), puffs = [0, 1, 2].map(() => this.mesh([ring(0, 0, .8, c, 12)], car));
  const all = [body, ...wheels, ...puffs]; for (const o of all) o.userData.nosh = 1; let h0 = -1;
  const F = B.M.fish, fish = F ? ['#ff9a2e', '#ffd23f', '#ff6a5a'].map(k => { const o = this.mesh([[ball(1, 0, 0, 0, 1.7, 1.0, .55), k, .3], [new T.ConeGeometry(.9, 1.3, 4).scale(1, 1, .25).rotateZ(-Math.PI / 2).translate(-2.0, 0, 0), k, .4], [ball(.16, 1.1, .25, .42), '#15161a', .1], [ball(.16, 1.1, .25, -.42), '#15161a', .1]]); return o; }) : [];
  this.f.push((t, dt, hall = 0, lead = 0) => {
    const c_ = (B.bt ?? 0) + lead, q = B.sponge(c_); S.position.copy(q.p); S.rotation.z = Math.cos(c_ * TAU / B.M.erase.per) * .07; S.lit(V(q.p.x, q.p.y, q.p.z + 3), hall);
    const u = (t * 7) % 176, x = -70 + u; car.position.set(x, 48.2 + .5 * Math.abs(Math.sin(t * 5)), B.M.erase.z + .02); car.visible = x > -60 && x < 102; wheels.forEach(o => o.rotation.z = -t * 7); puffs.forEach((o, k) => { const a = (t * 1.1 + k / 3) % 1; o.position.set(-5 - a * 5, 2 + a * 1.6, 0); o.scale.setScalar(.3 + a); o.visible = a < .9; });
    if (Math.abs(h0 - hall) > .01 || (this.nc = (this.nc | 0) + 1) % 40 === 0) { h0 = hall; for (const o of all) o.lit(V(x, 52, B.M.erase.z + 3), hall); }
    fish.forEach((o, k) => { const a = t * (.5 + k * .13) + k * 2.1, r = F[3] - k * 1.2; o.position.set(F[0] + Math.cos(a) * r, F[1] + Math.sin(t * .7 + k * 2) * 3, F[2] + Math.sin(a) * F[4]); o.rotation.y = -a - Math.PI / 2 + Math.PI * 0; o.scale.setScalar(.95); if (!o.on || k === (this.nc % 3)) { o.on = 1; o.lit(V(F[0], F[1], F[2] + 8), hall); } });
  });
};
