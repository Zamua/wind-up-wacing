// Living things: one soft body with bones (made by bake/beasts.py), and whoever moves them says where each bone is and how it is turned.
// Own frame: +x ahead, +y up, +z to its right. A bone has a place p and a turn q in that frame, and optionally how much it is stretched.
import * as T from 'three'; import { load } from '../load.js'; import { patch } from '../gfx/toys.js';
export const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), lerp = (a, b, k) => a + (b - a) * k, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), PI = Math.PI, turn = a => Math.atan2(Math.sin(a), Math.cos(a)), sm = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
const made = new Map(), E = new T.Euler(), v = V(), q = new T.Quaternion(), X = V(1, 0, 0);
export async function beast(name) {   // the shape, once
  if (made.has(name)) return made.get(name); const f = name.includes('_') ? name : 'button_' + name, [J, b] = await Promise.all([load(`data/${f}.json`, 'json'), load(`data/${f}.bin`)]), n = J.v, G = new T.BufferGeometry(), A = (k, s, C, nz) => new T.BufferAttribute(new C(b, J[k], n * s), s, nz), P = new Int16Array(b, J.p, n * 4), Q = new Float32Array(n * 3), N = new Int8Array(b, J.n, n * 4), c = new Uint8Array(b, J.c, n * 4), Cc = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { Q[i * 3 + k] = P[i * 4 + k] * J.q; Cc[i * 3 + k] = Math.pow(c[i * 4 + k] / 255, 2.2); }
  G.setAttribute('position', new T.BufferAttribute(Q, 3)); G.setAttribute('normal', new T.InterleavedBufferAttribute(new T.InterleavedBuffer(N, 4), 3, 0, true)); G.setAttribute('col', new T.BufferAttribute(Cc, 3)); G.setAttribute('mr', A('m', 4, Uint8Array, true)); G.setAttribute('bi', A('bi', 4, Uint8Array, false)); G.setAttribute('bw', A('bw', 4, Uint8Array, true)); G.setIndex(new T.BufferAttribute(n > 65535 ? new Uint32Array(b, J.x, J.i) : new Uint16Array(b, J.x, J.i), 1)); G.computeBoundingSphere(); const o = { G, B: J.bones.map(([n, x, y, z]) => ({ n, r: V(x, y, z) })) }; made.set(name, o); return o;
}
export class Body {
  constructor(core, rv, S, o = {}) {
    this.core = core; this.rv = rv; this.B = S.B.map(b => ({ n: b.n, r: b.r, p: b.r.clone(), q: new T.Quaternion(), s: V(1, 1, 1) })); this.b = Object.fromEntries(this.B.map(b => [b.n, b])); const U = this.U = Array.from({ length: 72 }, () => new T.Vector4()), six = Array.from({ length: 6 }, () => V());
    this.mat = core.mat({ side: T.DoubleSide, u: { uAmb: { value: six }, uBn: { value: U }, uA: { value: new T.Color() }, uBc: { value: new T.Color() }, uCc: { value: new T.Color() }, uSty: { value: 99 }, tNum: { value: core.black }, uFlash: { value: 0 }, uFade: { value: 1 }, uGlow: { value: new T.Vector4() }, uDirt: { value: 0 }, uBase: { value: new T.Vector4() } } }, { CAR: 1, SKIN: 1 });
    this.g = new T.Group(); this.m = new T.Mesh(S.G, this.mat); this.m.frustumCulled = false; this.m.userData.nosh = 1; this.g.add(this.m); this.sh = patch(core, 2, 2, o.dark ?? .55); this.sh.position.y = .06; this.g.add(this.sh); core.scene.add(this.g); this.lift = o.lift ?? 5; this.R = o.R ?? 14; this.x = this.z = this.y = this.yaw = 0; this.flush();
  }
  get on() { return this.g.visible; } set on(v) { this.g.visible = v; }
  flush() { const U = this.U, M = new T.Matrix4(), e = M.elements; this.B.forEach((b, i) => { v.copy(b.r).negate(); M.compose(b.p, b.q, b.s); const x = e[12] + e[0] * v.x + e[4] * v.y + e[8] * v.z, y = e[13] + e[1] * v.x + e[5] * v.y + e[9] * v.z, z = e[14] + e[2] * v.x + e[6] * v.y + e[10] * v.z; U[i * 3].set(e[0], e[4], e[8], x); U[i * 3 + 1].set(e[1], e[5], e[9], y); U[i * 3 + 2].set(e[2], e[6], e[10], z); }); }
  // after its bones have been set: out into the world, and the light that falls there
  put(x, y, z, yaw, shade = [2, 2, 0, 0], up = 0) { this.x = x; this.y = y; this.z = z; this.yaw = yaw; this.g.position.set(x, y, z); this.g.rotation.y = yaw; this.g.updateMatrixWorld(true); this.sh.scale.set(shade[0], 1, shade[1]); this.sh.position.set(shade[2], .07 - up, shade[3]); this.sh.visible = up < 12; this.rv.light(v.set(x, y + this.lift, z), 0, this.mat.uniforms.uAmb.value); this.flush(); }
  at(n, off) { const b = this.b[n], o = (off ? off.clone().applyQuaternion(b.q) : V()).add(b.p); return o.applyEuler(E.set(0, this.yaw, 0)).add(this.g.position); }   // a place on a bone, in the world
  into(p) { return p.clone().sub(this.g.position).applyEuler(E.set(0, -this.yaw, 0)); }
  dispose() { this.core.scene.remove(this.g); this.core.drop([this.mat]); this.mat.dispose(); this.sh.geometry.dispose(); this.sh.material.dispose(); }
}
// a joint in the middle: from a to c with two bones of lengths l1 and l2, the elbow towards `out`
export function elbow(a, c, l1, l2, out) { const d = c.clone().sub(a), L = clamp(d.length(), Math.abs(l1 - l2) + .01, (l1 + l2) * .999); d.normalize(); const x = (l1 * l1 - l2 * l2 + L * L) / (2 * L), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)), o = out.clone().addScaledVector(d, -out.dot(d)).normalize(); return a.clone().addScaledVector(d, x).addScaledVector(o, h); }
export const aim = (b, from, to, rest) => b.q.setFromUnitVectors(rest, v.copy(to).sub(from).normalize());   // turn a bone so that what pointed along rest points at `to`
export const rot = (b, yaw = 0, pitch = 0, roll = 0) => b.q.setFromEuler(E.set(roll, yaw, pitch, 'YZX'));   // yaw to the left, nose up, leaning to the right
export { E, X, T };
