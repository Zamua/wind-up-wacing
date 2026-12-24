// Autumn in the air: a leaf comes down here and there, and a fast car stirs up what lies beside it. Never between the camera and the car, never many.
import * as T from 'three'; import { COMMON } from '../gfx/shader.js';
const N = 44, OUT = [[0, 1], [.24, .55], [.72, .62], [.52, .22], [.95, -.05], [.45, -.22], [.40, -.62], [.06, -.42], [0, -.95], [-.06, -.42], [-.40, -.62], [-.45, -.22], [-.95, -.05], [-.52, .22], [-.72, .62], [-.24, .55]], TINT = ['#c9481f', '#d9822b', '#c62f22', '#dfa836', '#a8641f'].map(c => new T.Color(c)), E = new T.Euler(), Q = new T.Quaternion(), rr = (a, b) => a + Math.random() * (b - a);
const VS = `attribute vec4 iA, iQ; attribute vec3 iC; uniform vec4 uL; uniform sampler2D tL; varying vec3 vP, vN, vI, vC;
vec3 tw(vec3 v){ return v+2.*cross(iQ.xyz,cross(iQ.xyz,v)+iQ.w*v); }
void main(){ vec3 q=position; q.y+=(q.x*q.x*.22-q.z*q.z*.10); vN=tw(normalize(vec3(-q.x*.44,1.,q.z*.2))); vec3 p=tw(q*iA.w)+iA.xyz; vP=p; vC=iC*(.80+.34*smoothstep(-.9,.9,position.z)); vI=max(pow(texture2D(tL,uL.zw+p.xz*uL.xy).rgb,vec3(LMP))*LMR,vec3(.40,.38,.42)); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FS = `varying vec3 vP, vN, vI, vC; #HZ
void main(){ vec3 v=normalize(uEye-vP), n=normalize(vN); if(dot(n,v)<0.) n=-n; vec3 dl,sl; lamps(vP,n,v,.6,-1,dl,sl); float su=pow(max(-dot(v,-uMoon),0.),3.); vec3 c=vC*(vI*(.62+.38*abs(n.y))+dl)+sl*.05+vC*vI*su*.9;
 if(uHaze.w>0.){ float hz=1.-exp(-max(0.,length(uEye-vP)-70.)*uHaze.w); c=mix(c,mix(uHaze.rgb,vec3(1.5,.72,.30),pow(max(0.,dot(v,uMoon)),5.)*.85),hz); } gl_FragColor=vec4(c,1.); }`;
export class Leaves {
  constructor(core, turf, tex) {
    this.core = core; this.turf = turf; const G = this.G = new T.InstancedBufferGeometry(), P = [0, 0, 0], X = []; OUT.forEach(([x, y], i) => { P.push(x, 0, -y); X.push(0, 1 + i, 1 + (i + 1) % OUT.length); }); G.setAttribute('position', new T.BufferAttribute(new Float32Array(P), 3)); G.setIndex(X); const at = (k, s) => { const a = new T.InstancedBufferAttribute(new Float32Array(N * s), s); a.setUsage(T.DynamicDrawUsage); G.setAttribute(k, a); return a; }; this.A = at('iA', 4); this.Q = at('iQ', 4); this.C = at('iC', 3);
    const o = turf.uv(0, 0), a = turf.uv(1000, 1000), J = turf.J; this.mat = new T.ShaderMaterial({ vertexShader: COMMON.replace(/gl_FragCoord/g, 'vec4(0.)') + VS, fragmentShader: COMMON + FS.replace('#HZ', COMMON.includes('uHaze') ? '' : 'uniform vec4 uHaze;'), side: T.DoubleSide, defines: { LMR: J.lmr.toFixed(3), LMP: J.lmp.toFixed(4) } }); this.mat.uniforms = { ...core.U, tL: { value: tex.floor }, uL: { value: new T.Vector4((a[0] - o[0]) / 1000, (a[1] - o[1]) / 1000, o[0], o[1]) } };
    this.o = new T.Mesh(G, this.mat); this.o.frustumCulled = false; this.o.userData.nosh = this.o.userData.norefl = 1; core.scene.add(this.o); this.L = Array.from({ length: N }, () => ({ t: 9, d: 0 })); this.i = 0; this.w = this.f = 0;
  }
  add(x, y, z, vx, vy, vz, s, d) { const i = this.i = (this.i + 1) % N, c = TINT[Math.random() * TINT.length | 0], k = rr(.8, 1.15); Object.assign(this.L[i], { x, y, z, vx, vy, vz, s, d, t: 0, a: rr(0, 6.28), b: rr(-1, 1), c: rr(-1, 1), wa: rr(-5, 5), wb: rr(-7, 7), ph: rr(0, 6.28), g: 0 }); this.C.setXYZ(i, c.r * k, c.g * k, c.b * k); this.C.needsUpdate = true; }
  tick(dt, me, out) {
    const T_ = this.turf, C = this.core.cam, v = me.v, p = v.mid, sp = Math.abs(me.c.speed); if (!dt) return;
    if (out && sp > 15 && me.c.air < .1 && (this.w += dt * Math.min(16, sp * .3)) > 1) { this.w = 0; const s = Math.random() < .5 ? 1 : -1, k = Math.sign(me.c.speed), x = p.x - v.f.x * 2 * k + v.f.z * s * 1.9, z = p.z - v.f.z * 2 * k - v.f.x * s * 1.9, o = rr(5, 13) * s; this.add(x, T_.y(x, z) + .15, z, v.f.x * sp * k * .35 + v.f.z * o, rr(7, 13), v.f.z * sp * k * .35 - v.f.x * o, rr(.55, .95), rr(1.3, 2)); }
    if (out && (this.f += dt) > .55) { this.f = 0; const f = C.matrixWorld.elements, a = Math.atan2(-f[10], -f[8]) + rr(-.7, .7), r = rr(34, 100), x = C.position.x + Math.cos(a) * r, z = C.position.z + Math.sin(a) * r; if (-z < 380) this.add(x, T_.y(x, z) + rr(16, 44), z, rr(-3, 3), -4, rr(-3, 3), rr(1.5, 2.6), 12); }
    let n = 0; for (let i = 0; i < N; i++) {
      const q = this.L[i]; if (q.t < q.d) { q.t += dt; n++; if (!q.g) { const e = Math.exp(-dt * 2.2), y = T_.y(q.x, q.z) + .12; q.vx = q.vx * e + Math.sin(q.t * 2.3 + q.ph) * 14 * dt; q.vz = q.vz * e + Math.cos(q.t * 1.9 + q.ph) * 14 * dt; q.vy = q.vy > -5 ? q.vy - 26 * dt : q.vy + (-5 - q.vy) * (1 - e); q.x += q.vx * dt; q.z += q.vz * dt; q.y += q.vy * dt; q.a += q.wa * dt; q.b += q.wb * dt; q.c = Math.sin(q.t * 3 + q.ph) * .7; if (q.y < y) { q.y = y; q.g = 1; q.b = Math.round(q.b / Math.PI) * Math.PI + rr(-.08, .08); q.c = rr(-.08, .08); q.d = Math.min(q.d, q.t + 2.2); } } }
      const k = q.t < q.d ? Math.min(1, q.t * 8, (q.d - q.t) * 2.5) : 0; Q.setFromEuler(E.set(q.b || 0, q.a || 0, q.c || 0, 'YXZ')); this.A.setXYZW(i, q.x || 0, q.y || 0, q.z || 0, (q.s || 0) * k); this.Q.setXYZW(i, Q.x, Q.y, Q.z, Q.w);
    } this.o.visible = n > 0; this.A.needsUpdate = this.Q.needsUpdate = n > 0;
  }
  dispose() { this.core.scene.remove(this.o); this.G.dispose(); this.mat.dispose(); }
}
