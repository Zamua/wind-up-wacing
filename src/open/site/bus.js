// The last bus, number 42. It leaves when you have just come out of the gate, it stays a little ahead of you, and at the crossing it has to wait at a red light.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { Body } from '../beast.js'; import { V, clamp, lerp } from '../../tale/stage.js'; import { motor } from '../../audio.js'; import { P } from './ground.js'; import { nsfx } from './sound.js';
export const LANE = 494, STOP = -455, HALT = 206, HALF = 143, STEP = HALF + 7;   // HALT: where its middle is when it waits at the light
const Q = new T.Quaternion(), X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1);
export class Bus {
  constructor(S, shape) {
    this.S = S; const b = this.b = new Body(S.core, S.sess.rv, shape, { lift: 60, dark: .5 }); b.mat.uniforms.uA.value.set('#a81f17'); this.x = STOP; this.z = -LANE; this.v = 0; this.roll = 0; this.open = 1; this.want = 1; this.st = 'stand'; this.t = 0; this.sway = 0; this.dip = 0; this.dd = 0; this.low = this.down = 0; this.lamp = .5; this.col = S.sess.w.fixed(R.ColliderDesc.cuboid(HALF - 1, 46, 39).setTranslation(this.x, 57, this.z), 'prop'); this.place();
  }
  get on() { return this.b.on; } set on(v) { this.b.on = v; if (!v) { this.col.setTranslation({ x: this.x, y: -400, z: this.z }); motor('bus', null); } }
  get rear() { return this.x - HALF; }
  // the step at the back that everything depends on
  step(s = 0) { return V(this.x - STEP, 13.1 + this.dip, this.z + s); }
  at(x, o = {}) { this.x = x; Object.assign(this, { v: 0, st: 'stand', open: 0, want: 0, down: 0, ...o }); this.on = true; this.place(); return this; }
  door(k) { if (k !== this.want) nsfx('door', this.S.near(V(this.x + 118, 40, this.z + 40))); this.want = k; }
  go(st) { this.st = st; this.t = 0; }
  // it lets some air out, so that somebody small gets on
  kneel(d) { if (d !== this.down) nsfx('hiss', { ...this.S.near(V(this.rear, 10, this.z)) }); this.down = d; }
  place() {
    const b = this.b, B = b.b, r = Q.setFromAxisAngle(Z, -this.roll); for (const k of ['axF', 'axR']) B[k].q.copy(r); B.dA.q.setFromAxisAngle(Y, this.open * 1.35); B.dB.q.setFromAxisAngle(Y, -this.open * 1.35); const d = this.dip, p = this.sway * .02; B.body.q.setFromAxisAngle(X, p); B.body.p.copy(B.body.r).add(V(0, d, 0)); for (const k of ['dA', 'dB']) B[k].p.copy(B[k].r).add(V(0, d, 0));
    b.put(this.x, 0, this.z, 0, [HALF + 6, 44, 0, 0]); this.col.setTranslation({ x: this.x, y: 57, z: this.z });
  }
  tick(dt, me) {
    if (!this.on || !dt) return; const S = this.S, was = this.v; this.t += dt; let v = 0;
    // it stays just out of reach, however fast you are, and never so far ahead that it is gone
    if (this.st === 'off') { const p = me.v.mid, k = clamp((p.x + 640) / 640, 0, 1), left = HALT - this.x; v = this.t < .9 ? 0 : clamp(Math.max(0, me.c.speed) + (lerp(105, 40, k) - (this.rear - p.x)) * .9, 17, 64); v = Math.min(v, Math.sqrt(Math.max(0, left) * 2 * 26)); if (left < 1.5 && this.v < 4) { this.go('red'); this.v = 0; } } else if (this.st === 'gone') v = 70;
    this.v += clamp(v - this.v, -60 * dt, (this.st === 'gone' ? 16 : 30) * dt); if (this.st === 'red' || this.st === 'stand') this.v = 0; this.x += this.v * dt; this.roll += this.v * dt / 17; const a = (this.v - was) / dt; this.low += (this.down - this.low) * (1 - Math.exp(-dt * 3.4)); this.dd += ((-this.low - this.dip) * 60 - this.dd * 5 + a * .02 + (Math.random() - .5) * Math.min(this.v, 40) * 1.1) * dt; this.dip = clamp(this.dip + this.dd * dt, -1.2 - this.low, 1.2); this.sway = Math.sin(this.x * .021) * Math.min(1, this.v / 30); this.open += (this.want - this.open) * (1 - Math.exp(-dt * 5));
    const u = this.b.mat.uniforms.uGlow.value; this.lamp = lerp(this.lamp, .5 + (Math.random() < dt * 1.2 ? -.12 : 0), 1 - Math.exp(-dt * 12)); u.set(this.lamp, 0, this.st === 'off' && a < -4 || this.st === 'red' ? 1 : .1, 0); if (this.st !== 'stand' && (this.pT = (this.pT || 0) - dt) < 0) { this.pT = this.v < 6 ? .22 : .12; S.puff(V(this.x - HALF - 6, 16, this.z - 27), 1, 2.2); }
    const n = S.near(V(clamp(me.v.mid.x, this.x - HALF, this.x + HALF), 20, this.z)); motor('bus', { tone: .36, sp: 5 + (this.v % 24) * .8, gas: a > 1, slide: 0, v: Math.min(1, (n.v ?? 0) * 2.2), pan: n.pan || 0, surf: 'tile', off: 0 }); if (this.on) this.place();
  }
  dispose() { motor('bus', null); this.b.dispose(); try { this.S.sess.w.w.removeCollider(this.col, false); } catch { } }
}
// the light at the crossing: red, amber, green, as seen by whoever comes along the road
export class Light {
  constructor(S) { this.S = S; const G = this.geo = new T.CircleGeometry(4.7, 28).rotateY(-Math.PI / 2), a = P(358 - 6.3, 444, 152); this.L = ['#ff3a24', '#ffa424', '#4dff86'].map((c, i) => [0, 1].map(on => { const m = new T.Mesh(G, new T.MeshBasicMaterial({ color: c, toneMapped: false, fog: false })); m.material.color.multiplyScalar(on ? 2.8 : .07); m.position.set(a.x, a.y + 12.6 - i * 12.6, a.z); m.userData.nosh = m.userData.norefl = 1; S.core.scene.add(m); return m; })); this.set('green'); }
  set(c) { this.is = c; this.L.forEach((l, i) => { const on = ['red', 'amber', 'green'][i] === c; l[1].visible = on; l[0].visible = !on; }); }
  dispose() { for (const l of this.L) for (const m of l) { this.S.core.scene.remove(m); m.material.dispose(); } this.geo.dispose(); }
}

