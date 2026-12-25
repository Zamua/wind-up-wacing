// The prize: a ball of wool on its own thread. It hangs on your key and comes along behind you, and there is one who can't resist that.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V, clamp } from '../../tale/stage.js';
const R = 1.5, ROPE = 4.5, PI = Math.PI;
const ball = () => { const P = [[new T.SphereGeometry(R * .95, 22, 14), '#a32a24', .95]]; for (let i = 0; i < 17; i++) { const g = new T.TorusGeometry(R * (.93 - .012 * (i % 3)), .15, 5, 34); g.rotateX(i * 1.27).rotateY(i * 2.1).rotateZ(i * .7); g.translate(Math.sin(i * 3.1) * .14, Math.cos(i * 2.3) * .14, Math.sin(i * 1.7) * .14); P.push([g, i % 3 ? '#c4382e' : '#d95446', .95]); } return P; };
export class Wool {
  constructor(S, at) { this.S = S; const c = S.core, rv = S.sess.rv; this.b = new Thing(c, rv, ball(), at.x, at.y + R, at.z, 0, { lift: 1 }); this.l = new Thing(c, rv, [[new T.CylinderGeometry(.09, .09, 1, 5).rotateZ(-PI / 2).translate(.5, 0, 0), '#c4382e', .95]], 0, -60, 0, 0, { lift: 1 }); this.p = V(at.x, at.y + R, at.z); this.v = V(); this.on = false; this.q = new T.Quaternion(); this.free = null; }
  get hook() { const v = this.S.sess.me.v; return v.mid.clone().addScaledVector(v.f, -2.1).addScaledVector(v.u, .1); }
  show(v) { this.b.m.visible = v; this.l.m.visible = v && this.on; }
  lie(x, y, z) { this.on = false; this.p.set(x, y + R, z); this.v.set(0, 0, 0); this.show(true); this.place(); return this; }
  // onto your line, straight behind you
  tie(now) { this.on = true; if (now) { const v = this.S.sess.me.v; this.p.copy(this.hook).addScaledVector(v.f, -ROPE * .9); this.p.y = this.floor(this.p) + R; this.v.set(0, 0, 0); } this.show(true); return this; }
  // somebody has given it a good one
  bat(x, z, up = 14) { this.v.set(x, up, z); }
  floor(p) { return this.S.ground(p.x, p.z, p.y) ?? 0; }
  place() { this.b.m.position.copy(this.p); this.b.m.quaternion.copy(this.q); this.b.light(); const L = this.l.m; if (!this.on) { L.visible = false; return; } const h = this.hook, d = this.p.clone().sub(h), l = d.length(); L.position.copy(h); L.quaternion.setFromUnitVectors(V(1, 0, 0), d.normalize()); L.scale.set(l, 1, 1); this.l.light(); }
  tick(dt) {
    if (!this.b.m.visible || !dt) { if (this.on) this.place(); return; } const p = this.p, was = p.clone(), v = this.v; v.y -= 34 * dt; const f = Math.exp(-dt * .9); v.x *= f; v.z *= f; p.addScaledVector(v, dt);
    if (this.on) { const h = this.hook, d = p.clone().sub(h), l = d.length(); if (l > ROPE) { d.divideScalar(l); p.copy(h).addScaledVector(d, ROPE); const c = this.S.sess.me.c.v, r = V(c.x, c.y, c.z).sub(v).dot(d); if (r < 0) v.addScaledVector(d, r); } else if (l < 3.0) { d.setY(0).normalize(); p.addScaledVector(d, (3.0 - l) * .5); } }
    const g = this.floor(p) + R; if (p.y < g) { p.y = g - p.y > 3 ? was.y : g; if (v.y < 0) v.y *= -.3; } const m = p.clone().sub(was).setY(0), l = m.length(); if (l > 1e-4) this.q.premultiply(new T.Quaternion().setFromAxisAngle(V(m.z / l, 0, -m.x / l), l / R)); this.place();
  }
  dispose() { this.b.dispose(); this.l.dispose(); }
}
export { R as WOOL };
