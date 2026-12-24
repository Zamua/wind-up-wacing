// Open water under a sky: a pond and what runs into it and out of it. One sheet over all of it, clear where it is shallow, with the picture of the place in it, rings around whatever moves, and a wake behind whoever swims.
// land: something with y(x, z), d (how far apart its corners are) and wl, how high the water stands (open/land.js). flow: a line [[x, y], ...] in bake coordinates down which it runs
import * as T from 'three'; import { COMMON } from './shader.js';
const RINGS = 10, VS = `attribute vec4 aW; attribute vec2 aS; uniform vec4 uL; varying vec3 vP; varying vec4 vW; varying vec2 vS; varying vec2 vU;
void main(){ vec3 p=position; vP=p; vW=aW; vS=aS; vU=uL.zw+p.xz*uL.xy; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FS = `varying vec3 vP; varying vec4 vW; varying vec2 vS; varying vec2 vU; uniform sampler2D tL; uniform vec4 uRing[${RINGS}], uBoat; uniform vec3 uDeep, uSun; uniform float uKeel; #HZ
vec2 swell(vec2 p, float k, float t){ return vec2(cos(p.x*k+p.y*k*.43+t)+.6*cos(p.x*k*1.93-p.y*k*1.21-t*1.37), .8*cos(p.y*k*1.13-p.x*k*.52+t*1.13)+.6*cos(p.y*k*2.07+p.x*k*1.47-t*1.61)); }
void main(){ vec3 e=vP-uEye; float far=length(e); vec3 v=-e/far; float dep=vW.x; vec2 p=vP.xz; float run=clamp(vW.y,0.,1.);
 vec2 g=vec2(0.); float near=smoothstep(260.,20.,far), t=uT, px=max(length(dFdx(p)),length(dFdy(p)));   // px: how much water one point of the picture holds. Ripples finer than that would only flicker
 #define FINE(k) (1.-smoothstep(.5,1.7,px*k))
 if(run<.99){ vec2 q=p+.9*sin(p.yx*.21+t*.31); float gust=.35+.65*smoothstep(-.6,.9,sin(p.x*.017+t*.13)+sin(p.y*.023-t*.11)); g+=(swell(q,.42,t*1.1)*.020*FINE(.7)+swell(q.yx,1.31,t*1.9)*.026*near*FINE(2.4))*gust*(1.-run); }
 if(run>.01){ vec2 a=normalize(vW.zw+1e-5), b=vec2(-a.y,a.x), c=vS; c.x-=t*9.*(1.-.012*c.y*c.y/(1.+.02*c.y*c.y)); c+=vec2(1.3,.8)*sin(c.yx*vec2(.37,.21)+vec2(t*.6,-t*.4)); vec2 w=swell(vec2(c.x*.42,c.y*.95),.8,t*.5)*.034*FINE(1.6)+swell(vec2(c.x*.9,c.y*1.5)+7.,1.2,-t*.8)*.030*FINE(3.4)*near; g+=(a*w.x+b*w.y)*run; }   // vS: how far down the stream, how far from its middle
 for(int i=0;i<${RINGS};i++){ vec4 R=uRing[i]; if(R.w<=0.) continue; vec2 d=p-R.xy; float r=length(d)+.01, a=R.z, s=r-a*8.; if(s>1.5||s<-14.) continue; g+=d/r*cos(s*1.9)*R.w*exp(-a*.9)*exp(s*.22)*smoothstep(1.5,0.,s)*FINE(1.9)/(1.+r*.10); }
 float foam=0.; if(uBoat.w>.5){ vec2 d=p-uBoat.xy, f=vec2(cos(uBoat.z),-sin(uBoat.z)), s=vec2(-f.y,f.x); vec2 q=vec2(dot(d,f),dot(d,s)); float b=-q.x+uKeel*.5, w=abs(q.y)-uKeel*.24-b*.30; if(b>0.&&b<uBoat.w*4.2){ float k=min(1.,uBoat.w*.05)*exp(-b*.022)*exp(-w*w*.10); g+=(s*sign(q.y)*cos(w*1.3)-f*.5*cos(w*1.3))*k*.34; g+=f*cos(b*.9+t*2.)*k*.10; foam=k*smoothstep(.4,1.,k)*.5; } }
 vec3 n=normalize(vec3(-g.x,1.,-g.y)); vec3 li=pow(texture2D(tL,vU).rgb,vec3(LMP))*LMR; float lum=dot(li,vec3(.35,.5,.15)), sun=smoothstep(uSun.x,uSun.y,lum);
 float nv=max(dot(n,v),.02), F=.03+.97*pow(1.-nv,5.); F=min(F,.86); vec3 R=reflect(-v,n); R.y=abs(R.y)+.02; vec3 re=envAt(vP,normalize(R),.13+.14*smoothstep(20.,240.,far)+.10*smoothstep(.5,2.,px));
 float path=dep/max(.28,v.y), a=1.-exp(-path*.20); vec3 dl,sl; lamps(vP,n,v,.12,-1,dl,sl); float cs=carShade(vP,vec3(0.,1.,0.),-1,.35);
 vec3 body=uDeep*(li*cs*(.85+.9*dot(n,uMoon))+dl*.6); vec2 c=p*.34+g*2.; float ca=0.; if(dep<7.&&near>.02){ vec2 q=c; for(int i=0;i<3;i++){ q+=vec2(cos(t*.7+q.y*1.7),sin(t*.8+q.x*1.7))*.62; ca+=1./(length(vec2(sin(q.x+t*.3),cos(q.y)))*5.+.35); } ca=pow(ca*.34,2.3); }   // light that dances on the ground
 float shal=smoothstep(.1,1.,dep)*exp(-dep*.34); vec3 h=normalize(v+uMoon); float gl=pow(max(dot(n,h),0.),900.)*18.+pow(max(dot(n,h),0.),120.)*.5; vec3 add=li*vec3(1.,.97,.82)*(ca*.42*shal*near*sun)+vec3(1.,.93,.78)*gl*sun*cs+sl;
 float rim=smoothstep(.55,.0,dep)*(.5+.5*sin(dep*22.-t*1.6+p.x*.6+p.y*.4))*.35*near*FINE(1.2); float A=clamp(a*(1.-F)+F+foam+rim*.5,0.,1.); vec3 col=(body*a*(1.-F)+re*F+li*(foam*.8+rim*.32))/max(A,.02); col+=add/max(A,.06); A=max(A,min(1.,dot(add,vec3(.33))));
 A*=smoothstep(0.,.16,dep); if(uHaze.w>0.){ float hz=1.-exp(-max(0.,far-70.)*uHaze.w); col=mix(col,mix(uHaze.rgb,uHazeS,pow(max(0.,dot(v,uMoon)),5.)*.85),hz); } gl_FragColor=vec4(col,A); }`;
export class Water {
  // boat: how long whoever swims is
  constructor(core, J, land, tex, { flow, boat = 30, deep = '#3b5136', sun = [.7, 1.6], pad = 0 } = {}) {
    this.core = core; const { d, nx, ny, X, Y, wl } = land, id = new Map(), P = [], W = [], A = [], I = [], F = flow ? flow.slice(1).map((b, i) => [flow[i], b]) : []; let S0 = 0; const far = F.map(([a, b]) => { const s = S0; S0 += Math.hypot(b[0] - a[0], b[1] - a[1]); return s; });
    const run = (x, y) => { let m = 1e9, o = [0, 1, 0, 0, 0]; F.forEach(([a, b], i) => { const u = b[0] - a[0], v = b[1] - a[1], l = Math.hypot(u, v), k = Math.min(1, Math.max(0, ((x - a[0]) * u + (y - a[1]) * v) / (l * l))), e = Math.hypot(x - a[0] - k * u, y - a[1] - k * v); if (e < m) { m = e; o = [0, u / l, -v / l, far[i] + k * l, e * Math.sign((x - a[0]) * v - (y - a[1]) * u)]; } }); o[0] = Math.min(1, Math.max(0, (58 - m) / 26)); return o; };
    const v = (i, j) => { const k = i * ny + j; if (!id.has(k)) { id.set(k, P.length / 3); const x = X + i * d, y = Y - j * d, f = F.length ? run(x, y) : [0, 1, 0, 0, 0]; P.push(x, wl, -y); W.push(wl - land.h[k], f[0], f[1], f[2]); A.push(f[3], f[4]); } return id.get(k); }, h = (i, j) => land.h[i * ny + j] < wl + pad;
    for (let i = 0; i < nx - 1; i++) for (let j = 0; j < ny - 1; j++) if (h(i, j) || h(i + 1, j) || h(i, j + 1) || h(i + 1, j + 1)) { const a = v(i, j), b = v(i + 1, j), c = v(i + 1, j + 1), e = v(i, j + 1); I.push(a, c, b, a, e, c); }
    const G = this.G = new T.BufferGeometry(); G.setAttribute('position', new T.BufferAttribute(new Float32Array(P), 3)); G.setAttribute('aW', new T.BufferAttribute(new Float32Array(W), 4)); G.setAttribute('aS', new T.BufferAttribute(new Float32Array(A), 2)); G.setIndex(I); const b = J.bounds, w = b[1] - b[0], q = b[3] - b[2];
    this.mat = new T.ShaderMaterial({ vertexShader: COMMON.replace(/gl_FragCoord/g, 'vec4(0.)') + VS, fragmentShader: COMMON + FS.replace('#HZ', COMMON.includes('uHaze') ? '' : 'uniform vec4 uHaze;'), transparent: true, depthWrite: false, defines: { LMR: J.lmr.toFixed(3), LMP: J.lmp.toFixed(4) } });
    this.R = Array.from({ length: RINGS }, () => new T.Vector4(0, 0, 0, 0)); this.i = 0; this.mat.uniforms = { ...core.U, tL: { value: tex.floor }, uL: { value: new T.Vector4(1 / w, -1 / q, -b[0] / w, -b[2] / q) }, uRing: { value: this.R }, uBoat: { value: new T.Vector4(0, 0, 0, 0) }, uKeel: { value: boat }, uDeep: { value: new T.Color(deep) }, uSun: { value: new T.Vector3(...sun, 0) } };
    this.o = new T.Mesh(G, this.mat); this.o.matrixAutoUpdate = false; this.o.renderOrder = 2; this.o.userData.nosh = this.o.userData.norefl = 1; core.scene.add(this.o);
  }
  // something touches the water there
  ring(x, z, a = .3) { const r = this.R[this.i = (this.i + 1) % RINGS]; r.set(x, z, 0, a); }
  // who swims: where, which way, how fast. null: nobody
  boat(p, dir, v) { const b = this.mat.uniforms.uBoat.value; if (p) b.set(p.x, p.z, dir, b.w + (v - b.w) * .06); else b.w = 0; }
  tick(dt) { for (const r of this.R) if (r.w > 0 && (r.z += dt) > 5) r.w = 0; }
  dispose() { this.core.scene.remove(this.o); this.G.dispose(); this.mat.dispose(); }
}
