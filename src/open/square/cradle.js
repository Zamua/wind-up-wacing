// The window cleaner's cradle in front of the toy shop. It hangs from two arms on the roof, and whoever parks in it goes up, or down again.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V, clamp, lerp, ease } from '../../tale/stage.js'; import { sfx } from '../../audio.js'; import { qsfx, qloop } from './sound.js'; import { LIFT } from './day.js';
const PI = Math.PI, X = LIFT.x, Z = -685.5, W = 31, D = 9.5, LOW = 6.55, TOP = 350.05, HANG = 404, B = (w, h, d, x, y, z, c, r = .5, m = 0) => [new T.BoxGeometry(w, h, d).translate(x, y, z), c, r, m], SPEED = 58;
export class Cradle {
  constructor(S, up, low) {
    this.S = S; this.y = this.to = up ? TOP : low ? LOW : 118; this.v = 0; this.on = false; const c = S.core, rv = S.sess.rv, Y = '#e2a32a', G = '#8d949b', L = [B(W * 2, .5, D * 2, 0, -.25, 0, '#a9823f', .8), B(W * 2 + 1, 1.2, .8, 0, -.4, D, Y), B(W * 2 + 1, 1.2, .8, 0, -.4, -D, Y)];
    for (const s of [-1, 1]) { L.push(B(.9, 13, .9, s * W, 6.5, D, Y), B(.9, 13, .9, s * W, 6.5, -D, Y), B(.6, .6, D * 2, s * W, 12.7, 0, Y), B(.5, .5, D * 2, s * W, 7, 0, Y), B(1.6, 3.4, 1.6, s * W, 14.4, 0, G, .3, .8)); for (let i = 1; i < 8; i++) L.push(B(.35, 12, .35, s * W, 6.2, -D + i * D / 4, Y)); }
    L.push([new T.CylinderGeometry(3.0, 2.4, 5.6, 26, 1, true).translate(-24, 2.8, 3.4), '#3f7fb0', .4], [new T.CylinderGeometry(2.7, 2.7, .2, 26).translate(-24, 4.6, 3.4), '#cfe3e6', .1], B(9, .8, 1.1, -14, .5, -6.4, '#2b2d31'), B(.7, .7, 13, -16, .9, 0, '#c9a06a', .7)); this.t = new Thing(c, rv, L, X, this.y, Z, 0, { lift: 5 });
    const gate = (len, n) => { const Q = [B(W * 2 - 2, .7, .7, 0, 0, len, Y), B(W * 2 - 2, .5, .5, 0, 0, len * .5, Y)]; for (let i = 0; i <= n; i++) Q.push(B(.4, .4, len, -W + 1 + i * (W * 2 - 2) / n, 0, len / 2, Y)); Q.push(B(W * 2 - 2, .22, len, 0, -.1, len / 2, '#a9823f', .8)); return new Thing(c, rv, Q, X, this.y, Z, 0, { lift: 5 }); }; this.front = gate(11, 12); this.back = gate(6.5, 12);   // each is a gate when it stands and a ramp when it lies
    this.ropes = [-1, 1].map(s => new Thing(c, rv, [[new T.CylinderGeometry(.28, .28, 1, 6).translate(0, .5, 0), '#33363b', .5]], X + s * W, 0, Z, 0, { lift: 60 })); const w = S.sess.w, R = w.R, q = (a, b, d, x, y, z, rx = 0) => w.fixed(R.ColliderDesc.cuboid(a, b, d).setTranslation(x, y, z).setRotation({ x: Math.sin(rx / 2), y: 0, z: 0, w: Math.cos(rx / 2) }), 'wood'), a = Math.asin(.55 / 11);
    this.low = [q(W, .5, D, X, LOW - .5, Z), q(W, .3, 5.6, X, LOW - .56, Z + D + 5.5, a), q(.6, 6, D, X - W, LOW + 6, Z), q(.6, 6, D, X + W, LOW + 6, Z), q(W, 6, .5, X, LOW + 6, Z - D)]; this.high = [q(W, .5, D, X, TOP - .5, Z), q(W, .3, 4, X, TOP - .32, Z - D - 3), q(.6, 6, D, X - W, TOP + 6, Z), q(.6, 6, D, X + W, TOP + 6, Z), q(W, 6, .5, X, TOP + 6, Z + D)]; this.solid();
  }
  get at() { return this.y <= LOW + .01 ? -1 : this.y >= TOP - .01 ? 1 : 0; }
  solid() { const a = this.at; for (const c of this.low) c.setEnabled(a < 0); for (const c of this.high) c.setEnabled(a > 0); }
  call(up) { const y = up ? TOP : LOW; if (this.to === y) return; this.to = y; this.solid_ = 0; qsfx('twist', { ...this.S.near(this.t.m.position), v: .5 }); }
  has(p) { return Math.abs(p.x - X) < W - 2 && Math.abs(p.z - Z) < D - 1 && Math.abs(p.y - this.y) < 4; }
  tick(dt) {
    const S = this.S, me = S.sess.me, p = me.v.mid; let d = this.to - this.y; if (S.stage === 2 && S.mode === 'roam' && !this.on && !d) {
      if (this.has(p)) { this.inT = Math.abs(me.c.speed) < 9 ? (this.inT || 0) + dt : 0; if (!this.out && this.inT > .7) this.board(); } else { this.inT = 0; this.out = false; const n = Math.hypot(p.x - X, p.z - Z); if (n < 190 && (p.y < 60 && this.at > 0 || p.y > 300 && this.at < 0)) this.call(p.y > 200); }
    }
    if (d < 0 && !this.on && this.y < LOW + 12 && this.y > LOW + 8 && Math.abs(p.x - X) < W + 3 && Math.abs(p.z - Z) < D + 9 && p.y < this.y) { d = 0; this.v = 0; this.wait = (this.wait || 0) + dt; if (this.wait > .5) { const b = me.c.body, v = b.linvel(); b.setLinvel({ x: v.x, y: v.y, z: 15 }, true); if (!this.rang) { this.rang = 1; S.mood(me, 'startled'); sfx('ding', { v: .5 }); } } } else if (d) this.wait = this.rang = 0;   // never onto somebody: it rings and shoos them out
    if (d) { this.v = Math.min(SPEED, this.v + dt * 26); const st = Math.min(Math.abs(d), Math.min(this.v, 5 + Math.abs(d) * 1.1) * dt); this.y += Math.sign(d) * st; if (Math.abs(this.to - this.y) < .02) { this.y = this.to; this.v = 0; this.solid(); sfx('wood', { ...S.near(this.t.m.position), v: .7 }); if (this.on) this.leave(); } const n = S.near(this.t.m.position); qloop('winch', S.mode === 'away' ? 0 : clamp(1.2 - S.sess.cam.p.distanceTo(this.t.m.position) / 420, 0, 1) * .5, n.pan || 0, .8 + this.v / SPEED * .4); this.solid_ ||= (this.solid(), 1); } else qloop('winch');
    const y = this.y, sw = d ? Math.sin(S.sess.t * 1.1) * .010 : 0, low = clamp(1 - (y - LOW) / 16, 0, 1), high = clamp(1 - (TOP - y) / 16, 0, 1); this.t.m.position.set(X, y, Z); this.t.m.rotation.set(0, 0, sw); this.front.m.position.set(X, y - .05, Z + D); this.front.m.rotation.set(lerp(-H_, .055, ease(low)), 0, sw); this.back.m.position.set(X, y - .05, Z - D); this.back.m.rotation.set(0, PI, -sw); this.back.m.rotateX(lerp(-H_, .02, ease(high))); this.ropes.forEach((r, i) => { r.m.position.set(X + (i ? W : -W), y + 15.5, Z); r.m.scale.y = Math.max(1, HANG - y - 15.5); });
    if (d || !this.lit) { this.lit = 1; for (const t of [this.t, this.front, this.back]) t.light(); }
    if (this.on) S.carry(me, { x: this.px, y: y + this.h, z: this.pz }, this.q);
  }
  // you stand in it
  board() { const S = this.S, me = S.sess.me, c = me.c, p = c.body.translation(); this.on = true; this.px = p.x; this.pz = p.z; this.h = p.y - this.y; const a = Math.atan2(-c.f.z, c.f.x) / 2; this.q = { x: 0, y: Math.sin(a), z: 0, w: Math.cos(a) }; S.rises(this.at < 0); this.call(this.at < 0); }
  leave() { const me = this.S.sess.me; this.on = false; this.out = true; this.inT = 0; me.c.ride = null; me.a.hit({ sq: .8 }); this.S.risen(this.at > 0); }
  dispose() { qloop('winch'); for (const t of [this.t, this.front, this.back, ...this.ropes]) t.dispose(); const w = this.S.sess && this.S.sess.w; if (w) for (const c of [...this.low, ...this.high]) try { w.w.removeCollider(c, false); } catch { } }
}
const H_ = PI / 2;
