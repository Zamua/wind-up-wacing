// What moves in the four places of "At the Fair" (the rules are in src/sim/fair.js). Drawn from the race clock, like everything in movers.js.
import * as T from 'three'; import { Movers } from './movers.js'; import { box, cyl } from './pieces.js';
const V = (x, y, z) => new T.Vector3(x, y, z), TAU = Math.PI * 2, M = Movers.prototype;
// a shape from the bake that carries "mold": all its materials in one, in units, looking along +x. swap: other colours than the ones it was made with, by the number of the material
M.baked = function (name, swap = {}) {
  const P = [], N = [], C = [], W = [], X = [], c = new T.Color(); let b = 0;
  for (const m of this.J.meshes) {
    if (!m.m.startsWith(name + '_')) continue; const K = this.rv.K[m.m], q = m.q || .01, buf = m.buf || this.buf, p = new Int16Array(buf, m.p, m.v * 4), n = new Int8Array(buf, m.n, m.v * 4), x = new (m.v > 65535 ? Uint32Array : Uint16Array)(buf, m.x, m.i); c.set(swap[m.m.slice(name.length + 1)] || K.tint);
    for (let i = 0; i < m.v; i++) { for (let k = 0; k < 3; k++) { P.push(p[i * 4 + k] * q); N.push(n[i * 4 + k] / 127); } C.push(c.r, c.g, c.b); W.push(K.rough * 255, K.metal * 255, K.emit ? 3 : 0, 0); } for (const i of x) X.push(i + b); b += m.v;
  }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('col', new T.Float32BufferAttribute(C, 3)); g.setAttribute('mr', new T.BufferAttribute(new Uint8Array(W), 4, true)); g.setIndex(b > 65535 ? new T.Uint32BufferAttribute(X, 1) : new T.Uint16BufferAttribute(X, 1)); return g;
};
// one copy of a baked shape
M.cast = function (G, p) { const o = this.mesh([[box(.1, .1, .1), '#000']], p); this.geos.push(o.geometry); if (!this.geos.includes(G)) this.geos.push(G); o.geometry = G; return o; };
// parts of the room itself that turn round an upright line (meta.spins), with the light that fell on them
M.spins = function (at) {
  const L = (this.J.meta.spins || []).map(d => ({ ...d, l: [] })), A = new T.Matrix4(), B = new T.Matrix4(); let n = -1;
  this.f.push((t, dt, hall, lead) => {
    const K = this.rv.g.children; if (K.length !== n) { n = K.length; for (const d of L) d.l = K.filter(o => o.userData.m && o.userData.m.startsWith(d.pre)); }
    for (const d of L) { A.makeRotationY(d.w * (at() + lead)).setPosition(d.c[0], 0, d.c[1]).multiply(B.makeTranslation(-d.c[0], 0, -d.c[1])); for (const o of d.l) { o.matrix.copy(A).scale(o.scale); o.matrixWorldNeedsUpdate = true; } }
  });
};
// ---- the carousel
M.gallopers = function (B) {
  const D = B.M, n = D.horses.length, sad = [{}, { 2: '#1c6a70', 3: '#e8dcc0' }, { 2: '#6a3a1c', 3: '#2c3f8a' }], G = sad.map(s => this.baked('horse', s)), bl = this.blobs(n), M4 = new T.Matrix4(), q = V(0, 0, 0), Q = new T.Quaternion(), E = new T.Euler(), H = D.horses.map((_, k) => { const o = this.cast(G[k % 3]); o.rotation.order = 'YZX'; return o; });
  this.spins(() => B.bt ?? 0);
  // the music: a strip of stiff cards with holes in them, folded like a fan. It is the same card over and over, so the strip only ever moves on by one card
  const [cx, cy, z0, z1, cw] = D.cards, L = 6.2, k = Math.round((z1 - z0) / L), len = (z1 - z0) / k, P = []; for (let i = 0; i <= k; i++) { const z = z0 + (i - .5) * len; P.push([box(cw - .5, .07, len - .22, cx, cy + .05, z), i % 2 ? '#e9d3a0' : '#e9d3a0', .8]); for (let j = 0; j < 11; j++) { const a = (j * 37 % 11) / 11, w = .9 + (j * 53 % 7) * .32; P.push([box(.55, .03, w, cx - cw / 2 + 1.2 + j * (cw - 2.4) / 10, cy + .09, z - len / 2 + .5 + w / 2 + a * (len - 1 - w)), '#2a1c14', .9]); } P.push([box(cw - .5, .10, .16, cx, cy + .05, z + len / 2 - .12), '#a5372c', .7]); }
  const cards = this.mesh(P); cards.userData.nosh = 1; const cm = V(cx, cy + 3, (z0 + z1) / 2); let hh = -1;
  // gold underneath: a ring of light runs outwards when somebody has just got a push
  const W = D.wheel, ring = this.glowpool('void main(){ if(k<0.) discard; float r=length(u), e=1.-uK; gl_FragColor=vec4(vec3(2.6,1.5,.35)*smoothstep(.10,.0,abs(r-e*.95))*uK*(1.-r*.4),1.); }'); ring.position.set(W.c[0], W.z + .09, W.c[1]); ring.scale.set(W.r, 1, W.r);
  this.f.push((t, dt, hall, lead) => {
    const c = (B.bt ?? 0) + lead; H.forEach((o, i) => { const h = B.horse(i, c); o.position.set(h.p.x, h.p.y + h.y, h.p.z); o.rotation.set(0, h.a, h.pitch); if (((this.n_ = (this.n_ | 0) + 1) % 4) === 0 || !o.on) { o.on = 1; o.lit(q.set(h.p.x, h.p.y + 16, h.p.z), hall); } const s = 1 + h.y * .03; bl.setMatrixAt(i, M4.compose(V(h.p.x, D.y + .06, h.p.z), Q.setFromEuler(E.set(0, h.a, 0)), V(17 * s, 1, 5.4 * s))); }); bl.instanceMatrix.needsUpdate = true;
    cards.position.z = (D.v * c) % len; if (Math.abs(hh - hall) > .01) { hh = hall; cards.lit(cm, hall); } ring.material.uniforms.uK.value = B.gold; ring.visible = B.gold > .01;
  });
};
// ---- the prize stalls
M.gallery = function (B) {
  const D = B.M, n = B.n * 3, G = this.baked('tin'), H = Array.from({ length: n }, () => { const o = this.cast(G); o.rotation.order = 'YXZ'; return o; }), q = V(0, 0, 0), P = D.pan, cl = this.cast(this.baked('cloud')); this.spins(() => B.bt ?? 0); let hh = -1;
  // sugar threads that fly round over the turning floor
  const th = this.glowpool('uniform float uP; float h(float x){ return fract(sin(x*91.7)*437.5); } void main(){ if(k<0.) discard; float r=length(u), a=atan(u.y,u.x), c=0.; for(int i=0;i<9;i++){ float f=float(i), R=.34+.62*h(f+1.), w=fract((a+uP*(1.+.25*h(f+5.)))/6.28318+h(f+9.)); c+=smoothstep(.0045,.0,abs(r-R-.02*sin(a*3.+f)))*smoothstep(.0,.05,w)*smoothstep(.55,.1,w); } gl_FragColor=vec4(vec3(1.0,.55,.72)*c*.75,1.); }', { uP: { value: 0 } }); th.position.set(P[0], P[1] + 2.6, P[2]); th.scale.set(P[3] + 3, 1, P[3] + 3);
  this.f.push((t, dt, hall, lead) => {
    const c = (B.bt ?? 0) + lead; for (let k = 0; k < 3; k++) for (let i = 0; i < B.n; i++) { const o = H[k * B.n + i], d = B.duck(k, i, c); o.visible = d.hid < .95; o.position.set(d.p.x, d.p.y - d.hid * 6 + .12 * Math.abs(Math.sin(c * 4 + i)) * (1 - d.fall), d.p.z); o.rotation.set((k % 2 ? 1 : -1) * d.fall * 1.5, (k % 2 ? -1 : 1) * Math.PI / 2, .07 * Math.sin(c * 4 + i * 2) * (1 - d.fall)); if (((this.n_ = (this.n_ | 0) + 1) % 5) === 0 || !o.on) { o.on = 1; o.lit(q.set(d.p.x, d.p.y + 2.5, d.p.z - 1), hall); } }
    const b = D.cloud; cl.position.set(b[0], b[1] + .5 * Math.sin(c * .9), b[2]); cl.rotation.y = c * 1.4; const s = 1 + .04 * Math.sin(c * 1.7); cl.scale.set(s, 1 / s, s); if (Math.abs(hh - hall) > .01) { hh = hall; cl.lit(q.set(...b), hall); } th.material.uniforms.uP.value = -c * 3.1 % (TAU * 40);
  });
};
// ---- the hall of mirrors
// A mirror is an opening in the outer wall, and behind it stands everything that is in front of it, turned round: the same shapes and the same light pictures, drawn once more. sy: how much taller, sh: how much longer along the wall
M.looking = function (L) {
  const sc = this.core.scene, b = this.J.bounds, H = b[4], all = L.map(m => { const g = new T.Group(); g.matrixAutoUpdate = false; g.userData.glass = 1; sc.add(g); const sg = Math.sign(m.at), R = new T.Matrix4().makeScale(m.ax === 0 ? -1 : m.sh, m.sy, m.ax === 2 ? -1 : m.sh).setPosition(m.ax === 0 ? 2 * m.at + sg * .7 : 0, 0, m.ax === 2 ? 2 * m.at + sg * .7 : 0), box = m.ax === 0 ? new T.Box3(V(m.at - .1, 0, -b[3]), V(m.at + .1, H * .75, -b[2])) : new T.Box3(V(b[0], 0, m.at - .1), V(b[1], H * .75, m.at + .1)); return { m, g, R, sg, box, l: [] }; }); this.glasses = all.map(a => a.g);
  const F = new T.Frustum(), P4 = new T.Matrix4(), S = new T.Sphere(), c = V(0, 0, 0); let was = -1, tick = 0;
  const gather = () => {
    const src = []; sc.traverse(o => { if (!o.isMesh || o.userData.twin) return; let p = o; while (p) { if (p.userData.glass) return; p = p.parent; } src.push(o); }); if (src.length === was) return; was = src.length;
    for (const a of all) { a.g.clear(); a.l = []; for (const o of src) { const g = o.geometry; if (!g || o.material.depthTest === false || o.userData.m === a.m.own) continue; if (!g.boundingSphere) g.computeBoundingSphere(); const still = o.parent === this.rv.g; if (still) { S.copy(g.boundingSphere).applyMatrix4(o.matrixWorld); const d = Math.abs((a.m.ax ? S.center.z : S.center.x) - a.m.at) - S.radius; if (d > 105) continue; }
      const q = o.isInstancedMesh ? new T.InstancedMesh(g, o.material, o.instanceMatrix.count) : new T.Mesh(g, o.material); if (o.isInstancedMesh) { q.instanceMatrix = o.instanceMatrix; q.instanceColor = o.instanceColor; } q.matrixAutoUpdate = q.matrixWorldAutoUpdate = false; q.renderOrder = o.renderOrder; q.frustumCulled = o.frustumCulled; q.userData = { twin: 1, nosh: 1, norefl: 1 }; a.g.add(q); a.l.push([o, q]); } }
  };
  const glass = L.map(m => {   // a sheen in every opening
    const G = new T.BufferGeometry(), P = [], U = [], X = []; for (const [a, c, y0, y1] of m.holes) { const n = P.length / 3, o = m.at + Math.sign(m.at) * .5; for (const [u, y] of [[a, y0], [c, y0], [c, y1], [a, y1]]) { P.push(m.ax ? u : o, y, m.ax ? o : -u); U.push(u / 26, y / 26); } X.push(n, n + 1, n + 2, n, n + 2, n + 3); } G.setAttribute('position', new T.Float32BufferAttribute(P, 3)); G.setAttribute('uv', new T.Float32BufferAttribute(U, 2)); G.setIndex(X);
    const e = new T.Mesh(G, this.glowing('varying vec2 u; varying float k; uniform vec4 uClip; void main(){ u=uv; vec4 p=modelMatrix*vec4(position,1.); k=dot(p,uClip); gl_Position=projectionMatrix*viewMatrix*p; }', 'void main(){ if(k<0.) discard; float f=fract(u.x+u.y*.5), s=smoothstep(.30,.31,f)*smoothstep(.42,.41,f)+smoothstep(.45,.46,f)*smoothstep(.49,.48,f); gl_FragColor=vec4(mix(vec3(.02,.03,.05),vec3(.55,.62,.75),s*.5),.12+.05*s); }', {}, { blending: T.NormalBlending })); e.renderOrder = 5; e.userData.nosh = 1; e.userData.twin = 1; this.geos.push(G); this.g.add(e); return e; });
  this.f.push(() => {
    if (tick++ % 20 === 0) gather(); const cam = this.core.cam; cam.updateMatrixWorld(); F.setFromProjectionMatrix(P4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    all.forEach((a, i) => { a.g.visible = glass[i].visible = F.intersectsBox(a.box); });
  });
  // after everything has been put in its place, right before the picture
  const up = sc.onBeforeRender; this.unglass = () => { sc.onBeforeRender = up; for (const a of all) sc.remove(a.g); };
  sc.onBeforeRender = (...e) => { up.apply(sc, e); if (e[2] !== this.core.cam) return; for (const a of all) { if (!a.g.visible) continue; for (const [o, q] of a.l) { let v = o.visible, p = o.parent; while (v && p) { v = p.visible; p = p.parent; } if (o.userData.off) v = false; q.visible = v; if (v) { q.matrixWorld.multiplyMatrices(a.R, o.matrixWorld); if (o.isInstancedMesh) q.count = o.count; } } } };
};
const gone = M.dispose; M.dispose = function () { this.unglass?.(); gone.call(this); };
M.mirrorhall = function (B) {
  const D = B.M, W = D.wave, n = W.n, dx = B.dx, q = V(0, 0, 0), M4 = new T.Matrix4();
  // the boards: one shape whose corners are moved
  const parts = []; for (let i = 0; i < n; i++) { const c = i % 2 ? '#f0e4c8' : '#e6d2a8'; parts.push([box(dx - .05, 3.4, W.w, 0, -1.7, 0), c, .5]); for (const s of [1, -1]) parts.push([box(dx - .04, .06, 1.0, 0, .012, s * (W.w / 2 - 1.5)), i % 4 < 2 ? '#c4251c' : '#17767f', .4]); }
  const fl = this.mesh(parts), P = fl.geometry.attributes.position, N = fl.geometry.attributes.normal, p0 = P.array.slice(), n0 = N.array.slice(), per = P.count / n; fl.frustumCulled = false; fl.lit(V((W.x[0] + W.x[1]) / 2, 5, W.z)); let hh = 0;
  const wave = c => { for (let i = 0; i < n; i++) { const x = W.x[0] + (i + .5) * dx, r = B.roll(x, c), a = Math.atan(r.s), C = Math.cos(a), S = Math.sin(a); for (let j = i * per, e = j + per; j < e; j++) { const u = p0[j * 3], v = p0[j * 3 + 1]; P.array[j * 3] = x + u * C - v * S; P.array[j * 3 + 1] = r.y + u * S + v * C; P.array[j * 3 + 2] = W.z + p0[j * 3 + 2]; const s = n0[j * 3], w = n0[j * 3 + 1]; N.array[j * 3] = s * C - w * S; N.array[j * 3 + 1] = s * S + w * C; } } P.needsUpdate = N.needsUpdate = true; };
  const G = this.baked('door'), H = D.doors.map(d => { const o = this.cast(G); o.position.set(d[0], .02, d[1]); o.lit(q.set(d[0], 8, d[1])); return o; });
  // the barrel rolls round a lying line, with the light that fell into it
  const rolls = this.J.meta.rolls || [], A = new T.Matrix4(), Z = new T.Matrix4(); let kids = -1, L = [];
  this.f.push((t, dt, hall, lead) => {
    const c = (B.bt ?? 0) + lead; wave(c); if (Math.abs(hh - hall) > .01) { hh = hall; fl.lit(V((W.x[0] + W.x[1]) / 2, 5, W.z), hall); } H.forEach((o, k) => { o.rotation.y = B.door(k, c); });
    const K = this.rv.g.children; if (K.length !== kids) { kids = K.length; L = rolls.map(d => K.filter(o => o.userData.m && o.userData.m.startsWith(d.pre))); }
    rolls.forEach((d, i) => { A.makeRotationX(d.w * c).setPosition(0, d.y, d.z).multiply(Z.makeTranslation(0, -d.y, -d.z)); for (const o of L[i]) { o.matrix.copy(A).scale(o.scale); o.matrixWorldNeedsUpdate = true; } });
  });
  if (this.J.meta.mirrors) this.looking(this.J.meta.mirrors);
};
// ---- the roller coaster
// a flat strip that lies on the road from s0 on: u counts units along it, v goes from -1 to 1 across
M.ribbon = function (s0, len, lat, w, y, step = 2) {
  const K = this.w.track, P = [], N = [], U = [], X = [], n = Math.ceil(len / step); for (let k = 0; k <= n; k++) { const o = K.at(K.mod(s0 + k * len / n)), l = lat(o.w); for (const e of [-1, 1]) { const x = l + w * e; P.push(o.p.x + o.r.x * x + o.u.x * y, o.p.y + o.r.y * x + o.u.y * y, o.p.z + o.r.z * x + o.u.z * y); N.push(o.u.x, o.u.y, o.u.z); U.push(k * len / n, e); } if (k < n) X.push(k * 2, k * 2 + 1, k * 2 + 2, k * 2 + 2, k * 2 + 1, k * 2 + 3); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(U, 2)); g.setIndex(X); return g;
};
const LIE = 'uniform vec4 uClip; varying vec2 u; varying float k; void main(){ u=uv; vec4 p=modelMatrix*vec4(position,1.); k=dot(p,uClip); gl_Position=projectionMatrix*viewMatrix*p; }';
M.rattler = function (B) {
  const D = B.M, K = B.w.track, n = D.n * D.cars, F = this.baked('front'), C = this.baked('wagon'), R = [{}, { 0: 0 }], W = Array.from({ length: n }, (_, i) => this.cast(i % D.cars ? C : F)), q = V(0, 0, 0), M4 = new T.Matrix4(), X = V(0, 0, 0), Y = V(0, 0, 0), Z = V(0, 0, 0); W.forEach(o => { o.matrixAutoUpdate = false; });
  // the chain in the middle of the way up, with its hooks
  const len = K.mod(B.c1 - B.c0), cg = this.ribbon(B.c0, len, () => 0, 1.05, .05), cm = this.glowing(LIE, 'uniform float uP; void main(){ if(k<0.) discard; float f=fract((u.x-uP)/2.25), a=abs(u.y), l=smoothstep(.62,.56,a)*smoothstep(.0,.05,f)*smoothstep(.78,.72,f), o=smoothstep(.26,.32,a)+smoothstep(.17,.10,abs(f-.38)-.10)*0.+step(.60,f)+step(f,.18); float h=step(mod(floor((u.x-uP)/2.25),4.),.5)*smoothstep(1.,.94,a)*smoothstep(.30,.34,f)*smoothstep(.52,.48,f); float m=max(l*min(1.,o),h); gl_FragColor=vec4(mix(vec3(.03,.025,.03),mix(vec3(.34,.33,.36),vec3(1.5,.75,.12),h),m),.92*smoothstep(1.02,.98,a)); }', { uP: { value: 0 } }, { blending: T.NormalBlending, side: T.DoubleSide }), ch = new T.Mesh(cg, cm); ch.renderOrder = 2; ch.userData.nosh = 1; this.geos.push(cg); this.g.add(ch);
  // the still air behind a train: streaks on the road, brighter the longer somebody stays in them
  const wk = Array.from({ length: D.n }, () => { const g = new T.PlaneGeometry(1, 1, 24, 1), m = this.glowing(LIE, 'uniform float uT; float h(float x){ return fract(sin(x*78.2)*437.5); } void main(){ if(k<0.) discard; float l=floor((u.y*.5+.5)*9.), f=fract((u.y*.5+.5)*9.)-.5, z=fract(u.x*1.3-uT*(1.4+h(l))+h(l+3.)), a=smoothstep(.16,.0,abs(f))*smoothstep(0.,.08,z)*smoothstep(.55,.1,z); gl_FragColor=vec4(mix(vec3(.35,.55,.9),vec3(1.8,1.2,.5),uK)*a*(.35+1.3*uK)*(1.-u.x),1.); }', { uT: { value: 0 } }), o = new T.Mesh(g, m); o.frustumCulled = false; o.userData.nosh = o.userData.norefl = 1; o.renderOrder = 4; this.geos.push(g); this.g.add(o); const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i), uv.getY(i) * 2 - 1); return o; });
  // lamps beside the left lane: they burn red where a train is about to come by
  const L = []; for (let s = 0; s < K.len; s += 13) { const a = K.at(s); L.push({ s, p: [a.p.x + a.r.x * -(a.w / 2 - .35) + a.u.x * .55, a.p.y + a.r.y * -(a.w / 2 - .35) + a.u.y * .55, a.p.z + a.r.z * -(a.w / 2 - .35) + a.u.z * .55] }); } const lamp = this.lamps(L.map(l => l.p), new T.SphereGeometry(.34, 10, 8));
  const near = (a, b) => { let d = K.mod(b - a); return d > K.len / 2 ? d - K.len : d; };
  this.f.push((t, dt, hall, lead) => {
    const c = (B.bt ?? 0) + lead; let me = 0; for (const o of B.w.cars) me = Math.max(me, !o.bot && !o.remote ? o.wake || 0 : 0);
    for (let k = 0; k < D.n; k++) {
      for (let j = 0; j < D.cars; j++) { const o = W[k * D.cars + j], g = B.wagon(k, j, c); X.set(g.f.x, g.f.y, g.f.z); Y.set(g.u.x, g.u.y, g.u.z); Z.crossVectors(X, Y).normalize(); Y.crossVectors(Z, X); o.matrix.makeBasis(X, Y, Z).setPosition(g.p.x + Y.x * .1, g.p.y + Y.y * .1, g.p.z + Y.z * .1); o.matrixWorldNeedsUpdate = true; if (((this.n_ = (this.n_ | 0) + 1) % 5) === 0 || !o.on) { o.on = 1; o.lit(q.set(g.p.x + Y.x * 3, g.p.y + Y.y * 3, g.p.z + Y.z * 3), hall); } }
      const o = wk[k], P = o.geometry.attributes.position, s = B.head(k, c) - D.cars * D.gap, m = P.count / 2; for (let i = 0; i < m; i++) { const a = K.at(K.mod(s - i / (m - 1) * 24)), l = B.lane(a.w); for (let e = 0; e < 2; e++) { const x = l + (e ? -2.2 : 2.2); P.setXYZ(e * m + i, a.p.x + a.r.x * x + a.u.x * .12, a.p.y + a.r.y * x + a.u.y * .12, a.p.z + a.r.z * x + a.u.z * .12); } } P.needsUpdate = true; const v = this.w.cars.find(o => !o.bot && !o.remote), mine = v && near(v.s, s) > 0 && near(v.s, s) < 26; o.material.uniforms.uT.value = c % 1000; o.material.uniforms.uK.value = mine ? me : 0;
    }
    cm.uniforms.uP.value = c * 15 % (2.25 * 4000); L.forEach((l, i) => { let w = 0; for (let k = 0; k < D.n; k++) { const d = near(B.head(k, c), l.s), v = B.pace(l.s); if (d > -32 && d < v * 2.2) w = 1; } const b = w ? .45 + .55 * (Math.sin(c * 14 + l.s) > 0 ? 1 : 0) : 0; lamp(i, .30 + 5 * b, .20 + .25 * b, .06 + .1 * b); });
  });
};
