// The gate of the building site: two wings of boards with a chain round them. One board is missing, just above the lowest one, and the light of the street falls in through the gap.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { Thing } from '../../tale/props.js'; import { V } from '../../tale/stage.js'; import { P, GATE, FENCE, KH } from './ground.js'; import { nsfx } from './sound.js';
const Bx = T.BoxGeometry, L = 61, H = 56, WOOD = ['#9a7046', '#8a6440', '#a57c50', '#7f5a38'], GALV = '#9aa3a9';
function wing(s) {
  const o = [[new Bx(L - 2, 5.2, 2.2).translate(s * L / 2, 3.4, 0), '#8f6a42', .85], ...[17, 49].map(y => [new Bx(L - 2, 3.4, 2).translate(s * L / 2, y, 1.7), '#86613c', .85])]; for (let i = 0; i < 7; i++) { const h = 40 + [0, 1.4, -.8, .6, 1.8, -.4, .9][i]; o.push([new Bx(7.7, h, 1.4).translate(s * (4.9 + i * 8.55), 15.2 + h / 2, 0), WOOD[(i * 3 + (s > 0 ? 0 : 1)) % 4], .85]); }
  o.push([new Bx(Math.hypot(L - 8, 30), 3, 1.6).rotateZ(-s * Math.atan2(30, L - 8)).translate(s * L / 2, 33, 1.9), '#86613c', .85]); for (const x of [.9, L - 1.3]) o.push([new T.CylinderGeometry(1.2, 1.2, H, 12).translate(s * x, H / 2 + .6, 2.4), GALV, .4, .8]); for (const y of [10, 46]) o.push([new T.CylinderGeometry(1.9, 1.9, 4, 14).translate(s * .2, y, 2.4), GALV, .4, .8]); return o;
}
const lock = () => { const o = [[new Bx(4.4, 4.2, 1.8).translate(0, -3.2, 0), '#c9a23c', .25, 1], [new T.TorusGeometry(1.5, .38, 10, 24, Math.PI).translate(0, -1.2, 0), '#c8ced3', .2, 1]]; for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; o.push([new T.TorusGeometry(.95, .26, 8, 16).scale(1, 1.4, 1).rotateY(i % 2 ? Math.PI / 2 : 0).rotateZ(a).translate(Math.cos(a) * 3.2, .8 + Math.sin(a) * 1.6, Math.sin(a) * 2.6), '#aab2b8', .3, 1]); } return o; };
export class Gate {
  constructor(S, open) {
    this.S = S; const c = S.core, rv = S.sess.rv, w = S.sess.w, a = P(GATE[0] + 1, FENCE), b = P(GATE[1] - 1, FENCE), m = this.mid = P((GATE[0] + GATE[1]) / 2, FENCE); this.W = [new Thing(c, rv, wing(1), a.x, KH, a.z, 0, { lift: 26 }), new Thing(c, rv, wing(-1), b.x, KH, b.z, 0, { lift: 26 })]; this.lock = new Thing(c, rv, lock(), m.x, KH + 30, m.z - 1, 0, { lift: 1 }); this.a = [0, 0]; this.d = [0, 0]; this.on = !!open;
    this.K = open ? [] : [[2.9, 3.4], [21, 36]].map(([h, y]) => w.fixed(R.ColliderDesc.cuboid(L + 1, h, 1.3).setTranslation(m.x, KH + y, m.z), 'prop')); if (open) { this.a = [1.72, 1.66]; this.lock.m.visible = false; this.posts(); } this.pose();
  }
  posts() { const w = this.S.sess.w; for (const [i, s] of [[0, 1], [1, -1]]) { const h = this.W[i].m.position, a = this.a[i], x = h.x + s * Math.cos(a) * L / 2, z = h.z - Math.sin(a) * L / 2, y = s * a; this.K.push(w.fixed(R.ColliderDesc.cuboid(L / 2, 27, 1.2).setTranslation(x, KH + 28, z).setRotation({ x: 0, y: Math.sin(y / 2), z: 0, w: Math.cos(y / 2) }), 'prop')); } }
  off() { const w = this.S.sess.w; for (const k of this.K) try { w.w.removeCollider(k, false); } catch { } this.K = []; }
  // somebody big comes through
  burst() { if (this.on) return; this.on = true; this.off(); this.posts_ = 1.2; this.d = [15, 13]; this.fly = V(6, 24, -46); const m = this.mid; nsfx('crash', { ...this.S.near(V(m.x, KH + 20, m.z)), v: 1 }); this.S.puff(V(m.x, KH + 8, m.z), 26, 5); }
  set(open) { this.off(); this.on = open; this.a = open ? [1.72, 1.66] : [0, 0]; this.d = [0, 0]; this.lock.m.visible = !open; this.fly = null; if (open) this.posts(); this.pose(); }
  pose() { this.W[0].m.rotation.y = this.a[0]; this.W[1].m.rotation.y = -this.a[1]; }
  tick(dt) {
    if (!this.on) return; if (this.posts_ > 0 && (this.posts_ -= dt) <= 0) this.posts();
    for (let i = 0; i < 2; i++) { const top = 1.72 - i * .06; if (Math.abs(this.a[i] - top) < .002 && Math.abs(this.d[i]) < .01) continue; for (let n = 0; n < 4; n++) { const h = dt / 4; this.d[i] += ((top - this.a[i]) * 34 - this.d[i] * 3.4) * h; this.a[i] += this.d[i] * h; if (this.a[i] > 1.95) { this.a[i] = 1.95; this.d[i] *= -.4; nsfx('gate', { ...this.S.near(this.W[i].m.position), v: .5 }); } } this.pose(); }
    if (this.fly) { const m = this.lock.m, v = this.fly; v.y -= 60 * dt; m.position.addScaledVector(v, dt); m.rotation.x += dt * 9; m.rotation.z += dt * 13; if (m.position.y < KH + 1.2) { m.position.y = KH + 1.2; v.y *= -.4; v.x *= .6; v.z *= .6; if (Math.abs(v.y) < 3) { this.fly = null; m.rotation.set(Math.PI / 2, 0, .7); m.position.y = KH + 1; } } this.lock.light(); }
  }
  dispose() { this.off(); for (const w of this.W) w.dispose(); this.lock.dispose(); }
}
