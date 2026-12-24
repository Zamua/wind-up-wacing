// The green plastic soldiers from the sandbox (bake/soldiers.py). Each is cast in one piece with its base, so nobody has a joint to bend: they hop, tip from corner to corner, turn as a whole, fall over stiff as a board, and wobble a little after everything.
// new Squad(core, rv, shapes.soldiers, [[kind, x, y, z, yaw], ...], { ground: (x, z) => y }). One mesh for each kind and one for the shade below: eight draw calls at most, however many they are.
import * as T from 'three'; import { V, lerp, clamp, PI, turn, sm } from '../beast.js'; import { Act } from '../../tale/act.js'; import { blobMat } from '../../gfx/fx.js';
// half length and half width of the base, and how tall: aims, aims on one knee, lies and aims, officer who points ahead, binoculars, radio, mine sweeper
export const KINDS = { aim: [1.28, .80, 4.7], kneel: [1.45, .82, 3.7], lie: [2.55, .98, 1.9], officer: [1.10, .84, 5], look: [1.10, .84, 4.9], radio: [1.25, .84, 4.9], mine: [1.25, .84, 4.6] };
const SP = { tp: [3.3, .15], tr: [3.7, .15], yw: [4.6, .42] }, REST = { tp: 0, tr: 0, yw: 0 }, UP = V(0, 1, 0), G9 = 78, M = new T.Matrix4(), M2 = new T.Matrix4(), Q = new T.Quaternion(), Q2 = new T.Quaternion(), A = V(), B = V(), ONE = V(1, 1, 1), xz = q => Array.isArray(q) ? [q[0], q[1]] : [q.x, q.z];
const PLASTIC = [[0, '#0b2610'], [.35, '#17551f'], [.72, '#26802f'], [.92, '#34953b'], [1, '#62b45a']];   // from the folds, where hardly any light gets, to thin edges that let some through
export class Soldier {
  constructor(S, kind, x, y, z, yaw = 0) { [this.bx, this.bz, this.tall] = KINDS[kind]; this.S = S; this.kind = kind; this.p = V(x, y, z); this.dir = yaw; this.a = new Act(SP, REST); this.on = true; this.st = null; this.todo = []; this.th = 0; this.thv = 0; this.fd = 0; this.k = 0; this.foot = 1; this.new = true; }
  get busy() { return !!this.st || this.todo.length > 0 || this.a.q.length > 0; }
  get down() { return this.th > 0; }
  get head() { return this.at(0, this.tall, 0); }
  at(x, y, z) { return V(x, y, z).applyMatrix4(this.matrix()); }   // a place on it, in the world
  // ---- what it can do
  hop(to, h = 1.6) { const b = to ? V(to.x, to.y ?? this.S.G(to.x, to.z) ?? this.p.y, to.z) : this.p.clone(), d = Math.hypot(b.x - this.p.x, b.z - this.p.z), top = Math.max(h, b.y - this.p.y + .6); this.st = { do: 'hop', a: this.p.clone(), b, h: top, t: 0, d: 2 * Math.sqrt(2 * top / G9) + d * .008, fwd: d > .3 ? turn(Math.atan2(-(b.z - this.p.z), b.x - this.p.x) - this.dir) : null }; return this; }
  march(P, v = 7, then) { this.todo = P.map(xz); this.v = v; this.then = then || null; return this; }
  halt() { this.todo = []; this.then = null; return this; }
  face(p) { this.want = typeof p === 'number' ? p : Math.atan2(-(p.z - this.p.z), p.x - this.p.x); return this; }
  nod(n = 1) { for (let i = 0; i < n; i++) this.a.in(i * .42, { tp: -.30 }).in(i * .42 + .17, { tp: .05 }); this.a.in(n * .42, { tp: 0 }); return this; }
  shake(n = 2) { for (let i = 0; i < n; i++) this.a.in(i * .36, { yw: .42 }).in(i * .36 + .18, { yw: -.42 }); this.a.in(n * .36, { yw: 0 }); return this; }
  salute() { this.a.in(0, { tp: .22 }).in(.55, { tp: 0 }); return this; }   // chest out
  hit(o) { this.a.hit(o); this.new = true; return this; }
  // where to: an angle in the world, or a place it falls towards. It lies on whatever sticks out first: helmet, barrel, radio. What props it up, like the pole of the mine sweeper, makes it go over sideways, and the one who lies rolls over his long side
  fall(to = this.dir, push = 1.6) { let w = typeof to === 'number' ? to : Math.atan2(-(to.z - this.p.z), to.x - this.p.x); this.halt(); for (const o of this.kind === 'lie' ? [Math.sign(Math.sin(w - this.dir) || 1) * PI / 2 + this.dir - w] : [0, .35, -.35, .7, -.7, 1.1, -1.1, 1.5, -1.5]) if (this.kind === 'lie' || this.S.lies(this, w + o - this.dir) > 1.1) { w += o; break; } this.a.q = []; this.a.snap({ ...REST }); this.fd = turn(w - this.dir); this.st = { do: 'fall', end: this.S.lies(this, this.fd) }; this.th = Math.max(this.th, .03); this.thv = push; return this; }
  up(h = 2.6) { if (!this.down) return this; this.st = { do: 'up', t: 0, d: 2 * Math.sqrt(2 * h / G9) + .1, h, from: this.th }; return this; }
  // ---- how it stands at this moment: tipped over an edge or a corner of its base, never through the ground
edge(a) { return this.bx * Math.abs(Math.cos(a)) + this.bz * Math.abs(Math.sin(a)) - .03; }
  matrix(o = M) {
    const v = this.a.v, w = this.th > 0 ? this.fd : Math.atan2(-(v.tr + (this.rl || 0)), -(v.tp + (this.pt || 0))), k = this.th > 0 ? this.th : Math.min(Math.hypot(v.tr + (this.rl || 0), v.tp + (this.pt || 0)), this.S.lean(this, w)), r = this.edge(w), px = Math.cos(w) * r, pz = -Math.sin(w) * r;   // it leans towards w: 0 ahead, a quarter turn to the left
    Q.setFromAxisAngle(A.set(-Math.sin(w), 0, -Math.cos(w)), k); B.set(-px, 0, -pz).applyQuaternion(Q); B.x += px; B.z += pz; Q2.setFromAxisAngle(UP, this.dir + v.yw + (this.sw || 0)); B.applyQuaternion(Q2); B.add(this.p); B.y += this.k; return o.compose(B, Q2.multiply(Q), ONE);
  }
  tell(what, k = 1) { if (this.S.told) this.S.told(this, what, k); }   // for whoever makes the sounds: 'step', 'land', 'fall'
  tick(dt) {
    const a = this.a, st = this.st; a.tick(dt); this.pt = this.rl = this.sw = 0; this.k = 0;
    if (st && st.do === 'hop') { st.t += dt; const u = clamp(st.t / st.d, 0, 1); this.p.lerpVectors(st.a, st.b, u); this.p.y += 4 * st.h * u * (1 - u); const l = Math.sin(u * PI * 2) * .16; if (st.fwd !== null) { this.pt = l * Math.cos(st.fwd); this.rl = l * Math.sin(st.fwd); } if (u >= 1) { this.st = null; a.hit({ tp: -2.2 * (st.fwd === null ? .5 : Math.cos(st.fwd)) + (Math.random() - .5), tr: (st.fwd === null ? 1.4 : -2.2 * Math.sin(st.fwd)) + (Math.random() - .5) * 1.4 }); this.tell('land', Math.min(1, st.h / 5)); } }
    else if (st && st.do === 'fall') { const n = Math.max(1, Math.ceil(dt * 180)), h = dt / n; for (let i = 0; i < n && this.st; i++) { this.thv += Math.sin(Math.min(this.th, 1.5)) * 62 / this.tall * 3.4 * h; this.th += this.thv * h; if (this.th >= st.end) { this.th = st.end; this.tell('fall', Math.min(1, this.thv / 14)); this.thv *= -.26; if (Math.abs(this.thv) < 1.1) { this.thv = 0; this.st = null; } } } }
    else if (st && st.do === 'up') { st.t += dt; const u = clamp(st.t / st.d, 0, 1); this.th = st.from * (1 - sm(.05, .85, u)); this.k = 4 * st.h * u * (1 - u); this.sw = (1 - u) * 0; if (u >= 1) { this.th = 0; this.st = null; a.hit({ tp: 3.0 * Math.cos(this.fd), tr: -3.0 * Math.sin(this.fd) }); this.tell('land', .6); } }
    else if (st && st.do === 'step') {   // tipped onto one front corner, swung round it, and down on the other
      st.t += dt; const u = clamp(st.t / st.d, 0, 1), s = Math.sin(u * PI), f = st.foot; this.p.lerpVectors(st.a, st.b, u); this.k = s * st.h; this.rl = f * .15 * s * st.w; this.pt = -.05 * s; this.dir = st.d0 + st.dd * sm(.1, .9, u); this.sw = f * .16 * Math.sin((u - .5) * PI) * st.w * (st.turn ? 0 : 1); if (u >= 1) { this.st = null; this.foot = -f; this.tell('step', .25); if (!this.todo.length && !this.want) a.hit({ tr: f * 1.6 }); }
    }
    if (!this.st && !this.down) {
      while (this.todo.length && Math.hypot(this.todo[0][0] - this.p.x, this.todo[0][1] - this.p.z) < .35) this.todo.shift(); const g = this.todo[0], L = this.S.G;
      if (g) { const dx = g[0] - this.p.x, dz = g[1] - this.p.z, d = Math.hypot(dx, dz), w = Math.atan2(-dz, dx), off = turn(w - this.dir), s = Math.abs(off) > 1.2 ? 0 : Math.min(d, Math.max(1.15, this.v * .15)), x = this.p.x + dx / d * s, z = this.p.z + dz / d * s; this.want = undefined; this.st = { do: 'step', a: this.p.clone(), b: V(x, L(x, z) ?? this.p.y, z), t: 0, d: Math.max(.09, (s || .8) / this.v), h: .16 + s * .06, d0: this.dir, dd: clamp(off, -.7, .7), foot: this.foot, w: 1, turn: !s }; }
      else if (this.then) { const f = this.then; this.then = null; f(this); }
      else if (this.want !== undefined) { const off = turn(this.want - this.dir); if (Math.abs(off) < .02) this.want = undefined; else this.st = { do: 'step', a: this.p.clone(), b: this.p.clone(), t: 0, d: .15, h: .28, d0: this.dir, dd: clamp(off, -.8, .8), foot: this.foot, w: .5, turn: true }; }
    }
    const d = a.d, v = a.v; return !!this.st || Math.abs(d.tp) + Math.abs(d.tr) + Math.abs(d.yw) > .02 || Math.abs(v.tp) + Math.abs(v.tr) + Math.abs(v.yw) > .002;
  }
}
export class Squad {
  constructor(core, rv, shape, list, o = {}) {
    this.core = core; this.rv = rv; this.G = o.ground || (() => null); this.L = list.map(q => new Soldier(this, ...q)); this.g = new T.Group(); core.scene.add(this.g); const G = shape.G, I = G.index.array, bi = G.attributes.bi, col = G.attributes.col, N = shape.B.map(b => b.n), F = {}; for (const n of N) F[n] = []; for (let i = 0; i < I.length; i += 3) F[N[bi.getX(I[i])]].push(I[i], I[i + 1], I[i + 2]); this.own = []; this.sets = []; this.six = Array.from({ length: 6 }, () => V());
    const ramp = this.ramp = new T.DataTexture(new Uint8Array(64 * 4), 64, 1), c = new T.Color(), c2 = new T.Color(); for (let i = 0; i < 64; i++) { const u = i / 63, k = PLASTIC.findIndex(q => q[0] >= u) || 1, [a, x] = PLASTIC[k - 1], [b, y] = PLASTIC[k]; c.set(x).convertLinearToSRGB().lerp(c2.set(y).convertLinearToSRGB(), (u - a) / (b - a)); ramp.image.data.set([c.r * 255, c.g * 255, c.b * 255, 255], i * 4); } ramp.colorSpace = T.SRGBColorSpace; ramp.magFilter = ramp.minFilter = T.LinearFilter; ramp.needsUpdate = true;
    this.mat = core.mat({}, { INST: 1 }); this.mat.uniforms.tA.value = ramp; this.mat.uniforms.uPbr.value.set(.36, 0, 0); const P = G.attributes.position, nn = G.attributes.normal; this.pts = {};
    for (const n of N) {
      const who = this.L.filter(s => s.kind === n), to = new Map(), X = [], p = [], q = [], u = []; for (const i of F[n]) { if (!to.has(i)) { to.set(i, p.length / 3); p.push(P.getX(i), P.getY(i), P.getZ(i)); q.push(nn.getX(i), nn.getY(i), nn.getZ(i)); u.push(Math.pow(col.getX(i), 1 / 2.2), .5); } X.push(to.get(i)); } this.pts[n] = p; if (!who.length) continue;
      const g = new T.BufferGeometry(), t = {}; g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(q, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); g.setIndex(X); for (const [a, s] of [['iTop', 3], ['iSide', 3], ['iTint', 4]]) g.setAttribute(a, t[a] = new T.InstancedBufferAttribute(new Float32Array(who.length * s), s)); const m = new T.InstancedMesh(g, this.mat, who.length); m.frustumCulled = false; this.g.add(m); this.own.push(g); who.forEach((s, i) => { s.i = i; s.set = m; s.lit = t; const k = .92 + (s.p.x * 7.3 + i * 3.1) % 1 * .16, w = (s.p.z * 5.7 + i * 1.7) % 1 * .10; t.iTint.setXYZW(i, k + w, k, k - w * .4, 1); }); this.sets.push(m);
    }
    const bg = new T.PlaneGeometry(2, 2).rotateX(-PI / 2), sh = this.sh = new T.InstancedMesh(bg, this.shm = blobMat(core), this.L.length); sh.frustumCulled = false; sh.renderOrder = 3; sh.userData.nosh = sh.userData.norefl = 1; this.g.add(sh); this.own.push(bg); this.act(0);
  }
  of(k) { return this.L.filter(s => s.kind === k); }
  // one after the other, a little apart, for nobody does anything at the same moment: all(s => s.nod(), .07)
  all(f, gap = .06) { this.L.forEach((s, i) => gap ? s.a.in(i * gap + Math.random() * gap * .6, () => { f(s, i); }) : f(s, i)); for (const s of this.L) s.new = true; return this; }
  get busy() { return this.L.some(s => s.busy); }
  // how far it tips over before something touches the ground
  lies(s, w) { const P = this.pts[s.kind], c = Math.cos(w), n = -Math.sin(w), r = s.edge(w); let b = 2.2; for (let i = 0; i < P.length; i += 3) { const h = P[i + 1]; if (h < .3 && Math.abs(P[i]) < s.bx + .03 && Math.abs(P[i + 2]) < s.bz + .03) continue; b = Math.min(b, Math.atan2(h, P[i] * c + P[i + 2] * n - r)); } return b; }
  // the same for a small tilt, looked up: the plate of the mine sweeper is close to the ground and stops a nod
  lean(s, w) { const L = (this.tilt ||= {})[s.kind] ||= Array.from({ length: 24 }, (_, i) => this.lies(s, i / 24 * 2 * PI)), i = ((w / (2 * PI)) % 1 + 1) % 1 * 24, j = Math.floor(i); return lerp(L[j % 24], L[(j + 1) % 24], i - j); }
  act(dt) {
    let any = false; this.L.forEach((s, i) => {
      const on = s.on ? 1 : 0; if (s.was === on && !s.new && !s.moves && !s.busy && s.want === undefined && !(s.x0 !== s.p.x || s.y0 !== s.p.y || s.z0 !== s.p.z || s.d0 !== s.dir)) return; const w = s.on && s.tick(dt); s.moves = w; s.new = false; s.was = on; any = true; s.x0 = s.p.x; s.y0 = s.p.y; s.z0 = s.p.z; s.d0 = s.dir; const m = s.matrix(); if (!on) m.makeScale(0, 0, 0); s.set.setMatrixAt(s.i, m); s.set.instanceMatrix.needsUpdate = true;
      const L = this.rv.light(A.set(s.p.x, s.p.y + s.k + 2.2, s.p.z), 0, this.six), q = B.set(0, 0, 0); for (const k of [0, 1, 3, 4, 5]) q.addScaledVector(L[k], .2); s.lit.iTop.setXYZ(s.i, L[2].x, L[2].y, L[2].z); s.lit.iSide.setXYZ(s.i, q.x, q.y, q.z); s.lit.iTop.needsUpdate = s.lit.iSide.needsUpdate = true;
      const gy = s.st && s.st.do === 'hop' ? lerp(s.st.a.y, s.st.b.y, clamp(s.st.t / s.st.d, 0, 1)) : s.p.y, air = clamp(1 - (s.p.y + s.k - gy) * .16, 0, 1) * on, f = sm(.4, 1.4, s.th), d = s.dir + (s.th > 0 ? s.fd : 0), c = Math.cos(d), n = -Math.sin(d), e = s.edge(s.fd) + s.tall * .42; Q.setFromAxisAngle(UP, f > .5 ? d : s.dir + s.a.v.yw); M2.compose(A.set(s.p.x + c * e * f, gy + .05, s.p.z + n * e * f), Q, B.set(lerp(s.bx * 1.42, s.tall * .62, f) * air, 1, lerp(s.bz * 1.5, 1.1, f) * air)); this.sh.setMatrixAt(i, M2); this.sh.instanceMatrix.needsUpdate = true;
    }); return any;
  }
  dispose() { this.core.forget(this.g); this.core.drop([this.mat]); this.mat.dispose(); this.shm.dispose(); this.ramp.dispose(); for (const g of this.own) g.dispose(); }
}
