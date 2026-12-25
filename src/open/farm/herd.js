// Who lives here: sheep who go where the others go, hens who have an opinion, and a cow who has to know what everything tastes like. Bones from bake/flock.py; here is what they do with them.
import { Soft, V, clamp, lerp, PI, turn, T } from '../soft.js'; import R from '@dimforge/rapier3d-compat'; import { fsfx } from './sound.js';
const A4 = [['foreR', 0], ['hindL', .12], ['foreL', .5], ['hindR', .62]], S_ = { hy: [2.2, .7], hp: [2.4, .6], hr: [2.2, .6], jaw: [6, .8], bob: [3.4, .3], sq: [4, .35], ear: [3, .3], tail: [2.4, .2], lie: [1.6, .9], tong: [4, .55], sp: [4.5, .5], sit: [2.2, .8], up: [3, .5] }, B_ = Object.fromEntries(Object.keys(S_).map(k => [k, 0]));
class Beast4 extends Soft {
  constructor(S, shape, at, o) { super(S.core, S.sess.rv, shape, S.sess.w, at, S_, B_, o); this.S = S; this.ph = Math.random() * 6; this.K = 1; this.act(0); }
  // legs like a pair of scissors, one after the other. st: how long a step is
  legs(dt, st) { this.ph += this.v * dt / st * PI * 2; const am = clamp(this.v / 9, 0, 1) * .42; for (const [n, o] of A4) { const a = Math.sin(this.ph + o * PI * 2) * am; this.hang(n, 'body', 0, a - this.a.v.lie * (n[0] === 'f' ? -1.3 : 1.3)); } }
  voice(n, k = 1) { const q = this.S.near(this.p); fsfx(n, { ...q, v: q.v * .8, k }); }
}
export class Sheep extends Beast4 {
  constructor(S, shape, at) { super(S, shape, at, { lift: 22, R: 40, dark: .6 }); this.high = 14; this.quick = 6; this.nT = Math.random() * 3; this.k_ = .92 + Math.random() * .14; this.b_ = S.sess.w.w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(at.x, -60, at.z)); S.sess.w.w.createCollider(R.ColliderDesc.cylinder(18, 11).setFriction(.2).setCollisionGroups((4 << 16) | 2), this.b_); this.solid(true); }
  solid(now) { const p = { x: this.p.x, y: this.on ? this.p.y + 20 : -60, z: this.p.z }; if (now) this.b_.setTranslation(p, true); this.b_.setNextKinematicTranslation(p); }
  baa(k = 1) { this.voice('baa', k / this.k_); this.a.set({ jaw: 1, hp: .25 }).in(.5, { jaw: 0, hp: 0 }); }
  hop() { this.a.hit({ bob: 26, sq: 1 }); }
  act(dt) {
    this.walk(dt, 5, 5); const a = this.a, v = a.tick(dt), b = this.b, w = Math.abs(Math.sin(this.ph)) * clamp(this.v / 20, 0, 1) * 1.6; if (dt && this.v < 1 && !this.eyes && (this.nT -= dt) < 0) { this.nT = 1.2 + Math.random() * 4; const r = Math.random(); r < .45 ? a.set({ hp: -.85, hy: 0 }) : a.set({ hy: (Math.random() - .5) * 1.4, hp: (Math.random() - .5) * .3 }); if (r > .92) this.baa(); if (r > .7) a.hit({ tail: 16, ear: 6 }); } if (this.v > 6) a.set({ hp: .1, hy: 0 });
    const graze = v.hp < -.5 && this.v < 1 ? Math.sin(this.t * 9) * .5 + .5 : 0; this.t += dt; b.body.p.copy(b.body.r).setY(b.body.r.y + v.bob + w - v.lie * 14); b.body.q.setFromEuler(new T.Euler(Math.sin(this.ph) * .03 * clamp(this.v / 12, 0, 1), 0, Math.cos(this.ph * 2) * .02, 'YZX')); b.body.s.set(1, 1 + v.sq * .05, 1); const dn = Math.min(0, v.hp);
    this.hang('neck', 'body', v.hy * .45, v.hp * .55 + dn * .35); this.hang('head', 'neck', v.hy * .55, v.hp * .45 + dn * .12, v.hr); this.hang('jaw', 'head', graze * .1, -(v.jaw * .45 + graze * .22)); this.hang('tail', 'body', v.tail * .4); for (const [n, s] of [['R', -1], ['L', 1]]) { this.hang('ear' + n, 'head', 0, 0, s * (v.ear * .3 + Math.sin(this.t * .7 + s) * .06)); const e = this.hang('eye' + n, 'head'); e.s.setScalar(a.blink ? .2 : 1); } this.legs(dt, 26); this.put(this.p.x, this.p.y, this.p.z, this.dir, [25, 15, 0, 0]); if (dt) this.solid();
  }
  dispose() { super.dispose(); try { this.S.sess.w.w.removeRigidBody(this.b_); } catch { } }
}
export class Hen extends Beast4 {
  constructor(S, shape, at) { super(S, shape, at, { lift: 12, R: 20, dark: .5 }); this.quick = 9; this.nT = Math.random(); }
  cluck(n = 3, long) { this.a.set({ jaw: 1 }).hit({ bob: 5, ear: 1 }); const q = this.S.near(this.p); fsfx('cluck', { ...q, v: q.v * .8, n, long }); }
  flap(d = .9) { this.a.set({ sp: 1 }).in(d, { sp: 0 }); this.fl = d; const D = this.S.sess.dust; for (let i = 0; i < 7; i++) D.add(this.p.x + (Math.random() - .5) * 9, this.p.y + 10 + Math.random() * 8, this.p.z + (Math.random() - .5) * 9, (Math.random() - .5) * 9, 3 + Math.random() * 7, (Math.random() - .5) * 9, .45, 1.8, [.86, .52, .3], .9, 1.6, .9); }
  act(dt) {
    if (this.fly) { const f = this.fly; f.t = Math.min(1, f.t + dt / f.d); const k = f.t; this.p.lerpVectors(f.a, f.b, k); this.p.y += Math.sin(k * PI) * f.h; this.dir = this.want = f.yaw; if (k >= 1) { this.fly = null; this.stood = 0; this.a.set({ sp: 0 }).hit({ bob: -8 }); f.then && f.then(); } } else if (!this.held) this.walk(dt, 2, 8); this.t += dt; const a = this.a, v = a.tick(dt), b = this.b, go = clamp(this.v / 10, 0, 1); this.ph += this.v * dt / 9 * PI * 2; const nod = Math.sin(this.ph * 2) * go * .22;
    if (dt && !go && !this.eyes && (this.nT -= dt) < 0) { this.nT = .4 + Math.random() * 1.6; const r = Math.random(); if (r < .4 && v.sit < .4) { a.set({ hp: -1.5 }).in(.16, { hp: -1.1 }).in(.3, { hp: -1.5 }).in(.5, { hp: 0 }); } else a.set({ hy: (Math.random() - .5) * 2, hp: Math.random() * .3, hr: (Math.random() - .5) * .8 }); }
    const pk = clamp(-v.hp, 0, 1.5) / 1.5, fl = v.sp > .3 || this.fly ? Math.sin(this.t * 44) : 0; b.body.p.copy(b.body.r).setY(b.body.r.y + v.bob * .4 - v.sit * 5.6 + go * Math.abs(Math.sin(this.ph)) * .5); b.body.q.setFromEuler(new T.Euler(Math.sin(this.ph) * .08 * go, 0, -pk * .5 + v.up * .3, 'YZX')); b.body.s.set(1, 1 - v.sit * .05, 1 + v.sit * .1);
    this.hang('neck', 'body', v.hy * .4, -pk * .95 + nod); this.hang('head', 'neck', v.hy * .6, -pk * .55 - nod + Math.max(0, v.hp), v.hr); this.hang('tail', 'body', v.tail * .3, go * .1); for (const [n, s] of [['R', -1], ['L', 1]]) { this.hang('wing' + n, 'body', s * v.sp * .5, 0, -s * v.sp * (1.0 + fl * .8)); const l = Math.sin(this.ph + (s > 0 ? PI : 0)) * .7 * go; const g = this.hang('leg' + n, 'body', 0, l - pk * -.5 + (this.fly ? -.9 : 0)); g.s.set(1, 1 - v.sit * .75, 1); this.hang('foot' + n, 'leg' + n, 0, -l + pk * -.0); const e = this.hang('eye' + n, 'head'); e.s.setScalar(a.blink ? .15 : 1); } this.put(this.p.x, this.p.y, this.p.z, this.dir, [10, 8, 0, 0]);
  }
  // up and over, with a great deal of noise
  over(to, d = .8, h = 14, then) { const b = V(to.x, to.y, to.z); this.held = false; this.todo = []; this.fly = { a: this.p.clone(), b, t: 0, d, h, yaw: Math.atan2(-(b.z - this.p.z), b.x - this.p.x), then }; this.a.set({ sit: 0, sp: 1 }); this.flap(d); this.cluck(4, 1); return this; }
}
export class Cow extends Beast4 {
  constructor(S, shape, at) { super(S, shape, at, { lift: 40, R: 80, dark: .65 }); this.quick = 2.2; this.nT = 2; }
  moo() { this.voice('moo', .95 + Math.random() * .1); this.a.set({ jaw: .7, hp: .35 }).in(1.1, { jaw: 0, hp: 0 }); }
  lick() { this.a.set({ tong: 1, jaw: .6 }).in(.75, { tong: 0 }).in(1.0, { jaw: 0 }); this.lT = 1; }
  get mouth() { return this.at('tong2', V(5, 0, 0)); }
  act(dt) {
    this.walk(dt, 9, 2.4); this.t += dt; const a = this.a, v = a.tick(dt), b = this.b, go = clamp(this.v / 10, 0, 1), dn = Math.min(0, v.hp); this.ph += this.v * dt / 62 * PI * 2; this.lT = Math.max(0, (this.lT || 0) - dt);
    if (dt && !go && !this.eyes && (this.nT -= dt) < 0) { this.nT = 2.5 + Math.random() * 5; const r = Math.random(); r < .5 ? a.set({ hp: -1.15, hy: (Math.random() - .5) * .4 }) : a.set({ hp: 0, hy: (Math.random() - .5) * 1.2 }); if (r > .93) this.moo(); } const ch = !go && v.tong < .1 ? Math.sin(this.t * 5.2) : 0;
    b.body.p.copy(b.body.r).setY(b.body.r.y + Math.sin(this.t * 1.6) * .3 + Math.abs(Math.sin(this.ph)) * go * 1.2 + v.bob); b.body.q.setFromEuler(new T.Euler(Math.sin(this.ph) * .025 * go, 0, 0, 'YZX')); this.hang('neck', 'body', v.hy * .45, v.hp * .62 + dn * .25 + Math.sin(this.ph * 2) * .04 * go); this.hang('head', 'neck', v.hy * .5, v.hp * .38 + dn * .02, v.hr); this.hang('jaw', 'head', ch * .06, -(v.jaw * .34 + Math.max(0, ch) * .07));
    const tg = clamp(v.tong, 0, 1.2), sw = this.lT > 0 ? Math.sin(this.lT * 7) : 0, t1 = this.hang('tongue', 'jaw', sw * .3 * tg, -.10 + tg * .15); t1.s.set(.55 + tg * .9, 1, 1); t1.p.y -= .6; const t2 = this.hang('tong2', 'tongue', sw * .4 * tg, tg * .7); t2.s.set(.4 + tg * .9, 1, 1);
    this.hang('tail', 'body', Math.sin(this.t * 1.1) * .25 + v.tail * .4, 0, Math.sin(this.t * 1.9) * .08); this.hang('tuft', 'tail', Math.sin(this.t * 1.1 - .7) * .5, 0); for (const [n, s] of [['R', -1], ['L', 1]]) { this.hang('ear' + n, 'head', s * Math.max(0, Math.sin(this.t * .8 + s) - .86) * 3, 0, 0); const e = this.hang('eye' + n, 'head'); e.s.setScalar(a.blink ? .2 : 1); }
    for (const [n, o] of A4) { const q = this.ph + o * PI * 2, c = Math.sin(q) * .3 * go, k = Math.max(0, Math.cos(q)) * .55 * go, h = n[0] === 'f'; this.hang(n, 'body', 0, c); this.hang(n.slice(0, 4) + 'S' + n[4], n, 0, h ? -k : -k * .8 - c * .3); } this.put(this.p.x, this.p.y, this.p.z, this.dir, [50, 24, 0, 0]);
  }
}
// The flock. It stands where it is most in the way, and runs from whoever comes near: into the pen, if one comes from the right side
export class Flock {
  constructor(S, shape, pen, home, done) { this.S = S; this.pen = pen; this.L = home.map(([x, y, yaw]) => new Sheep(S, shape, { x, y: S.ground(x, -y), z: -y, yaw })); this.done = done; this.t = 0; this.n = 0; if (done) this.inside(); }
  inside() { const [x0, , y0, y1] = this.pen; this.done = true; this.L.forEach((s, i) => { const x = x0 + 40 + (i % 3) * 32, y = y0 + 32 + (i / 3 | 0) * 46 + (i % 2) * 6; s.place({ x, y: this.S.ground(x, -y), z: -y }, (i * 1.7) % 6); s.act(0); s.solid(true); s.out = false; }); }
  in(s) { const [x0, x1, y0, y1] = this.pen; return s.p.x > x0 + 13 && s.p.x < x1 && -s.p.z > y0 && -s.p.z < y1; }
  // the horn: everybody jumps
  scare(p) { for (const s of this.L) { const d = Math.hypot(p.x - s.p.x, p.z - s.p.z); if (d < 95 && !s.held) { s.fr = 1.1; s.hop(); if (Math.random() < .5) s.baa(1.1); } } }
  tick(dt, me) {
    for (const s of this.L) { if (!s.held) this.mind(s, dt, me); s.act(dt); } if (!dt || this.done) return false; const n = this.L.filter(s => this.in(s)).length; if (n > this.n) this.ding = true; this.n = n; return n === this.L.length;
  }
  mind(s, dt, me) {
    if (!dt) return; const [x0, x1, y0, y1] = this.pen, my = (y0 + 22 + y1 - 34) / 2, d = Math.hypot(me.x - s.p.x, me.z - s.p.z), inn = this.in(s); s.fr = Math.max(0, (s.fr || 0) - dt); let vx = 0, vz = 0; const add = (x, z, k) => { const l = Math.hypot(x, z) || 1; vx += x / l * k; vz += z / l * k; }, near = clamp(1 - d / (s.fr ? 95 : 46), 0, 1);
    for (const o of this.L) if (o !== s) { const x = s.p.x - o.p.x, z = s.p.z - o.p.z, l = Math.hypot(x, z); if (l < 36) add(x, z, (1 - l / 36) * 1.5); }
    if (inn || this.done) { if (s.p.x < x0 + 28) vx += .8; if (s.p.x > x1 - 30) vx -= .8; if (-s.p.z < y0 + 20) vz -= .8; if (-s.p.z > y1 - 20) vz += .8; if (near > .3 && !this.done) add(1, 0, .3); }
    else { if (near > 0) { this.t += dt / 6; const gx = s.p.x < x0 - 6 ? x0 - 2 : x0 + 40, gz = -my, k = .45 + Math.min(.9, this.t / 50) + (s.p.x > x0 - 30 && Math.abs(s.p.z + my) < 34 ? 1 : 0); add(s.p.x - me.x, s.p.z - me.z, near * 1.6); add(gx - s.p.x, gz - s.p.z, near * k * 1.3); if (s.p.x > x0 - 16 && Math.abs(s.p.z + my) > 22) add(-.6, -my - s.p.z, 1.2); if (Math.random() < dt * .5) s.baa(1.05); }
      else { const f = this.L.find(o => o !== s && this.in(o)); if (f && this.t > 8) add(x0 + 30 - s.p.x, (Math.abs(s.p.z + my) > 24 && s.p.x > x0 - 20 ? 0 : -my - s.p.z), .22); } if (s.p.x < 1560) vx += .8; if (-s.p.z < -2205) vz -= 1; if (-s.p.z > -1960) vz += .8; }
    const l = Math.hypot(vx, vz); if (l > .14) s.go([{ x: s.p.x + vx / l * 26, z: s.p.z + vz / l * 26 }], clamp(l * 24, 5, s.fr ? 50 : 34)); else if (s.busy && l < .06) s.stop();
  }
  dispose() { for (const s of this.L) s.dispose(); }
}
