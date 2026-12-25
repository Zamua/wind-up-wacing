// A small railway engine out of tin, and whatever runs behind somebody on wheels: its three wagons.
import * as T from 'three'; import { Thing } from '../../tale/props.js'; import { V, clamp, lerp, turn, facing } from '../../tale/stage.js'; import { sfx } from '../../audio.js'; import { fsfx } from './sound.js';
const PI = Math.PI, H = PI / 2, bx = (w, h, d, x, y, z, c, r = .35, m = 0, ry = 0, rz = 0) => [new T.BoxGeometry(w, h, d).rotateY(ry).rotateZ(rz).translate(x, y, z), c, r, m], cy = (r, h, x, y, z, c, ro = .3, me = 0, ax, r2 = r, n = 28) => { const g = new T.CylinderGeometry(r2, r, h, n); if (ax === 'x') g.rotateZ(-H); if (ax === 'z') g.rotateX(H); return [g.translate(x, y, z), c, ro, me]; }, sp = (r, x, y, z, c, ro = .2, a = 1, b = 1, e = 1) => [new T.SphereGeometry(r, 24, 16).scale(a, b, e).translate(x, y, z), c, ro, 0], both = f => [...f(1), ...f(-1)];
const RED = '#b8291f', GRN = '#2d6a4c', BRS = '#d9a441', BLK = '#1b1c1f', CRM = '#f3e6c8', TIN = '#b9bec4';
const wheel = (r, w = .8) => [cy(r, w, 0, 0, 0, RED, .35, 0, 'z'), cy(r * 1.12, .22, 0, 0, -w / 2, TIN, .25, .9, 'z'), ...[0, 1, 2, 3].map(i => { const a = i * PI / 4; return bx(r * 1.7, r * .2, w + .12, 0, 0, 0, CRM, .4, 0, 0, a); }), cy(r * .28, w + .3, 0, 0, 0, BRS, .25, .9, 'z')];
const BODY = () => [bx(11.6, .8, 5.0, 0, 1.75, 0, BLK, .4), bx(.8, 1.4, 5.8, 5.9, 1.9, 0, RED), bx(.8, 1.4, 5.8, -5.9, 1.9, 0, RED), ...both(e => [cy(.55, .8, 6.6, 1.9, 1.7 * e, TIN, .25, .9, 'x'), cy(.8, .2, 7.0, 1.9, 1.7 * e, TIN, .25, .9, 'x')]),
  cy(2.15, 7.2, 1.9, 4.5, 0, GRN, .25, .1, 'x', 2.15, 40), ...[-1.4, 1.2, 3.8].map(x => cy(2.21, .28, x, 4.5, 0, BRS, .25, .9, 'x', 2.21, 40)), cy(2.2, .5, 5.7, 4.5, 0, BLK, .35, 0, 'x', 2.0, 40), cy(.62, 2.2, 4.4, 7.4, 0, BLK, .35, 0, 'y', .82), cy(1.0, .4, 4.4, 8.6, 0, BRS, .25, .9, 'y', .95), cy(.75, .8, 1.7, 6.8, 0, BRS, .2, .9), sp(.76, 1.7, 7.2, 0, BRS, .2),
  bx(4.0, 4.0, 5.0, -3.6, 4.1, 0, GRN), bx(4.9, .4, 5.8, -3.6, 8.7, 0, RED), ...both(e => [bx(.4, 2.6, .4, -1.8, 7.3, 2.2 * e, GRN), bx(.4, 2.6, .4, -5.4, 7.3, 2.2 * e, GRN), bx(3.4, .25, .1, -3.6, 5.6, 2.52 * e, CRM), bx(3.4, .25, .1, -3.6, 2.7, 2.52 * e, CRM), bx(7, 1.0, .3, 1.6, 2.7, 2.6 * e, GRN), bx(7, .18, .34, 1.6, 3.2, 2.62 * e, BRS, .3, .8)]),
  cy(.14, 1.2, -5.2, 5.1, 0, BRS, .3, 1, 'x'), ...both(e => [[new T.TorusGeometry(.72, .2, 8, 24).rotateY(H).translate(-6.1, 5.1, .85 * e), BRS, .3, 1]])];   // the key in its back
const EYES = () => both(e => [cy(.95, .35, 0, 0, 1.02 * e, CRM, .15, 0, 'x'), cy(1.08, .22, -.12, 0, 1.02 * e, BRS, .25, .9, 'x')]), PUP = () => both(e => [cy(.44, .1, 0, 0, 1.02 * e, '#14100c', .08, 0, 'x'), sp(.13, .06, .18, 1.02 * e - .14, '#ffffff', .1)]), LID = () => both(e => [[new T.CylinderGeometry(1.0, 1.0, .5, 24, 1, false, 0, PI).rotateZ(-H).rotateX(H).translate(0, 0, 1.02 * e), GRN, .3, 0]]);
const WAGON = [
  () => [bx(9.4, .7, 4.8, 0, 1.75, 0, BLK, .4), ...both(e => [bx(9.2, 2.5, .3, 0, 3.4, 2.4 * e, '#d08a2a'), bx(9.2, .2, .34, 0, 4.7, 2.4 * e, CRM), ...[-3, 0, 3].map(x => bx(.3, 2.5, .36, x, 3.4, 2.42 * e, '#8a5418'))]), bx(.3, 2.5, 4.8, 4.5, 3.4, 0, '#d08a2a'), bx(.3, 2.5, 4.8, -4.5, 3.4, 0, '#d08a2a')],
  () => [bx(9.4, .7, 4.8, 0, 1.75, 0, BLK, .4), bx(8.8, 4.3, 4.6, 0, 4.3, 0, '#2f6d9c'), bx(9.4, .5, 5.4, 0, 6.7, 0, CRM), ...both(e => [...[-2.8, 0, 2.8].map(x => bx(1.7, 1.6, .1, x, 4.9, 2.33 * e, '#ffe3a0', .1)), bx(8.8, .24, .1, 0, 3.4, 2.34 * e, CRM), ...[-2.8, 0, 2.8].map(x => bx(2.1, .2, .16, x, 4.0, 2.34 * e, BRS, .3, .8))])],
  () => [bx(9.4, .7, 4.8, 0, 1.75, 0, BLK, .4), cy(2.2, 8.4, 0, 4.4, 0, CRM, .22, 0, 'x', 2.2, 36), sp(2.2, 4.2, 4.4, 0, CRM, .22, .3), sp(2.2, -4.2, 4.4, 0, CRM, .22, .3), cy(2.26, .5, 0, 4.4, 0, RED, .3, 0, 'x', 2.26, 36), cy(.7, .9, 0, 6.9, 0, BRS, .25, .9), ...both(e => [bx(6, .3, .3, 0, 2.6, 2.1 * e, RED)])]];
const Q = new T.Quaternion(), E = new T.Euler();
// one thing on four or six wheels
class Rolls {
  constructor(S, parts, W, r) { const mk = p => new Thing(S.core, S.sess.rv, p, 0, -60, 0, 0, { lift: 4 }); this.S = S; this.b = mk(parts); this.b.m.rotation.order = 'YZX'; this.w = W.map(([x, z, R = r]) => ({ t: mk(wheel(R)), x, z, r: R })); this.p = V(0, -60, 0); this.yaw = 0; this.d = 0; this.up = 0; this.tilt = 0; this.lean = 0; this.bob = 0; this.k = 1; this.extra = []; }
  // onto the ground, front and back
  set(x, z, yaw, y) { const S = this.S, c = Math.cos(yaw), s = Math.sin(yaw), g = (a) => S.ground(x + c * a, z - s * a, (y ?? this.p.y) + 3); this.p.x = x; this.p.z = z; this.yaw = yaw; const f = g(4), b = g(-4); this.p.y = (f + b) / 2; this.tilt = Math.atan2(f - b, 8); return this.pose(); }
  pose() { const m = this.b.m; m.position.set(this.p.x, this.p.y + this.up + this.bob, this.p.z); m.rotation.set(this.lean, this.yaw, this.tilt + (this.nod || 0)); m.updateMatrix(); for (const w of this.w) { const q = w.t.m; q.position.set(w.x, w.r, w.z).applyMatrix4(m.matrix); q.quaternion.copy(m.quaternion).multiply(Q.setFromEuler(E.set(w.z > 0 ? PI : 0, 0, (w.z > 0 ? 1 : -1) * this.d / w.r))); } return this; }
  light() { this.b.light(); for (const w of this.w) w.t.light(); } show(v) { this.b.m.visible = v; for (const w of this.w) w.t.m.visible = v; } get on() { return this.b.m.visible; }
  at(x, y, z = 0) { return V(x, y, z).applyMatrix4(this.b.m.matrix); }
  dispose() { this.b.dispose(); for (const w of this.w) w.t.dispose(); }
}
export class Wagon extends Rolls { constructor(S, i) { super(S, WAGON[i](), [[3, 2.1], [3, -2.1], [-3, 2.1], [-3, -2.1]], 1.25); this.i = i; } }
export class Engine extends Rolls {
  constructor(S) { super(S, BODY(), [[3.6, 2.2, 1.35], [3.6, -2.2, 1.35], [.6, 2.2, 1.35], [.6, -2.2, 1.35], [-3.2, 2.2, 1.9], [-3.2, -2.2, 1.9]], 1.35); const mk = f => { const t = new Thing(S.core, S.sess.rv, f(), 0, -60, 0, 0, { lift: 2, gain: 1.15 }); return t; }; this.eye = mk(EYES); this.pup = mk(PUP); this.lid = mk(LID); this.lidK = .2; this.lk = .2; this.gx = this.gy = 0; this.tx = this.ty = 0; this.fear = 0; this.t = 0; this.v = 0; this.todo = []; this.max = 14; this.pT = 0; this.bt = 2; this.smoke = .5; }
  look(p) { this.eyeOn = p; return this; } lids(k) { this.lidK = k; return this; }
  go(P, v = 14) { this.todo = P.map(q => q.x === undefined ? { x: q[0], z: q[1] } : q); this.max = v; return this; } get busy() { return this.todo.length > 0; } stop() { this.todo = []; return this; } face(p) { this.want = typeof p === 'number' ? p : facing(this.p, p); return this; }
  hop(k = 1) { this.bv = 9 * k; } toot(k = 1, n = 1) { const q = this.S.near(this.p); fsfx('toot', { ...q, v: q.v * .9 * k, n }); this.hop(.6 * k); this.puffs(6 * k); }
  puffs(n = 1, k = 1) { const p = this.at(4.4, 9, 0), D = this.S.sess.dust; for (let i = 0; i < n; i++) D.add(p.x, p.y, p.z, (Math.random() - .5) * 2, 6 + Math.random() * 5, (Math.random() - .5) * 2, .9 * k + Math.random() * .5, 1.7, [1.05, 1.0, .92], .5, 0, 1.4); }
  tick(dt) {
    if (!dt) return; const S = this.S, g = this.todo[0]; this.t += dt; let to = 0; if (g) { const dx = g.x - this.p.x, dz = g.z - this.p.z, d = Math.hypot(dx, dz); if (d < (this.todo.length > 1 ? 4.5 : 1.4)) this.todo.shift(); else { this.want = Math.atan2(-dz, dx); to = Math.min(this.max, this.todo.length > 1 ? 1e9 : 2 + d * 1.8) * clamp(1.2 - Math.abs(turn(this.want - this.yaw)) * .7, .25, 1); } }
    this.v += (to - this.v) * (1 - Math.exp(-dt * 2.6)); if (!g && this.v < .06) this.v = 0; if (this.want !== undefined) { const w = turn(this.want - this.yaw); this.yaw += clamp(w * (1 - Math.exp(-dt * 5)), -dt * 2.6, dt * 2.6); } this.d += this.v * dt; this.bv = (this.bv || 0) - (this.bob * 190 + (this.bv || 0) * 9) * dt; this.bob += this.bv * dt; const x = this.p.x + Math.cos(this.yaw) * this.v * dt, z = this.p.z - Math.sin(this.yaw) * this.v * dt, f = this.fear;
    this.lean = f * .035 * Math.sin(this.t * 34) + .012 * Math.sin(this.d * 1.6) * Math.min(1, this.v / 8); this.nod = f * .012 * Math.sin(this.t * 41) + .008 * Math.sin(this.d * 2.1) * Math.min(1, this.v / 8); this.set(x, z, this.yaw);
    if ((this.pT -= dt) < 0) { this.pT = this.v > 1 ? 3.4 / this.v : .5 / Math.max(.1, this.smoke); if (this.smoke > .05) this.puffs(1, .8); if (this.v > 1) { const n = S.near(this.p); fsfx('chuff', { ...n, v: n.v * .35 }); } }
    if (f > .3 && !((this.rT = (this.rT || 0) - dt) > 0)) { this.rT = .19; const n = S.near(this.p); if (n.v > .05) sfx('tick', { ...n, v: n.v * .35 * f }); }
    if ((this.bt -= dt) < 0) { this.bt = 1.6 + Math.random() * 3.4; this.bl = .14; } this.bl = Math.max(0, (this.bl || 0) - dt); let e = this.eyeOn; if (typeof e === 'function') e = e(); if (e) { const h = this.at(6.2, 5.6), y = clamp(turn(facing(h, e) - this.yaw), -1.1, 1.1), u = clamp(Math.atan2(e.y - h.y, Math.hypot(e.x - h.x, e.z - h.z)), -.7, .7); this.tx = -y * .42; this.ty = u * .55; } else this.tx = this.ty = 0; const k = 1 - Math.exp(-dt * 12); this.gx += (this.tx - this.gx) * k; this.gy += (this.ty - this.gy) * k; this.lk += ((this.bl > 0 ? 1.1 : this.lidK) - this.lk) * (1 - Math.exp(-dt * 26));
    this.faces(); if ((this.lT = (this.lT || 0) - dt) < 0) { this.lT = this.v ? .1 : .5; this.light(); for (const q of [this.eye, this.pup, this.lid]) q.light(); }
  }
  faces() { const m = this.b.m, s = (t, x, y, z, a) => { t.m.position.set(x, y, z).applyMatrix4(m.matrix); t.m.quaternion.copy(m.quaternion).multiply(Q.setFromEuler(E.set(0, 0, a))); }; s(this.eye, 6.0, 5.5, 0, 0); s(this.pup, 6.22, 5.5 + this.gy, this.gx, 0); this.lid.m.scale.y = clamp(this.lk, .02, 1.1); s(this.lid, 6.12, 5.5 + (1 - clamp(this.lk, 0, 1)) * .98 + .06, 0, 0); }
  show(v) { super.show(v); for (const q of [this.eye, this.pup, this.lid]) q.m.visible = v; }
  place(x, z, yaw, y) { this.todo = []; this.v = 0; this.want = yaw; this.yaw = yaw; if (y !== undefined) this.p.y = y; this.set(x, z, yaw); this.faces(); this.light(); return this; }
  dispose() { super.dispose(); for (const q of [this.eye, this.pup, this.lid]) q.dispose(); }
}
// what is hitched on, and follows exactly the way whoever pulls it has gone. lead: () => [place, yaw, how far behind its middle the hook is]
export class Row {
  constructor(S) { this.S = S; this.L = []; this.T = []; }
  hitch(w, lead) { this.lead = lead || this.lead; this.L.push(w); if (this.L.length === 1) this.fresh(); return this; }
  // straight out behind it
  fresh() { const [p, yaw] = this.lead(), c = Math.cos(yaw), s = Math.sin(yaw); this.T = Array.from({ length: 34 }, (_, i) => ({ x: p.x - c * (33 - i) * 1.5, z: p.z + s * (33 - i) * 1.5, y: p.y })); }
  drop() { const L = this.L; this.L = []; this.T = []; return L; }
  tick(dt) {
    if (!this.L.length || !dt) return; const [p, yaw, hook] = this.lead(), l = this.T[this.T.length - 1], m = Math.hypot(p.x - l.x, p.z - l.z); if (m > 30) this.fresh(); else if (m > .7) { this.T.push({ x: p.x, z: p.z, y: p.y }); if (this.T.length > 160) this.T.shift(); } const at = d => { let q = p, left = d; for (let i = this.T.length - 1; i >= 0; i--) { const t = this.T[i], e = Math.hypot(q.x - t.x, q.z - t.z); if (e >= left && e > 1e-6) { const k = left / e; return { x: lerp(q.x, t.x, k), z: lerp(q.z, t.z, k), y: lerp(q.y, t.y, k) }; } left -= e; q = t; } return q; };
    this.L.forEach((w, i) => { const d = hook + 5.4 + i * 10.6, a = at(d - 3.4), b = at(d + 3.4), x = (a.x + b.x) / 2, z = (a.z + b.z) / 2; w.d += Math.hypot(x - w.p.x, z - w.p.z); if (Math.abs(w.p.y - a.y) > 9) w.p.y = a.y; w.set(x, z, facing(b, a), a.y + 1); w.lean = .02 * Math.sin(w.d * .9 + i); w.lT = (w.lT || 0) - dt; if (w.lT < 0) { w.lT = .12; w.light(); } });
  }
}
