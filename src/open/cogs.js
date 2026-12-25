// Loose brass cogs that lie about in the places. Drive into one and it is yours; tune.js says what they are good for.
// WHERE: [x, y, height of the ground], as in the bake. Found with dev/s/reach.mjs, which says where a car gets to at all. What is remembered is the place and the number in the list, so only ever add at the end, and leave a gap (null) for one that has to go.
import * as T from 'three'; import { vgeo, dyn, patch } from '../gfx/toys.js'; import { V } from '../tale/stage.js'; import { log, note } from './log.js'; import { left, any } from './tune.js'; import { sfx } from '../audio.js';
export const WHERE = {
  button: [[24, 231, 6], [-342, 363, 7.8], [-603, 384, 6.8], [576, 423, 6], [-498, -387, 7.2], [78, -390, 6.4], [-9, -309, 6], [342, -390, 6.9], [867, -408, 0], [867, 408, 0], [-600, -39, 0], [420, 3, 0]],
  park: [[960, -345, 5.8], [1536, -405, 6.1], [1422, -468, 42.7], [1389, -966, 64], [1752, -1092, 44.4], [1581, -621, 6.4], [1845, -708, 8.9], [1020, -1263, 5.3], [921, -699, 5.9], [2070, -216, 5.7], [1236, -972, 10.7], [2076, -1272, 5.4]],
  square: [[1245, 387, 32.5], [1449, 522, 26.5], [1986, 249, 6], [921, 684, 6], [1275, 648, 5.8], [1755, 726, 24], [1962, 441, 187.2], [2034, -180, 6], [1479, -123, 6], [1833, 612, 6], [1341, 789, 304], [1161, 867, 0]],
  under: [[141, 213, .8], [-192, 141, 6.1], [234, -120, 0], [291, 60, 0], [429, 144, 0], [456, 72, 0], [-228, -150, 0], [15, 3, 0], [-111, 96, 0], [108, -93, 0]],
  site: [[-600, 69, 214], [-258, 60, 214.7], [-462, 195, 6.4], [-651, 441, 6.1], [-960, -192, 36.8], [-1047, -330, 6], [-372, -663, 6], [-144, -624, 6], [15, -624, -53], [-21, 396, -52.8], [63, -45, 84], [-693, -216, 28.5]],
  farm: [[1563, -1557, 20.8], [900, -1302, 6], [1950, -1449, 22.8], [1179, -1689, 20], [2475, -2457, 6], [900, -2460, 6], [1899, -1959, 72.1], [2100, -1830, 64], [2001, -2046, 29.4], [1761, -2370, 21.4], [2439, -1551, 9.3], [1299, -2079, 9.6]],
  town: [[0, -159, 0], [-153, -204, 25.8], [-75, -351, 0], [-231, -339, 0], [195, -60, .5], [216, -300, 0], [111, -177, 0], [-195, -78, .1], [-189, -225, 26], [93, -339, 0]],
};
const R = 1.5, UP = 2.3, NEAR = 3.3, FAR = 320;
const shape = () => { const s = new T.Shape(), n = 10; for (let i = 0; i < n; i++) for (const [a, r] of [[-.30, .80], [-.19, 1], [.19, 1], [.30, .80]]) { const q = (i + a) / n * Math.PI * 2, x = Math.cos(q) * r * R, y = Math.sin(q) * r * R; i || a > -.3 ? s.lineTo(x, y) : s.moveTo(x, y); } s.closePath(); for (let i = 0; i < 5; i++) { const h = new T.Path(), a0 = (i + .16) / 5 * 6.2832, a1 = (i + .84) / 5 * 6.2832; h.absarc(0, 0, R * .60, a0, a1, false); h.absarc(0, 0, R * .34, a1, a0, true); h.closePath(); s.holes.push(h); }
  return [[new T.ExtrudeGeometry(s, { depth: .34, bevelEnabled: true, bevelSize: .06, bevelThickness: .06, bevelSegments: 2, curveSegments: 5 }).translate(0, 0, -.17), '#e2a22e', .30, .45], [new T.CylinderGeometry(R * .20, R * .20, .62, 16).rotateX(Math.PI / 2), '#f3cf78', .25, .5]]; };
export class Cogs {
  static has = id => !!WHERE[id];
  constructor(S) {
    this.S = S; const c = this.core = S.core, L = log().cogs; this.geo = vgeo(shape()); this.geo.computeBoundingSphere(); this.t = 0; this.cT = 0;
    this.L = WHERE[S.id].flatMap((q, i) => { const id = S.id + i; if (!q || L.includes(id)) return []; const [x, y, z] = q, mt = dyn(c), m = new T.Mesh(this.geo, mt), sh = patch(c, 3.4, 2.2, .5, 1), o = { id, m, mt, sh, x, y: z, z: -y, u: -1 }; m.position.set(x, z + UP, -y); sh.position.set(x, z + .07, -y); m.rotation.y = i * 1.3; c.scene.add(m, sh); const A = mt.uniforms.uAmb.value; S.sess.rv.light(V(x, z + UP, -y), 0, A); for (const v of A) v.set(Math.max(v.x, .34), Math.max(v.y, .30), Math.max(v.z, .24)); return [o]; });   // brass shows in the dark too
  }
  marks() { return this.L.filter(o => o.u < 0 && this.S.map.known(o.x, -o.z) > 1).map(o => ['cog', o.x, o.z]); }   // on the big map, where you have been already
  take(o) { const S = this.S, L = log(), me = S.sess.me, D = S.sess.dust, p = o.m.position; o.u = 0; o.sh.visible = false; if (!L.cogs.includes(o.id)) { L.cogs.push(o.id); note(); } sfx('key', { v: .55 }); me.a.hit({ bob: 1.2 }); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; D.add(p.x, p.y, p.z, Math.cos(a) * 9 + me.c.v.x * .5, 6 + Math.random() * 7, Math.sin(a) * 9 + me.c.v.z * .5, .16, .5, [3.2, 2.1, .7], 1, 1, 0); } }
  tick(dt) {
    const S = this.S, C = this.core.cam.position, me = S.sess.me, here = S.trip.cur === S && !S.held && !S.busy && (S.mode === 'roam' || S.mode === 'race'), c = me.c.p; this.t += dt;
    for (const o of this.L) {
      const m = o.m; if (o.u >= 0) { if (o.u >= 1) continue; o.u = Math.min(1, o.u + dt * 2.6); const k = o.u, v = me.v; m.position.lerp(V(v.mid.x, v.mid.y + 3.2 * Math.sin(k * 3.14) + .4, v.mid.z), Math.min(1, dt * 14)); m.rotation.y += dt * 16; m.scale.setScalar(Math.max(.01, 1 - k * k)); m.visible = k < 1; continue; }
      m.visible = o.sh.visible = (o.x - C.x) ** 2 + (o.z - C.z) ** 2 < FAR * FAR; if (!m.visible) continue; m.rotation.y += dt * 1.7; m.position.y = o.y + UP + Math.sin(this.t * 2 + o.x) * .16;
      if (dt && here && Math.abs(c.x - o.x) < NEAR && Math.abs(c.z - o.z) < NEAR && Math.abs(c.y - o.y) < 5) this.take(o);
    }
    if (here && S.mode === 'roam' && (this.cT -= dt) < 0) { this.cT = .2; S.map.pock.cogs(left(), any()); }
  }
  dispose() { for (const o of this.L) { this.core.scene.remove(o.m, o.sh); this.core.drop([o.mt]); o.mt.dispose(); o.sh.geometry.dispose(); o.sh.material.dispose(); } this.geo.dispose(); }
}
