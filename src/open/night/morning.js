// The morning after, in the street as one knows it. It is played by the place `button`, which is there while the night is still black (Night.after_dawn). A secret from the user like the rest of the ending.
import * as T from 'three'; import { V } from '../../tale/stage.js'; import { sheet } from '../../tale/props.js'; import { tsfx, song } from '../../tale/sound.js'; import { nsfx } from '../site/sound.js'; import { Item } from '../things.js';
import { P, PORCH, PUMP, BELL } from './day.js'; import { Pumpkin, Bell } from './parts.js'; import { Dwarfs } from './folk.js'; import { nail } from './acts.js';
const H = Math.PI / 2, MAT = P(-4.4, 389, PORCH, -H), BOX = P(-14.2, 391.4, PORCH, -H + .2), E = new T.Euler();
const shot = (S, e, a, f = 40, o = {}) => { const at = q => [q[0], q[2], -q[1]]; S.cam({ x: 0, y: 0, z: 0, yaw: 0 }, at(e), at(a), f, { ...o, e2: o.e2 && at(o.e2), a2: o.a2 && at(o.a2) }); };
// somebody small has drawn a heart over the sheet with the eight cars
class Heart {
  constructor(S) {
    this.S = S; const cv = sheet(256, 355, g => { let s = 77; const R = () => (s = (s * 16807) % 2147483647) / 2147483647 - .5; g.strokeStyle = '#d6283c'; g.lineWidth = 13; g.lineCap = g.lineJoin = 'round'; for (let k = 0; k < 3; k++) { const q = () => R() * 13; g.beginPath(); g.moveTo(128 + q(), 300 + q()); g.bezierCurveTo(-28 + q(), 196 + q(), 46 + q(), 52 + q(), 128 + q(), 132 + q()); g.bezierCurveTo(210 + q(), 52 + q(), 284 + q(), 196 + q(), 128 + q(), 300 + q()); g.stroke(); } });
    this.tex = new T.CanvasTexture(cv); this.tex.colorSpace = T.SRGBColorSpace; this.mat = new T.MeshBasicMaterial({ map: this.tex, transparent: true, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }); this.geo = new T.PlaneGeometry(15.6, 21.6).rotateY(H); const m = this.m = new T.Mesh(this.geo, this.mat); m.position.set(-65.4, 50, -128); m.userData.nosh = 1; m.updateMatrixWorld(true); S.core.scene.add(m);
  }
  tick() { }
  dispose() { this.S.core.scene.remove(this.m); this.geo.dispose(); this.mat.dispose(); this.tex.dispose(); }
}
// what there is to see from now on: the friend beside the door, the heart, a pumpkin without a lid, and one gnome who hasn't gone home
export const settle = S => {
  if (S.pal) return; S.heart = new Heart(S); S.pump = new Pumpkin(S, { ...PUMP, y: S.turf.y(PUMP.x, PUMP.z) - .2 }, 13, -2.6); S.pump.light(false, true); S.pump.wear(() => [V(26, PORCH + 1.0, -391), new T.Quaternion().setFromEuler(E.set(.5, .6, -.16))]); const g = S.pal = S.shade('biscuit', { x: MAT.x + 2.3, y: PORCH, z: MAT.z, yaw: -H }); g.keyAt = undefined;
  S.bell = new Bell(S); S.gift = ['acorn', 'ball'].filter(k => k === 'acorn' || S.flag('dog')).map((k, i) => { const o = new Item(S, k, { x: 0, y: -90, z: 0 }); o.lie(8.4 + 4.6 * i, PORCH, -(387 + i * 3)); return o; }); S.extra.push(S.heart, S.pump, S.bell, ...S.gift);
  Dwarfs.prototype.set.call(S.gnomes, S.gnomes.L[4], 38, -391, PORCH); S.gnomes.turn(S.gnomes.L[4], .55); S.gnomes.L[4].stay = true;
};
export function* morning(S) {
  settle(S); const me = S.sess.me, g = S.pal, h = S.mum, was = S.mum_ = { ...h.at }, off = o => S.sleep(o), nod = o => { o.eye = null; off(o); o.a.set({ gx: 0, gy: 0 }); }; song.stop(); S.held = null; S.fade = S.fadeTo = 1; S.W = 3; S.put(me, { ...MAT, x: MAT.x - 2.3 }); nail(g, { x: MAT.x + 2.3, y: PORCH, z: MAT.z, yaw: -H - .06, gp: 0 }); nod(me); nod(g); me.a.set({ p0: .5, p1: .5, p2: .5, p3: .5 }); me.a.snap(); g.a.snap(); void was;
  // asleep in its box, with the hat over its eyes
  Object.assign(h.at, BOX); h.live = null; h.on = null; h.up_('rest', { up: 5.1, lid: 1, hp: -.30, hr: .16, smile: .5, brow: .2 }); h.a.snap(); S.pump.wear(() => { const v = h.a.v, q = new T.Quaternion().setFromEuler(E.set(v.hr, h.at.yaw + v.hy, v.hp * .4 + .20, 'YZX')); return [h.head.add(V(-.15, .92, 0).applyQuaternion(q)), q]; }); nsfx('birds', { v: .5 }); yield .9;
  // nobody is lost any more
  shot(S, [-34, 142, 56], [-65.6, 128, 50], 36, { e2: [-37, 140, 55], d: 4.6 }); yield* S.light(1.3); yield 2.4; tsfx('found', { v: .4 }); yield .5;
  shot(S, [-30, 142, 58], [-65, 170, 50], 44, { e2: [-10, 196, 34], a2: [0, 390, 44], d: 3.6 }); yield 3.7;
  // two, side by side, in the shade of the porch
  const D = S.D.look_; S.ex_ ??= D.ex; D.ex = S.ex_ * 1.4;
  S.cam(MAT, [25, 2.6, 4.4], [0, 3.2, 3.4], 38, { e2: [18, 2.2, 3.4], a2: [0, 2.8, 3.0], d: 8 }); nsfx('birds', { v: .35 }); yield 2.0; h.say('huh', { v: .25 }); h.a.hit({ up: 3 }); yield 2.2;
  // the one who still points at the bell
  { const q = S.gnomes.L[4]; shot(S, [14, 336, 33], [(q.p.x + BELL.x) / 2, 396, 57], 54, { e2: [17, 342, 34], d: 3.6 }); yield 2.8; }
  // or do they only pretend?
  S.cam(MAT, [13.6, 3.2, -1.6], [0, 1.3, 0], 34, { e2: [11.4, 2.6, -1.2], d: 9 }); yield 1.3; me.a.set({ up: .35, winkL: 1, glow: .7, gx: .8, core: .5 }); tsfx('lamp', { k: 0, v: .3 }); yield 1.0; g.a.set({ up: .35, winkR: 1, glow: .7, gx: -.8, core: .5 }); tsfx('lamp', { k: 1, v: .3 }); yield 1.0; for (const o of [me, g]) o.a.hit({ bob: .7 }).set({ low: .6 }); tsfx('call', { v: .4 }); yield 1.3; tsfx('answer', { v: .4, slow: 1.3 }); yield 1.2; nod(me); nod(g); yield .9;
  // and up, over the whole street
  D.ex = S.ex_; shot(S, [5, 330, 44], [0, 386, 30], 46, { e2: [26, 64, 236], a2: [2, 350, 60], f2: 54, d: 7.5 }); yield 5.6; yield* S.black(1.0); yield .5;
}
// it is over, and the street is yours
export function after_morning() {
  const me = this.sess.me, h = this.mum, g = this.pal; if (this.ex_) this.D.look_.ex = this.ex_; if (this.mum_) Object.assign(h.at, this.mum_); this.mum_ = null; h.up_().mood('friend'); h.live = undefined; this.pump.wear(() => [V(26, PORCH + 1.0, -391), new T.Quaternion().setFromEuler(E.set(.5, .6, -.16))]); this.W = 3; this.put(me, P(MAT.x - 2.3, 378, PORCH, -H)); this.wake(me, 'happy'); this.wake(g, 'warm'); g.eye = 'me'; this.settle_(); this.roam();
  this.big({ x: 0, z: -386, fin: true, way: [[620, 150], [560, 148], [420, 152], [300, 148], [180, 154], [70, 150], [16, 168], [2, 220], [0, 300], [0, 384]] });
}
