// The things the last evening needs: the bus that comes down Chestnut Road, the front door, the bell, and a pumpkin somebody has left on the lawn with a light in it.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { Thing } from '../../tale/props.js'; import { V, clamp, lerp } from '../../tale/stage.js'; import { motor } from '../../audio.js'; import { Bus, HALF, STEP } from '../site/bus.js'; import { nsfx } from '../site/sound.js'; import { P, BUSX, BELL, PORCH } from './day.js';
const PI = Math.PI, Q = new T.Quaternion(), X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1), box = (w, h, d, x, y, z, c, r = .5, m = 0) => [new T.BoxGeometry(w, h, d).translate(x, y, z), c, r, m], plain = (c, k = 1) => { const m = new T.MeshBasicMaterial({ color: c, toneMapped: false, fog: false }); m.color.multiplyScalar(k); return m; };
// ---- the same bus, now on its way south. s: where its middle is along the road (to the south)
export class Ride extends Bus {
  constructor(S, shape) { super(S, shape); this.x = BUSX; this.z = -900; this.on = false; }
  get rear() { return this.z - HALF; }
  step(s = 0) { return V(this.x - s, 13.1 + this.dip, this.z - STEP); }   // s: towards the kerb
  drive(z, v) { this.z = z; this.v = v; this.st = 'go'; this.on = true; this.open = this.want = 0; this.halt = null; this.place(); return this; }
  place() {
    const b = this.b, B = b.b, r = Q.setFromAxisAngle(Z, -this.roll); for (const k of ['axF', 'axR']) B[k].q.copy(r); B.dA.q.setFromAxisAngle(Y, this.open * 1.35); B.dB.q.setFromAxisAngle(Y, -this.open * 1.35); const d = this.dip; B.body.q.setFromAxisAngle(X, this.sway * .02); B.body.p.copy(B.body.r).add(V(0, d, 0)); for (const k of ['dA', 'dB']) B[k].p.copy(B[k].r).add(V(0, d, 0));
    b.put(this.x, 0, this.z, -PI / 2, [HALF + 6, 44, 0, 0]); this.col.setTranslation({ x: this.x, y: -400, z: this.z });
  }
  // halt: the place where it stops, else it goes on
  tick(dt, me) {
    if (!this.on || !dt) return; const S = this.S, was = this.v; this.t += dt; const left = this.halt === null ? 1e4 : this.halt - this.z; let v = this.st === 'stand' ? 0 : Math.min(78, Math.sqrt(Math.max(0, left) * 2 * 24)); if (this.st === 'go' && left < 1.2) { this.st = 'stand'; this.v = 0; v = 0; this.z = this.halt; nsfx('hiss', { ...S.near(V(this.x, 10, this.z)), v: .7 }); }
    this.v += clamp(v - this.v, -46 * dt, 17 * dt); if (this.st === 'stand') this.v = 0; this.z += this.v * dt; this.roll += this.v * dt / 17; const a = (this.v - was) / dt; this.dd += ((-this.dip) * 60 - this.dd * 5 + a * .02 + (Math.random() - .5) * Math.min(this.v, 40) * 1.1) * dt; this.dip = clamp(this.dip + this.dd * dt, -1.2, 1.2); this.sway = Math.sin(this.z * .021) * Math.min(1, this.v / 30); this.open += (this.want - this.open) * (1 - Math.exp(-dt * 5));
    const u = this.b.mat.uniforms.uGlow.value; this.lamp = lerp(this.lamp, .5, 1 - Math.exp(-dt * 12)); u.set(this.lamp, 0, this.st === 'stand' || a < -4 ? 1 : .1, 0); if ((this.pT = (this.pT || 0) - dt) < 0) { this.pT = this.v < 6 ? .22 : .12; S.puff(V(this.x + 27, 16, this.z - HALF - 6), 1, 2.2); }
    const n = S.near(V(this.x, 20, clamp(me.v.mid.z, this.z - HALF, this.z + HALF))); motor('bus', { tone: .36, sp: 5 + (this.v % 24) * .8, gas: a > 1, slide: 0, v: Math.min(1, (n.v ?? 0) * 2.2), pan: n.pan || 0, surf: 'tile', off: 0 }); this.place(); if (this.z > 1500) this.on = false;
  }
}
// ---- the front door, shut for the night, and the bell beside it with its little light
export class Door {
  constructor(S) {
    const c = '#b83224', L = [box(56, 114, 4, 0, 57, 0, c, .35)]; for (const a of [-1, 1]) for (const [z, h] of [[30, 38], [84, 46]]) L.push(box(18, h, 1.4, a * 13, z, 2.4, c, .3), box(20.4, h + 2.4, .8, a * 13, z, 2.1, '#8f2219', .4)); L.push([new T.CylinderGeometry(2.4, 2.4, 4, 24).rotateX(PI / 2).translate(20, 54, 4), '#e0b04a', .22, 1], [new T.CylinderGeometry(3.4, 3.4, .6, 24).rotateX(PI / 2).translate(20, 54, 2.3), '#c8963a', .3, 1], box(26, 5, .8, 0, 60, 2.5, '#d6a640', .3, 1), box(22, 3, .9, 0, 60, 2.6, '#1a120c', .6));
    this.t = new Thing(S.core, S.sess.rv, L, 0, PORCH, -399.6, 0); this.col = S.sess.w.fixed(R.ColliderDesc.cuboid(28, 57, 2).setTranslation(0, PORCH + 57, -399.6), 'prop'); S.sess.rv.light(V(0, PORCH + 44, -372), 0, this.t.mat.uniforms.uAmb.value);
    this.bell = new Bell(S); this.S = S;
  }
  ring() { this.bell.ring(); }
  dispose() { this.t.dispose(); this.bell.dispose(); try { this.S.sess.w.w.removeCollider(this.col, false); } catch { } }
}
export class Bell {
  constructor(S) {
    this.b = new Thing(S.core, S.sess.rv, [box(5, 10, .9, 0, 0, 0, '#d6a640', .28, 1), [new T.TorusGeometry(1.75, .3, 10, 30).translate(0, -.4, .5), '#f0d28a', .2, 1]], BELL.x, BELL.y, BELL.z, 0); S.sess.rv.light(V(BELL.x, BELL.y, BELL.z + 8), 0, this.b.mat.uniforms.uAmb.value); this.k = new T.Mesh(this.g = new T.SphereGeometry(1.45, 20, 12).scale(1, 1, .45), this.m = plain('#ffc070', 2.4)); this.k.position.set(BELL.x, BELL.y - .4, BELL.z + .6); this.k.userData.nosh = 1; S.core.scene.add(this.k); this.S = S;
  }
  // ding, dong
  ring() { this.k.position.z = BELL.z + .3; const n = { ...this.S.near(this.k.position), wet: .6 }; nsfx('bell', { ...n, v: Math.max(.6, n.v ?? 0) }); this.S.later(.2, () => { this.k.position.z = BELL.z + .6; }); }
  dispose() { this.b.dispose(); this.S.core.scene.remove(this.k); this.g.dispose(); this.m.dispose(); }
}
// ---- the big pumpkin. Its face looks along yaw. lit: the candle in it; eyes: somebody else is in it
const RIB = 5, rib = t => 1 - .10 * Math.abs(Math.sin(RIB * t + .6)), skin = (R_, prof, out = 1) => { const n = 80, m = prof.length, p = [], x = []; for (const [r, y] of prof) for (let i = 0; i <= n; i++) { const t = i / n * 2 * PI; p.push(R_ * r * rib(t) * Math.cos(t), R_ * y, -R_ * r * rib(t) * Math.sin(t)); } for (let j = 0; j < m - 1; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + 1, c = a + n + 1, d = c + 1; out > 0 ? x.push(a, b, d, a, d, c) : x.push(a, d, b, a, c, d); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(new Float32Array(p.length / 3 * 2), 2)); g.setIndex(x); g.computeVertexNormals(); return g; };
const BODY = [[.03, .02], [.5, 0], [.76, .07], [.92, .26], [1, .52], [.98, .78], [.86, .99], [.66, 1.13], [.46, 1.19], [.40, 1.17]], HOLE = [[.40, 1.17], [.40, 1.08], [.6, .95], [.8, .6], [.6, .2], [.02, .16]], LID = [[.44, .02], [.40, -.04], [.30, .02], [.15, .0], [.02, -.02]], UNDER = [[.44, .02], [.36, -.10], [.02, -.10]];
const at = (R_, u, v, k = 1.012) => { const r = R_ * k * rib(u) * (1 - .30 * Math.abs(v - .55) ** 1.6 * 1.6); return [r * Math.cos(u), R_ * v, -r * Math.sin(u)]; };
export class Pumpkin {
  constructor(S, p, R_, yaw) {
    this.S = S; this.R = R_; this.at = p; this.lit = 1; this.k = 1; this.eyes = 0; this.ek = 0; this.jx = this.jv = 0; this.off = false; const core = S.core, rv = S.sess.rv, stem = new T.TubeGeometry(new T.CatmullRomCurve3([V(0, -.02, 0), V(.05, .14, 0), V(.16, .30, .05), V(.32, .36, .08)].map(v => v.multiplyScalar(R_))), 14, R_ * .055, 9);
    this.b = new Thing(core, rv, [[skin(R_, BODY), '#d9681a', .42], [skin(R_, HOLE, -1), '#6b3410', .8]], p.x, p.y, p.z, yaw, { lift: R_ * .8, shade: [R_ * 2.4, R_ * 2.4, .7] }); this.lid = new Thing(core, rv, [[skin(R_, LID), '#d9681a', .42], [skin(R_, UNDER, -1), '#e7a14a', .7], [stem, '#6d7a35', .8]], p.x, p.y + R_ * 1.17, p.z, yaw, { lift: 2 }); this.lid0 = this.lid.m.position.clone();
    // two eyes, a nose and a mouth full of teeth
    const T_ = [], P_ = [], n = 10; for (const e of [1, -1]) T_.push([[e * .62, .60], [e * .20, .60], [e * .38, .92]]); T_.push([[-.09, .47], [.09, .47], [0, .60]]); for (let i = 0; i < n; i++) { const a = -.8 + 1.6 * i / n, b = -.8 + 1.6 * (i + 1) / n, lo = u => .16 + .34 * u * u, hi = u => .38 + .10 * u * u, m = (a + b) / 2; if (i % 2) T_.push([[a, lo(a)], [b, lo(b)], [m, hi(m)]]); else T_.push([[a, lo(a) + .02], [b, lo(b) + .02], [b, hi(b)]], [[a, lo(a) + .02], [b, hi(b)], [a, hi(a)]]); }
    const cut = (a, b, c, d) => { if (!d) return P_.push(...at(R_, ...a), ...at(R_, ...b), ...at(R_, ...c)); const m = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], x = m(a, b), y = m(b, c), z = m(c, a); cut(a, x, z, d - 1); cut(x, b, y, d - 1); cut(z, y, c, d - 1); cut(x, y, z, d - 1); }; for (const t of T_) cut(...t, 2);
    const g = this.fg = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P_, 3)); this.fm = plain('#ffffff'); this.fm.side = T.DoubleSide; this.f = new T.Mesh(g, this.fm); this.f.userData.nosh = 1; this.b.m.add(this.f);
    // whoever sits in it now
    this.em = plain('#fff3dc', 1.25); this.pm = plain('#120804'); this.eg = new T.SphereGeometry(1, 18, 12); this.E = [1, -1].map(e => { const o = new T.Group(), w = new T.Mesh(this.eg, this.em), q = new T.Mesh(this.eg, this.pm), [x, y, z] = at(R_, e * .38, .69, 1.0); w.scale.set(.25, .115, .115).multiplyScalar(R_); w.scale.x = R_ * .03; q.scale.set(.03, .05, .05).multiplyScalar(R_); q.position.x = R_ * .022; o.add(w, q); o.position.set(x, y, z); o.rotation.y = e * .38; o.visible = false; o.p = q; o.children.forEach(c => { c.userData.nosh = 1; }); this.b.m.add(o); return o; });
    // the light it throws
    this.u = { uK: { value: 1 }, uR: { value: R_ * 4.6 } }; this.hm = new T.ShaderMaterial({ uniforms: this.u, transparent: true, depthWrite: false, blending: T.AdditiveBlending, vertexShader: 'varying vec2 u; uniform float uR; void main(){ u=position.xy*2.; vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.); p.xy+=position.xy*uR; p.z+=uR*.34; gl_Position=projectionMatrix*p; }', fragmentShader: 'precision highp float; varying vec2 u; uniform float uK; void main(){ float d=length(u); gl_FragColor=vec4(vec3(1.,.42,.10)*pow(max(0.,1.-d),2.6)*.30*uK,1.); }' }); this.h = new T.Mesh(this.hg = new T.PlaneGeometry(1, 1), this.hm); this.h.position.set(...at(R_, 0, .5, 1.05)); this.h.frustumCulled = false; this.h.renderOrder = 8; this.h.userData.nosh = this.h.userData.norefl = 1; this.b.m.add(this.h);
    this.col = S.sess.w.fixed(R.ColliderDesc.cylinder(R_ * .6, R_ * .9).setTranslation(p.x, p.y + R_ * .6, p.z), 'prop'); this.tick(0);
  }
  get top() { return V(this.at.x, this.at.y + this.R * 1.17, this.at.z); }
  light(on, now) { this.lit = on ? 1 : 0; if (now) this.k = this.lit; return this; }
  look(on, now) { this.eyes = on ? 1 : 0; if (now) this.ek = this.eyes; return this; }
  kick(v = 1) { this.jv += v * 7; }
  // the lid lies on it, or it is on somebody's head: [place, turn]
  wear(f) { this.on = f; if (!f) { this.lid.m.position.copy(this.lid0); this.lid.m.rotation.set(0, this.b.m.rotation.y, 0); this.lid.light(); } }
  tick(dt) {
    const t = this.t = (this.t || 0) + dt, n = Math.max(1, Math.ceil(dt * 120)), h = dt / n; for (let i = 0; i < n; i++) { this.jv += (-this.jx * 900 - this.jv * 13) * h; this.jx += this.jv * h; } this.k += (this.lit - this.k) * (1 - Math.exp(-dt * 22)); this.ek += (this.eyes - this.ek) * (1 - Math.exp(-dt * 20)); const w = this.k * (1 + .06 * Math.sin(t * 9.1) + .05 * Math.sin(t * 15.7 + 1) + .04 * Math.sin(t * 27.3));
    this.fm.color.setRGB(.012 + 3.4 * w, .005 + 1.15 * w, .002 + .17 * w); this.u.uK.value = w; this.h.visible = w > .01; this.b.m.rotation.z = this.jx * .30; this.b.m.scale.set(1, 1 + this.jx * .5, 1); if ((this.bT = (this.bT ?? 1) - dt) < 0) this.bT = 1.2 + Math.random() * 2; const lid = this.bT < .12 ? .08 : 1; for (const o of this.E) { o.visible = this.ek > .05; o.scale.set(1, Math.max(.05, this.ek * lid), 1); o.p.position.z = -(this.gx || 0) * this.R * .05; o.p.position.y = (this.gy || 0) * this.R * .045; }
    if (this.on) { const [p, q] = this.on(); this.lid.m.position.copy(p); this.lid.m.quaternion.copy(q); this.lid.light(); } else if (!this.free) { this.lid.m.position.y = this.lid0.y + Math.max(0, this.jx) * this.R * .5; }
  }
  dispose() { this.b.dispose(); this.lid.dispose(); for (const g of [this.fg, this.eg, this.hg]) g.dispose(); for (const m of [this.fm, this.em, this.pm, this.hm]) m.dispose(); try { this.S.sess.w.w.removeCollider(this.col, false); } catch { } }
}
// ---- where a hubcap is missing one sees the bare hub
export class Bare {
  constructor(S, car, i) { this.c = car; this.i = i; this.t = new Thing(S.core, S.sess.rv, [[new T.CylinderGeometry(.40, .40, .05, 28).rotateX(PI / 2), '#17130f', .8], [new T.CylinderGeometry(.10, .10, .09, 14).rotateX(PI / 2), '#77706a', .4, 1], ...[0, 1, 2, 3, 4].map(k => [new T.CylinderGeometry(.035, .035, .08, 8).rotateX(PI / 2).translate(Math.cos(k * 1.257) * .24, Math.sin(k * 1.257) * .24, 0), '#77706a', .4, 1])], 0, -90, 0); }
  // where that hub is, and which way it looks
  get at() { const w = this.c.v.wheels[this.i]; w.updateWorldMatrix(true, false); const s = w.dir, p = V(0, 0, s * .42).applyMatrix4(w.matrixWorld), q = new T.Quaternion(); w.getWorldQuaternion(q); return [p, q]; }
  tick() { if (!this.t.m.visible) return; const [p, q] = this.at; this.t.m.position.copy(p); this.t.m.quaternion.copy(q); this.t.light(); }
  dispose() { this.t.dispose(); }
}
