// Many of the same in one draw call, each in the light of the spot where it is (and of the candle, in the storm drain).
// new Swarm(S, geo, n, { tex, pbr, emit, both }): put(i, matrix), tint(i, r, g, b), light(i, p), and up() once a picture
import { V, T } from '../beast.js';
const P = V(), white = () => { const t = new T.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); t.needsUpdate = true; return t; };
export class Swarm {
  constructor(S, g, n, o = {}) {
    this.S = S; this.core = S.core; this.g = g; this.tex = o.tex || white(); if (o.tex) o.tex.colorSpace = T.SRGBColorSpace; const m = this.mat = S.core.mat(o.both ? { side: T.DoubleSide } : {}, { INST: 1 }); m.uniforms.tA.value = this.tex; m.uniforms.uPbr.value.set(o.pbr ?? .8, 0, 0); m.uniforms.uEmit.value = o.emit || 0; const a = (k, s) => { const q = new T.InstancedBufferAttribute(new Float32Array(n * s), s); g.setAttribute(k, q); return q; };
    this.m = new T.InstancedMesh(g, m, n); this.a = a('iTop', 3); this.s = a('iSide', 3); this.t = a('iTint', 4); for (let i = 0; i < n; i++) this.t.setXYZW(i, 1, 1, 1, 1); this.m.frustumCulled = false; this.m.userData.nosh = this.m.userData.norefl = 1; S.core.scene.add(this.m); this.six = Array.from({ length: 6 }, () => V());
  }
  set visible(v) { this.m.visible = v; }
  put(i, M) { this.m.setMatrixAt(i, M); }
  tint(i, r, g, b) { this.t.setXYZW(i, r, g, b, 1); this.t.needsUpdate = true; }
  light(i, p, k = 1) { const A = this.S.sess.rv.light(p, 0, this.six), d = P.set(0, 0, 0); for (const q of [0, 1, 3, 4, 5]) d.addScaledVector(A[q], .2 * k); this.a.setXYZ(i, A[2].x * k, A[2].y * k, A[2].z * k); this.s.setXYZ(i, d.x, d.y, d.z); this.a.needsUpdate = this.s.needsUpdate = true; }
  up() { this.m.instanceMatrix.needsUpdate = true; }
  dispose() { this.core.scene.remove(this.m); this.m.dispose(); this.core.drop([this.mat]); this.mat.dispose(); this.tex.dispose(); this.g.dispose(); }
}
// a few shapes made into one, each with its own colour: [[geometry, '#rrggbb'], ...] gives { g, tex }
export function patch(parts) {
  const C = [...new Set(parts.map(q => q[1]))], c = document.createElement('canvas'), n = C.length; c.width = n * 4; c.height = 4; const x = c.getContext('2d'), p = [], m = [], uv = [], ix = []; C.forEach((q, k) => { x.fillStyle = q; x.fillRect(k * 4, 0, 4, 4); }); parts.forEach(([g, col]) => { const k = C.indexOf(col), a = g.attributes, o = p.length / 3; for (let i = 0; i < a.position.count; i++) { p.push(a.position.getX(i), a.position.getY(i), a.position.getZ(i)); m.push(a.normal.getX(i), a.normal.getY(i), a.normal.getZ(i)); uv.push((k + .5) / n, .5); } if (g.index) for (const i of g.index.array) ix.push(i + o); else for (let i = 0; i < a.position.count; i++) ix.push(i + o); g.dispose(); });
  const G = new T.BufferGeometry(); for (const [k, a, s] of [['position', p, 3], ['normal', m, 3], ['uv', uv, 2]]) G.setAttribute(k, new T.BufferAttribute(new Float32Array(a), s)); G.setIndex(ix); const tex = new T.CanvasTexture(c); tex.generateMipmaps = false; tex.minFilter = tex.magFilter = T.NearestFilter; return { g: G, tex };
}
// a flat shape as a right wing or fin: the front is +x, it reaches to +z. u, v run over w by h
export function wing(s, w, h, n = 8) { const g = new T.ShapeGeometry(s, n), p = g.attributes.position, uv = g.attributes.uv, ix = g.index.array; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w, p.getY(i) / h + .5); g.rotateX(-Math.PI / 2).rotateY(Math.PI / 2).scale(1, 1, -1); for (let i = 0; i < ix.length; i += 3) { const a = ix[i]; ix[i] = ix[i + 1]; ix[i + 1] = a; } g.computeVertexNormals(); return g; }
