// A tennis ball as big as a car. It lies on top of the scaffolding, rides on your roof, flies, bounces, rolls, and comes back between somebody's teeth.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V } from '../../tale/stage.js'; import { G, free } from './ground.js'; import { nsfx } from './sound.js';
export const R = 1.9, SEAM = () => { const P = []; for (let i = 0; i < 90; i++) { const t = i / 90 * Math.PI * 2, a = .72, b = 1 - a, x = a * Math.cos(t) + b * Math.cos(3 * t), z = a * Math.sin(t) - b * Math.sin(3 * t), y = 2 * Math.sqrt(a * b) * Math.sin(2 * t); P.push(V(x, y, z).normalize().multiplyScalar(R * .985)); } return new T.TubeGeometry(new T.CatmullRomCurve3(P, true), 120, .085, 8, true); };
export const shape = (up = 0) => [[new T.SphereGeometry(R, 32, 20).translate(0, up, 0), '#c3d52e', .95], [SEAM().translate(0, up, 0), '#f2f0e4', .7]];
const W = V(), Q = new T.Quaternion();
export class Ball {
  constructor(S, at) { this.S = S; this.t = new Thing(S.core, S.sess.rv, shape(), at.x, at.y + R, at.z, 0, { lift: 1.5, shade: [4.4, 4.4, .65] }); this.p = this.t.m.position; this.v = V(); this.is = 'lie'; this.floor = at.y; this.n = 0; }
  get on() { return this.t.m.visible; }
  lie(p) { this.is = 'lie'; this.p.set(p.x, p.y + R, p.z); this.t.m.visible = true; this.floor = p.y; this.v.set(0, 0, 0); return this; }
  // off it goes
  fly(from, v, o = {}) { this.is = 'fly'; this.p.copy(from); this.v.copy(v); this.t.m.visible = true; this.floor = null; this.wall = o.wall ?? true; this.n = 0; this.told = false; return this; }
  // held: f gives [place, turn]
  held(f) { this.is = 'held'; this.f = f; this.t.m.visible = true; return this; }
  // in a bow onto somebody's roof
  arc(to, d, then) { this.is = 'arc'; this.a = { p: this.p.clone(), to, t: 0, d, then }; this.t.m.visible = true; return this; }
  hide() { this.is = 'gone'; this.t.m.visible = false; return this; }
  roll(d) { const l = Math.hypot(d.x, d.z); if (l > 1e-4) this.t.m.quaternion.premultiply(Q.setFromAxisAngle(W.set(d.z / l, 0, -d.x / l), l / R)); }
  tick(dt) {
    if (!this.on || !dt) return; const p = this.p, v = this.v, sh = this.t.sh;
    if (this.is === 'fly') for (let n = Math.ceil(dt * 90), h = dt / n; n--;) {
      const x = p.x, z = p.z; v.y -= 40 * h; p.addScaledVector(v, h); if (this.wall && !free(p.x, -p.z, 3)) { p.x = x; p.z = z; if (!free(x + v.x * h, -z, 3)) v.x *= -.55; else v.z *= -.55; if (!free(p.x, -p.z, 3)) { p.x += v.x * h; p.z += v.z * h; } }
      this.roll({ x: p.x - x, z: p.z - z }); const g = (this.S.high_ ? this.S.high_(p) : G(p.x, p.z)) + R; if (p.y <= g) { p.y = g; if (v.y < -5) { nsfx('boing', { ...this.S.near(p), k: 1 + Math.random() * .15, v: Math.min(1, -v.y / 30) * (this.S.near(p).v ?? 1) * 1.6 }); v.y *= -.60; v.x *= .84; v.z *= .84; this.n++; } else { v.y = 0; const e = 1.5, sx = (G(p.x + e, p.z) - G(p.x - e, p.z)) / (2 * e), sz = (G(p.x, p.z + e) - G(p.x, p.z - e)) / (2 * e), k = Math.exp(-h * .9); v.x = (v.x - sx * 22 * h) * k; v.z = (v.z - sz * 22 * h) * k; } }
    }
    else if (this.is === 'held') { const [a, q] = this.f(); p.copy(a); if (q) this.t.m.quaternion.copy(q); }
    else if (this.is === 'arc') { const a = this.a; a.t += dt; const k = Math.min(1, a.t / a.d), b = a.to(); p.lerpVectors(a.p, b, k); p.y += Math.sin(k * Math.PI) * 7; this.t.m.rotateX(dt * 8); if (k >= 1) { const f = a.then; this.is = 'lie'; f && f(); } }
    if (this.is !== 'lie' || !this.lit) { this.lit = this.is === 'lie'; this.t.light(); } if (sh) { const g = this.floor ?? G(p.x, p.z), h = p.y - R - g; sh.visible = h < 9 && this.is !== 'held'; if (sh.visible) { sh.quaternion.copy(this.t.m.quaternion).invert(); sh.position.set(0, -(p.y - g) + .06, 0).applyQuaternion(sh.quaternion); } }
  }
  get slow() { return this.is === 'fly' && Math.hypot(this.v.x, this.v.y, this.v.z) < 7; }
  dispose() { this.t.dispose(); }
}

