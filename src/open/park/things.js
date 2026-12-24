// What moves in the park without being alive: the plank over the creek, the pole across the gate, the swings, the seesaw, and a bath duck that has come a long way.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { Thing } from '../../tale/props.js'; import { V, clamp, lerp, ease, turn, facing } from '../../tale/stage.js'; import { sfx } from '../../audio.js'; import { tsfx } from '../../tale/sound.js'; import { BRIDGE, GATE } from './day.js';
const PI = Math.PI, H = PI / 2, bx = (w, h, d, x, y, z, c, r = .6, m = 0) => [new T.BoxGeometry(w, h, d).translate(x, y, z), c, r, m], cy = (r, h, x, y, z, c, ro = .5, me = 0, ax) => { const g = new T.CylinderGeometry(r, r, h, 20); if (ax === 'x') g.rotateZ(H); if (ax === 'z') g.rotateX(H); return [g.translate(x, y, z), c, ro, me]; };
const WOOD = '#b98a58', DARK = '#8a6440';
const ends = (S, a, b) => { const A = V(a.x, S.turf.y(a.x, a.z) + .5, a.z), B = V(b.x, S.turf.y(b.x, b.z) + .5, b.z); return [A, B, A.distanceTo(B)]; };
// It stands upright on the far bank until those who guard it let it down. From then on it is a bridge
export class Bridge {
  constructor(S, down) {
    this.S = S; const [A, B, L] = ends(S, ...BRIDGE); this.A = A; this.up = 1.40; this.lie = Math.asin((B.y - A.y) / L); const n = 11, w = L / n; this.t = new Thing(S.core, S.sess.rv, [...Array.from({ length: n }, (_, i) => bx(w - .5, 1.1, 22, w * (i + .5), 0, 0, i % 3 ? WOOD : '#a87a4a')), ...[8.4, -8.4].map(z => bx(L, 2.2, 1.8, L / 2, -1.4, z, DARK)), ...[8.4, -8.4].map(z => cy(.5, .5, 1.2, .7, z, '#50565c', .4, 1))], A.x, A.y, A.z, H, { lift: 4 }); this.L = L;
    this.b = S.sess.w.w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(A.x, A.y, A.z)); const c = S.sess.w.w.createCollider(R.ColliderDesc.cuboid(L / 2, .55, 11).setTranslation(L / 2, 0, 0).setFriction(.5).setCollisionGroups((4 << 16) | 0xffff), this.b); S.sess.w.surf.set(c.handle, 'wood'); this.a = down ? this.lie : this.up; this.v = 0; this.down = down; this.set();
  }
  set() { const q = this.t.m.quaternion.setFromEuler(new T.Euler(0, H, this.a, 'YZX')); this.t.light(); const o = { x: q.x, y: q.y, z: q.z, w: q.w }; this.b.setRotation(o, true); this.b.setNextKinematicRotation(o); }
  lower(now) { if (now) { this.down = true; this.a = this.lie; this.v = 0; this.set(); return; } if (this.down) return; this.down = true; this.v = -.12; sfx('creak', { ...this.S.near(this.A), v: .8 }); }
  tick(dt) { if (!dt || !this.down || this.a === this.lie && !this.v) return; this.v -= Math.cos(this.a) * 2.6 * dt; this.a += this.v * dt; if (this.a <= this.lie) { this.a = this.lie; if (this.v < -.35) { sfx('thud', { ...this.S.near(this.A), v: Math.min(1, -this.v * .8) }); const B = V(this.A.x, this.A.y + 1, this.A.z - this.L * .95); this.S.puff(B, 14, 1.4); this.v *= -.24; } else this.v = 0; } this.set(); }
  dispose() { this.t.dispose(); try { this.S.sess.w.w.removeRigidBody(this.b); } catch { } }
}
// a red and white pole across the gate
export class Barrier {
  constructor(S, open) {
    this.S = S; const y = S.turf.y(GATE.x, GATE.z + 26), z = GATE.z + 27; this.p = V(GATE.x - 27, y, z); this.post = new Thing(S.core, S.sess.rv, [bx(3.4, 12, 3.4, 0, 6, 0, '#4d6b3a'), bx(4.4, 1, 4.4, 0, 12.4, 0, '#3a522c'), bx(3, 9, 3, 54, 4.5, 0, '#4d6b3a'), bx(3.6, 1, 4.6, 54, 9.2, 0, '#3a522c')], this.p.x, y, z, 0, { lift: 6 });
    this.t = new Thing(S.core, S.sess.rv, [...Array.from({ length: 8 }, (_, i) => cy(.85, 7.2, 3.6 + i * 7.2 - 2, 0, 0, i % 2 ? '#f4ecda' : '#c22f22', .35, 0, 'x')), bx(6, 4, 3.4, -6, 0, 0, '#50565c', .4, .6)], this.p.x, y + 10.6, z, 0, { lift: 2 }); this.a = open ? 1.28 : 0; this.v = 0; this.open = open; this.col = S.sess.w.fixed(R.ColliderDesc.cuboid(29, 6, 1).setTranslation(GATE.x, y + 6 + (open ? 500 : 0), z), 'prop'); this.set();
  }
  set() { this.t.m.rotation.set(0, 0, this.a); this.t.light(); }
  lift(now) { this.open = true; this.col.setTranslation({ x: GATE.x, y: 600, z: this.p.z }); if (now) { this.a = 1.28; this.v = 0; this.set(); } else sfx('creak', { ...this.S.near(this.p), v: .5 }); }
  tick(dt) { if (!dt) return; const g = this.open ? 1.28 : 0; if (this.a === g && !this.v) return; this.v += (g - this.a) * 14 * dt - this.v * 3.2 * dt; this.a += this.v * dt; if (Math.abs(this.v) + Math.abs(g - this.a) < .002) { this.a = g; this.v = 0; } this.set(); }
  dispose() { this.post.dispose(); this.t.dispose(); }
}
// two swings, and only the wind on them
export class Swings {
  constructor(S) { this.S = S; const [x, y, z, n] = S.sess.J.meta.swing, L = 74; this.L = [-19, 19].map((u, i) => { const t = new Thing(S.core, S.sess.rv, [bx(9, 1.6, 21, 0, -L, 0, i ? '#c22f22' : '#2a6fb8', .4), ...[10, -10].map(w => cy(.35, L, 0, -L / 2, w, '#b9a27a', .9)), ...[10, -10].map(w => [new T.TorusGeometry(1, .35, 8, 16).translate(0, -L + 1.4, w), '#8e959b', .3, 1])], x, z - 3, -(y + u), 0, { lift: -L + 4 }); return { t, ph: i * 1.7, k: i ? 1 : .6 }; }); this.t = 0; this.nT = 1; }
  tick(dt) { if (!dt || this.S.far && this.S.far(this.L[0].t.m.position) > 1) return; this.t += dt; for (const s of this.L) { s.t.m.rotation.set(0, 0, Math.sin(this.t * 1.45 + s.ph) * (.05 + .05 * s.k * (1 + Math.sin(this.t * .21 + s.ph)))); s.t.light(); } if ((this.nT -= dt) < 0) { this.nT = 2.17; const p = this.L[0].t.m.position, n = this.S.near(p); if (n.v > .05) sfx('creak', { ...n, v: n.v * .22 }); } }
  dispose() { for (const s of this.L) s.t.dispose(); }
}
// its east end is the heavier one and always comes back down. It tips once you are past the middle, unless somebody is getting on behind you: then it is you who goes up
export class Seesaw {
  constructor(S) {
    const w = S.sess.w, [x, y, z, a] = S.sess.J.meta.seesaw, L = 33, N = this.L = L + 9, c = Math.cos(a), n = Math.sin(a), low = e => Math.asin(clamp((z - S.turf.y(x + e * c * N, -y - e * n * N) - .25) / N, .1, .3));
    // the ends are thin and lie on the ground, so that one gets on at any speed
    const tip = e => { const g = new T.BoxGeometry(9, .9, 19).translate(e * (L + 4.5), .45, 0), p = g.attributes.position; for (let i = 0; i < p.count; i++) if (p.getX(i) * e > L + 1 && p.getY(i) > .5) p.setY(i, .08); g.computeVertexNormals(); return [g, '#cf9420', .5, 0]; };
    this.S = S; this.p = V(x, z, -y); this.yaw = a; this.lo = -low(1); this.hi = low(-1); this.a = this.lo; this.v = 0;
    this.t = new Thing(S.core, S.sess.rv, [bx(L * 2, .9, 19, 0, .45, 0, '#c22f22', .35), bx(L * 2, .1, 2, 0, .92, 0, '#f4ecda', .4), ...[1, -1].flatMap(e => [bx(1.2, 7, 1.2, e * (L - 13), 4.5, 8.6, '#50565c', .3, 1), bx(1.2, 7, 1.2, e * (L - 13), 4.5, -8.6, '#50565c', .3, 1)]), tip(1), tip(-1)], x, z, -y, a, { lift: 4 });
    this.b = w.w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(x, z, -y)); const P = []; for (const e of [1, -1]) for (const r of [9.5, -9.5]) P.push(e * L, .9, r, e * N, .08, r, e * N, 0, r, e * L, 0, r);
    const col = w.w.createCollider(R.ColliderDesc.convexHull(new Float32Array(P)).setFriction(.5).setCollisionGroups((4 << 16) | 0xffff), this.b); w.surf.set(col.handle, 'wood'); this.set(true);
  }
  set(now) { const q = this.t.m.quaternion.setFromEuler(new T.Euler(0, this.yaw, this.a, 'YZX')), o = { x: q.x, y: q.y, z: q.z, w: q.w }; if (now) this.b.setRotation(o, true); this.b.setNextKinematicRotation(o); this.t.light(); }
  tick(dt) {
    if (!dt) return; const c = Math.cos(this.yaw), n = Math.sin(this.yaw), S = this.S, N = this.L, race = S.mode === 'race'; let east = false, west = false, under = 0;
    for (const o of S.sess.cars) {
      const p = o.v.mid, dx = p.x - this.p.x, dz = p.z - this.p.z, f = dx * c - dz * n, r = dx * n + dz * c, h = p.y - this.p.y - Math.sin(this.a) * f, v = -(o.c.v.x * c - o.c.v.z * n); o.saw = 0; if (Math.abs(r) > 11 || f < -N - 1) continue;
      if (f > N ? f < N + 6 + v * .8 : h > -.4 && h < 3.4 && f > -5) east = true; else if (f < N && h > -.4 && h < 3.4) west = true; else if (f < N && h <= -.4) { under = Math.sign(f); o.under = (o.under || 0) + dt; if (race && o.under > 1.2) { o.under = 0; S.sess.w.rescue(o.c, 'stuck'); } }
    }
    const g = west && !east ? 1 : -1, end = g > 0 ? this.hi : this.lo; if (this.a === end && !this.v) return; if (under * g < 0) return void (this.v = 0);   // it never comes down on anybody
    this.v = (this.v + g * 5.5 * dt) * Math.exp(-dt * .9); this.a += this.v * dt; const e = this.a < this.lo ? 1 : this.a > this.hi ? -1 : 0;
    if (e) { this.a = e > 0 ? this.lo : this.hi; if (Math.abs(this.v) > .3) { const x = this.p.x + e * c * N, z = this.p.z - e * n * N; sfx('thud', { ...S.near(this.p), v: .5 }); S.puff(V(x, S.turf.y(x, z) + .6, z), 8, 1); this.v *= -.14; } else this.v = 0; } this.set();
  }
  dispose() { this.t.dispose(); try { this.S.sess.w.w.removeRigidBody(this.b); } catch { } }
}
// the door of the shed, with a padlock on it. It opens towards the lawn
export class Door {
  constructor(S, x, y, z, open) {
    const c = S.core, rv = S.sess.rv, W = 37.4, HH = 64; this.S = S; this.p = V(x - W / 2, z, -y); const B = []; for (let i = 0; i < 5; i++) B.push(bx(W / 5 - .4, HH, 1.8, (i + .5) * W / 5, HH / 2 + .6, 0, i % 2 ? '#5b7f94' : '#54778c', .6)); for (const h of [10, 54]) B.push(bx(W - 2, 5, 1, W / 2, h, -1.3, '#48687b', .6)); B.push(bx(4.6, 1, 1.4, W - 1.6, 32.5, -2.0, '#8b9095', .35, 1));
    this.t = new Thing(c, rv, B, this.p.x, z, this.p.z, 0, { lift: 20 }); const ring = new T.TorusGeometry(2.1, .5, 8, 20, PI).translate(0, 2.0, 0); this.l = new Thing(c, rv, [[new T.BoxGeometry(6.4, 5.4, 2.4).translate(0, -.6, 0), '#d2a13a', .3, 1], [ring, '#b9bfc4', .25, 1], cy(.8, .5, 0, -.2, -1.3, '#2b2320', .6, 0, 'z'), bx(.7, 1.8, .5, 0, -1.4, -1.3, '#2b2320', .6)], 0, 0, 0, 0, { lift: 3 });
    const w = S.sess.w; this.b = w.w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(this.p.x, z, this.p.z)); const col = w.w.createCollider(R.ColliderDesc.cuboid(W / 2, HH / 2, .9).setTranslation(W / 2, HH / 2, 0).setFriction(.3).setCollisionGroups((4 << 16) | 0xffff), this.b); w.surf.set(col.handle, 'wood'); this.hang = V(x + W / 2 - 1.6, z + 29.5, this.p.z - 3.2); this.turn(0, true); this.l.put(this.hang.x, this.hang.y, this.hang.z); if (open) this.done();
  }
  turn(a, now) { const q = { x: 0, y: Math.sin(a / 2), z: 0, w: Math.cos(a / 2) }; this.a = a; this.t.m.rotation.y = a; this.t.light(); if (now) this.b.setRotation(q, true); this.b.setNextKinematicRotation(q); }
  // where the lock lies when it is off
  fall(k) { const h = this.hang, g = this.S.ground(h.x + 3, h.z - 6) + 1.2, m = this.l.m; m.position.set(h.x + 3 * k, lerp(h.y, g, k * k), h.z - 6 * k); m.rotation.set(-1.5 * k, .7 * k, 0); this.l.light(); }
  done() { this.turn(1.95, true); this.fall(1); }
  dispose() { this.t.dispose(); this.l.dispose(); try { this.S.sess.w.w.removeRigidBody(this.b); } catch { } }
}
// a yellow one, out of somebody's bath. The white one can't stand it
export class Bath {
  constructor(S) { this.S = S; const y = '#f2c02c', b = (r, x, h, z, a, e, c, k = y, ro = .18) => [new T.SphereGeometry(r, 24, 16).scale(a, e, c).translate(x, h, z), k, ro, 0]; this.t = new Thing(S.core, S.sess.rv, [b(3.4, 0, 1.2, 0, 1.3, .82, 1), b(2.3, 2.6, 5.2, 0, 1, .95, 1), b(1.1, -4.2, 2.6, 0, 1.3, .7, .9), b(1.0, 5.0, 4.9, 0, 1.1, .4, 1.1, '#e2561c'), ...[1, -1].map(e => b(.36, 4.1, 6.1, 1.25 * e, 1, 1, 1, '#16130f', .1)), ...[1, -1].map(e => b(1.5, -.6, 2.4, 2.9 * e, 1.3, .8, .5))], 1700, 0, 690, 0, { lift: 3 }); this.p = V(1692, S.land.wl, 770); this.v = V(); this.yaw = 1; this.w = 0; this.dip = 0; this.dv = 0; this.tm = 0; this.st = 0; }
  // she has seen it
  meet(d) {
    const S = this.S, e = Math.hypot(d.p.x - this.p.x, d.p.z - this.p.z), T_ = S.sess.t; if (e < 56 && !this.st) { this.st = 1; this.sT = T_; d.look(this.p.clone().setY(this.p.y + 5)); d.set({ up: 1.4 }); d.quack(); S.quack_(); S.mood(S.sess.me, 'curious'); S.later(1.1, () => S.rides && d.quack() && S.quack_(1.1)); } if (this.st === 1 && e < 56) d.look(this.p.clone().setY(this.p.y + 5));
    if (e < 21) { const a = Math.atan2(this.p.z - d.p.z, this.p.x - d.p.x), v = Math.abs(S.pad.v) + 5; if (!(this.hT > T_)) { this.hT = T_ + 1.1; this.dv = 26; S.water.ring(this.p.x, this.p.z, .6); sfx('squeak', { ...S.near(this.p), v: .8 }); d.hit({ beak: 9, ahead: 5 }); S.splash(this.p, .3); S.mood(S.sess.me, 'happy'); if (this.st < 3) { this.st = 3; S.later(1.2, () => { d.flap(.8); S.quack_(1.2); }); } } this.v.x = Math.cos(a) * v; this.v.z = Math.sin(a) * v; this.w = (Math.random() - .5) * 7; } else if (e > 90 && this.st) { this.st = this.st > 2 ? 4 : 0; d.look(null); d.set({ up: 1 }); if (this.st === 4) this.st = 0; }
  }
  tick(dt) {
    if (!dt) return; const L = this.S.land, k = Math.exp(-dt * .8), p = this.p; this.tm += dt; this.v.multiplyScalar(k); const x = p.x + (this.v.x + Math.sin(this.tm * .3) * .9) * dt, z = p.z + (this.v.z + Math.cos(this.tm * .23) * .9) * dt; if (L.deep(x, z) > 3 && Math.hypot(x - 1812, z - 706) > 62) { p.x = x; p.z = z; } else this.v.multiplyScalar(-.5); this.w *= k; this.yaw += (this.w + .05) * dt; this.dv += (-this.dip * 42 - this.dv * 2.2) * dt; this.dip += this.dv * dt; this.t.m.position.set(p.x, L.wl - Math.max(-1.5, this.dip) + Math.sin(this.tm * 1.7) * .15, p.z); this.t.m.rotation.set(Math.sin(this.tm * 1.1) * .05 + this.dv * .01, this.yaw, Math.sin(this.tm * 1.5) * .05); this.t.light(); }
  dispose() { this.t.dispose(); }
}
