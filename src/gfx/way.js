// The Long Way Home as you see it: six rooms far apart, and between each two an opening (sim/door.js) through which you see the next one before you get there. The shapes of the first two are there from the start, those of the others come on the way and stay; the baked light and the materials come and go with you. To the rest of the game this looks like one RoomView.
// at: the place the eye is in. nb: the one that shows through an opening right now. A picture is drawn in two goes then: first the other place, seen from where the eye would be over there, then the opening itself as an invisible pane that keeps it from being painted over, and then the place around it.
import * as T from 'three'; import { RoomView } from './room.js'; import { Glows } from './fx.js'; import { loadPart, dropParts } from '../load.js'; import { Door } from '../sim/door.js'; import { Thresholds } from './thresholds.js';
const sat = x => x < 0 ? 0 : x > 1 ? 1 : x, v3 = v => new T.Vector3(v.x, v.y, v.z), FAR = 900;
// from how far away one can look through each opening, forwards and back; and what fills it while the place behind it is not there
const SEE = [[150, 400, [.05, .045, .035]], [90, 400, [2.4, 2.2, 1.8]], [420, 1700, [.9, .55, .45]], [1700, 500, null], [150, 400, [.5, .4, .3]]];
export class WayView {
  constructor(core, A) {   // A: what loadRoom brought
    const { J, buf, mats, parts } = A; Object.assign(this, { core, J, mats }); this.tex = parts; this.at = -1; this.nb = null; this.jobs = []; this.doors = J.track.doors.map(d => new Door(d)); this.V = J.parts.map((p, k) => { const v = new RoomView(core, p, buf, parts[k] || { t: {} }, mats[p.id]); v.gl = p.glows.length ? new Glows(core, p.glows, k === 3 ? { SOFT: 1 } : {}) : null; return v; }); this.panes(); this.frames = new Thresholds(this); this.go(0);
  }
  get ex() { return this.J.parts[this.at].ex; } get low() { return this.J.parts[this.at].meta.base || 0; }
  get ready() { return this.up_(this.at); } up_(k) { return !!this.tex[k]?.up; }
  // into a place: the one after it goes to the graphics card, and the one after that is fetched
  // from: the first place that may still be needed (in front of the start the toy box looks around). on: through an opening, so the place it came from is still in sight, and the next one waits until that is over (trim)
  go(k, from = k, on) {
    if (k === this.at) return; const was = this.at; this.at = k; this.nb = null; if (on) { this.keep(Math.min(was, k)); this.tail = Math.min(was, k); } else { this.tail = null; this.keep(Math.min(from, k), k); } this.face(k);
  }
  keep(a, k = this.at) { const n = this.V.length, L = [a, a + 1, a + 2, k].filter((i, j, L) => i < n && L.indexOf(i) === j); for (let i = 0; i < n; i++) if (!L.includes(i) && this.tex[i]) { this.tex[i] = null; this.V[i].dress({ t: {} }); } dropParts(this.J, this.mats, L); for (const i of L) this.want(i, i > a + 1 && i !== k); }
  // far enough into a place that nobody looks back into the one before
  trim(eye) { if (this.tail === null || this.tail >= this.at) return; const s = this.doors[this.at - 1].past(eye, -1); if (s > 90 || s < -90) { this.tail = null; this.keep(this.at); } }
  // only one place is drawn at a time
  face(p) { this.V.forEach((v, i) => { const on = this.open || i === p; v.g.visible = on; if (v.mv) v.mv.g.visible = on; if (v.gl) v.gl.m.visible = on; v.lit = i === p; }); this.sets?.forEach((q, i) => { q.g.visible = this.open || i === p; }); this.pane.forEach(m => { m.visible = !!m.on && p === this.at; }); this.V[p].on(); this.frames.sky(p); }
  // everything at once, for the one picture behind the loading screen that makes it all ready
  all(on) { this.open = on; this.face(this.at); }
  want(k, later) { const t = this.tex[k]; if (t && !t.then) { if (!later) this.up(k); return; } if (!later && t) t.now = true; if (!t) { const p = this.tex[k] = loadPart(this.core, this.J, this.mats, k, undefined, true); p.now = !later; p.then(x => { if (this.dead || this.tex[k] !== p) return; this.tex[k] = x; if (p.now || k === this.at) this.up(k); }).catch(() => { if (this.tex[k] === p) { this.tex[k] = null; this.again(k, !p.now); } }); } }
  // one strip of a picture or one shape each frame, so that nothing stutters; the place you stand in as fast as it goes
  up(k) { const x = this.tex[k]; if (!x || x.then || x.up) return; x.q ||= [...Object.values(x.t), ...Object.values(x)].filter(t => t && t.isTexture); if (!this.jobs.includes(k)) this.jobs.push(k); if (k === this.at) { this.jobs.sort((a, b) => (b === k) - (a === k)); this.work(); } }
  work() { let r = false; while (this.jobs.length && r === false) { const k = this.jobs[0]; r = this.one(k); if (r) this.jobs.shift(); if (k !== this.at) break; } }
  one(k) {   // true: all there, false: there is more, null: it is still being unpacked
    const x = this.tex[k]; if (!x || !x.q) return true; const t = x.q[0]; if (t) { let r = true; if (t.pour) try { r = t.pour(); } catch { this.tex[k] = null; this.again(k); return true; } else this.core.r.initTexture(t); if (r) x.q.shift(); return r === null ? null : false; }
    if (x.shapes && !this.V[k].feed(x.shapes)) return false; x.q = null; x.up = true; this.V[k].dress(x); return true;
  }
  again(k, later) { setTimeout(() => { if (!this.dead && Math.abs(k - this.at - 1) <= 1) this.want(k, later); }, 1200); }
  // which place a point belongs to
  part(p) { const L = this.J.parts; for (let i = 0; i < L.length; i++) { const { bounds: b, off: [x, z] } = L[i]; if (p.x > x + b[0] - 15 && p.x < x + b[1] + 15 && p.z > z - b[3] - 15 && p.z < z - b[2] + 15) return i; } return this.at; }
  here(p) { const k = this.part(p); return k === this.at || k === this.nb; }
  // a point of the place next to this one as it lies from here, through the opening
  from(p) { const k = this.part(p), D = this.doors; return k === this.at ? p : k === this.at + 1 ? v3(D[this.at].move(p, -1)) : k === this.at - 1 ? v3(D[k].move(p)) : FARAWAY; }
  // how far a point of place k is past the opening it leaves by, and past the one it came in by. Far from them: never, and long ago
  out(k, p) { const D = this.doors[k]; if (!D) return -1e9; const s = D.past(p); return s < 40 && s > -60 && D.within(p, -12) ? s : -1e9; }
  in(k, p) { const D = this.doors[k - 1]; if (!D) return 1e9; const s = D.past(p, -1); return s < 60 && s > -60 && D.within(p, -25, -1) ? s : 1e9; }
  light(p, hall, out) { return this.V[this.part(p)].light(p, hall, out); }
  // the light on something that goes through: what it gets here slowly becomes what it gets over there, both as the eye sees them
  shine(p, hall, out) {
    const k = this.part(p), P = this.J.parts, S = (v, k) => { this.V[k].light(v, hall, SIX); for (let i = 0; i < 6; i++) SIX[i].multiplyScalar(P[k].ex); return SIX; }, w = x => { const t = sat(x / 16 + .5); return t * t * (3 - 2 * t); }; S(p, k).forEach((v, i) => out[i].copy(v)); const a = this.out(k, p), b = this.in(k, p); let q = null, m = 1;
    if (a > -8) { m = 1 - w(a); q = S(v3(this.doors[k].move(p)), k + 1); } else if (b < 8) { m = w(b); q = S(v3(this.doors[k - 1].move(p, -1)), k - 1); } for (let i = 0; i < 6; i++) { if (q) out[i].lerp(q[i], 1 - m); out[i].divideScalar(P[k].ex); } return out;
  }
  // ---- the openings
  panes() {
    const { core } = this, shape = D => { const P = [], B = D.box; if (B) P.push([B[0], B[2]], [B[1], B[2]], [B[1], B[3]], [B[0], B[3]]); else for (let i = 0; i < 40; i++) { const a = i / 40 * Math.PI * 2; P.push([Math.cos(a) * D.r, D.c + Math.sin(a) * D.r]); } return P; };
    this.pane = this.doors.map(D => { const P = shape(D), g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(P.flatMap(p => [...p, 0])), 3)); g.setIndex(P.slice(2).flatMap((_, i) => [0, i + 1, i + 2])); const m = new T.Mesh(g, new T.ShaderMaterial({ vertexShader: 'void main(){ gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'uniform vec3 c; void main(){ gl_FragColor=vec4(c,1.); }', uniforms: { c: { value: new T.Vector3() } }, side: T.DoubleSide })); m.P = P; m.frustumCulled = false; m.matrixAutoUpdate = false; m.renderOrder = -1000; m.visible = false; m.userData.nosh = m.userData.norefl = 1; core.scene.add(m); return m; });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3)); this.veil = new T.Mesh(g, new T.ShaderMaterial({ vertexShader: 'void main(){ gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'uniform vec3 c; uniform float k, a; void main(){ gl_FragColor=vec4(c*a,k*(1.-a)); }', uniforms: { c: { value: new T.Vector3() }, k: { value: 1 }, a: { value: 0 } }, transparent: true, depthTest: false, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.SrcAlphaFactor })); this.veil.frustumCulled = false; this.veil.renderOrder = 1000; this.veil.visible = false; this.veil.userData.nosh = 1; core.scene.add(this.veil);   // over there it is as bright as over there
    this.cam2 = new T.PerspectiveCamera(); this.fade = this.doors.map(() => 1);
  }
  // which opening is in the picture, and where. Then nb is set and through says how to draw it
  look(C, dt = 0) {
    const { at, doors } = this; this.nb = null; this.through = null; for (const m of this.pane) m.on = false; if (this.open) return; for (let k = 0; k < doors.length; k++) if (!this.up_(k) || !this.up_(k + 1)) this.fade[k] = 1;
    for (const [k, w] of [[at, 1], [at - 1, -1]]) {
      const D = doors[k]; if (!D) continue; const N = w > 0 ? D.n : D.m, far = this.frames.slide(k, w) * w, eye = new T.Vector3(C.position.x - N[0] * far, C.position.y, C.position.z - N[1] * far), s = -D.past(eye, w) * w, nb = w > 0 ? k + 1 : k, [ahead, back, plug] = SEE[k], see = w > 0 ? ahead : back; if (s < -.05 || s > see || this.frames.shut(k, w)) continue; const R = this.rect(k, w, C, s, far); if (!R) continue; const m = this.pane[k], u = m.material.uniforms.c.value;
      if (!this.up_(nb)) { if (plug) { m.on = true; m.material.colorWrite = true; u.set(...plug); } continue; }
      m.on = true; m.material.colorWrite = false; this.fade[k] = Math.max(0, this.fade[k] - dt / .5); this.nb = nb; const P = this.J.parts, c = this.cam2, V = this.veil.material.uniforms, B = w > 0 ? D.b : D.a, M = w > 0 ? D.m : D.n; c.fov = C.fov; c.aspect = C.aspect; c.near = C.near; c.far = (P[nb].meta.far || FAR) + Math.abs(far); c.updateProjectionMatrix(); c.position.copy(v3(D.move(eye, w))); const q = D.spin(C.quaternion, w); c.quaternion.set(q.x, q.y, q.z, q.w); c.updateMatrixWorld();
      V.k.value = P[nb].ex / P[at].ex; V.a.value = plug ? Math.max(this.fade[k], w > 0 ? sat((s / see - .8) / .2) : 0) : 0; if (plug) V.c.value.set(...plug); this.through = { k: nb, cam: c, rect: R, clip: new T.Vector4(M[0] * w, 0, M[1] * w, -(B[0] * M[0] + B[2] * M[1]) * w - .02), mist: plug ? 0 : .012 * Math.max(this.fade[k], this.frames.mist(w)) ** 2 }; break;
    }
  }
  // the pane into its place, and the part of the picture it covers. Right in front of the eye it steps back a little, or it would be too close to be drawn at all
  rect(k, w, C, s, far = 0) {
    const D = this.doors[k], m = this.pane[k], A = w > 0 ? D.a : D.b, N = w > 0 ? D.n : D.m, off = Math.max(0, .5 - s) * w + far; m.matrix.set(-N[1], 0, N[0], A[0] + N[0] * off, 0, 1, 0, A[1], N[0], 0, N[1], A[2] + N[1] * off, 0, 0, 0, 1); m.matrixWorldNeedsUpdate = true;
    const M = new T.Matrix4().multiplyMatrices(C.matrixWorldInverse.copy(C.matrixWorld).invert(), m.matrix), P = m.P.map(p => new T.Vector3(p[0], p[1], 0).applyMatrix4(M)), n = -C.near, O = []; P.forEach((a, i) => { const b = P[(i + 1) % P.length]; if (a.z < n) O.push(a); if (a.z < n !== b.z < n) O.push(a.clone().lerp(b, (n - a.z) / (b.z - a.z))); }); if (!O.length) return null;
    let x0 = 1, x1 = -1, y0 = 1, y1 = -1; const px = C.projectionMatrix.elements; for (const p of O) { const x = -p.x * px[0] / p.z, y = -p.y * px[5] / p.z; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } x0 = Math.max(-1, x0); y0 = Math.max(-1, y0); x1 = Math.min(1, x1); y1 = Math.min(1, y1); if (x1 <= x0 || y1 <= y0) return null;
    const { W, H } = this.core, X = Math.max(0, Math.floor((x0 * .5 + .5) * W) - 2), Y = Math.max(0, Math.floor((y0 * .5 + .5) * H) - 2); return new T.Vector4(X, Y, Math.min(W, Math.ceil((x1 * .5 + .5) * W) + 2) - X, Math.min(H, Math.ceil((y1 * .5 + .5) * H) + 2) - Y);
  }
  // the town goes by, and what is behind it stays away. left: how far the car still has over the roofs
  ride(k, left, sp, dt, cut) { this.frames.drive(k, left, sp, dt, cut); this.clip = this.at === 3 && !this.open ? this.frames.clip(this.J.parts[3].off[0]) : null; }
  // everything that is a piece of one of the places, to which it belongs anyway
  mine(S) { this.V.forEach((v, i) => { S.add(v.g); if (v.mv) S.add(v.mv.g); if (v.gl) S.add(v.gl.m); if (this.sets) S.add(this.sets[i].g); }); for (const m of [...this.pane, this.veil]) S.add(m); return S; }
  movers(buf, tex, world, kit) { this.V.forEach((v, k) => v.movers(buf, this.tex[k] || { t: {} }, null, kit)); this.face(this.at); }
  tick(t, dt, hall, lead) { this.work(); this.frames.tick(this.open || this.at === 3 || this.nb === 3); if (this.nb !== null) this.V[this.nb].tick(t, dt, hall, lead); this.V[this.at].tick(t, dt, hall, lead); }
  // the loose things, one set for each place
  props(make) { this.sets = this.V.map((_, k) => make(k)); this.sets.forEach((p, k) => { p.g.visible = k === this.at; }); return { sets: this.sets, tick: (dt, hall, all) => { this.sets[this.at].tick(dt, hall, all); if (this.nb !== null) this.sets[this.nb].tick(dt, hall, all); }, dispose: () => this.sets.forEach(p => p.dispose()) }; }
  dispose() { this.dead = true; for (const m of [...this.pane, this.veil]) { this.core.scene.remove(m); m.geometry.dispose(); m.material.dispose(); } this.frames.dispose(); for (const v of this.V) { v.gl?.dispose(); v.dispose(); } dropParts(this.J, this.mats, [0, 1]); }
}
const SIX = Array.from({ length: 6 }, () => new T.Vector3()), FARAWAY = new T.Vector3(1e5, 0, 1e5);
