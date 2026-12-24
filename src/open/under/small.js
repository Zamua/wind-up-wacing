// Small things of the storm drain that are made by the page: the wax on the leak, the friend cut out of cardboard, and the little key on the teddy's ribbon.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V, clamp } from '../../tale/stage.js'; import { brolly } from '../square/bits.js';
const Cy = T.CylinderGeometry, Sp = T.SphereGeometry, WAX = '#f3e9d6', RED = '#c4281d';
export class Wax {   // sits on the crocodile, more of it with every drop
  constructor(S, c) { this.c = c; this.k = 0; this.to = 0; this.t = new Thing(S.core, S.sess.rv, [[new Sp(1, 20, 12, 0, 6.2832, 0, 1.5708).scale(1.0, .42, .92), WAX, .32], [new Sp(.55, 16, 10, 0, 6.2832, 0, 1.5708).scale(1, .8, 1).translate(.34, .18, .30), RED, .32], [new Sp(.5, 16, 10, 0, 6.2832, 0, 1.5708).scale(1, .7, 1).translate(-.5, .12, -.42), WAX, .32], [new T.CapsuleGeometry(.16, .9, 4, 10).rotateX(1.1).translate(.1, -.16, 1.0), WAX, .32]], 0, -90, 0, 0, { lift: 1 }); this.d = new Thing(S.core, S.sess.rv, [[new Sp(.17, 12, 10).scale(1, 1.35, 1), WAX, .3]], 0, -90, 0, 0); this.d.m.visible = false; this.tick(0); }
  set(n, now) { this.to = n / 3; if (now) this.k = this.to; return this; }
  drop(a, b) { const m = this.d.m; m.visible = true; return u => { m.position.lerpVectors(a, b, u * u); m.visible = u < 1; this.d.light(); }; }
  tick(dt) { this.k += (this.to - this.k) * (1 - Math.exp(-dt * 7)); const m = this.t.m; m.visible = this.k > .02 && this.c.on; if (!m.visible) return; const b = this.c.b.body; m.position.copy(this.c.at('body', V(-9.5, 9.55, -3.4).sub(b.r))); m.quaternion.setFromEuler(new T.Euler(-.36, this.c.dir, 0, 'YXZ')); m.scale.setScalar(1.0 * this.k ** .5); this.t.light(); }
  dispose() { this.t.dispose(); this.d.dispose(); }
}
// seen from the side, on a stick: a small car with something on its roof
export class Doll {
  constructor(S) {
    const s = new T.Shape(); s.moveTo(-2.1, .35); s.lineTo(-2.05, 1.0); s.lineTo(-1.35, 1.12); s.lineTo(-.85, 1.72); s.lineTo(.45, 1.72); s.lineTo(1.0, 1.15); s.lineTo(1.95, .98); s.lineTo(2.1, .35); s.lineTo(1.72, .35); for (const x of [1.25, -1.25]) { s.absarc(x, .35, .47, 0, -Math.PI, true); if (x > 0) s.lineTo(-.78, .35); } s.lineTo(-2.1, .35); const box = new T.Shape(); box.moveTo(-.72, 1.80); box.lineTo(-.72, 2.62); box.lineTo(-.16, 2.62); box.lineTo(-.46, 3.02); box.lineTo(-.12, 2.70); box.lineTo(.22, 3.02); box.lineTo(-.02, 2.62); box.lineTo(.42, 2.62); box.lineTo(.42, 1.80); const ex = q => new T.ExtrudeGeometry(q, { depth: .10, bevelEnabled: false }).translate(0, 0, -.05); const w = r => new Cy(r, r, .12, 22).rotateX(Math.PI / 2);
    this.t = new Thing(S.core, S.sess.rv, [[ex(s), '#6db59a', .9], [ex(box), '#e7d3a4', .9], [w(.40).translate(1.25, .35, 0), '#3b3430', .9], [w(.40).translate(-1.25, .35, 0), '#3b3430', .9], [new Cy(.09, .09, 5.4, 8).translate(0, -2.2, .12), '#d9b77c', .8], [new Cy(.13, .13, .5, 10).translate(0, -4.9, .12), '#b03226', .7]], 0, -90, 0, 0, { lift: 0 }); this.t.m.userData.cast = 1; this.fn = null; this.off();
  }
  on(fn) { this.fn = fn; this.t.m.visible = true; this.tick(); } off() { this.fn = null; this.t.m.visible = false; }
  tick() { if (!this.fn) return; const [p, q] = this.fn(), m = this.t.m; m.position.copy(p); m.quaternion.copy(q); this.t.light(); }
  dispose() { this.t.dispose(); }
}
// a paper umbrella over your roof. k: how far it is open, to: how far it should be
export class Brolly {
  constructor(S) { this.S = S; this.k = this.to = 0; this.t = [0, .5, 1].map(k => { const t = new Thing(S.core, S.sess.rv, brolly(k), 0, -60, 0, 0, { lift: 4 }); t.m.visible = false; return t; }); }
  tick(dt) { this.k = clamp(this.k + Math.sign(this.to - this.k) * dt * 4.5, 0, 1); if (Math.abs(this.to - this.k) < dt * 4.5) this.k = this.to; const v = this.S.sess.me.v, n = this.k <= 0 ? -1 : this.k < .4 ? 0 : this.k < .8 ? 1 : 2; this.t.forEach((t, i) => { t.m.visible = i === n && v.obj.visible; }); if (n < 0) return; const m = this.t[n].m; m.position.copy(v.obj.position).addScaledVector(v.u, v.d.roof - .1).addScaledVector(v.f, -1.25); m.quaternion.copy(v.obj.quaternion); m.scale.setScalar(.92 + .08 * Math.sin(this.k * 9) * (1 - this.k)); this.t[n].light(); }
  dispose() { for (const t of this.t) t.dispose(); }
}
