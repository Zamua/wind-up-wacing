// The gnomes. They never move, at least nobody has ever seen it. What they are up to depends on what you have taken.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { Thing } from '../../tale/props.js'; import { V, facing } from '../../tale/stage.js'; import { sfx } from '../../audio.js'; import { P } from './day.js';
const PI = Math.PI, Cy = T.CylinderGeometry, lathe = (p, n = 26) => new T.LatheGeometry(p.map(a => new T.Vector2(...a)), n), ball = (r, x, y, z, a = 1, b = 1, c = 1) => new T.SphereGeometry(r, 18, 12).scale(a, b, c).translate(x, y, z), limb = (a, b, r) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), l = d.length(); return new Cy(r * .9, r, l, 12).applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize())).translate((A.x + B.x) / 2, (A.y + B.y) / 2, (A.z + B.z) / 2); };
export const SHRINE = P(-400, 268);
const WHO = [['#c5281f', '#2f6fae', 0], ['#3f8f4a', '#b98a3a', 1], ['#2f6fae', '#c5562a', 2], ['#e0a52c', '#3f7f5a', 3], ['#8a4fb0', '#d9b25a', 4]];
// one gnome, looking along +x. pose: what its arms do
function shape([hat, coat, k]) {
  const sk = '#e9b48c', wh = '#f4efe3', L = [[lathe([[0, 0], [2.3, 0], [2.9, 1.6], [3.0, 3.4], [2.5, 5.6], [1.9, 7.0], [0, 7.2]]), coat, .5], [new T.TorusGeometry(2.92, .34, 8, 30).rotateX(PI / 2).translate(0, 3.1, 0), '#2a1d16', .5], [new T.BoxGeometry(.3, 1.0, 1.1).translate(3.05, 3.1, 0), '#d9a63a', .3, 1], [ball(2.0, .25, 8.1, 0), sk, .5], [ball(.62, 2.25, 8.1, 0, 1.1, .9, 1), '#dd8d6c', .4], ...[1, -1].flatMap(s => [[ball(.30, 1.78, 8.8, s * .78, .6, 1.1, 1), '#1b1614', .15], [ball(.09, 2.0, 8.95, s * .72), '#ffffff', .1], [ball(.55, 1.6, 9.35, s * .8, .5, .34, 1.2), wh, .8], [ball(.62, 1.2, 7.6, s * 1.45, 1, .8, .7), '#e58f78', .5], [ball(1.35, .9, .55, s * 1.25, 1.5, .62, .8), '#4a2c1a', .45]]), [lathe([[0, 0], [2.35, 0], [2.3, .5], [1.6, 2.2], [.95, 4.2], [.35, 6.1], [0, 6.5]]).rotateZ(.10 + .06 * k).translate(-.1, 9.2, 0), hat, .55], [new T.TorusGeometry(2.2, .36, 8, 28).rotateX(PI / 2).translate(-.05, 9.35, 0), hat, .55]];
  for (let i = 0; i < 26; i++) { const a = (i / 25 - .5) * 2.7, r = 1.75, y = 7.3 - Math.cos(a) * 1.3, b = i % 3; L.push([ball(.72 - .12 * b, Math.cos(a) * r + .35, y - b * .85, Math.sin(a) * r * (1 - b * .22), 1, 1.35, .9), b % 2 ? '#e7e0d0' : wh, .85]); } L.push([ball(1.15, 1.75, 5.3, 0, .8, 1.5, 1), wh, .85], [ball(.52, 2.15, 7.45, .55, .8, .5, 1.5), wh, .85], [ball(.52, 2.15, 7.45, -.55, .8, .5, 1.5), wh, .85]);
  const arm = (s, e, h) => L.push([limb([.1, 6.3, s * 2.0], e, .72), coat, .5], [limb(e, h, .66), coat, .5], [ball(.72, ...h), sk, .5]);
  if (k === 0) { arm(1, [1.6, 5.4, 3.2], [3.4, 6.3, 2.6]); arm(-1, [.2, 4.6, -3.4], [2.0, 4.2, -2.6]); L.push([new Cy(.2, .2, 10.5, 10).translate(3.5, 5.3, 2.7), '#8a5a30', .7], [new T.BoxGeometry(.28, 2.4, 2.0).translate(3.5, .9, 2.7), '#9aa3a8', .3, 1]); }   // a spade
  if (k === 1) { arm(1, [1.0, 7.4, 3.3], [2.6, 9.0, 3.0]); arm(-1, [.4, 4.8, -3.3], [2.4, 4.9, -2.2]); L.push([new Cy(.8, .8, 1.5, 12).translate(2.7, 7.0, 3.0), '#ffd98a', .3], [new Cy(1.0, 1.0, .25, 12).translate(2.7, 6.2, 3.0), '#2b2a2c', .4], [new Cy(.3, 1.0, .5, 12).translate(2.7, 8.0, 3.0), '#2b2a2c', .4]); }   // a lantern
  if (k === 2) { for (const s of [1, -1]) arm(s, [.4, 4.4, s * 3.5], [.9, 3.4, s * 2.9]); }   // both hands on its belt
  if (k === 3) { for (const s of [1, -1]) arm(s, [1.7, 5.2, s * 2.7], [3.2, 5.6, s * .9]); L.push([lathe([[0, 0], [.7, 0], [.8, 1.2], [.7, 1.4], [0, 1.3]], 16).translate(3.5, 5.0, 0), '#e9e2cf', .3]); }   // a cup
  if (k === 4) { arm(1, [1.6, 6.5, 2.9], [4.2, 7.0, 2.2]); arm(-1, [.3, 4.4, -3.4], [.9, 3.4, -2.9]); L.push([limb([4.2, 7.0, 2.2], [5.7, 7.2, 2.0], .26), sk, .5]); }   // it points
  return L;
}
export class Gnomes {
  constructor(S, mode = 'calm') {
    this.S = S; this.mode = mode; this.L = []; this.V = V();
  }
  // one after the other: each takes a moment
  *raise() {
    const S = this.S, w = S.sess.w; for (let k = 0; k < WHO.length; k++) { const q = WHO[k], a = k * 1.2566 + .5, h = { x: SHRINE.x + Math.cos(a) * 15.5, z: SHRINE.z + Math.sin(a) * 15.5 }, y = S.turf.y(h.x, h.z), t = new Thing(S.core, S.sess.rv, shape(q), h.x, y - .15, h.z, 0, { lift: 6, shade: [8.4, 8.4, .62] }), c = w.fixed(R.ColliderDesc.cylinder(4, 2.6).setTranslation(h.x, y + 4, h.z), 'prop'), g = { k, h, t, c, p: V(h.x, y, h.z), cd: k * .1, yaw: 0, st: 0 }; this.turn(g, facing(g.p, SHRINE)); this.L.push(g); yield; }
  }
  turn(g, a) { g.yaw = a; g.t.m.rotation.y = a; }
  move(g, x, z) { const y = this.S.turf.y(x, z); g.p.set(x, y, z); g.t.put(x, y - .15, z, g.yaw); g.c.setTranslation({ x, y: y + 4, z }); }
  // does the picture show it? A little more than the picture, so that nobody ever catches one
  seen(g) { const C = this.S.core.cam, v = this.V.copy(g.p); v.y += 7; v.applyMatrix4(C.matrixWorldInverse); const d = -v.z, w = Math.tan(C.fov * PI / 360) * C.aspect; return d > -2.6 && d < 420 && Math.abs(v.x) < w * Math.max(0, d) + 4.4; }
  // for the scenes: 0, everybody at its place and busy with the acorn. 1, everybody looks at you
  pose_(k) { const to = this.S.sq.p; for (const g of this.L) { this.move(g, g.h.x, g.h.z); this.turn(g, k ? facing(g.p, to) : facing(g.p, SHRINE)); } }
  // you have taken it: they need a moment to believe it
  hunt() { this.mode = 'hunt'; for (const g of this.L) { g.cd = 1 + g.k * .12; g.n = -2; } }
  scatter() { this.L.forEach((g, i) => this.move(g, g.h.x, g.h.z)); }
  tick(dt) {
    const S = this.S, me = S.sess.me, p = me.v.mid, L = this.L, C = S.core.cam.position; for (const g of L) g.t.m.visible = Math.hypot(C.x - g.p.x, C.z - g.p.z) > 4.8;   // never a picture from the inside of a gnome
    const d0 = Math.hypot(p.x - SHRINE.x, p.z - SHRINE.z); for (const g of L) {
      if (this.mode === 'hunt' && S.mode === 'roam') { const n = Math.hypot(p.x - g.p.x, p.z - g.p.z) < 6.8; if (n && !g.n) S.shiver(g); g.n = n ? (g.n || 0) + dt : Math.max(0, (g.n || 0) - dt * 2); if (g.n > 1.5 + .6 * (this.tries || 0)) { g.n = 0; S.robbed(g); return; } }   // whoever stays beside one that long has nothing left on the roof
      if (g.stay || this.seen(g)) { g.cd = .25; continue; } if ((g.cd -= dt) > 0) continue; g.cd = .20; let q = null, far = 0; const dm = Math.hypot(p.x - g.p.x, p.z - g.p.z);
      if (this.mode === 'calm') { q = g.h; far = .5; }   // back to its place, but now it looks at you
      else if (this.mode === 'hunt') { if (d0 < 175 && p.z < -186) { q = p; far = 5.8; } else { q = g.h; far = .5; } }
      else if (this.mode === 'follow') { const a = Math.atan2(-me.v.f.z, me.v.f.x), b = 26 + g.k * 9, s = (g.k % 2 ? 1 : -1) * 9; q = dm > 700 ? g.h : { x: p.x - Math.cos(a) * b + Math.sin(a) * s, z: p.z + Math.sin(a) * b + Math.cos(a) * s }; far = 10; if (Math.abs(q.z) < 118) q = null; }
      const near = this.mode === 'calm' ? d0 < 120 : true; if (!q) continue; const dx = q.x - g.p.x, dz = q.z - g.p.z, d = Math.hypot(dx, dz); if (near) this.turn(g, facing(g.p, p)); if (d <= far) { if (this.mode === 'hunt' && q === p && S.mode === 'roam') { S.robbed(g); return; } continue; }
      const l = Math.min(d - far * .85, this.mode === 'follow' ? 14 : this.mode === 'hunt' ? 4.2 * Math.max(.5, 1 - .16 * (this.tries || 0)) : 5.4), free = [0, .8, -.8, 1.4, -1.4].map(w => [g.p.x + (dx * Math.cos(w) - dz * Math.sin(w)) / d * l, g.p.z + (dx * Math.sin(w) + dz * Math.cos(w)) / d * l]).find(([x, z]) => !L.some(o => o !== g && Math.hypot(o.p.x - x, o.p.z - z) < 6)); if (!free) continue; const [x, z] = free; this.move(g, x, z); if (dm < 130 && near) sfx('tin', { ...S.near(g.p), v: S.near(g.p).v * .35 });
    }
  }
  dispose() { for (const g of this.L) { g.t.dispose(); try { this.S.sess.w.w.removeCollider(g.c, false); } catch { } } }
}
