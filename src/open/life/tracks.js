// What wheels bring along: water out of a puddle, which dries again, and paint, which doesn't. One ribbon for each hind wheel. It dries by itself in the shader: nothing is reckoned while it lies there.
import * as T from 'three';
export class Ribbons {
  constructor(core, n, life = 0) {
    this.core = core; this.n = n; this.k = 0; this.top = 0; this.last = new Map(); this.P = new Float32Array(n * 12); this.C = new Float32Array(n * 16); this.E = new Float32Array(n * 12); const g = this.geo = new T.BufferGeometry(), X = new Uint32Array(n * 6); for (let i = 0; i < n; i++) X.set([0, 1, 2, 0, 2, 3].map(v => v + i * 4), i * 6);
    for (const [k, a, s] of [['position', this.P, 3], ['c', this.C, 4], ['e', this.E, 3]]) g.setAttribute(k, new T.BufferAttribute(a, s).setUsage(T.DynamicDrawUsage)); g.setIndex(new T.BufferAttribute(X, 1)); g.setDrawRange(0, 0); this.now = { value: 0 };
    this.mat = new T.ShaderMaterial({ vertexShader: 'attribute vec4 c; attribute vec3 e; varying vec4 vC; varying vec3 vE; uniform vec4 uClip; varying float cl; void main(){ vC=c; vE=e; cl=dot(vec4(position,1.),uClip); gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }', fragmentShader: `precision highp float; varying vec4 vC; varying vec3 vE; varying float cl; uniform float uNow, uLife; float hs(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); } void main(){ if(cl<0.) discard; float a=vC.a*smoothstep(1.,.70,abs(vE.x)); float t=fract(vE.y*2.6+abs(vE.x)*.5); a*=.62+.38*smoothstep(.10,.22,t)*smoothstep(1.,.88,t); a*=.75+.25*hs(floor(vec2(vE.x*2.+7.,vE.y*5.))); if(uLife>0.) a*=clamp(1.-(uNow-vE.z)/uLife,0.,1.); if(a<.01) discard; gl_FragColor=vec4(vC.rgb,a); }`, uniforms: { uClip: core.U.uClip, uNow: this.now, uLife: { value: life } }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -6, side: T.DoubleSide });
    this.m = new T.Mesh(g, this.mat); this.m.frustumCulled = false; this.m.userData.nosh = this.m.userData.norefl = 1; this.m.renderOrder = 3; core.scene.add(this.m);
  }
  // the wheel is there. p: on the ground, r: to its right, c: colour in the light that falls there, a: how much of it
  mark(id, p, r, c, a, w = .20) {
    const l = this.last.get(id), A = [p.x - r.x * w, p.y + .03 - r.y * w, p.z - r.z * w, p.x + r.x * w, p.y + .03 + r.y * w, p.z + r.z * w], d = l ? Math.hypot(l.p.x - p.x, l.p.y - p.y, l.p.z - p.z) : 0; if (l && d < .5) return false; const q = { p: { x: p.x, y: p.y, z: p.z }, A, a, s: (l && d < 6 ? l.s : 0) + d };
    if (l && d < 6) { const i = this.k; this.k = (i + 1) % this.n; this.top = Math.max(this.top, i + 1); this.P.set([...l.A, A[3], A[4], A[5], A[0], A[1], A[2]], i * 12); for (let j = 0; j < 4; j++) { this.C.set([c[0], c[1], c[2], j < 2 ? l.a : a], i * 16 + j * 4); this.E.set([j === 0 || j === 3 ? -1 : 1, j < 2 ? q.s - d : q.s, this.now.value], i * 12 + j * 3); } this.up = true; } this.last.set(id, q); return true;
  }
  lift(id) { this.last.delete(id); }
  tick(dt) { this.now.value += dt; if (!this.up) return; this.up = false; for (const k of ['position', 'c', 'e']) this.geo.attributes[k].needsUpdate = true; this.geo.setDrawRange(0, this.top * 6); }
  dispose() { this.core.scene.remove(this.m); this.geo.dispose(); this.mat.dispose(); }
}
