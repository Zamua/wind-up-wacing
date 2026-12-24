// new Glide(S) in live_(), glide.tick(dt) in live(): whoever has the umbrella sails. In the place's day: flues, where it is warm, and trees.
// A paper umbrella and somebody small enough for it. Off an edge it opens by itself: steering turns, gas dives, the brake holds you up. Warm air carries you back up, and a tree you go through loses a few leaves.
import { Thing, under } from '../tale/props.js'; import { V, clamp, lerp } from '../tale/stage.js'; import * as T from 'three'; import { qsfx, qloop } from './square/sound.js'; import { brolly } from './square/bits.js';
const Q = new T.Quaternion(), Q1 = new T.Quaternion(), E = new T.Euler(), ZX = V(0, 1, 0);
export class Glide {
  constructor(S) { this.S = S; this.flues = S.D.flues || []; this.trees = S.D.trees || []; this.k = 0; this.t = [0, .5, 1].map(k => { const t = new Thing(S.core, S.sess.rv, brolly(k), 0, -60, 0, 0, { lift: 4 }); t.m.visible = false; return t; }); this.on = false; this.air = 0; }
  // the wind over the roofs, and where it is warm
  lift(p) { let l = 0; for (const f of this.flues) { const d = Math.hypot(p.x - f.x, p.z - f.z); if (d < 46 && p.y < 520) l = Math.max(l, (1 - (d / 46) ** 2) * 30); } return l; }
  high(p) { const h = under(this.S.sess.w, p.x, p.y - .8, p.z, 90); return h === null ? 90 : p.y - h; }
  tick(dt) {
    const S = this.S, me = S.sess.me, c = me.c, p = me.v.mid, I = c.input, ok = S.have('umbrella') && S.mode === 'roam' && !c.ride && !(S.sT > S.sess.t + 2.5); if (!this.on) { this.air = ok && !c.ground ? this.air + dt : 0; if (this.air > .16 && this.high(p) > (this.shutT > S.sess.t ? 26 : 9)) this.open(); }
    if (this.on) { const h = this.high(p); if (!ok || c.ground > 1 || h < 1.5) this.shut(c.ground > 0 || h < 1.5); else this.fly(dt, I, p, h); }
    this.k = clamp(this.k + (this.on ? dt * 5 : -dt * 4), 0, 1); const n = this.k <= 0 ? -1 : this.k < .4 ? 0 : this.k < .8 ? 1 : 2; this.t.forEach((t, i) => { t.m.visible = i === n && me.v.obj.visible; }); if (n < 0) return; const v = me.v, m = this.t[n].m, s = .92 + .08 * Math.sin(Math.min(1, this.k) * 9) * (1 - this.k); this.sx = lerp(this.sx || 0, this.on ? -.10 - this.dive * .16 : 0, 1 - Math.exp(-dt * 5)); this.sz = lerp(this.sz || 0, this.on ? -this.bank * .5 : 0, 1 - Math.exp(-dt * 4)); m.position.copy(v.obj.position).addScaledVector(v.u, v.d.roof - .1).addScaledVector(v.f, -.15); m.quaternion.copy(v.obj.quaternion).multiply(Q.setFromEuler(E.set(this.sz, 0, this.sx + Math.sin(S.sess.t * 2.3) * .025, 'YZX'))); m.scale.setScalar(s); this.t[n].light();
  }
  open() { const S = this.S, me = S.sess.me, v = me.c.body.linvel(); this.on = true; this.v = Math.max(20, Math.hypot(v.x, v.z)); this.sink = -v.y; this.yaw = Math.atan2(-me.c.f.z, me.c.f.x); this.bank = 0; this.dive = 0; this.h0 = this.high(me.v.mid); this.up_ = false; qsfx('brolly', { v: .9 }); me.a.hit({ sq: -.8, bob: 1.6 }); S.mood(me, 'startled'); S.later(.7, () => this.on && S.mood(me, 'happy')); S.flies(true); }
  shut(down) { const S = this.S, me = S.sess.me; this.on = false; this.shutT = S.sess.t + 1.2; qloop('glide'); if (down) { me.a.hit({ sq: 1.2 }); S.puff(me.v.mid.clone().setY(me.v.mid.y - .5), 6, .6); } qsfx('brolly', { v: .4, k: .6 }); S.flies(false, down); }
  fly(dt, I, p, h) {
    const S = this.S, c = S.sess.me.c, B = c.body, e = (r) => 1 - Math.exp(-dt * r), up = this.lift(p); this.bank += (clamp(I.steer, -1, 1) - this.bank) * e(3.2); this.dive += ((I.gas > .5 ? .55 : 0) - (I.brake > .5 ? 1 : 0) - this.dive) * e(2.4); this.yaw -= this.bank * 1.05 * dt; const want = 33 + this.dive * 11; this.v += (want - this.v) * e(.9); const sink = 8.6 + this.dive * 4.4 + Math.abs(this.bank) * 2.2 + (this.load || 0) - up; this.sink += (sink - this.sink) * e(up ? 1.8 : 1.5);
    if (up > 8 && !this.up_) { this.up_ = true; S.warm(); } else if (up < 1) this.up_ = false; const w = clamp((h - 6) / 40, 0, 1) * 6; B.setLinvel({ x: Math.cos(this.yaw) * this.v + w, y: -this.sink, z: -Math.sin(this.yaw) * this.v }, true);
    const q = B.rotation(); Q.setFromEuler(E.set(this.bank * .42, this.yaw, clamp(-this.dive * .16 - .02, -.2, .2), 'YZX')).multiply(Q1.set(q.x, q.y, q.z, q.w).invert()); if (Q.w < 0) Q.set(-Q.x, -Q.y, -Q.z, -Q.w); const a = 2 * Math.acos(clamp(Q.w, -1, 1)), n = Math.sqrt(Math.max(1e-9, 1 - Q.w * Q.w)); B.setAngvel({ x: Q.x / n * a * 7, y: Q.y / n * a * 7, z: Q.z / n * a * 7 }, true);
    qloop('glide', clamp(.16 + (this.v - 20) / 90 + Math.max(0, this.sink) / 90, 0, .5), this.bank * -.25, .8 + this.v / 90); for (const t of this.trees) { const d = Math.hypot(p.x - t.x, p.z - t.z); if (d < 74 && p.y > 92 && p.y < 246 && Math.random() < dt * 26) S.leafy(p); }
  }
  dispose() { qloop('glide'); for (const t of this.t) t.dispose(); }
}
