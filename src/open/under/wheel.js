// A wheel for grown-up hands, lying flat, and the gate it lifts. A toy car can only push it round, bar by bar. It holds what it has gained.
import R from '@dimforge/rapier3d-compat'; import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V, clamp, turn } from '../../tale/stage.js'; import { flat } from '../place.js'; import { usfx, loop } from './sound.js';
const PI = Math.PI, H = PI / 2, Cy = T.CylinderGeometry, RED = '#8e2a1e', RUST = '#5a3a28', IRON = '#4a4e50', LEN = 21.5, NEED = PI * 2.6, UP = 29;   // NEED: how far round it has to go
const bar = i => { const a = i * H, c = Math.cos(a), s = Math.sin(a), at = (g, r, y) => g.rotateZ(-H).translate(r, y, 0).rotateY(a); return [[at(new Cy(.82, 1.0, LEN - 3, 14), (LEN - 3) / 2 + 3, 1.75), RED, .42], [at(new Cy(1.15, 1.15, 1.0, 14), 5.2, 1.75), RUST, .7], [at(new Cy(1.25, 1.25, 3.4, 16), LEN - 1, 1.75), RUST, .55], [new T.SphereGeometry(1.25, 14, 10).scale(1, 1, 1).translate(c * (LEN + .8), 1.75, -s * (LEN + .8)), RUST, .55]]; };
export class Wheel {
  constructor(S, at, gate) {
    this.S = S; this.at = at; this.a = .35; this.w = 0; this.n = 0; this.lift = 0; this.sd = [0, 0, 0, 0]; this.on = null; this.clk = 0; const { core, sess: { rv, w } } = S;
    this.t = new Thing(core, rv, [[new Cy(3.5, 4.0, 2.6, 28).translate(0, 1.7, 0), RED, .45], [new Cy(1.7, 2.1, 2.0, 24).translate(0, 3.9, 0), IRON, .35, .8], [new T.SphereGeometry(1.7, 20, 12, 0, 6.2832, 0, H).scale(1, .5, 1).translate(0, 4.9, 0), IRON, .35, .8], ...[0, 1, 2, 3, 4, 5].map(i => [new Cy(.36, .36, .5, 6).translate(Math.cos(i * PI / 3) * 2.8, 3.2, Math.sin(i * PI / 3) * 2.8), IRON, .4, .8]), ...[0, 1, 2, 3].flatMap(bar)], at.x, at.y, at.z, 0, { lift: 3 }); this.t.m.userData.cast = 1;
    this.hub = w.fixed(R.ColliderDesc.cylinder(3, 4).setTranslation(at.x, at.y + 3, at.z), 'prop'); const g = this.g0 = { x: gate.x + 2.4, y: 0, z: gate.z }, V_ = [], W = 15.4;
    for (let i = -4; i <= 4; i++) V_.push([new Cy(.8, .8, 33, 10).translate(0, 17, i * W / 4), IRON, .5, .7], [new T.ConeGeometry(.8, 1.6, 10).rotateX(PI).translate(0, -.2, i * W / 4), IRON, .5, .7]); for (const y of [5, 16, 27]) V_.push([new T.BoxGeometry(1.1, 2.0, W * 2 + 2).translate(0, y, 0), RUST, .6, .4]); for (let i = -4; i <= 4; i++) for (const y of [5, 16, 27]) V_.push([new T.SphereGeometry(.5, 8, 6).translate(.75, y, i * W / 4), IRON, .4, .8]);
    this.gate = new Thing(core, rv, V_, g.x, 0, g.z, 0, { lift: 8 }); this.gate.m.userData.cast = 1; this.col = w.fixed(R.ColliderDesc.cuboid(1.2, 17, W + 1).setTranslation(g.x, 17, g.z), 'prop'); this.place();
  }
  get up() { return this.lift; } set up(v) { this.lift = v; this.n = v * NEED; this.place(); }
  place() { this.t.m.rotation.y = this.a; const y = this.lift * UP; this.gate.m.position.y = y; this.col.setTranslation({ x: this.g0.x, y: 17 + y, z: this.g0.z }); }
  // a place on the bar i, r from the middle, s beside it
  spot(i, r, s = 0) { const a = this.a + i * H, c = Math.cos(a), n = Math.sin(a); return { x: this.at.x + c * r - n * s, y: this.at.y, z: this.at.z - n * r - c * s, yaw: a - Math.sign(s) * H }; }
  // who stands at a bar and goes on, takes it along. dt 0: only look
  push(o, dt) {
    const v = o.v, dx = v.mid.x - this.at.x, dz = v.mid.z - this.at.z, r = Math.hypot(dx, dz); this.hot = false; if (r > LEN + 2.6 || r < 3 || Math.abs(v.mid.y - this.at.y) > 6) { this.sd.fill(0); return 0; } const phi = Math.atan2(-dz, dx), yaw = Math.atan2(-v.f.z, v.f.x), k = Math.abs(Math.sin(yaw - phi)), e = (2.15 * k + 1.0 * (1 - k) + .85) / r; let by = 0;
    for (let i = 0; i < 4; i++) { const d = turn(phi - this.a - i * H), s0 = this.sd[i]; if (Math.abs(d) < e && s0) { const q = turn(phi - s0 * e - this.a - i * H); if (Math.abs(q) > Math.abs(by)) { by = q; this.on = i; this.side = s0; } } else this.sd[i] = Math.abs(d) < 1.2 ? Math.sign(d) || 1 : 0; }
    by = clamp(by, -1.6 * dt - .001, 1.6 * dt + .001); if (!by) return 0; this.hot = true; this.a += by; return by;
  }
  tick(dt) {
    const S = this.S, me = S.sess.me; this.turning = 0; if (S.mode === 'roam' && S.k >= 4 && dt) { const by = this.push(me, dt); if (this.hot) { this.turning = Math.abs(by) / dt; if (S.k === 4) { this.n += Math.abs(by); this.lift = clamp(this.n / NEED, 0, 1); } this.clk += Math.abs(by); if (this.clk > .16) { this.clk = 0; const q = S.near(this.t.m.position); usfx('ratchet', { ...q, v: .8 }); me.a.hit({ sq: .25 }); } } }
    me.c.heavy_ = this.hot; this.w += (this.turning - this.w) * (1 - Math.exp(-dt * 6)); const g = S.near(V(this.g0.x, 10, this.g0.z)); loop('creak', S.k === 4 ? clamp(this.w * 1.2, 0, .8) * Math.max(.25, g.v) : 0, g.pan, .8 + .3 * Math.sin(this.a * 9)); this.place(); this.gate.light();
  }
  dispose() { this.t.dispose(); this.gate.dispose(); loop('creak', 0); }
}
export { LEN };
