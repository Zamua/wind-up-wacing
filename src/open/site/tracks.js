// The new concrete keeps what drives over it. Your friend was here while it was soft: from one rest to the next it gets shorter. What you add stays as well.
import * as T from 'three'; import { V } from '../../tale/stage.js'; import { SLAB, KH } from './ground.js';
const Y = KH + .43, W = .30, MAX = 900;
export const SLEEPS = [60, 38, 22, 12, 7, 5, 3];   // how far your friend got each time
const LINE = [[-424, -110], [-440, -92], [-462, -72], [-488, -56], [-512, -40], [-530, -22], [-541, -6], [-545, 2]];
const mat = core => new T.ShaderMaterial({ vertexShader: 'attribute vec3 e; varying vec3 v; varying vec3 q; uniform vec4 uClip; varying float c; void main(){ v=e; q=position; vec4 w=vec4(position,1.); c=dot(w,uClip); gl_Position=projectionMatrix*viewMatrix*w; }', fragmentShader: 'precision highp float; varying vec3 v; varying vec3 q; varying float c; float hs(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); } void main(){ if(c<0.) discard; float a=abs(v.x), k; if(v.z>.5) k=mix(.24,.5,smoothstep(.45,.95,length(v.xy))); else { float t=fract(v.y*1.9+a*.4), g=mix(.27,.36,smoothstep(.3,.4,t)*smoothstep(.95,.85,t)); k=mix(g,.68,smoothstep(.52,.78,a)); k=mix(k,.5,smoothstep(.84,1.,a)); } k+=(hs(floor(q.xz*14.))-.5)*.03; gl_FragColor=vec4(vec3(k),1.); }', uniforms: { uClip: core.U.uClip }, transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.DstColorFactor, blendDst: T.SrcColorFactor, polygonOffset: true, polygonOffsetFactor: -7, polygonOffsetUnits: -7, side: T.DoubleSide });
class Grooves {
  constructor(core, n) { this.core = core; this.n = n; this.i = 0; const g = this.geo = new T.BufferGeometry(); this.A = new T.BufferAttribute(new Float32Array(n * 12), 3).setUsage(T.DynamicDrawUsage); this.E = new T.BufferAttribute(new Float32Array(n * 12), 3).setUsage(T.DynamicDrawUsage); const X = new Uint16Array(n * 6); for (let i = 0; i < n; i++) X.set([0, 1, 2, 0, 2, 3].map(q => q + i * 4), i * 6); g.setAttribute('position', this.A); g.setAttribute('e', this.E); g.setIndex(new T.BufferAttribute(X, 1)); g.setDrawRange(0, 0); this.mat = mat(core); const m = this.m = new T.Mesh(g, this.mat); m.frustumCulled = false; m.userData.nosh = m.userData.norefl = 1; m.renderOrder = 3; core.scene.add(m); }
  quad(P, E) { if (this.i >= this.n) return; this.A.array.set(P.flat(), this.i * 12); this.E.array.set(E.flat(), this.i * 12); this.i++; this.A.needsUpdate = this.E.needsUpdate = true; this.geo.setDrawRange(0, this.i * 6); }
  // a piece of both wheels' way, from [x, z, dx, dz, length so far] to the next
  piece(a, b) { for (const s of [-.82, .82]) { const p = (q, w) => [q[0] - q[3] * (s + w), Y, q[1] + q[2] * (s + w)]; this.quad([p(a, -W), p(a, W), p(b, W), p(b, -W)], [[-1, a[4], 0], [1, a[4], 0], [1, b[4], 0], [-1, b[4], 0]]); } }
  // where it stood for a while: four wheels, a little deeper
  dent(q, r = .42) { for (const f of [-1.15, 1.15]) for (const s of [-.82, .82]) { const x = q[0] + q[2] * f - q[3] * s, z = q[1] + q[3] * f + q[2] * s; this.quad([[x - r, Y, z - r], [x + r, Y, z - r], [x + r, Y, z + r], [x - r, Y, z + r]], [[-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]]); } }
  dispose() { this.core.scene.remove(this.m); this.geo.dispose(); this.mat.dispose(); }
}
const on = (x, y, m = 1.4) => x > SLAB[0] + m && x < SLAB[1] - m && y > SLAB[2] + m && y < SLAB[3] - m;
export class Tracks {
  constructor(S) {
    this.S = S; this.old = new Grooves(S.core, 460); this.mine = new Grooves(S.core, MAX); const C = new T.CatmullRomCurve3(LINE.map(([x, y]) => V(x, 0, -y))), L = C.getLength(), n = Math.round(L / 1.1), at = d => { const u = Math.min(1, Math.max(0, d / L)), p = C.getPointAt(u), t = C.getTangentAt(u); return [p.x, p.z, t.x, t.z, d]; }; let last = null; for (let i = 0; i <= n; i++) { const q = at(i / n * L); if (on(q[0], -q[1])) { if (last) this.old.piece(last, q); last = q; } else last = null; }
    let d = 8; this.rests = []; for (const l of SLEEPS) { d += l; const q = at(d); if (!on(q[0], -q[1], 2)) break; this.old.dent(q); this.rests.push(q); } const r = this.rests[2]; if (r) { const s = 3.4, x = r[0] - r[3] * s, z = r[1] + r[2] * s, h = .95; for (let i = 0; i < 1; i++) this.old.quad([[x - h, Y, z - h], [x + h, Y, z - h], [x + h, Y, z + h], [x - h, Y, z + h]], [[-.2, -.2, 1], [.2, -.2, 1], [.2, .2, 1], [-.2, .2, 1]]); }   // something small stood beside it
    this.P = S.flag('slab') || []; for (let i = 0; i + 3 < this.P.length; i += 2) if (this.P[i] !== null && this.P[i + 2] !== null) this.add(i); this.last = null;
  }
  add(i) { const P = this.P, a = [P[i] / 10, P[i + 1] / 10], b = [P[i + 2] / 10, P[i + 3] / 10], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, d = [(b[0] - a[0]) / l, (b[1] - a[1]) / l], len = this.len = (this.len || 0) + l, o = this.d0 && this.at === a.join() ? this.d0 : d; this.mine.piece([...a, ...o, len - l], [...b, ...d, len]); this.d0 = d; this.at = b.join(); }
  // your own: a point every unit and a half, until there is enough of it
  tick(me) {
    const p = me.v.mid, c = me.c, P = this.P; if (P.length > 640) return; if (!(c.ground > 1 && on(p.x, -p.z) && p.y < Y + 3)) { if (this.last) { this.last = null; P.push(null, null); this.S.flag('slab', P.slice()); } return; }
    const x = Math.round(p.x * 10), z = Math.round(p.z * 10); if (this.last && Math.hypot(x - this.last[0], z - this.last[1]) < 15) return; P.push(x, z); if (this.last) this.add(P.length - 4); this.last = [x, z];
  }
  get full() { return this.P.length > 640; }
  dispose() { this.old.dispose(); this.mine.dispose(); }
}

