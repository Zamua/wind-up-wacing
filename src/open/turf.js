// Mown grass for a whole street: only the piece around the camera is there, made in small squares as one drives. The hills are the ones in bake/button.py, so that every blade stands on the ground.
import * as T from 'three'; import { COMMON } from '../gfx/shader.js'; import { Land } from './land.js';
const CV = COMMON.replace(/gl_FragCoord/g, 'vec4(0.)'), CELL = 22, rnd = s => { let a = s >>> 0 || 1; return () => ((a = Math.imul(a ^ a >>> 15, 1 | a) + 0x6D2B79F5 | 0, a ^ a >>> 14) >>> 0) / 4294967296; }, cl = (v, a, b) => Math.min(b, Math.max(a, v));
export const hill = ([x0, x1, y0, y1, a, b, c], x, y) => { const u = (x - x0) / (x1 - x0), v = (y - y0) / (y1 - y0); let e = cl(Math.min(Math.min(u, 1 - u) * (x1 - x0), Math.min(v, 1 - v) * (y1 - y0)) / 26, 0, 1); e = e * e * (3 - 2 * e); return a * e * (1 + .6 * Math.sin(x * .052 + b) * Math.sin(y * .047 + c) + .4 * Math.sin(x * .021 + y * .033 + b * 2)) * .5; };
const VS = `attribute vec4 aB; attribute vec3 aR; attribute vec4 iA, iB; uniform sampler2D tL; varying vec3 vP, vI; varying float vt, vk;
void main(){ float t=aB.w, y0=iB.w, h=iA.w*aR.x, an=iA.z+aB.x; vec2 d=vec2(cos(an),sin(an)), s=vec2(-d.y,d.x), b=iA.xy+d*aB.y; float gone=smoothstep(uFar,uFar-16.,distance(iA.xy,uEye.xz)); h*=gone; float bend=h*(aR.y*t*t+(.10*sin(uT*1.25+iA.x*.13+iA.y*.09)+.05*sin(uT*2.9+iA.x*.5))*t*t);
 vec3 p=vec3(b.x,0.,b.y); p.xz+=d*bend+s*aB.z*(1.-t*.92)*(.7+.3*aR.x); float y=h*t*(1.-.25*aR.y*t);
#ifndef FAR
 for(int i=0;i<NL;i++){ if(i>=uNL) break; vec2 q=b-uCp[i].xz; if(abs(uCp[i].y-y0)>3.) continue; float x=dot(q,uCf[i].xz), z=dot(q,uCr[i].xz); vec2 e=vec2(x+max(0.,-x-2.)*.72,z)/vec2(2.7,1.5); float r=length(e), f=smoothstep(1.35,.55,r); y*=1.-.86*f; p.xz+=(uCr[i].xz*sign(z)*.8+uCf[i].xz*.9)*f*t*h*.55; }
#endif
 vI=pow(texture2D(tL,iB.xy).rgb,vec3(LMP))*LMR; y*=smoothstep(COVER*.3,COVER,max(vI.r,vI.g));   // no light reaches the ground: something lies on it, a landing stage or a stone, and black blades would come through
 p.y=y0+y; vP=p; vt=t; vk=iB.z; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FS = `varying vec3 vP, vI; varying float vt, vk; uniform vec3 cA, cB, cC; uniform vec4 uHaze;
void main(){ vec3 v=normalize(uEye-vP), n=normalize(vec3(0.,.55,0.)+v*.8); vec3 a=mix(cA,cB,smoothstep(0.,1.,vt)); a=mix(a,cC,smoothstep(.80,1.,vk)*vt); a*=.74+.5*fract(vk*7.3); vec3 dl,sl; lamps(vP,n,v,.45,-1,dl,sl); float cs=carShade(vP,vec3(0.,1.,0.),-1,.5), su=pow(max(dot(v,uMoon),0.),4.); vec3 c=a*(vI*mix(.30,1.30,vt)*cs+dl*mix(.35,1.,vt))+sl*.10*vt+vec3(.95,1.05,.35)*a*vI*su*vt*1.5;
 if(uHaze.w>0.){ float hz=1.-exp(-max(0.,length(uEye-vP)-70.)*uHaze.w); c=mix(c,mix(uHaze.rgb,uHazeS,pow(max(0.,dot(v,uMoon)),5.)*.85),hz); } gl_FragColor=vec4(c,1.); }`;
// The lawns of the street: rectangles with a hill in each. land.js is the same for a place that is one piece of country
class Lawns {
  constructor(M) { this.L = M.hills; }
  y(x, z) { for (const L of this.L) if (x >= L[0] && x <= L[1] && -z >= L[2] && -z <= L[3]) return 6 + hill(L, x, -z); return Math.abs(z) < 110 ? 0 : 6; }
  on(x, z) { for (const L of this.L) if (x >= L[0] && x <= L[1] && -z >= L[2] && -z <= L[3]) return true; return false; }
  // for one square: how far it is from there to the edge of the grass, or null when there is none in it
  edge(x0, x1, y0, y1) { const Ls = this.L.filter(L => L[0] < x1 && L[1] > x0 && L[2] < y1 && L[3] > y0); return Ls.length ? (x, y) => { let d = -1; for (const L of Ls) d = Math.max(d, Math.min(x - L[0], L[1] - x, y - L[2], L[3] - y)); return d; } : null; }
}
export class Turf {
  constructor(core, rv, J, buf, tex) {
    this.core = core; this.g = new T.Group(); core.scene.add(this.g); this.cells = new Map(); this.J = J; this.land = J.meta.land ? new Land(J.meta) : new Lawns(J.meta); this.bare = J.meta.bare; this.beds = J.meta.beds; this.R = core.qn === 'low' ? 62 : core.qn === 'mid' ? 92 : 120; const R = rnd(77);
    const m = J.meshes.find(q => q.m === 'lawn' && q.lm === 'floor'), P = new Int16Array(buf, m.p, m.v * 4), U = new Uint16Array(buf, m.l, m.v * 2), at = i => [P[i * 4] * m.q, P[i * 4 + 2] * m.q, U[i * 2] / 65535, U[i * 2 + 1] / 65535]; let lo = at(0), hx = lo, hz = lo; for (let i = 0; i < m.v; i++) { const q = at(i); if (q[0] + q[1] < lo[0] + lo[1]) lo = q; } hx = lo; hz = lo; for (let i = 0; i < m.v; i++) { const q = at(i); if (Math.abs(q[0] - lo[0]) > Math.abs(hx[0] - lo[0])) hx = q; if (Math.abs(q[1] - lo[1]) > Math.abs(hz[1] - lo[1])) hz = q; }
    const ku = (hx[2] - lo[2]) / (hx[0] - lo[0]), kv = (hz[3] - lo[3]) / (hz[1] - lo[1]); this.uv = (x, z) => [lo[2] + (x - lo[0]) * ku, lo[3] + (z - lo[1]) * kv];   // the floor's light lies square under the street
    const tuft = (nb, sg, wide) => { const B = [], Rr = [], X = []; for (let q = 0; q < nb; q++) { const an = q / nb * 6.283 + R() * .6, of = .10 + R() * .55, hh = .62 + R() * .55, le = .18 + R() * .62; for (let k = 0; k <= sg; k++) for (const s of [-1, 1]) { B.push(an, of, s * .105 * wide, k / sg); Rr.push(hh, le, q); } for (let k = 0; k < sg; k++) { const w = (q * (sg + 1) + k) * 2; X.push(w, w + 1, w + 2, w + 1, w + 3, w + 2); } } return { p: new T.BufferAttribute(new Float32Array(B.length / 4 * 3), 3), b: new T.BufferAttribute(new Float32Array(B), 4), r: new T.BufferAttribute(new Float32Array(Rr), 3), x: new T.BufferAttribute(new Uint16Array(X), 1) }; };
    this.lod = [tuft(7, 3, 1.1), tuft(4, 1, 2.1)]; const D = { LMR: J.lmr.toFixed(3), LMP: J.lmp.toFixed(4), COVER: J.base ? '.004' : '.06' }, u = { ...core.U, tL: { value: tex.floor }, uFar: { value: this.R }, cA: { value: new T.Color('#33521a') }, cB: { value: new T.Color('#8dbb45') }, cC: { value: new T.Color('#c9b85a') } }; this.u = u; this.mats = [{}, { FAR: 1 }].map(q => { const mt = new T.ShaderMaterial({ vertexShader: 'uniform float uFar;\n' + CV + VS, fragmentShader: COMMON.includes('uHaze') ? COMMON + FS.replace(', cC; uniform vec4 uHaze;', ', cC;') : COMMON + FS, side: T.DoubleSide, defines: { ...D, ...q } }); mt.uniforms = u; return mt; });
    core.scene.traverse(o => { if (o.material && o.material.defines && o.material.defines.SKY) this.sky = o; });
    const C = J.track, p = new Float32Array(buf, C.p, C.n * 3), w = new Float32Array(buf, C.w, C.n); this.way = []; for (let i = 0; i < C.n; i += 2) if (p[i * 3 + 1] > 5) this.way.push([p[i * 3], -p[i * 3 + 2], w[i] / 2]);
  }
  // how high the ground is, for whoever walks about on it
  y(x, z) { return this.land.y(x, z); }
  on(x, z) { return this.land.on(x, z); }
  make(i, j) {
    const x0 = i * CELL, y0 = j * CELL, x1 = x0 + CELL, y1 = y0 + CELL, edge = this.land.edge(x0, x1, y0, y1); if (!edge) return null; const R = rnd(i * 7919 + j * 104729 + 12345), A = [], B = [], near = (o, r) => o[0] > x0 - r && o[0] < x1 + r && o[1] > y0 - r && o[1] < y1 + r, bare = this.bare.filter(b => near(b, b[2] + 6)), beds = this.beds.filter(b => b[0] < x1 && b[1] > x0 && b[2] < y1 && b[3] > y0), way = this.way.filter(b => near(b, 14)); let ym = 99, yM = -99;
    for (let q = CELL * CELL * .95 | 0; q > 0; q--) {
      const x = x0 + R() * CELL, y = y0 + R() * CELL, a = R() * 6.283, k = R(), hr = R(), d = edge(x, y); if (d <= .5) continue; let h = .62 + .55 * cl(1 - d / 5, 0, 1); if (beds.some(b => x > b[0] && x < b[1] && y > b[2] && y < b[3])) continue; let no = false; for (const b of bare) { const e = Math.hypot(x - b[0], y - b[1]) - b[2]; if (e < 0) { no = true; break; } h += .9 * cl(1 - e / 6, 0, 1); } if (no) continue; for (const b of way) { const e = Math.hypot(x - b[0], y - b[1]) - b[2]; if (e < 0) h = Math.min(h, .34); } h *= (.75 + .5 * hr) * (1 + .22 * Math.sin(x * .09 + 1) * Math.sin(y * .11)); const g = this.land.y(x, -y), u = this.uv(x, -y); if (g < ym) ym = g; if (g > yM) yM = g; A.push(x, -y, a, h); B.push(u[0], u[1], k, g - .05);
    }
    if (!A.length) return null; const a4 = new T.InstancedBufferAttribute(new Float32Array(A), 4), b4 = new T.InstancedBufferAttribute(new Float32Array(B), 4), n = A.length / 4, G = this.lod.map(f => { const G = new T.InstancedBufferGeometry(); G.setAttribute('position', f.p); G.setAttribute('aB', f.b); G.setAttribute('aR', f.r); G.setIndex(f.x); G.setAttribute('iA', a4); G.setAttribute('iB', b4); G.instanceCount = n; G.boundingBox = new T.Box3(new T.Vector3(x0, ym, -y1), new T.Vector3(x1, yM + 2.5, -y0)); G.boundingSphere = G.boundingBox.getBoundingSphere(new T.Sphere()); return G; }), o = new T.Mesh(G[1], this.mats[1]); o.userData.nosh = 1; o.userData.norefl = 1; o.matrixAutoUpdate = false; this.g.add(o); return { o, G, n, x: x0 + CELL / 2, z: -y0 - CELL / 2 };
  }
  // a few new squares in each picture, the nearest first
  tick(all) {
    const c = this.core.cam.position; if (this.sky) { this.sky.matrix.setPosition(c.x, 0, c.z); this.sky.updateMatrixWorld(true); }   // the sky goes along, or its far side is cut off
    const R = this.R, r = Math.ceil(R / CELL), ci = Math.floor(c.x / CELL), cj = Math.floor(-c.z / CELL), want = []; for (let i = ci - r; i <= ci + r; i++) for (let j = cj - r; j <= cj + r; j++) { const d = Math.hypot((i + .5) * CELL - c.x, (j + .5) * CELL + c.z); if (d < R + 8 && !this.cells.has(i + ',' + j)) want.push([d, i, j]); } if (want.length) { want.sort((a, b) => a[0] - b[0]); for (const [, i, j] of want.slice(0, all ? 1e3 : 2)) this.cells.set(i + ',' + j, this.make(i, j)); }
    const nr = this.core.qn === 'low' ? 18 : this.core.qn === 'mid' ? 25 : 36; for (const [k, q] of this.cells) { if (!q) { const [i, j] = k.split(',').map(Number); if (Math.hypot((i + .5) * CELL - c.x, (j + .5) * CELL + c.z) > R + 60) this.cells.delete(k); continue; } const d = Math.hypot(q.x - c.x, q.z - c.z); if (d > R + 50) { this.drop(q); this.cells.delete(k); continue; } const f = d > nr + c.y * .3 ? 1 : 0, G = q.G[f]; q.o.visible = d < R + 16; if (q.o.geometry !== G) { q.o.geometry = G; q.o.material = this.mats[f]; } G.instanceCount = f ? Math.ceil(q.n * cl(1.15 - d / R * .55, .45, 1)) : q.n; }
  }
  // one square with both kinds of grass, for the picture behind the loading picture: else the first near blades hold up the drive
  both() { const q = this.make(...this.J.meta.square || [2, 11]), o = new T.Mesh(q.G[0], this.mats[0]); o.matrixAutoUpdate = false; this.g.add(o); return () => { this.g.remove(o); this.drop(q); }; }
  drop(q) { this.g.remove(q.o); for (const G of q.G) { for (const k of ['position', 'aB', 'aR']) G.deleteAttribute(k); G.dispose(); } }
  dispose() { for (const q of this.cells.values()) q && this.drop(q); this.cells.clear(); this.core.scene.remove(this.g); this.mats.forEach(m => m.dispose()); }
}
