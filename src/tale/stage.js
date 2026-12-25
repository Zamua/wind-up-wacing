// The stage of a chapter: cars that act, a clown that is alive, a camera that can be told where to stand, and scenes.
import * as T from 'three'; import R from '@dimforge/rapier3d-compat'; import { Actor } from './actor.js'; import { Clown, HANDS } from './clown.js'; import { BASE, swing } from './puppet.js'; import { Act, Play, must, CAR, FACE, PUP, clamp, lerp, ease, turn } from './act.js'; import { under, curve } from './props.js'; import { tsfx } from './sound.js'; import { gsfx } from '../giftsound.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), PI = Math.PI, H = PI / 2; export { must, V, clamp, lerp, ease, turn };
// a place: { x, y, z, yaw }. yaw 0 looks along +x, a quarter turn along -z. rel: ahead, up, to its right
export const rel = (b, a, u, s) => { const c = Math.cos(b.yaw), n = Math.sin(b.yaw); return V(b.x + a * c + s * n, (b.y || 0) + u, b.z - a * n + s * c); }, facing = (a, b) => Math.atan2(-(b.z - a.z), b.x - a.x);
export const MOOD = {
  asleep: { up: 1.05, low: .75, brow: 0, glow: 0, core: .5, beam: 0, sq: .03, pitch: -.03, gy: -.2, gx: 0 }, awake: { up: .02, low: .10, brow: 0, glow: 1, core: .48, beam: 1, sq: 0, pitch: 0 }, cross: { up: .56, low: .32, brow: -.85, glow: 1.1, core: .42, beam: .8, sq: .03, pitch: -.02 }, lonely: { up: .42, low: 0, brow: .85, glow: .6, core: .48, beam: .5, sq: .04, pitch: -.02 },
  happy: { up: .02, low: .75, brow: 0, glow: 1.05, core: .5, beam: .9, sq: 0, pitch: .02 }, startled: { up: -.28, low: 0, brow: .2, glow: 1.1, core: .28, beam: 1, sq: -.05, pitch: .03 }, sly: { up: .55, low: .45, brow: 0, glow: .9, core: .45, beam: .8 }, tired: { up: .45, low: .05, brow: .5, glow: .42, core: .42, beam: .4, sq: .03, pitch: -.02 }, curious: { up: -.12, low: 0, brow: .15, glow: .95, core: .5, beam: 1 }, warm: { up: .10, low: .6, brow: .05, glow: .85, core: .5, beam: .7, sq: 0, pitch: 0 }, firm: { up: .28, low: .3, brow: -.65, glow: 1.1, core: .46, beam: 1 }, ashamed: { up: .45, low: .3, brow: .55, glow: .75, core: .45, beam: .6, sq: .03 },
};
const both = (o, m = {}) => { const q = {}; for (const k in o) { q['r' + k] = o[k]; q['l' + k] = (k === 'z' || k === 'b' ? -1 : 1) * o[k]; } return { ...q, ...m }; }, hn = n => HANDS.indexOf(n);
export const REST = both({ x: 1.9, y: 4.3, z: 1.9, a: -.9, b: -.2, g: 0, t: 0, h: 0 }, { cl: 0 });
export const POSE = {
  rest: { ...REST, up: 5.6, fx: .6, sx: 0, hp: -.2, hr: 0, smile: .5, mo: 0, brow: 0, bl: .2, lid: .14 },
  fold: { cl: 0, up: 6.1, fx: .4, sx: 0, rx: 1.95, ry: 4.4, rz: -.80, ra: .30, rb: 2.35, rt: 0, rg: 0, rh: hn('flat'), lx: 1.5, ly: 4.72, lz: .80, la: .30, lb: -2.35, lt: 0, lg: 0, lh: hn('flat'), smile: -.6, mo: 0, brow: -.8, bl: -.3, lid: .38, hr: 0 },
  palm: { ...REST, up: 5.9, fx: 1.2, sx: 0, hp: -.28, hr: .12, smile: -.1, mo: 0, brow: -.3, bl: .5, lid: .42, rx: 4.4, ry: 3.7, rz: 1.5, ra: .05, rb: .1, rt: PI, rh: hn('open'), lx: 1.6, ly: 4.0, lz: -2.6, la: -.9, lb: .5, lh: hn('fist') },
  wave: { ...REST, up: 6.3, fx: .7, sx: .2, hp: -.12, hr: .16, smile: 1, mo: .9, brow: .1, bl: .7, lid: .05, rx: 2.0, ry: 7.0, rz: 3.0, ra: 1.1, rb: -.2, rh: hn('open') },
  cheer: { cl: 0, ...both({ x: 1.9, y: 7.0, z: 2.9, a: 1.0, b: 0, h: 1, t: 0, g: 0 }), up: 6.7, fx: .7, sx: 0, hp: -.1, hr: 0, smile: 1, mo: 1.2, brow: .1, bl: .7, lid: .03 },
  clap: { ...both({ x: 3.6, y: 4.0, z: 1.1, a: .5, b: -.34, h: 5, t: 0, g: 0 }), cl: 1, up: 5.2, fx: 1.4, sx: 0, hp: -.15, smile: 1, mo: .8, bl: .5, brow: 0, lid: .06 },
  left: { ...REST, up: 5.9, fx: 1.2, sx: -.6, smile: .3, mo: 0, brow: .1, bl: .3, lid: .15, lx: 2.7, ly: 5.0, lz: -4.3, la: -.10, lb: 1.25, lh: hn('point') }, right: { ...REST, up: 5.9, fx: 1.2, sx: .6, smile: .3, mo: 0, brow: .1, bl: .3, lid: .15, rx: 2.7, ry: 5.0, rz: 4.3, ra: -.10, rb: -1.25, rh: hn('point') },
  ahead: { ...REST, up: 5.6, fx: 1.4, smile: .3, mo: 0, brow: .1, bl: .3, lid: .15, rx: 4.3, ry: 4.6, rz: 1.3, ra: -.05, rb: 0, rh: hn('point') }, sad: { ...REST, up: 5.0, fx: 1.5, hp: -.42, smile: -.55, mo: 0, brow: .9, bl: .3, lid: .25, hr: .08, gy: -.4 },
  chin: { ...REST, up: 5.6, fx: 1.0, hp: -.15, hr: .14, smile: -.05, mo: 0, brow: .25, bl: .5, lid: .22, rx: 1.75, ry: 5.55, rz: .55, ra: 1.0, rb: .9, rh: hn('fist') }, hush: { ...REST, up: 5.6, fx: 1.2, hp: -.1, smile: .1, mo: .2, brow: .4, bl: .6, lid: .1, rx: 2.35, ry: 6.0, rz: .25, ra: 1.5, rb: 0, rh: hn('point') },
  heart: { ...REST, up: 5.8, fx: .9, hp: -.2, hr: .12, smile: .8, mo: .1, brow: .45, bl: .3, lid: .4, rx: 1.45, ry: 4.6, rz: .3, ra: .35, rb: 1.5, rh: hn('flat') }, down: { cl: 0, show: 1, up: -2.6, fx: 0, sx: 0, ...both({ x: 1.0, y: -1.5, z: .8, a: -1.4, b: 0, h: 0, g: 0, t: 0 }), lid: 1, hp: -.1, hy: 0 },
};
// ---- the driver of a car that is not racing
export class Pilot {
  constructor(c) { this.c = c; this.done = true; }
  go(P, v = 15, o = {}) { const c = this.c, L = curve([[c.p.x, c.p.z], ...P], 1); this.P = L; this.i = 0; this.v = v; this.o = o; this.done = false; this.t = 0; let len = 0; for (let i = 1; i < L.length; i++) len += Math.hypot(L[i][0] - L[i - 1][0], L[i][1] - L[i - 1][1]); this.max = len / v * 2.2 + 3; return () => this.done; }
  halt() { this.done = true; }
  think(dt) {
    const c = this.c, I = c.input; I.drift = false; if (this.done) { I.steer = 0; I.brake = c.speed > 1.4 ? .8 : 0; I.gas = c.speed < -1.4 ? .6 : 0; return; } this.t += dt; const P = this.P, n = P.length, ahead = 3 + Math.max(0, c.speed) * .26; while (this.i < n - 1 && Math.hypot(P[this.i][0] - c.p.x, P[this.i][1] - c.p.z) < ahead) this.i++;
    const g = P[this.i], end = P[n - 1], left = Math.hypot(end[0] - c.p.x, end[1] - c.p.z), dx = g[0] - c.p.x, dz = g[1] - c.p.z, f = dx * c.f.x + dz * c.f.z, r = dx * c.r.x + dz * c.r.z, a = Math.atan2(r, f); if (this.i >= n - 1 && (left < 1.8 || f < 0 && left < 6) || this.t > this.max) { this.done = true; return; }
    let v = this.v * (1 - .55 * clamp(Math.abs(a) - .3, 0, 1)); if (!this.o.through) v = Math.min(v, 3.2 + Math.sqrt(Math.max(0, left - 1.2) * 22)); I.steer = clamp(a * 2.3, -1, 1); I.gas = c.speed < v ? 1 : 0; I.brake = c.speed > v * 1.2 + 1 ? .6 : 0;
  }
}
// ---- a clown in its box, somewhere in a room
export class Host {
  constructor(S, look, at, o = {}) { this.S = S; const s = S.sess; this.at = { ...at }; this.k = new Clown(S.core, look); this.a = new Act(PUP, { ...BASE, ...POSE.rest, show: 0, lidA: 0, fill: o.fill ?? .12, crank: 0, ox: 0, oz: 0, bt: 0, bs: 0 }); this.on = null; this.live = null; this.lt = 0; this.look = look; this.col = o.ghost ? null : s.w.fixed(R.ColliderDesc.cuboid(1.95, 1.9, 1.95).setTranslation(at.x, at.y + 1.9, at.z).setRotation({ x: 0, y: Math.sin(at.yaw / 2), z: 0, w: Math.cos(at.yaw / 2) }), 'prop'); this.tick(0); }
  move(at) { this.at = { ...at }; if (this.col) { this.col.setTranslation({ x: at.x, y: at.y + 1.9, z: at.z }); this.col.setRotation({ x: 0, y: Math.sin(at.yaw / 2), z: 0, w: Math.cos(at.yaw / 2) }); } this.tick(0); return this; }
  set(o) { this.a.set(o); return this; } pose(n, o) { this.live = this.cp = null; this.a.set({ ...POSE[n], ...o }); return this; } hands(r, l) { if (r) this.a.g.rh = hn(r); if (l) this.a.g.lh = hn(l); return this; }
  spot(a, s, yaw = 0) { const p = rel(this.at, a, 0, s); return { x: p.x, y: p.y, z: p.z, yaw: this.at.yaw + yaw }; }   // a place seen from the box
  get head() { return this.k.hc && this.a.v.show > .5 ? this.k.hc.clone().applyMatrix4(this.k.g.matrixWorld) : V(this.at.x, this.at.y + 4.5, this.at.z); }
  say(n, o = {}) { tsfx(n, { ...this.S.near(this.head), ...o }); } gsay(n, o = {}) { gsfx(n, { ...this.S.near(this.head), ...o }); }
  pop(o = {}) { this.a.snap({ ...POSE.down, up: -1.4 }); this.a.g.lidA = 1; this.a.d.lidA = 30; this.pose(o.pose || 'cheer'); this.a.hit({ up: 16, hp: 5, bt: -.8 }); this.gsay('pop', { v: .8 }); this.S.puff(rel(this.at, 0, 3.4, 0), 12, .9); }
  claps(n, k = 1) { this.pose('clap'); this.cp = { t: -.34, n, k }; return this; }   // n times, one every .3 s, the first after .34 s. At the end the hands stay together
  hide() { this.live = this.cp = null; this.a.set({ ...POSE.down, show: 1 }); this.a.in(.35, { lidA: 0 }).in(.8, a => { a.set({ show: 0 }); this.say('lid'); }); }
  away() { this.live = this.cp = null; this.a.snap({ ...POSE.down, show: 0, lidA: 0 }); }
  up_(n = 'rest', o) { this.cp = null; this.a.snap({ ...POSE.rest, ...POSE[n], show: 1, lidA: 1, ...o }); return this; }
  // what it does by itself while you drive about
  mood(m) { this.live = m; this.cp = null; this.lt = 0; }
  tick(dt) {
    const S = this.S, A = this.a, at = this.at; this.t = (this.t || 0) + dt;
    if (this.live && dt) { this.lt -= dt; const m = this.live, d = S.me ? Math.hypot(S.me.v.mid.x - at.x, S.me.v.mid.z - at.z) : 99, b = Math.sin(this.t * 1.7) * .06; if (m === 'fold') { if (this.lt < 0) { this.away_ = !this.away_; this.lt = this.away_ ? 2.6 + Math.random() * 2 : 1.4 + Math.random(); } A.set({ ...POSE.fold, up: 6.1 + b, hr: b }); this.on = this.away_ ? null : 'me'; if (this.away_) A.set({ hy: .75, hp: .12, gx: .5, gy: .2, bl: .6, lid: .66 }); } else if (m === 'friend') { this.on = 'me'; if (d < 46 && d > 8 && Math.sin(this.t * .7) > -.2) A.set({ ...POSE.wave, rb: Math.sin(this.t * 9) * .32 - .1, up: 6.3 + b * 2 }); else A.set({ ...POSE.rest, smile: .8, up: 5.6 + b }); } else if (m === 'palm') { this.on = 'me'; if (this.lt < 0) { this.lt = 1.3 + Math.random() * 1.6; A.hit({ ry: -4 }); } A.set({ ...POSE.palm, up: 5.9 + b }); } else if (m === 'aloof') { if (this.lt < 0) { this.away_ = !this.away_; this.lt = this.away_ ? 3.4 : .5; } this.on = null; A.set({ ...POSE.rest, up: 6.0 + b, smile: -.15, lid: this.away_ ? .7 : .4, hy: 1.0, hp: .16, hr: b, gx: this.away_ ? .4 : -.8, gy: .1, bl: .5 }); } else if (m === 'watch') { this.on = 'me'; A.set({ ...POSE.rest, smile: .1, up: 5.9 + b, bl: .4 }); } else if (m === 'cheer') { this.on = 'me'; A.set({ ...POSE.cheer, up: 6.6 + Math.abs(Math.sin(this.t * 5)) * .5, ry: 7 + Math.sin(this.t * 10) * .4, ly: 7 - Math.sin(this.t * 10) * .4 }); } else if (m === 'clap') { this.on = 'me'; if (!this.cp) { this.claps(1e9, .5); this.live = m; } } }
    if (this.cp && dt) { const c = this.cp, a = Math.floor(c.t / .3); c.t += dt; const b = Math.floor(c.t / .3); if (b > a && b >= 0) this.say('clap', { k: c.k }); A.set({ cq: c.t < 0 ? swing(clamp(1 + c.t / .34, .5, 1)) : b > a || b >= c.n - 1 ? 0 : swing(c.t / .3 - b) }); if (b >= c.n - 1) this.cp = null; }
    if (this.on) { const p = S.point(this.on); if (p) { const h = rel(at, A.v.fx, A.v.up + 1, A.v.sx), y = turn(facing(h, p) - at.yaw), l = Math.hypot(p.x - h.x, p.z - h.z), e = Math.atan2(p.y - h.y, l); A.set({ hy: clamp(y * .8, -1.05, 1.05), gx: clamp(y * .7, -.9, .9), hp: clamp(e * .8 - .02, -.62, .3), gy: clamp(e * 1.1, -.9, .6) }); } }
    const v = A.tick(dt), far = S.far && this.t > .5 ? S.far(at) : 0; this.k.g.visible = far < 2; if (far && (far > 1 || (this.nt = (this.nt | 0) + 1) % 4)) return;   // nobody looks, or only from far away: its soft body costs a millisecond
    this.k.act({ ...at, ...v, lid: A.blink && !(this.sleeps) ? 1 : v.lid, t: this.t }, S.sess.rv, 0);
  }
  dispose() { if (this.col) { try { this.S.sess.w.w.removeCollider(this.col, false); } catch { } } this.k.dispose(); }
}
// ---- somebody who is only there as an actor: a memory, a car far away
export class Shade {
  constructor(S, kind, at, o = {}) { this.S = S; this.v = new Actor(S.core, S.kit, kind, o.paint); this.a = new Act({ ...CAR, x: [0, 0], y: [0, 0], z: [0, 0], yaw: [0, 0] }, { ...FACE, ...MOOD.awake, ...at }); this.fade = o.fade ?? 1; this.fd = this.fade; this.key = 0; this.kv = 0; this.dist = 0; this.steer = 0; this.v.obj.traverse(q => { if (this.fade < 1) q.userData.nosh = 1; }); this.o = o; this.tick(0); }
  get mid() { return this.v.mid; }
  tick(dt) { const v = this.a.tick(dt), S = this.S; this.fade += (this.fd - this.fade) * (1 - Math.exp(-dt * 3)); this.key += this.kv * dt; const u = this.v; if (this.eye) { const p = S.point(this.eye); if (p) aim(this, p); } u.act({ ...v, y: v.y + (v.oy || 0), gp: v.gp || 0, gr: 0, steer: this.steer, dist: this.dist, key: this.keyAt ?? this.key, tail: .2, lamps: v.beam * (this.o.lamps ?? 1), up: this.a.blink ? 1 : v.up }, S.sess.rv); u.mat.uniforms.uFade.value = this.fade; u.fade = this.fade; if (this.o.shine) u.mat.uniforms.uFlash.value = this.o.shine; if (this.fade < 1) u.lamps *= .15; }
  // along a line on the floor, at an even pace
  *drive(P, d, o = {}) { const S = this.S, L = curve(P, .4), n = L.length - 1; let y = this.a.g.y; this.kv = 5; yield* S.tween(d, k => { const q = (o.ease === false ? k : ease(k)) * n, i = Math.min(n - 1, Math.floor(q)), f = q - i, x = lerp(L[i][0], L[i + 1][0], f), z = lerp(L[i][1], L[i + 1][1], f), g = under(S.sess.w, x, y + 1.6, z, 8); if (g !== null) y = g; const w = facing({ x: L[i][0], z: L[i][1] }, { x: L[Math.min(n, i + 3)][0], z: L[Math.min(n, i + 3)][1] }), old = this.a.v.yaw; this.dist = q * .4; this.steer = clamp(turn(w - old) * 3, -.6, .6); this.a.snap(); this.a.set({ x, z, y, yaw: old + turn(w - old) * .25 }); for (const p of ['x', 'y', 'z', 'yaw']) this.a.v[p] = this.a.g[p]; }, true); this.kv = 0; this.steer = 0; }
  dispose() { this.v.dispose(); }
}
const aim = (o, p) => { const v = o.v, d = p.clone().sub(v.mid), x = d.dot(v.f), y = d.dot(v.u), z = d.dot(v.r); o.a.set({ gx: clamp(Math.atan2(-z, x), -.95, .95), gy: clamp(Math.atan2(y, Math.hypot(x, z)), -.5, .8) }); };
export class Stage {
  constructor(core, kit) { this.core = core; this.kit = kit; this.play = new Play(); this.tws = []; this.hosts = []; this.shades = []; this.extra = []; this.sess = null; this.fade = 1; this.fadeTo = 0; this.fadeV = 4; }
  shade(kind, at, o) { const g = new Shade(this, kind, at, o); this.shades.push(g); return g; }
  actor(e) { const v = new Actor(this.core, this.kit, e.kind, e.paint); return v; }
  near(p) { return this.sess ? this.sess.near(p) : {}; }
  get me() { return this.sess && this.sess.me; }
  // where somebody is: 'me', a car, a clown, a point, or a function
  point(q) { if (!q) return null; if (typeof q === 'function') q = q(); if (q === 'me') q = this.me; if (!q) return null; if (q.isVector3) return q; if (q.head) return q.head; if (q.v && q.v.mid) return q.v.mid.clone().addScaledVector(q.v.f, 1).setY(q.v.mid.y + .3); return q; }
  dress(o) { o.a = new Act(CAR, { ...FACE, ...MOOD.awake }); o.pi = new Pilot(o.c); o.eye = null; }
  mood(o, n, x) { o.a.set({ ...MOOD[n], ...x }); return o; } sleep(o) { this.mood(o, 'asleep'); o.mum = true; o.eye = null; o.a.set({ gx: 0 }); } wake(o, n = 'awake') { o.mum = false; this.mood(o, n); o.a.hit({ bob: 1.3, pitch: .4 }); }
  hop(o, k = 1) { o.a.hit({ bob: 1.7 * k, pitch: .5 * k, sq: -.5 * k }); } honk(o, k = 1, long) { this.hop(o, k); tsfx('horn', { ...(o === this.me ? {} : this.near(o.v.mid)), kind: o.e ? o.e.kind : o.v.kind, v: (o === this.me ? .8 : this.near(o.v.mid).v * 1.2) * k, long }); }
  *shake(o) { for (let i = 0; i < 4; i++) { o.a.set({ gx: i % 2 ? .5 : -.5 }).hit({ roll: i % 2 ? 1.6 : -1.6 }); yield .13; } o.a.set({ gx: 0 }); } *nod(o) { for (let i = 0; i < 2; i++) { o.a.set({ gy: -.45 }).hit({ pitch: -.8 }); yield .16; o.a.set({ gy: .1 }); yield .18; } }
  // put a car somewhere at once. For behind a cut
  put(o, b, yaw) { const c = o.c, w = this.sess.w, y = under(w, b.x, (b.y || 0) + 2.5, b.z, 9) ?? (b.y || 0), a = yaw ?? b.yaw ?? 0; c.place({ x: b.x, y, z: b.z }, { x: Math.cos(a), y: 0, z: -Math.sin(a) }); c.ride = null; if (!w.roam && !c.roam) this.find_(c); o.p0 = V(c.p.x, c.p.y, c.p.z); o.p1 = o.p0.clone(); o.q0 = o.q1 = { ...c.q }; c.spots = null; c.ghost = 0; o.pi.halt(); o.v.pv.set(0, 0, 0); o.v.lean = [0, 0, 0]; o.v.lv = [0, 0, 0]; for (let i = 0; i < 4; i++) c.wheels[i].x = 0; this.sess.cam.init = false; o.v.pose(o.p0, o.q0, c, 0); if (this.sess.skids) for (let i = 0; i < 4; i++) this.sess.skids.lift(o.idx * 4 + i); return o; }
  find_(c) { const f = this.sess.w.track.find(c.p, -1); c.idx = f.i; c.s = c.prog = c.safe = f.s; c.lat = f.lat; c.w_ = f.w; c.cut = c.via = null; c.lost = c.out = c.offK = 0; }
  // carried by something: no wheels, no road, only where it is told to be
  carry(o, p, q) { const B = o.c.body; o.c.ride ||= { by: { drive: c => { B.setTranslation(o.at_.p, true); B.setRotation(o.at_.q, true); B.setLinvel({ x: 0, y: 0, z: 0 }, true); B.setAngvel({ x: 0, y: 0, z: 0 }, true); c.read(); c.speed = 0; } } }; o.at_ = { p, q }; }
  go(o, P, v, q) { return o.pi.go(P.map(p => p.isVector3 || p.x !== undefined ? [p.x, p.z] : p), v, q); }
  // turn on the spot, as toys do when somebody picks them up a little
  *spin(o, yaw, d = .5) { const c = o.c, y0 = Math.atan2(-c.f.z, c.f.x), dy = turn(yaw - y0), p = { ...c.p }; this.hop(o, .5); yield* this.tween(d, k => { const a = y0 + dy * ease(k); c.body.setRotation({ x: 0, y: Math.sin(a / 2), z: 0, w: Math.cos(a / 2) }, true); c.body.setTranslation({ x: p.x, y: p.y + Math.sin(k * PI) * .25, z: p.z }, true); c.body.setAngvel({ x: 0, y: 0, z: 0 }, true); c.body.setLinvel({ x: 0, y: 0, z: 0 }, true); }, true); }
  // ---- time
  tween(d, f, end) { const t = { t: 0, d, f }; this.tws.push(t); return (function* () { yield () => t.t >= t.d; })(); }
  settle() { for (const t of this.tws.splice(0)) t.f(1); }
  // ---- the camera. b: a place or a function that gives one; e, a: [ahead, up, right] from there; with e2/a2/f2 it glides there in d seconds
  cam(b, e, a, f = 38, o = {}) { this.sh = { b, e, a, f, t: 0, d: 4, ease: 'io', ...o }; if (this.sess) this.sess.shot = (dt, C, K) => this.look(dt, C, K); }
  look(dt, C, K) {
    const s = this.sh, b = typeof s.b === 'function' ? s.b() : s.b, k0 = clamp((s.t += dt) / s.d, 0, 1), k = s.ease === 'l' ? k0 : s.ease === 'o' ? 1 - (1 - k0) ** 3 : ease(k0), m = (p, q) => q ? p.map((v, i) => lerp(v, q[i], k)) : p, E = rel(b, ...m(s.e, s.e2)), A = s.at ? this.point(s.at).clone() : rel(b, ...m(s.a, s.a2)), sw = .016 * E.distanceTo(A) / 12, t = this.sess.t; if (s.smooth) { if (!s.S) { s.S = E.clone(); s.Q = A.clone(); } const q = 1 - Math.exp(-dt * s.smooth); s.S.lerp(E, q); s.Q.lerp(A, q); E.copy(s.S); A.copy(s.Q); } E.x += Math.sin(t * .9) * sw; E.y += Math.sin(t * 1.27 + 1) * sw;
    const base = this.sess.way ? -40 : (this.sess.J.meta.base || 0) + .35; if (E.y < base) E.y = base; C.position.copy(E); C.up.set(0, 1, 0); C.lookAt(A); const f = lerp(s.f, s.f2 ?? s.f, k); C.fov = C.aspect < 1.72 ? Math.min(100, 2 * Math.atan(Math.tan(f * PI / 360) * 1.72 / C.aspect) * 180 / PI) : f; C.updateProjectionMatrix(); C.updateMatrixWorld(); K.foc = s.foc || E.distanceTo(A); K.f = C.fov;
  }
  free() { this.sh = null; if (this.sess) { this.sess.shot = null; this.sess.cam.init = false; } }
  *black(d = .35) { this.fadeTo = 1; this.fadeV = 1 / d; yield () => this.fade > .98; this.fade = 1; } *light(d = .45) { this.fadeTo = 0; this.fadeV = 1 / d; yield d * .6; }
  puff(p, n = 10, k = 1) { const D = this.sess.dust, l = this.sess.rv.light(p, 0, this.sess.six)[2]; for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, v = (1 + Math.random() * 2.4) * k; D.add(p.x, p.y, p.z, Math.cos(a) * v, .6 + Math.random() * k, Math.sin(a) * v, .28 * k, .9, [.6 * (l.x + .03), .58 * (l.y + .03), .55 * (l.z + .03)], .34, 0, 2.2); } }
  glint(p, c = [1.2, 3.4, 2.8], n = 3) { const D = this.sess.dust; for (let i = 0; i < n; i++) D.add(p.x + (Math.random() - .5) * 1.6, p.y + .2 + Math.random() * .6, p.z + (Math.random() - .5) * 1.6, (Math.random() - .5) * .5, .9 + Math.random() * 1.1, (Math.random() - .5) * .5, .07, 1.5, c, .9, 0, .1); }
  // ---- one picture
  tick(dt) { this.play.tick(dt); for (const t of [...this.tws]) { t.t += dt; t.f(Math.min(1, t.t / t.d)); if (t.t >= t.d) this.tws = this.tws.filter(q => q !== t); } const d = this.fadeTo - this.fade; this.fade += Math.sign(d) * Math.min(Math.abs(d), this.fadeV * dt); if (!this.sess) return; for (const h of this.hosts) h.tick(dt); for (const s of this.shades) s.tick(dt); this.shades = this.shades.filter(s => s.fade > .02 || (s.dispose(), false)); }
  face(o, dt) { if (!o.a) return; const p = this.point(o.eye); if (p) aim(o, p); const v = o.a.tick(dt); o.v.wear(v, o.a.blink, this.sess.t); o.v.lamps *= this.mode === 'race' ? 1 : (this.mode === 'roam' ? .34 : .2) * this.shield(o); if (o.keyAt !== undefined) o.v.turnKey(o.keyAt); }
  shield(o) { let k = 1; for (const h of this.hosts) { const m = o.v.mid, dx = h.at.x - m.x, dz = h.at.z - m.z, d = Math.hypot(dx, dz); if (d < 34 && (dx * o.v.f.x + dz * o.v.f.z) / d > .5) k = Math.min(k, lerp(.10, 1, clamp((d - 13) / 21, 0, 1))); } return k; }   // nobody shines a clown in the face
  lights(L) { return [...L, ...this.shades.filter(s => s.fade > .8).map(s => s.v)]; }
  clear() { this.play.stop(); this.tws = []; for (const h of this.hosts) h.dispose(); for (const s of this.shades) s.dispose(); for (const e of this.extra) e.dispose(); this.hosts = []; this.shades = []; this.extra = []; this.sh = null; if (this.sess) { const s = this.sess; this.sess = null; s.dispose(); } }
  // ---- what a clown does best. The car stands five in front of it with its back to the box; the hand comes down on the key
  *wind(h, o, turns, lamps, q = {}) {
    const A = h.a, z = q.z ?? 1.5, per = q.per ?? .62, d = q.d ?? .36, X = 4.58, Y = 1.81; h.live = null; h.on = null; const back = o.v.keyA; o.keyAt = -H; A.set({ ...POSE.rest, up: 5.5, fx: 1.9, sx: .3 * Math.sign(z), hy: -.10 * Math.sign(z), hp: -.38, gx: -.2 * Math.sign(z), gy: -.6, smile: q.smile ?? .7, brow: q.brow ?? -.2, bl: .1, lid: .2, rx: X, ry: Y + .95, rz: z, ra: -H, rb: 0, rt: PI, rh: 0 }); yield .55; let on = 0;
    for (let i = 0; i < turns; i++) { A.set({ rh: hn('grip'), ry: Y, rg: 1 }); yield .13; for (let j = 0; j < 5; j++) h.say('click', { k: (i + j / 5) / turns, at: d * (.1 + .19 * j), v: .8 }); o.a.hit({ sq: .5, roll: .6 }); A.hit({ up: -2.2, hr: .7 }); yield* this.tween(d, k => { const f = -H + PI * ease(k); A.g.rt = H - f; o.keyAt = f; }); while (lamps && on < lamps.length && (i + 1) / turns >= (on + 1) / lamps.length - .01) lamps[on++](); if (i < turns - 1) { A.set({ rh: 0, ry: Y + .42, rg: .8 }); yield* this.tween(Math.max(.05, per - d - .13), k => { A.g.rt = H - (H - PI * ease(k)); }); o.keyAt = -H; } }
    A.set({ rh: hn('open'), ...{ rx: 2.4, ry: 5.6, rz: 2.6, ra: .7, rb: 0, rt: 0, rg: 0 }, fx: .9, up: 6.2, mo: .6, smile: q.smile ?? .8 }); o.keyAt = undefined; o.v.keyA = back; yield .3;
  }
}
