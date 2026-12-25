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
// ---- the library: two shelves on rails, a page that turns, and a few books that fly about under the ceiling
const SPINE = ['#8a2f2a', '#2f5f4a', '#28587f', '#b8862e', '#5a3a5a', '#7a4a2a', '#3a3f4a', '#a8542c', '#4a6a3a', '#1f3a5a', '#9c8a5a', '#6a1f3a'];
M.library = function (B) {
  const a = B.M.arch, b = B.M.book, core = this.core; let r = 7; const rnd = () => (r = r * 16807 % 2147483647) / 2147483647;
  const shelf = k => {
    const L = [], h = a.h, w = a.l, t = a.t, n = 6, m = '#54301c', gh = (h - 6) / n; for (const s of [1, -1]) L.push([box(t, h - 1.4, 1.2, 0, .7, s * (w / 2 - .6)), m, .5]); L.push([box(t + .6, 1.4, w + .8, 0, h / 2 - .7, 0), '#6b3f26', .45], [box(t - .3, 3, w - 1, 0, -h / 2 + 3.2, 0), m, .5], [box(.5, h - 4, w - 2, 0, 1, 0), m, .6], [box(t + .5, .5, w + .6, 0, -h / 2 + 1.7, 0), '#aab0b6', .3, 1]);
    for (const z of [-24, -2, 20]) for (const x of [-1, 1]) L.push([cyl(1.15, .7, x * t * .28, -h / 2 + .95, z, 'z'), '#8d959e', .3, 1]);
    for (let i = 0; i < n; i++) { const y0 = -h / 2 + 4.7 + i * gh; if (i) L.push([box(t - .3, .7, w - 2, 0, y0 - .4, 0), m, .5]); for (const s of [1, -1]) { let z = -w / 2 + 1.6; while (z < w / 2 - 3) { if (rnd() < .09) { z += 1 + rnd() * 3; continue; } const T_ = 1.1 + rnd() * 1.5, H = gh * (.62 + rnd() * .24), D = t / 2 - .5 - rnd() * .5, c = SPINE[rnd() * 12 | 0]; L.push([box(D, H, T_ - .08, s * D / 2 + s * .2, y0 + H / 2, z + T_ / 2), c, .55]); if (rnd() < .7) for (const e of [.16, .82]) L.push([box(.05, .3, T_ - .1, s * (D + .22), y0 + H * e, z + T_ / 2), '#e8c878', .4]); z += T_; } } }
    // a wheel to turn, at the end one drives towards
    for (const s of [1, -1]) { L.push([new T.TorusGeometry(2.6, .28, 8, 26).translate(0, -h / 2 + 24, s * (w / 2 + 1.5)), '#d9a63a', .3, 1], [cyl(.4, 1.6, 0, -h / 2 + 24, s * (w / 2 + .8), 'z'), '#d9a63a', .3, 1]); for (let q = 0; q < 3; q++) L.push([box(5.0, .3, .3).rotateZ(q * Math.PI / 3).translate(0, -h / 2 + 24, s * (w / 2 + 1.5)), '#d9a63a', .3, 1]); }
    return this.mesh(L);
  }, S = [shelf(0), shelf(1)];
  // the page bends as it goes over: rows of points from the fold to the edge
  const nu = 14, nv = 4, geo = new T.PlaneGeometry(1, 1, nu, nv), page = side => { const o = this.mesh([[geo.clone(), side ? '#f0e6cc' : '#f3ead2', .8]]); return o; }, P = [page(0)], base = P[0].geometry.attributes.position, N = P[0].geometry.attributes.normal, uv = []; for (let i = 0; i < base.count; i++) uv.push([base.getX(i) + .5, base.getY(i)]); P[0].frustumCulled = false; P[0].material.side = T.DoubleSide;
  const ink = this.mesh([...[0, 1, 2, 3, 4].map(k => [box(.02, .02, .02), '#3a2a1a', .8])]); ink.visible = false;
  const birds = B.M.birds.map((c, k) => { const g = this.group(), col = SPINE[[0, 2, 1][k]], w = s => { const o = this.mesh([[box(5.6, .22, 4.0, 0, .3, s * 2.0), col, .5], [box(5.2, .7, 3.7, 0, -.1, s * 1.9), '#efe4c8', .85]], g); return o; }; return { g, c, k, w: [w(1), w(-1)], s: this.mesh([[box(5.6, .3, .6, 0, .3, 0), col, .5]], g) }; }), q = V(0, 0, 0), n1 = V(0, 0, 0);
  this.f.push((t, dt, hall = 0, lead = 0) => {
    const c = (B.bt ?? 0) + lead; S.forEach((o, k) => { o.position.set(B.shelf(k, c), a.h / 2 + .3, a.z); o.lit(q.set(o.position.x, 14, a.z + 30), hall); });
    const p = B.page(c), th = Math.PI * p.a, bend = Math.sin(Math.PI * p.k) * .9 * (p.k > 0 && p.k < 1 ? 1 : 0) * p.dir; let y = 0, z = 0; const col = []; for (let i = 0; i <= nu; i++) { const u = i / nu, an = th + bend * (u - .35); if (i) { z += Math.cos(an) * b.w / nu; y += Math.sin(an) * b.w / nu; } col.push([z, y, an]); }
    for (let i = 0; i < base.count; i++) { const [u, v] = uv[i], e = col[Math.round(u * nu)], flat = Math.max(0, 1.18 * Math.max(0, (Math.abs(e[0]) / (b.w + 1.2) - .40) / .60) ** 2); base.setXYZ(i, b.x + v * b.l, b.y + .07 + Math.max(e[1], 0) - flat * (1 - Math.min(1, Math.abs(e[1]) / 3)), b.z + e[0]); const s = Math.sin(e[2]) > 0 || true ? 1 : -1; N.setXYZ(i, 0, Math.abs(Math.cos(e[2])) * s, -Math.sin(e[2]) * Math.sign(Math.cos(e[2]) || 1)); } base.needsUpdate = N.needsUpdate = true; P[0].lit(q.set(b.x, 6, b.z), hall);
    birds.forEach(({ g, c: [x, y, z], k, w, s }) => { const v = .23 + k * .05, A = t * v + k * 2.2, R = 26 + k * 7, f = Math.sin(t * (5.2 + k)) * (.55 + .35 * Math.sin(t * .8 + k * 3)); n1.set(x + Math.cos(A) * R, y + Math.sin(t * .9 + k) * 5 + Math.sin(t * (5.2 + k) - 1) * .5, z + Math.sin(A) * R * .7); g.position.copy(n1); g.rotation.set(0, -A - Math.PI / 2, 0); w[0].rotation.x = -f - .15; w[1].rotation.x = f + .15; for (const o of [...w, s]) o.lit(n1, hall); });
  });
};
