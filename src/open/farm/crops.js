// The wheat, higher than any house for somebody of your size, and the stubble where it has been cut. Stalks stand around the camera only, in small squares made as one drives (as in turf.js); farther off the field is one skin as high as the ears. It parts in front of whoever drives through, swings back beside them, and the track they leave stays.
// this.land.crop: how far it is to where nothing grows (bake/farm.py). x below 1600: wheat, otherwise stubble
import * as T from 'three'; import { COMMON } from '../../gfx/shader.js';
const CV = COMMON.replace(/gl_FragCoord/g, 'vec4(0.)'), CELL = 22, HIGH = 40, rnd = s => { let a = s >>> 0 || 1; return () => ((a = Math.imul(a ^ a >>> 15, 1 | a) + 0x6D2B79F5 | 0, a ^ a >>> 14) >>> 0) / 4294967296; }, cl = (v, a, b) => Math.min(b, Math.max(a, v));
const bytes = s => { const b = atob(s), a = new Uint8Array(b.length); for (let i = 0; i < a.length; i++) a[i] = b.charCodeAt(i); return a; };
const LV = 64, FLAT = 1.56;   // the squares of 2 round the camera whose stalks really swing, and how far down is down
// A stalk is an arc of always the same length: stiff from the ground when it lies, bent in the middle when it only leans. tV: how far it leans and which way, tP: the tracks farther off.
const VS = `uniform float uFar, uNear; attribute vec4 aB, iA, iB; uniform sampler2D tL, tP, tV; uniform vec4 uBox, uGap; uniform vec3 uLive; uniform float uLow; varying vec3 vP, vI, vS; varying float vt, vk, vw, vs;
void main(){ float t=aB.w, an=iA.z, h=iA.w, c=cos(an), s=sin(an), far=distance(iA.xy,uEye.xz); vec2 o=vec2(aB.x*c-aB.y*s,aB.x*s+aB.y*c), b=iA.xy+o; float wd=aB.z, R=0.; vec2 D=vec2(0.);
#ifdef STUB
 vec2 g=uGap.zw-uGap.xy; float k=clamp(dot(b-uGap.xy,g)/(dot(g,g)+.01),0.,1.); R=smoothstep(5.6,3.,length(b-uGap.xy-g*k)); D=vec2(c,s);
#else
 float m=smoothstep(uNear*.22,uNear-15.6,distance(b,uEye.xz)); wd*=mix(1.,mix(2.2,0.,position.x),m)*mix(.62,1.,smoothstep(8.,34.,h));
 vec2 q=abs(b-uLive.xy); vec4 tr; if(max(q.x,q.y)<uLive.z){ tr=textureLod(tV,(b-uBox.xy)/${(LV * 2).toFixed(1)},0.); R=tr.r; D=tr.gb; } else { vec2 pu=(b-uBox.xy)*uBox.zw; if(pu.x>0.&&pu.y>0.&&pu.x<1.&&pu.y<1.){ tr=textureLod(tP,pu,0.); R=min(1.,tr.r*1.02); D=tr.gb*2.-1.; } }
#endif
 float gust=sin(uT*.9+b.x*.021+b.y*.013)+.5*sin(uT*2.3+b.x*.06-b.y*.04), own=sin(uT*(1.5+fract(iB.z*13.))+b.x*1.7+b.y*2.3); float r1=min(abs(R),1.); D/=length(D)+1e-3; { float w=(fract(iB.z*17.+aB.y*.7)-.5)*.6; D+=vec2(-D.y,D.x)*w; D/=length(D)+1e-3; }
 vec2 L=D*R*(FLAT-.03*fract(iB.z*29.+aB.x*3.1))+(vec2(.075+.05*gust,.03*gust)+vec2(own,-own)*.018)*(1.-r1); float an_=min(length(L),FLAT)+1e-4; vec2 d=L/length(L+1e-5);
#ifndef STUB
 // what would hang across the view, from the side of a bend or out of an older track, lies down as well
 if(far<70.&&uGap.x!=0.){ vec2 g=uGap.zw-uGap.xy; float l=length(g)+.01, f=0.; g/=l; for(int i=1;i<8;i++){ float k=float(i)/7., ca=an_*(mix(.35,1.,r1*r1)*(1.-k*.5)+k*.5); vec2 q=b+d*sin(ca)*h*k-uGap.xy; float y=cos(ca)*h*k; f=max(f,smoothstep(7.5,4.6,length(q-g*clamp(dot(q,g),-1.,l+6.)))*smoothstep(14.,9.,y)); } an_=mix(an_,FLAT,f); r1=max(r1,f); }
#endif
 h*=1.-.5*r1*r1*r1; if(abs(aB.z)>1.) wd*=1.-.9*r1; float hg=an_*mix(.35,1.,r1*r1), be=an_-hg;
 float ca=hg+be*t*.5, ta=hg+be*t; vec3 p=vec3(b.x+d.x*sin(ca)*h*t,iB.w+cos(ca)*h*t+.05*fract(iB.z*37.)+.1*r1,b.y+d.y*sin(ca)*h*t);
#ifndef STUB
 if(far<70.&&uGap.x!=0.){ vec2 g=uGap.zw-uGap.xy, q=p.xz-uGap.xy; float l=length(g)+.01; g/=l; p.y=min(p.y,mix(p.y,uLow,smoothstep(5.,2.8,length(q-g*clamp(dot(q,g),-2.,l+1.)))*smoothstep(15.,11.,p.y-uLow))); }   // the ground isn't level, so what lies can still stick out
#endif
 vec3 e=cross(vec3(d.x*sin(ta),cos(ta),d.y*sin(ta)),uEye-p); e/=length(e)+1e-4; p+=e*wd; vS=e; vs=sign(aB.z);
 vI=max(pow(texture2D(tL,iB.xy).rgb,vec3(LMP))*LMR,vec3(.30,.27,.22)); vP=p; vt=t; vk=iB.z+aB.x*.37; vw=r1; if(far>uFar) p.y=iB.w-9.; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`.replace(/FLAT/g, FLAT.toFixed(2));
const LIT = `uniform vec3 cA, cB; uniform vec4 uHaze; vec3 haze(vec3 c, vec3 P, vec3 v){ if(uHaze.w>0.){ float hz=1.-exp(-max(0.,length(uEye-P)-70.)*uHaze.w); c=mix(c,mix(uHaze.rgb,uHazeS,pow(max(0.,dot(v,uMoon)),5.)*.85),hz); } return c; }\n`.replace('uniform vec4 uHaze; ', COMMON.includes('uHaze') ? '' : 'uniform vec4 uHaze; ');
const FS = LIT + `varying vec3 vP, vI, vS; varying float vt, vk, vw, vs; void main(){ vec3 v=normalize(uEye-vP), e=normalize(vS); float a0=clamp(vs,-1.,1.); vec3 n=normalize(vec3(0.,.45+.5*vw,0.)+v*(1.05-abs(a0))+e*a0*.9); vec3 a=mix(cA,cB,smoothstep(.05,.9,vt)); a*=(.72+.5*fract(vk*7.3))*mix(1.12,.42,a0*a0)*(vt>.8?.8+.32*step(.4,fract(vt*46.+abs(a0)*.7)):1.); vec3 dl,sl; lamps(vP,n,v,.45,-1,dl,sl); float cs=carShade(vP,vec3(0.,1.,0.),-1,.5), su=pow(max(dot(-v,-uMoon),0.),4.); float sh=mix(mix(.34,1.15,vt*vt*.4+vt*.6),1.12,vw); vec3 c=a*(vI*sh*cs+dl*mix(.35,1.,vt))+vec3(1.1,.74,.26)*a*vI*su*vt*1.4; gl_FragColor=vec4(haze(c,vP,v),1.); }`;
// the skin farther off
const VF = `uniform float uFar; attribute vec4 aT; uniform sampler2D tL, tP; uniform vec4 uBox; varying vec3 vP, vI; varying float vt, vd; void main(){ vec3 p=position; vec2 pu=(p.xz-uBox.xy)*uBox.zw; p.y-=texture2D(tP,pu).r*aT.z*${(HIGH * .8).toFixed(1)}; vI=pow(texture2D(tL,aT.xy).rgb,vec3(LMP))*LMR; vt=aT.z; vP=p; vd=distance(p.xz,uEye.xz); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FF = LIT + `varying vec3 vP, vI; varying float vt, vd; uniform float uFar; float hs(vec2 p){ return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5); } float ns(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+1.),f.x),f.y); }
void main(){ if(vd<uFar-6.) discard; vec3 v=normalize(uEye-vP); float fade=smoothstep(700.,120.,vd); float a1=ns(vP.xz*vec2(1.1,1.1)), a2=ns(vP.xz*.32+vec2(uT*.35,0.)), a3=ns(vP.xz*.035); float st=mix(.5,a1,fade); vec3 a=mix(cA,cB,smoothstep(.1,.95,vt*(.72+.5*st)))*(.62+.5*st+.22*a2)*(.86+.28*a3); float su=pow(max(dot(-v,-uMoon),0.),4.); vec3 c=a*vI*mix(.2,1.06,vt)+vec3(1.1,.74,.26)*a*vI*su*vt; gl_FragColor=vec4(haze(c,vP,v),1.); }`;
export class Crops {
  constructor(S) {
    const { core } = S, J = S.sess.J, M = J.meta, L = M.land.crop, tex = S.sess.rv.tex; this.S = S; this.core = core; this.land = S.turf.land; this.e = bytes(L.z); this.d = L.d; this.nx = L.n[0]; this.ny = L.n[1]; this.g = new T.Group(); core.scene.add(this.g); this.cells = new Map(); this.uv = S.turf.uv; this.R = { low: 92, mid: 136 }[core.qn] || 176;
    // what has been trodden down: r how flat, g and b which way it lies
    const [x0, x1, y0, y1] = M.wheat; this.box = [x0, x1, y0, y1]; this.tw = Math.ceil((x1 - x0) / 2); this.th = Math.ceil((y1 - y0) / 2); this.px = new Uint8Array(this.tw * this.th * 4); for (let i = 0; i < this.px.length; i += 4) { this.px[i + 1] = this.px[i + 2] = 128; this.px[i + 3] = 255; } this.tp = new T.DataTexture(this.px, this.tw, this.th); this.tp.magFilter = this.tp.minFilter = T.LinearFilter; this.tp.needsUpdate = true;
    // what swings: how far each square of 2 leans, how fast that changes, which way (unit)
    const N = this.tw * this.th; this.a = new Float32Array(N); this.v = new Float32Array(N); this.dx = new Float32Array(N); this.dz = new Float32Array(N); this.want = new Float32Array(LV * LV); this.wx = new Float32Array(LV * LV); this.wz = new Float32Array(LV * LV); this.own = new Int32Array(LV * LV).fill(-1); this.lp = new Uint16Array(LV * LV * 4); this.tv = new T.DataTexture(this.lp, LV, LV, T.RGBAFormat, T.HalfFloatType); this.tv.wrapS = this.tv.wrapT = T.RepeatWrapping; this.tv.magFilter = this.tv.minFilter = T.LinearFilter; this.tv.needsUpdate = true; this.Q = []; this.was = new T.Vector3(1e9, 0, 0); this.near = { low: 36, mid: 44 }[core.qn] || 60;
    const D = { LMR: J.lmr.toFixed(3), LMP: J.lmp.toFixed(4) }, U = this.U = { ...core.U, tL: { value: tex.floor }, tP: { value: this.tp }, uBox: { value: new T.Vector4(x0, -y1, 1 / (x1 - x0), 1 / (y1 - y0)) }, uGap: { value: new T.Vector4() }, tV: { value: this.tv }, uLive: { value: new T.Vector3(0, 0, 0) }, uLow: { value: 0 }, uNear: { value: this.near }, uFar: { value: this.R } }, C = (a, b) => ({ cA: { value: new T.Color(a) }, cB: { value: new T.Color(b) } });
    const mk = (vs, fs, u, d) => { const m = new T.ShaderMaterial({ vertexShader: CV + vs, fragmentShader: COMMON + fs, side: T.DoubleSide, defines: { ...D, ...d } }); m.uniforms = { ...U, ...u }; return m; }; this.mats = [mk(VS, FS, C('#7d5a1e', '#e0b04a')), mk(VS, FS, C('#a8843c', '#e6c672'), { STUB: 1 }), mk(VF, FF, C('#7d5a1e', '#dcaa44'))];
    // a stalk: thin, then an ear. aB: where it stands, how far out this corner is, how high. position.x: 1 for those that go when it is farther off, while the other four grow thicker, so nobody sees the change
    const tuft = (n, ear) => { const B = [], X = [], R = rnd(317), F = []; for (let q = 0; q < n; q++) { const a = q * 2.4 + R(), r = .25 + 1.6 * Math.sqrt(R()), x = Math.cos(a) * r, y = Math.sin(a) * r, k = (ear ? [1, .93, .97, .88, .52, .95, .36, .9, .72, .99] : [1, .95, .9, .85, .97, .88, .93, 1])[q], P = ear ? [[0, .13], [.5, .11], [.82 * k, .09], [.85 * k, .34], [.90 * k, .40], [.96 * k, .30], [k, .04]] : [[0, .16], [1 * k, .13]], o = B.length / 4; for (const [t, w] of P) B.push(x, y, -w, t, x, y, w, t); for (let i = 0; i < P.length - 1; i++) { const j = o + i * 2; X.push(j, j + 1, j + 2, j + 1, j + 3, j + 2); } if (ear) { const j = B.length / 4, s = R() < .5 ? 1 : -1; B.push(x, y, 0, .22, x, y, s * .01, .235, x, y, s * 2.6, .30 + R() * .1); X.push(j, j + 1, j + 2); } while (F.length < B.length / 4 * 3) F.push(q < 4 ? 0 : 1, 0, 0); } return { b: new T.BufferAttribute(new Float32Array(B), 4), p: new T.BufferAttribute(new Float32Array(F), 3), x: new T.BufferAttribute(new Uint16Array(X), 1), n: X.length / 3 }; };
    this.lod = [tuft(10, 1), tuft(4, 1), tuft(8, 0)]; this.skin(); this.vT = 0;
  }
  // how far it is to where nothing grows
  free(x, y) { const u = cl((x - this.land.X) / this.d, 0, this.nx - 1.001), v = cl((this.land.Y - y) / this.d, 0, this.ny - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = i * this.ny + j, A = this.e, n = this.ny; return ((A[k] * (1 - a) + A[k + n] * a) * (1 - b) + (A[k + 1] * (1 - a) + A[k + n + 1] * a) * b) / 8 - 2; }
  // 1 where one stands in high wheat
  in(p) { return p.x < 1600 && this.free(p.x, -p.z) > .6 ? 1 - this.flat(p.x, -p.z) : 0; }
  flat(x, y) { const i = (x - this.box[0]) / 2 | 0, j = (this.box[3] - y) / 2 | 0; return i < 0 || j < 0 || i >= this.tw || j >= this.th ? 0 : this.px[(j * this.tw + i) * 4] / 255; }
  // somebody goes over it, dx dz: how fast. The stalks in front give way to the side, the wheels leave a track that stays
  tread(x, z, dx, dz, r = 2.6) {
    const [x0, , , y1] = this.box, u = (x - x0) / 2, v = (z + y1) / 2, q = r / 2 + 1, l = Math.hypot(dx, dz) || 1, X = dx / l, Z = dz / l, f = 2.6 + Math.min(60, l) * .1; this.push(x - X * 2, z - Z * 2, x + X * f, z + Z * f, r + .5, 4 + Math.min(1, l / 34) * 4); let ch = false;
    for (let i = Math.max(0, Math.floor(u - q)); i <= Math.min(this.tw - 1, u + q); i++) for (let j = Math.max(0, Math.floor(v - q)); j <= Math.min(this.th - 1, v + q); j++) { const ex = i + .5 - u, ez = j + .5 - v, d = Math.hypot(ex, ez) * 2, k = cl((r + 1.2 - d) / 1.8, 0, 1) * 250 | 0, n = j * this.tw + i, o = n * 4; if (k > this.px[o]) { if (this.a[n] < .3 && this.px[o] < 60) this.side(n, ex, ez, X, Z, 1); this.px[o] = k; this.px[o + 1] = 128 + this.dx[n] * 110; this.px[o + 2] = 128 + this.dz[n] * 110; ch = true; } } if (ch) this.dirty = true;
  }
  // which way a stalk falls that stands at ex, ez from something going X, Z: to its own side, never along the track, where one would drive over the whole of it
  side(n, ex, ez, X, Z, k) { const s = ex * -Z + ez * X, w = Math.abs(s) < .15 ? (n * 7 & 8 ? 1 : -1) : Math.sign(s), x = -Z * w, z = X * w, a = this.dx[n] + (x - this.dx[n]) * k, b = this.dz[n] + (z - this.dz[n]) * k, l = Math.hypot(a, b); if (l > .05) { this.dx[n] = a / l; this.dz[n] = b / l; } else { this.dx[n] = x; this.dz[n] = z; } }
  // for this picture: everything within r of the line lies down, and up to w farther out it leans away
  push(ax, az, bx, bz, r, w) { this.Q.push([ax, az, bx, bz, r, w]); }
  swing(dt) {
    const Q = this.Q.splice(0), c = this.core.cam.position, [x0, x1, y0, y1] = this.box, i0 = Math.floor((c.x - x0) / 2) - LV / 2, j0 = Math.floor((c.z + y1) / 2) - LV / 2, snap = this.was.distanceTo(c) > 8, W = this.want, A = this.a, U = this.v, H = T.DataUtils.toHalfFloat; this.was.copy(c); this.U.uLive.value.set(x0 + (i0 + LV / 2) * 2, (j0 + LV / 2) * 2 - y1, LV - 3);
    if (c.x < x0 - LV || c.x > x1 + LV || -c.z < y0 - LV || -c.z > y1 + LV) return; W.fill(0);
    for (const [ax, az, bx, bz, r, w] of Q) {
      const gx = bx - ax, gz = bz - az, L = Math.hypot(gx, gz) || 1e-3, X = gx / L, Z = gz / L, m = r + w, a0 = Math.max(0, i0, Math.floor((Math.min(ax, bx) - m - x0) / 2)), a1 = Math.min(this.tw - 1, i0 + LV - 1, Math.ceil((Math.max(ax, bx) + m - x0) / 2)), b0 = Math.max(0, j0, Math.floor((Math.min(az, bz) - m + y1) / 2)), b1 = Math.min(this.th - 1, j0 + LV - 1, Math.ceil((Math.max(az, bz) + m + y1) / 2));
      for (let j = b0; j <= b1; j++) for (let i = a0; i <= a1; i++) { const ex = x0 + i * 2 + 1 - ax, ez = j * 2 + 1 - y1 - az, k = cl(ex * X + ez * Z, 0, L), d = Math.hypot(ex - X * k, ez - Z * k); if (d >= m) continue; const e = d < r ? 0 : (d - r) / w, t = (1 - e) * (1 - e), o = (j - j0) * LV + i - i0; if (t > W[o]) { W[o] = t; const n = j * this.tw + i, a = Math.max(0, 1 - Math.abs(A[n])); this.side(n, ex, ez, X, Z, snap ? 1 : 1 - Math.exp(-dt * 26 * a * a)); } }
    }
    const up = 1 - Math.exp(-dt * 24); let ch = false;
    for (let j = 0; j < LV; j++) for (let i = 0; i < LV; i++) {
      const I = i + i0, J = j + j0, o = ((J % LV + LV) % LV) * LV + (I % LV + LV) % LV, q = o * 4; if (I < 0 || J < 0 || I >= this.tw || J >= this.th) { if (this.own[o] !== -2) { this.own[o] = -2; this.lp[q] = 0; ch = true; } continue; }
      const n = J * this.tw + I, t = Math.max(W[j * LV + i], this.px[n * 4] / 250); let a = A[n], v = U[n]; const still = Math.abs(t - a) < .002 && Math.abs(v) < .004; if (still && this.own[o] === n) continue;
      if (still || snap) { a = t; v = 0; } else if (t > a && t > .02) { a += (t - a) * up; v = 0; } else { const w = 4.1 + (n % 7) * .16; v += ((t - a) * w * w - v * w * .5) * dt; a += v * dt; }
      A[n] = a; U[n] = v; this.own[o] = n; this.lp[q] = H(a); this.lp[q + 1] = H(this.dx[n]); this.lp[q + 2] = H(this.dz[n]); ch = true;
    }
    if (ch) this.tv.needsUpdate = true;
  }
  skin() {
    const Q = 8, [x0, x1, y0, y1] = this.box, P = [], A = [], X = [], id = new Map(), L = this.land, v = (i, j) => { const k = i * 1000 + j; if (id.has(k)) return id.get(k); const x = x0 - 8 + i * Q, y = y0 - 8 + j * Q, f = this.free(x, y), t = cl(f / 3.5 + .1, 0, 1), g = L.y(x, -y), u = this.uv(x, -y); id.set(k, P.length / 3); P.push(x, g - .6 + t * (HIGH * .9 + 1.6 * Math.sin(x * .3) * Math.sin(y * .27)), -y); A.push(u[0], u[1], t, 0); return P.length / 3 - 1; };
    for (let i = 0; x0 - 8 + i * Q < x1 + 8; i++) for (let j = 0; y0 - 8 + j * Q < y1 + 8; j++) { if (![[0, 0], [1, 0], [0, 1], [1, 1]].some(([a, b]) => this.free(x0 - 8 + (i + a) * Q, y0 - 8 + (j + b) * Q) > 0)) continue; const a = v(i, j), b = v(i + 1, j), c = v(i + 1, j + 1), d = v(i, j + 1); X.push(a, b, c, a, c, d); }
    const G = new T.BufferGeometry(); G.setAttribute('position', new T.BufferAttribute(new Float32Array(P), 3)); G.setAttribute('aT', new T.BufferAttribute(new Float32Array(A), 4)); G.setIndex(X); G.computeBoundingSphere(); const o = this.far = new T.Mesh(G, this.mats[2]); o.userData.nosh = 1; o.matrixAutoUpdate = false; this.g.add(o);
  }
  make(i, j) {
    const x0 = i * CELL, y0 = j * CELL, R = rnd(i * 7919 + j * 104729 + 4242), A = [], B = [], wheat = x0 < 1600; let ym = 99, yM = -99, any = false; for (let a = 0; a <= 4 && !any; a++) for (let b = 0; b <= 4 && !any; b++) any = this.free(x0 + a * 5.5, y0 + b * 5.5) > 0; if (!any) return null; const st = wheat ? 3.1 : 3.4, n = Math.ceil(CELL / st);
    for (let a = 0; a < n; a++) for (let b = 0; b < n; b++) { const x = x0 + (a + (wheat ? .1 + R() * .8 : .5)) * CELL / n + (wheat ? 0 : (R() - .5) * .5), y = y0 + (b + R()) * CELL / n, f = this.free(x, y), k = R(); if (f < .2) continue; const h = wheat ? HIGH * (.86 + .2 * R()) * cl(.72 + f / 14, 0, 1) : 2.6 + R() * 2.2, g = this.land.y(x, -y), u = this.uv(x, -y); if (g < ym) ym = g; if (g > yM) yM = g; A.push(x, -y, R() * 6.28, h); B.push(u[0], u[1], k, g - .1); }
    if (!A.length) return null; const a4 = new T.InstancedBufferAttribute(new Float32Array(A), 4), b4 = new T.InstancedBufferAttribute(new Float32Array(B), 4), N = A.length / 4, G = (wheat ? [0, 1] : [2, 2]).map(k => { const f = this.lod[k], G = new T.InstancedBufferGeometry(); G.setAttribute('position', f.p); G.setAttribute('aB', f.b); G.setIndex(f.x); G.setAttribute('iA', a4); G.setAttribute('iB', b4); G.instanceCount = N; G.boundingBox = new T.Box3(new T.Vector3(x0 - 4, ym, -y0 - CELL - 4), new T.Vector3(x0 + CELL + 4, yM + HIGH + 4, -y0 + 4)); G.boundingSphere = G.boundingBox.getBoundingSphere(new T.Sphere()); return G; }), o = new T.Mesh(G[1], this.mats[wheat ? 0 : 1]); o.userData.nosh = 1; o.userData.norefl = 1; o.matrixAutoUpdate = false; this.g.add(o); return { o, G, x: x0 + CELL / 2, z: -y0 - CELL / 2 };
  }
  tick(dt = 0) {
    this.swing(Math.min(dt, .05)); const all = dt === true;
    const c = this.core.cam.position, R = this.R, r = Math.ceil(R / CELL), ci = Math.floor(c.x / CELL), cj = Math.floor(-c.z / CELL), W = []; for (let i = ci - r; i <= ci + r; i++) for (let j = cj - r; j <= cj + r; j++) { const d = Math.hypot((i + .5) * CELL - c.x, (j + .5) * CELL + c.z); if (d < R + 14 && !this.cells.has(i + ',' + j)) W.push([d, i, j]); } if (W.length) { W.sort((a, b) => a[0] - b[0]); let n = all ? 1e3 : 3; for (const [, i, j] of W) { const q = this.make(i, j); this.cells.set(i + ',' + j, q); if (q && --n <= 0) break; } }
    const nr = this.near; for (const [k, q] of this.cells) { if (!q) { const [i, j] = k.split(',').map(Number); if (Math.hypot((i + .5) * CELL - c.x, (j + .5) * CELL + c.z) > R + 70) this.cells.delete(k); continue; } const d = Math.hypot(q.x - c.x, q.z - c.z); if (d > R + 60) { this.drop(q); this.cells.delete(k); continue; } q.o.visible = d < R + 16; const G = q.G[d > nr ? 1 : 0]; if (q.o.geometry !== G) q.o.geometry = G; }
    if (this.dirty && performance.now() > this.vT) { this.vT = performance.now() + 500; this.dirty = false; this.tp.needsUpdate = true; }
  }
  // the camera can always see you: what stands between it and the car leans out of the way
  gap(p) { const c = this.core.cam.position; if (!p) return this.U.uGap.value.set(0, 0, 0, 0); this.U.uGap.value.set(c.x, c.z, p.x, p.z); this.U.uLow.value = p.y - .6; this.push(c.x, c.z, p.x, p.z, 3.2, 5); }
  drop(q) { this.g.remove(q.o); for (const G of q.G) { for (const k of ['position', 'aB']) G.deleteAttribute(k); G.dispose(); } }
  dispose() { for (const q of this.cells.values()) q && this.drop(q); this.cells.clear(); this.core.scene.remove(this.g); this.far.geometry.dispose(); this.mats.forEach(m => m.dispose()); this.tp.dispose(); this.tv.dispose(); }
}
