// The acorns under the oaks. They lie loose: a car knocks them aside and they roll away. They are no bodies in the physics, so nothing ever stops or trips a car, it is only they that give way. Where they lie is written by bake/acorns.mjs.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { vgeo, dyn, patch } from '../gfx/toys.js'; import { V, clamp } from '../tale/stage.js'; import { sfx } from '../audio.js';
const G = 26, FAR = 260, GR = (1 << 16) | 4, UP = V(0, 1, 0), Q = new T.Quaternion(), A = V(), B = V(), N = V(), lathe = P => new T.LatheGeometry(P.map(p => new T.Vector2(...p)), 22);
const SHAPE = () => [[lathe([[0, -1.28], [.06, -1.2], [.12, -1.08], [.28, -1.02], [.42, -.93], [.57, -.77], [.67, -.57], [.74, -.33], [.77, -.05], [.76, .3]]), '#8f5e30', .42], [lathe([[.70, .20], [.86, .20], [.93, .32], [.92, .46], [.84, .68], [.66, .88], [.40, 1.01], [.16, 1.06], [.11, 1.18], [.12, 1.44], [0, 1.47]]), '#54391f', .85]];
export class Acorns {
  constructor(S) {
    this.S = S; const c = this.core = S.core; this.geo = vgeo(SHAPE()); this.geo.computeBoundingSphere();
    this.L = S.sess.J.meta.acorns.map(([x, y, z, a, b, d, k]) => { const mt = dyn(c), m = new T.Mesh(this.geo, mt), o = { m, mt, k, r: .82 * k, p: m.position.set(x, y, z), was: V(x, y, z), v: V(), w: V(), q: m.quaternion.setFromUnitVectors(UP, A.set(a, b, d).normalize()), on: false, air: false, sh: null, t: 0 }; m.scale.setScalar(k); c.scene.add(m); this.light(o); return o; });
  }
  light(o) { this.S.sess.rv.light(A.set(o.p.x, o.p.y + .6, o.p.z), 0, o.mt.uniforms.uAmb.value); }
  // what it lies on there: the ground, or the water, on which it floats. null: that is inside of something
  floor(o) { const t = this.S.turf, l = t && t.land, h = this.S.sess.w.w.castRay(new R.Ray({ x: o.p.x, y: o.p.y + .3, z: o.p.z }, { x: 0, y: -1, z: 0 }), 14, true, undefined, GR); if (h && h.timeOfImpact < 1e-3) return null; const y = h ? o.p.y + .3 - h.timeOfImpact : t ? t.y(o.p.x, o.p.z) : 0; return l && l.wl !== undefined && l.deep(o.p.x, o.p.z) > .5 ? Math.max(y, l.wl - .5 * o.r) : y; }
  // from now on it has a shadow of its own, the one in the light of the ground stays where it lay
  wake(o) { o.on = true; if (!o.sh) { o.sh = patch(this.core, 2.5, 2.5, .5, 1); this.core.scene.add(o.sh); } }
  // out of the way of that car, always to one side as well, so that none is pushed along in front of it
  hit(o, c) {
    const D = c.dims, x = o.p.x - c.p.x, y = o.p.y - c.p.y, z = o.p.z - c.p.z; if (x * x + z * z > 16 || Math.abs(y) > 1.3 + o.r) return; const a = x * c.f.x + y * c.f.y + z * c.f.z, b = x * c.r.x + y * c.r.y + z * c.r.z, ca = clamp(a, D.tail, D.nose), cb = clamp(b, -.92, .92); let na = a - ca, nb = b - cb, d = Math.hypot(na, nb); if (d >= o.r) return; const s = Math.sign(b) || (o.k * 1e3 & 1 ? 1 : -1);
    if (d < 1e-4) { const e = [D.nose - a, a - D.tail, .92 - Math.abs(b)], i = e.indexOf(Math.min(...e)); na = i ? i === 1 ? -1 : 0 : 1; nb = i === 2 ? s : 0; d = -e[i]; } else { na /= d; nb /= d; } const deep = o.r - d; if (Math.abs(na) > .5) nb += s * .55;
    N.set(c.f.x * na + c.r.x * nb, 0, c.f.z * na + c.r.z * nb).normalize(); o.p.addScaledVector(N, deep); const u = (o.v.x - c.v.x) * N.x + (o.v.z - c.v.z) * N.z; if (!o.on) this.wake(o); if (u >= 0) return;
    o.v.addScaledVector(N, -u * 1.12); const l = Math.hypot(o.v.x, o.v.z); if (l > 17) { o.v.x *= 17 / l; o.v.z *= 17 / l; } if (u < -5 && !o.air) o.v.y = Math.min(6, -u * .2); if (u < -3 && this.S.sess.t > o.t) { o.t = this.S.sess.t + .25; const n = this.S.sess.near(o.p); sfx('wood', { ...n, v: Math.min(1, n.v * 1.6) * clamp(-u / 26, .15, .7) }); }
  }
  roll(o, dt) {
    const v = Math.hypot(o.v.x, o.v.z), w = this.S.sess.w.w;
    if (v > .5) { A.set(o.v.x / v, 0, o.v.z / v); const h = w.castRayAndGetNormal(new R.Ray(o.p, A), v * dt + o.r, true, undefined, GR); if (h && Math.abs(h.normal.y) < .6) { const n = N.set(h.normal.x, 0, h.normal.z).normalize(), u = o.v.dot(n); o.p.addScaledVector(A, Math.min(0, h.timeOfImpact - o.r)); if (u < 0) o.v.addScaledVector(n, -1.45 * u); } }
    for (const b of this.L) if (b !== o) { B.subVectors(b.p, o.p); const d = B.length(), l = o.r + b.r; if (d < l && d > 1e-3) { B.y = 0; B.normalize(); if (!b.on) this.wake(b); const u = (o.v.x - b.v.x) * B.x + (o.v.z - b.v.z) * B.z; o.p.addScaledVector(B, (d - l) / 2); b.p.addScaledVector(B, (l - d) / 2); if (u > 0) { o.v.addScaledVector(B, -u * .8); b.v.addScaledVector(B, u * .8); } } }
    o.v.y -= G * dt; o.p.addScaledVector(o.v, dt); let f = this.floor(o); if (f === null) { o.p.copy(o.was); o.v.x *= -.3; o.v.z *= -.3; o.v.y = 0; f = this.floor(o) ?? o.p.y - o.r * .97; } else o.was.copy(o.p); const y = f + o.r * .97, down = o.p.y <= y + .04; if (o.p.y < y) { o.p.y = y; o.v.y = o.v.y < -4 ? -o.v.y * .32 : 0; } o.air = !down;
    if (down) { const e = Math.exp(-dt * 1.7), s = Math.max(0, v * e - 2.6 * dt) / (v || 1); o.v.x *= s; o.v.z *= s; o.w.set(o.v.z, 0, -o.v.x).divideScalar(o.r); }   // it rolls as fast as it goes
    const a = o.w.length(); if (a > 1e-3) o.q.premultiply(Q.setFromAxisAngle(A.copy(o.w).divideScalar(a), a * dt)); if (down) { A.copy(UP).applyQuaternion(o.q); B.set(A.x, -.12 * Math.hypot(A.x, A.z), A.z); if (B.lengthSq() < .01) B.set(1, 0, 0); Q.setFromUnitVectors(A, B.normalize()); N.set(Q.x, Q.y, Q.z); const t = 2 * Math.atan2(N.length(), Q.w), k = 1 - Math.exp(-dt * 7); if (t > 1e-3) o.q.premultiply(Q.setFromAxisAngle(N.normalize(), t * k)); if (Math.hypot(o.v.x, o.v.z) < .05 && Math.abs(o.v.y) < .5 && t < .03) { o.on = false; o.v.set(0, 0, 0); } } o.q.normalize();
    o.sh.position.set(o.p.x, y - o.r * .97 + .06, o.p.z); this.light(o);
  }
  tick(dt) {
    const S = this.S, C = this.core.cam.position; if (dt) { const n = Math.ceil(dt * 60 - .01), h = Math.min(dt, .1) / n; for (let i = 0; i < n; i++) for (const o of this.L) { for (const q of S.sess.cars) if (q.c.p && !(q === S.sess.me && S.held)) this.hit(o, q.c); if (o.on) this.roll(o, h); } }
    for (const o of this.L) { o.m.visible = o.p.distanceToSquared(C) < FAR * FAR; if (o.sh) o.sh.visible = o.m.visible && !o.air; }
  }
  dispose() { for (const o of this.L) { this.core.scene.remove(o.m); this.core.drop([o.mt]); o.mt.dispose(); if (o.sh) { this.core.scene.remove(o.sh); o.sh.geometry.dispose(); o.sh.material.dispose(); } } this.geo.dispose(); }
}
