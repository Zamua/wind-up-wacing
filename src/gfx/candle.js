// One small flame that moves and throws real shadows: the candle on a roof, in places that are dark. A place asks for it with meta.candle, and only then do its materials know about it (define CANDLE in shader.js).
// The shadows are six pictures around the flame, side by side in one texture, each as deep as what the flame sees there. A few of them are made anew with every picture; each remembers where the flame was then, so an old one is still right for the walls.
import * as T from 'three';
const N = { low: 160, mid: 224, high: 384 }, PER = { low: 1, mid: 2, high: 3 }, FAR = 130, V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
const SIDES = [[V(0, 0, 1), V(0, 1, 0), V(-1, 0, 0)], [V(0, 0, -1), V(0, 1, 0), V(1, 0, 0)], [V(1, 0, 0), V(0, 0, 1), V(0, -1, 0)], [V(-1, 0, 0), V(0, 0, 1), V(0, 1, 0)], [V(-1, 0, 0), V(0, 1, 0), V(0, 0, -1)], [V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)]];   // right, up and backwards of who looks along +x -x +y -y +z -z
const DEEP = `void main(){ gl_FragColor=vec4(vZ,0.,0.,1.); }`, HEAD = 'varying float vZ; ', deep = (vs, u = {}) => new T.ShaderMaterial({ uniforms: u, vertexShader: HEAD + vs, fragmentShader: 'precision highp float; ' + HEAD + DEEP, side: T.DoubleSide });
export class Candle {
  // own: whose roof it stands on, that car's shadow is reckoned in the shader
  constructor(core, own) {
    this.core = core; this.scene = core.scene; this.own = own; this.due = false; this.p = V(); this.k = 0; this.i = 0; this.all = true; this.cam = new T.PerspectiveCamera(90, 1, .2, FAR); this.cam.matrixAutoUpdate = false; this.cam.matrixWorldAutoUpdate = false; this.size();
    this.plain = deep(`void main(){ vec4 p=vec4(position,1.);\n#ifdef USE_INSTANCING\n p=instanceMatrix*p;\n#endif\n p=modelViewMatrix*p; vZ=-p.z/${FAR}.; gl_Position=projectionMatrix*p; }`); this.bony = new Map();
  }
  size() { const n = this.n = N[this.core.qn] || 224; if (this.rt) this.rt.dispose(); this.rt = new T.WebGLRenderTarget(n * 3, n * 2, { type: T.FloatType, format: T.RedFormat, minFilter: T.NearestFilter, magFilter: T.NearestFilter }); this.core.U.tCan.value = this.rt.texture; this.q = this.core.qn; this.all = true; }
  // where the flame is and how bright. 0: out
  set(p, k, c) { if (p) { if (this.p.distanceToSquared(p) > 100) this.all = true; this.p.copy(p); } if (k > 0 && !this.k) this.all = true; this.k = k; this.due = true; const U = this.core.U; U.uCan.value.set(this.p.x, this.p.y, this.p.z, k); if (c) U.uCanC.value.set(...c); }
  // living things have bones, and so has their shadow
  boneMat(o) { let m = this.bony.get(o); if (!m) { m = deep(`attribute vec4 bi, bw; uniform vec4 uBn[72]; void main(){ vec4 p=vec4(position,1.), a=vec4(0.), b=a, c=a; for(int i=0;i<4;i++){ int k=int(bi[i]+.5)*3; a+=uBn[k]*bw[i]; b+=uBn[k+1]*bw[i]; c+=uBn[k+2]*bw[i]; } p=modelViewMatrix*vec4(dot(a,p),dot(b,p),dot(c,p),1.); vZ=-p.z/${FAR}.; gl_Position=projectionMatrix*p; }`, { uBn: o.material.uniforms.uBn }); this.bony.set(o, m); } return m; }
  // the shadows for this picture. Nothing to do while nobody has moved it: then its place is next door and out of sight
  shade() {
    const { scene, own } = this; if (this.q !== this.core.qn) this.size(); if (this.k < .003 || !this.due) return; this.due = false; const { r, U } = this.core, sw = [], hid = [], n = this.n, C = this.cam, e = C.matrixWorld.elements, p = this.p;
    scene.traverse(o => { if (!o.visible || !(o.isMesh || o.isPoints || o.isSprite)) return; const u = o.userData; if (!o.isMesh || u.nocan || u.nosh && !u.cast) { o.visible = false; hid.push(o); } else { sw.push([o, o.material]); o.material = o.material.defines && o.material.defines.SKIN ? this.boneMat(o) : this.plain; } }); if (own && own.visible) { own.visible = false; hid.push(own); }
    if (U.uCanP.value.some(q => q.distanceToSquared(p) > 30)) this.all = true; const m = this.all ? 6 : PER[this.core.qn]; this.all = false; r.setRenderTarget(this.rt); r.setClearColor(0xffffff, 1); this.rt.scissorTest = true;
    for (let j = 0; j < m; j++) { const f = this.i; this.i = (this.i + 1) % 6; const [R, H, B] = SIDES[f], x = f % 3 * n, y = f > 2 ? n : 0; e[0] = R.x; e[1] = R.y; e[2] = R.z; e[4] = H.x; e[5] = H.y; e[6] = H.z; e[8] = B.x; e[9] = B.y; e[10] = B.z; e[12] = p.x; e[13] = p.y; e[14] = p.z; C.matrixWorldInverse.copy(C.matrixWorld).invert(); this.rt.viewport.set(x, y, n, n); this.rt.scissor.set(x, y, n, n); r.setRenderTarget(this.rt); r.clear(); r.render(scene, C); U.uCanP.value[f].copy(p); }
    for (const [o, w] of sw) o.material = w; for (const o of hid) o.visible = true;
  }
  forget(o) { const m = this.bony.get(o); if (m) { m.dispose(); this.bony.delete(o); } }
  dispose() { this.set(null, 0); this.rt.dispose(); this.plain.dispose(); for (const m of this.bony.values()) m.dispose(); this.bony.clear(); this.core.U.tCan.value = null; if (this.core.can === this) this.core.can = null; }
}
