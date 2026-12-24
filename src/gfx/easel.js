// Two pictures of the same sheet, painted by the graphics card itself: the colour, and the way the wet paint lies. A stroke is a handful of small shapes, and only those go to the card.
// A canvas looks simpler, but after every stroke its whole picture has to be handed over again: two times 17 MB, up to 60 times a second.
import * as T from 'three';
const MAX = 1024, LINE = 0, BLOB = 1, OVAL = 2;
const VS = /* glsl */`attribute vec4 iA, iB, iC; uniform vec2 uS; varying vec2 p; varying vec4 a, b, c;
void main(){ a=iA; b=iB; c=iC; vec2 d=a.zw-a.xy; float l=length(d), e=b.x+1.5; d=l>1e-4?d/l:vec2(1.,0.); p=(position.x<0.?a.xy-d*e:a.zw+d*e)+vec2(-d.y,d.x)*position.y*e; gl_Position=vec4(p.x/uS.x*2.-1.,1.-p.y/uS.y*2.,0.,1.); }`;
const FS = /* glsl */`precision highp float; varying vec2 p; varying vec4 a, b, c;
void main(){ vec2 q=p-a.xy; float k; 
 if(b.y<.5){ vec2 d=a.zw-a.xy; k=min(b.x+.5-length(q-d*clamp(dot(q,d)/max(dot(d,d),1e-6),0.,1.)),b.x*2.); }                                                                   // a line with round ends
 else if(b.y<1.5){ float t=atan(q.y,q.x); k=b.z*(.80+.11*sin(t*3.+b.w)+.09*sin(t*7.+b.w*2.)+.05*sin(t*11.+b.w*3.))-length(q)+.5; }                                            // a splat with a wavy edge
 else { vec2 r=vec2(b.x,b.z), e=vec2(q.x*cos(b.w)+q.y*sin(b.w),q.y*cos(b.w)-q.x*sin(b.w))/r; float f=length(e); k=(1.-f)*f/max(length(e/r),1e-6)+.5; if(f<.01) k=1.; }           // a drop
 gl_FragColor=vec4(c.rgb,c.a*clamp(k,0.,1.)); }`;
export class Easel {
  constructor(core, w, h) {
    this.r = core.r; this.w = w; this.h = h; this.cam = new T.Camera(); this.mips = true; const G = new T.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3);
    this.m = new T.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, uniforms: { uS: { value: new T.Vector2(w, h) } }, transparent: true, depthTest: false, depthWrite: false, side: T.DoubleSide });
    this.L = [0, 1].map(() => { const g = new T.InstancedBufferGeometry(), A = ['iA', 'iB', 'iC'].map(n => { const a = new T.InstancedBufferAttribute(new Float32Array(MAX * 4), 4).setUsage(T.DynamicDrawUsage); g.setAttribute(n, a); return a; }); g.setAttribute('position', G); g.setIndex([0, 1, 2, 0, 2, 3]); const o = new T.Mesh(g, this.m), s = new T.Scene(); o.frustumCulled = false; s.add(o);
      return { g, A, s, n: 0, rt: new T.WebGLRenderTarget(w, h, { depthBuffer: false, generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, anisotropy: core.aniso }) }; });
  }
  get colour() { return this.L[0].rt.texture; } get lie() { return this.L[1].rt.texture; }
  // k: 0 on the colour, 1 on the other. c: red, green, blue up to 255, and how much of it
  put(k, c, x0, y0, x1, y1, half, kind, z, w) { const L = this.L[k], [A, B, C] = L.A, i = L.n * 4; A.array[i] = x0; A.array[i + 1] = y0; A.array[i + 2] = x1; A.array[i + 3] = y1; B.array[i] = half; B.array[i + 1] = kind; B.array[i + 2] = z; B.array[i + 3] = w; C.array[i] = c[0] / 255; C.array[i + 1] = c[1] / 255; C.array[i + 2] = c[2] / 255; C.array[i + 3] = c[3] ?? 1; if (++L.n === MAX) this.go(L); }
  line(k, c, w, x0, y0, x1, y1) { this.put(k, c, x0, y0, x1, y1, w / 2, LINE, 0, 0); }
  blob(k, c, x, y, r, sd) { this.put(k, c, x, y, x, y, r * 1.05, BLOB, r, sd); }
  oval(k, c, x, y, rx, ry, t) { this.put(k, c, x, y, x, y, rx, OVAL, ry, t); }   // rx is the longer one
  go(L, mips = false) { const { r } = this; for (const a of L.A) { a.clearUpdateRanges(); a.addUpdateRange(0, L.n * 4); a.needsUpdate = L.n > 0; } L.g.instanceCount = L.n; L.n = 0; L.rt.texture.generateMipmaps = mips; r.setRenderTarget(L.rt); r.render(L.s, this.cam); }
  // everything that is waiting. mips: also make the small copies of the picture for looking at it from far away, which takes longer than the strokes
  flush(mips) { for (const L of this.L) if (L.n || mips) this.go(L, mips); this.r.setRenderTarget(null); }
  dispose() { this.m.dispose(); for (const L of this.L) { L.g.dispose(); L.rt.dispose(); } }
}
