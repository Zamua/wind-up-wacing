// A car that can act: the game's own model, plus two big headlights with lids. Everything it does is a handful of numbers. Only the story uses it; in a normal race the headlights stay small.
import * as T from 'three'; import { CarView, PAINT } from '../gfx/cars.js';
const V = (x, y, z) => new T.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k;
function shape(parts) { // [geometry, colour, rough, metal, kind]
  let n = 0; parts = parts.map(([g, ...r]) => [g.index ? g.toNonIndexed() : g, ...r]); for (const [g] of parts) n += g.attributes.position.count; const P = new Float32Array(n * 3), N = new Float32Array(n * 3), C = new Float32Array(n * 3), M = new Uint8Array(n * 4); let o = 0;
  for (const [g, c, ro, me, kd] of parts) { const k = g.attributes.position.count, q = new T.Color(c); P.set(g.attributes.position.array, o * 3); N.set(g.attributes.normal.array, o * 3); for (let i = 0; i < k; i++) { C.set([q.r, q.g, q.b], (o + i) * 3); M.set([ro * 255, me * 255, kd, 0], (o + i) * 4); } o += k; }
  const G = new T.BufferGeometry(); G.setAttribute('position', new T.BufferAttribute(P, 3)); G.setAttribute('normal', new T.BufferAttribute(N, 3)); G.setAttribute('col', new T.BufferAttribute(C, 3)); G.setAttribute('mr', new T.BufferAttribute(M, 4, true)); G.setAttribute('uv', new T.BufferAttribute(new Float32Array(n * 2), 2)); G.computeBoundingSphere(); return G;
}
// unit eye: ball of radius 1 looking along +x
const ball = shape([[new T.SphereGeometry(1, 30, 20), '#fff', .1, 0, 7]]);
const lidG = up => { const g = new T.SphereGeometry(1.09, 32, 10, 0, Math.PI * 2, up ? 0 : Math.PI / 2, Math.PI / 2), r = new T.TorusGeometry(1.075, .045, 6, 32).rotateX(Math.PI / 2); return shape([[g, '#fff', .3, 0, 6], [r, '#000', .3, 0, 6]]); };
const lidU = lidG(true), lidL = lidG(false);
const pod = shape([[(() => { const g = new T.SphereGeometry(1.19, 30, 20), p = g.attributes.position; for (let i = 0; i < p.count; i++) if (p.getX(i) < 0) p.setX(i, p.getX(i) * 2.3); else p.setX(i, p.getX(i) * .12); g.computeVertexNormals(); return g; })(), '#fff', .3, 0, 6], [new T.TorusGeometry(1.15, .085, 8, 36).rotateY(Math.PI / 2).translate(.10, 0, 0), '#d8d8d8', .14, 1, 0]]);
// where the eyes sit: x (back from the nose), y, half distance, size
const EYE = { captain: [-.02, .65, .50, .182], biscuit: [-.03, .67, .50, .200], nickel: [-.02, .655, .51, .180], picnic: [-.02, .66, .51, .182], dozer: [-.0, .70, .54, .185], sundae: [-.02, .70, .53, .185], midnight: [-.20, .775, .54, .155], zip: [-.24, .625, .54, .155], gold: [-.02, .645, .50, .165] };
export const REST = { x: 0, y: 0, z: 0, yaw: 0, gp: 0, gr: 0, pitch: 0, roll: 0, bob: 0, sq: 0, steer: 0, dist: 0, up: 0, low: 0, brow: 0, winkL: 0, winkR: 0, gx: 0, gy: 0, glow: 1, core: .50, key: 0, tail: 0, p0: 0, p1: 0, p2: 0, p3: 0 };
export class Actor extends CarView {
  constructor(core, kit, kind, paint) {
    super(core, kit, kind, paint); const [ex, ey, ez, r] = EYE[kind] || EYE.captain, d = this.d; this.w = V(1, 0, 0); this.eyes = [-1, 1].map(s => { const g = new T.Group(); g.position.set(d.nose + ex, ey, s * ez); g.scale.setScalar(r); const b = new T.Mesh(ball, this.mat), u = new T.Mesh(lidU, this.mat), l = new T.Mesh(lidL, this.mat), h = new T.Mesh(pod, this.mat); for (const m of [b, u, l]) m.scale.setScalar(.985); g.add(b, u, l, h); this.tilt.add(g); return { g, u, l, s }; });
    this.mat.uniforms.uLid.value.copy(new T.Color((paint || PAINT[kind])[0])); this.mat.uniforms.uEye2.value.z = 1; this.p = { ...REST };
  }
  look(p, blink) {   // lids, gaze and the lamps on the bonnet
    const up = blink ? 1 : p.up; for (const e of this.eyes) { const k = clamp(up + (e.s < 0 ? p.winkL : p.winkR), -.3, 1.05), l = clamp(p.low + (e.s < 0 ? p.winkL : p.winkR) * .5, 0, 1), K = k > 0 && k < 1 ? Math.pow(k, .72) : k, Lw = Math.pow(l, .6); e.u.rotation.set(e.s * p.brow, 0, lerp(1.12, -.10, K)); e.l.rotation.set(-e.s * p.brow * .3, 0, lerp(-1.25, -.06, Lw)); }
    const g = V(1, 0, 0).applyEuler(new T.Euler(0, p.gx, p.gy, 'YZX')), u = this.mat.uniforms; u.uGaze.value.copy(g); u.uEye2.value.x = p.glow; u.uEye2.value.y = p.core; u.uPod.value.set(this.kind === 'captain' ? p.p0 : -1, p.p1, p.p2, p.p3); return clamp(1 - up * .92 - p.low * .3, 0, 1);
  }
  turnKey(a) { this.keyA = a; this.set({ lamps: this.lamps, boost: this.boost, brake: this.brake, fade: this.fade }); }
  // on top of what the wheels do (pose, set): the mood. The beam goes where the eyes look
  wear(p, blink, t = 0) {
    const o = this.tilt; o.position.y += p.bob + p.vib * .012 * Math.sin(t * 151); o.rotation.x += p.roll; o.rotation.z += p.pitch; o.scale.set(1 + p.sq * .5, 1 - p.sq, 1 + p.sq * .5); const open = this.look(p, blink); this.lamps *= Math.pow(clamp(p.glow, 0, 1.4), 1.4) * Math.max(open, .25) * p.beam; const u = this.mat.uniforms.uGlow.value; u.x = p.glow; this.obj.updateMatrixWorld(true); const g = V(1, 0, 0).applyEuler(new T.Euler(0, clamp(p.gx, -.75, .75), clamp(p.gy, -.35, .2) * .6, 'YZX')); this.w.set(0, 0, 0).addScaledVector(this.f, g.x).addScaledVector(this.u, g.y).addScaledVector(this.r, g.z).normalize();
  }
  // all angles in radians. y is the ground under the car
  act(q, rv, hall = 0) {
    const p = this.p = { ...REST, ...q }, o = this.obj; o.position.set(p.x, p.y, p.z); o.quaternion.setFromEuler(new T.Euler(p.gr, p.yaw, p.gp, 'YZX')); this.tilt.position.set(0, p.bob, 0); this.tilt.rotation.set(p.roll, 0, p.pitch, 'YZX'); this.tilt.scale.set(1 + p.sq * .5, 1 - p.sq, 1 + p.sq * .5);
    for (let i = 0; i < 4; i++) { const w = this.wheels[i]; w.position.y = this.d.hubs[i][1]; w.rotation.y = i < 2 ? -p.steer : 0; w.m.rotation.z = (this.d.hubs[i][2] < 0 ? 1 : -1) * p.dist / this.d.wr; }
    const open = this.look(p), g = V(1, 0, 0).applyEuler(new T.Euler(0, p.gx, p.gy, 'YZX'));
    const gl = this.mat.uniforms.uGlow.value; gl.set(p.glow, 0, p.tail, 0); this.brake = p.tail; this.boost = p.boost || 0; this.lamps = p.lamps ?? Math.pow(clamp(p.glow, 0, 1.4), 1.4) * open * (1 + .25 * (p.p0 + p.p1 + p.p2 + p.p3) / 4); this.fade = 1; this.mat.uniforms.uFade.value = 1; this.keyA = p.key; if (this.back) this.key.quaternion.setFromAxisAngle(V(0, 0, 1), Math.PI / 2).multiply(new T.Quaternion().setFromAxisAngle(V(0, 1, 0), p.key)); else this.key.rotation.y = p.key;
    o.updateMatrixWorld(true); const Q = new T.Quaternion(); this.tilt.getWorldQuaternion(Q); this.f.set(1, 0, 0).applyQuaternion(Q); this.u.set(0, 1, 0).applyQuaternion(Q); this.r.set(0, 0, 1).applyQuaternion(Q); this.w.copy(g).applyQuaternion(Q); this.mid.copy(o.position).addScaledVector(this.u, this.hy + .10 + p.bob).addScaledVector(this.f, this.off); if (rv) rv.light(this.mid, hall, this.amb); return this;
  }
}
export { shape };
