// People. From down here they are mostly shoes. They walk from one end of the pavement to the other, stand and look at things, or sit at a table and shuffle their feet. None of them looks where it steps.
import { Body, V, lerp, clamp, PI, turn, sm, elbow, aim, rot, T } from '../beast.js'; import { Act } from '../../tale/act.js'; import { sfx } from '../../audio.js'; import { qsfx } from './sound.js';
const SP = { hy: [1.5, .8], cp: [1.6, .8], hp: [2.2, .7], hd: [2.2, .7], go: [1.6, .95], rx: [2, .75], ry: [2, .75], rz: [2, .75], reach: [2.4, .8], lx: [2, .75], ly: [2, .75], lz: [2, .75], lift: [2.4, .8], hx: [1.5, .8], ff: [3, .6], tw: [1.5, .8] }, BASE = { hy: 0, cp: .04, hp: -.12, hd: 0, go: 0, rx: 6, ry: 44, rz: 11, reach: 0, lx: 6, ly: 44, lz: -11, lift: 0, hx: 0, ff: 0, tw: 0 };
const AX = V(1, 0, 0), EU = new T.Euler(), PAIRS = [['armR', 'foreR'], ['foreR', 'handR'], ['armL', 'foreL'], ['foreL', 'handL'], ['thighR', 'shinR'], ['shinR', 'footR'], ['thighL', 'shinL'], ['shinL', 'footL']], SEAT = 34.5;
const lin = h => { const c = new T.Color(h); return [c.r, c.g, c.b]; };
// the same body in other clothes: every point goes from the colour it is nearest to over to the new one
export function dye(shape, map) {
  const G = shape.G.clone(), C = shape.G.attributes.col, A = new Float32Array(C.array), L = Object.entries(map).map(([a, b]) => [lin(a), lin(b)]); for (let i = 0; i < A.length; i += 3) { let r = A[i], g = A[i + 1], b = A[i + 2]; for (const [p, q] of L) { const d = (A[i] - p[0]) ** 2 + (A[i + 1] - p[1]) ** 2 + (A[i + 2] - p[2]) ** 2, s = p[0] + p[1] + p[2], w = Math.exp(-d / (.004 + s * s * .012)); r += (q[0] - p[0]) * w; g += (q[1] - p[1]) * w; b += (q[2] - p[2]) * w; } A[i] = Math.max(0, r); A[i + 1] = Math.max(0, g); A[i + 2] = Math.max(0, b); } G.setAttribute('col', new T.BufferAttribute(A, 3)); return { G, B: shape.B, own: true };
}
export class Person extends Body {
  // at: { x, y, z, yaw }; o: { k: how tall, v: how fast, step: how long a step is, heel, bag, sit }
  constructor(S, shape, at, o = {}) {
    super(S.core, S.sess.rv, shape, { lift: 46, dark: .5 }); this.S = S; this.G = [shape.G, o.far ? o.far.G : shape.G]; this.own = o.far && o.far.own ? o.far.G : null; this.o = o; this.K = o.k ?? 1; this.g.scale.setScalar(this.K); this.shape = shape; this.a = new Act(SP, BASE); this.p = V(at.x, at.y ?? 6, at.z); this.dir = this.want = at.yaw || 0; this.ph = Math.random(); this.v = o.v || 52; this.stepL = o.step || 62; this.t = Math.random() * 20; const r = n => this.b[n].r; this.L = { a: r('armR').distanceTo(r('foreR')), f: r('foreR').distanceTo(r('handR')), t: r('thighR').distanceTo(r('shinR')), s: r('shinR').distanceTo(r('footR')) }; this.D = Object.fromEntries(PAIRS.map(([a, b]) => [a, r(b).clone().sub(r(a)).normalize()]));
    this.sit = !!o.sit; this.ft = [V(16, 3.6, 5), V(13, 3.6, -5)]; this.fg = this.ft.map(f => f.clone()); this.fT = 2 + Math.random() * 5; this.stopT = 0; this.b.bag.s.setScalar(o.bag ? 1 : .001); this.far = 0; if (this.sit) this.a.snap({ hp: -.35, ry: 50, rx: 15, rz: 6, reach: 1, ly: 50, lx: 15, lz: -7, lift: 1 }); this.act(0);
  }
  at(n, off) { const b = this.b[n], o = (off ? off.clone().applyQuaternion(b.q) : V()).add(b.p).multiplyScalar(this.K); return o.applyEuler(EU.set(0, this.yaw, 0)).add(this.g.position); }
  into(p) { return super.into(p).divideScalar(this.K); }
  get face() { return this.at('head', V(5, 3, 0)); } hand(s = 'R') { return this.at('hand' + s, V(.6, -3.4, 0)); }
  set(o) { this.a.set(o); return this; }
  // a way to go, over and over: [x, z, seconds to stand there, which way to look, what to do] ; wait: a function that says whether one may go on from here
  walk(P, i = 0) { this.R = P; this.i = i; return this; }
  halt(s = 1) { this.stopT = Math.max(this.stopT, s); return this; }
  look(p) { const h = this.at('head'), y = turn(Math.atan2(-(p.z - h.z), p.x - h.x) - this.dir); this.a.set({ hd: clamp(y, -1.1, 1.1), hp: clamp(Math.atan2(p.y - h.y, Math.hypot(p.x - h.x, p.z - h.z)), -1.15, .5) }); return this; }
  grab(p, s = 'R') { const q = this.into(p); this.a.set(s === 'R' ? { rx: q.x, ry: q.y, rz: q.z, reach: 1 } : { lx: q.x, ly: q.y, lz: q.z, lift: 1 }); return this; }
  tick(dt) {
    this.t += dt; if (this.sit) { if ((this.fT -= dt) < 0) { this.fT = 2.6 + Math.random() * 6; const i = Math.random() < .5 ? 0 : 1, w = this.o.reach ?? 20; this.fg[i].set(6 + Math.random() * w, 3.6, (i ? -1 : 1) * (3.6 + Math.random() * 6)); if (Math.random() < .25) this.a.hit({ ff: 6 }); } return; }
    if (this.stopT > 0) { this.stopT -= dt; this.a.set({ go: 0 }); return; } const g = this.R && this.R[this.i]; if (!g) { this.a.set({ go: 0 }); return; } const dx = g[0] - this.p.x, dz = g[1] - this.p.z, d = Math.hypot(dx, dz);
    if (g.wait && d < 9 && !g.wait()) { this.a.set({ go: 0 }); if (g[3] !== undefined) this.want = g[3]; return; }
    if (d < 9) { this.i++; if (this.i >= this.R.length) { this.i = 0; const h = this.R[0]; this.p.x = h[0]; this.p.z = h[1]; this.i = 1; this.gone && this.gone(); } if (g[2]) { this.stopT = g[2]; if (g[3] !== undefined) this.want = g[3]; g[4] && g[4](this); } return; }
    this.a.set({ go: 1 }); this.want = Math.atan2(-dz, dx); const w = turn(this.want - this.dir), k = this.a.v.go * clamp(1.25 - Math.abs(w), .15, 1), v = this.v * k; this.p.x += Math.cos(this.dir) * v * dt; this.p.z -= Math.sin(this.dir) * v * dt; if (g.y !== undefined) this.p.y += clamp(g.y - this.p.y, -14 * dt, 14 * dt); const q = Math.floor(this.ph * 2); this.ph += v * dt / this.stepL; if (Math.floor(this.ph * 2) !== q) this.tread();
  }
  tread() { const S = this.S, q = S.sess.me.v.mid, d = Math.hypot(q.x - this.p.x, q.z - this.p.z), k = clamp(1.2 - d / 190, 0, 1) * (Math.abs(q.y - this.p.y) < 60 ? 1 : .3); if (!k) return; qsfx(this.o.heel ? 'heel' : 'step', { ...S.near(this.p), v: .08 + .5 * k * k }); if (S.mode !== 'scene') S.sess.shake = Math.max(S.sess.shake || 0, k * k * .32); if (d < 40) S.puff(this.p.clone(), 3, .5); }
  act(dt) {
    const S = this.S, far = S.far && S.mode !== 'scene' ? S.far({ x: this.p.x, y: this.p.y + 40, z: this.p.z }, 60) : 0; this.g.visible = far < 2 && !this.off; if (this.g.visible) { const c = S.sess.cam.p, d = Math.hypot(c.x - this.p.x, c.z - this.p.z); this.m.geometry = this.G[d > (this.low ? 190 : 230) ? 1 : 0]; this.low = d > 210; } if (far > 1 && dt) { this.a.tick(dt); this.dir += turn(this.want - this.dir) * (1 - Math.exp(-dt * 4)); return; }
    const B = this.b, g = this.a.v, L = this.L; this.a.tick(dt); this.dir += turn(this.want - this.dir) * (1 - Math.exp(-dt * 4)); const go = clamp(g.go, 0, 1), sit = this.sit, w = this.ph * 2 * PI, br = Math.sin(this.t * 1.5) * .25, hy = (sit ? SEAT : 47 - 2.9 * go + 1.1 * go * Math.cos(w * 2)) + g.hy + br * .4, sw = Math.sin(w) * 1.2 * go;
    const J = (n, p, yaw, pitch, roll = 0) => { B[n].p.copy(p); rot(B[n], yaw, pitch, roll); return B[n]; }, on = (o, x, y, z) => V(x, y, z).applyQuaternion(o.q).add(o.p);
    const hip = J('hip', V(g.hx, hy, sw), Math.sin(w) * .10 * go, -g.cp * .35), ch = J('chest', on(hip, 0, 19, 0), -Math.sin(w) * .12 * go + g.tw, -g.cp + br * .02), hd = J('head', on(ch, 1, 17, 0), g.hd + g.tw * .5, g.hp - .05 * go * Math.cos(w * 2) + g.cp * .2); if ((this.blT = (this.blT ?? 2) - dt) < 0) this.blT = 2 + Math.random() * 3; for (const [e, z] of [['eyeR', 2.5], ['eyeL', -2.5]]) { J(e, on(hd, 5.6, 3, z), 0, 0); B[e].q.copy(hd.q); B[e].s.set(1, this.blT < .14 ? .12 : 1, 1); }
    for (const [s, n, k, i] of [[1, 'R', 0, 0], [-1, 'L', .5, 1]]) {
      const f = (this.ph + k) % 1, st = f < .6, u = st ? f / .6 : (f - .6) / .4, x = (st ? lerp(18, -18, u) : lerp(-18, 18, sm(0, 1, u))) * go, lift = st ? sm(.72, 1, u) * 5.5 : 5.5 * (1 - u) + 6.5 * Math.sin(u * PI), pit = st ? (u > .72 ? -sm(.72, 1, u) * .62 : (1 - sm(0, .16, u)) * .28) : lerp(-.62, .28, sm(0, .9, u)); let an, fp = pit * go; const h = on(hip, 0, -1, s * 4.6);
      if (sit) { const F = this.ft[i], G = this.fg[i], q = Math.hypot(G.x - F.x, G.z - F.z); F.x += (G.x - F.x) * (1 - Math.exp(-dt * 5)); F.z += (G.z - F.z) * (1 - Math.exp(-dt * 5)); F.y = 3.6 + Math.min(1.6, q * .4); an = F; fp = -clamp((F.x - 14) * .012, -.2, .3) + g.ff * .05 * (i ? 1 : 0); } else an = V(lerp(s * 1.5, x, go), 3.6 + lift * go, s * 4.8);
      const m = elbow(h, an, L.t, L.s, sit ? V(.6, 1, s * .1) : AX); B['thigh' + n].p.copy(h); aim(B['thigh' + n], h, m, this.D['thigh' + n]); B['shin' + n].p.copy(m); aim(B['shin' + n], m, an, this.D['shin' + n]); J('foot' + n, an, sit ? -s * .16 : 0, fp);
      const sh = on(ch, -.5, 7, s * (this.shape.w ?? 10)), r = s > 0 ? g.reach : g.lift, o = V(-1 + Math.sin(w + (s > 0 ? PI : 0)) * 8 * go, hy - 4 + Math.abs(Math.sin(w)) * 1.4 * go, s * 12.4), t = s > 0 ? V(lerp(o.x, g.rx, r), lerp(o.y, g.ry, r), lerp(o.z, g.rz, r)) : V(lerp(o.x, g.lx, r), lerp(o.y, g.ly, r), lerp(o.z, g.lz, r));
      const e = elbow(sh, t, L.a, L.f, V(-.6, -.5, s * .75)), l = sh.distanceTo(t), top = (L.a + L.f) * .999; if (l > top) t.sub(sh).multiplyScalar(top / l).add(sh); B['arm' + n].p.copy(sh); aim(B['arm' + n], sh, e, this.D['arm' + n]); B['fore' + n].p.copy(e); aim(B['fore' + n], e, t, this.D['fore' + n]); B['hand' + n].p.copy(t); B['hand' + n].q.copy(B['fore' + n].q);
    }
    const bg = B.bag; bg.p.copy(B.handL.p).add(V(0, 3.2, 3.4)); rot(bg, 0, Math.sin(w + .6) * .12 * go); this.put(this.p.x, this.p.y, this.p.z, this.dir, sit ? [15, 12, 6, 0] : [15, 13, 0, 0]);
  }
  // a shoe comes down, or swings by. o: the car. Gives the shoe that has it, and which way that goes
  kick(p) {
    if (Math.abs(p.y - this.p.y) > 9 || Math.hypot(p.x - this.p.x, p.z - this.p.z) > 42 * this.K) return null; for (const n of ['footR', 'footL']) { const b = this.b[n], q = this.into(p).sub(b.p), pr = this[n + '_'] || q; this[n + '_'] = b.p.clone(); const vx = b.p.x - (pr.isVector3 && pr !== q ? pr.x : b.p.x); if (b.p.y < 8.5 && q.x > -6 && q.x < 13.5 && Math.abs(q.z) < 6.2 && q.y < 5) return { n, side: Math.sign(q.z) || 1, fwd: this.sit ? 0 : this.a.v.go, q, vx }; } return null;
  }
  dispose() { super.dispose(); if (this.shape.own) this.shape.G.dispose(); if (this.own) this.own.dispose(); }
}
