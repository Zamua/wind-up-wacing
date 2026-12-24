// The one who guards the building site. Forty high, all hair and good will, and whatever rolls is a ball. bake/dog.py made it, here it learns to stand, sit, lie, trot and run.
import { Body, V, lerp, clamp, PI, turn, sm, elbow, aim, rot, T } from '../beast.js'; import { Act } from '../../tale/act.js';
const TAU = PI * 2, SP = { hx: [2.2, .8], hy: [2.2, .7], hp: [2.2, .75], cx: [2.2, .8], cy: [2.2, .7], cp: [2.2, .75], fx: [2.6, .9], bx: [2.6, .9], fo: [2.6, .9], nk: [2.4, .7], yaw: [3.0, .65], pit: [3.0, .65], roll: [2.4, .5], jaw: [6, .6], brow: [5, .6], ear: [3, .35], tail: [2, .6], wag: [3, 1], pant: [3, 1], sq: [3.2, .3], lift: [4, .8] };
// where the hips and the shoulders are, how they lean, and where the paws stand
export const POSE = { stand: { hx: -16, hy: 31, hp: 0, cx: 8, cy: 31, cp: 0, fx: 8.2, bx: -17.6, fo: 0, nk: 0 }, sit: { hx: -13, hy: 12.6, hp: .72, cx: 4.6, cy: 29.6, cp: .6, fx: 8.6, bx: -3.4, fo: .16, nk: -.42 }, lie: { hx: -14, hy: 11, hp: .04, cx: 9, cy: 14, cp: .05, fx: 23.5, bx: -4, fo: .2, nk: -.12 }, bow: { hx: -15, hy: 31, hp: -.44, cx: 6, cy: 18, cp: -.40, fx: 20, bx: -17.6, fo: 0, nk: .5 }, creep: { hx: -15, hy: 25, hp: .02, cx: 8, cy: 22, cp: -.05, fx: 10, bx: -16.5, fo: .05, nk: -.35 } };
const BASE = { ...POSE.stand, yaw: 0, pit: 0, roll: 0, jaw: 0, brow: 0, ear: 0, tail: 0, wag: 0, pant: 0, sq: 0, lift: 0 }, X1 = V(1, 1, 1), Z = V(0, 0, 1), X = V(1, 0, 0), Q = new T.Quaternion(), W = V();
const U = (a, b) => b.clone().sub(a).normalize(), ease = k => k * k * (3 - 2 * k), fr = x => x - Math.floor(x);
export class Dog extends Body {
  constructor(core, rv, shape, ground, at) {
    super(core, rv, shape, { lift: 26, dark: .6 }); this.G = ground; this.a = new Act(SP, BASE); this.p = V(at.x, 0, at.z); this.dir = at.yaw || 0; this.v = 0; this.max = 0; this.todo = []; this.w = 0; this.ph = 0; this.t = Math.random() * 9; this.wf = 13; this.is = 'stand'; this.blT = 2; this.sway = 0; this.air = null;
    const r = n => this.b[n].r; this.L = { a: r('armR').distanceTo(r('foreR')), f: r('foreR').distanceTo(r('pawR')), t: r('thighR').distanceTo(r('shinR')), s: r('shinR').distanceTo(r('footR')) }; this.D = {}; for (const k of 'RL') for (const [m, n] of [['arm', 'fore'], ['fore', 'paw'], ['thigh', 'shin'], ['shin', 'foot']]) this.D[m + k] = U(r(m + k), r(n + k)); this.act(0);
  }
  set(o) { this.a.set(o); return this; } hit(o) { this.a.hit(o); return this; }
  pose(n, now) { if (this.is !== n || now) { this.is = n; this.a.set(POSE[n]); if (now) this.a.snap(); } return this; }
  // along these places, this fast, and then
  go(P, v, then) { this.todo = P.map(q => ({ x: q.x ?? q[0], z: q.z ?? q[1] })); this.max = v; this.then = then || null; if (this.is !== 'creep') this.pose('stand'); return this; }
  stop() { this.todo = []; this.then = null; return this; }
  get busy() { return this.todo.length > 0; }
  get still() { return !this.todo.length && this.v < 1.5; }
  face(p, k = 5) { this.want = Math.atan2(-(p.z - this.p.z), p.x - this.p.x); this.turnV = k; return this; }
  put_(x, z, yaw) { this.p.set(x, this.G(x, z), z); this.dir = yaw; this.v = 0; this.want = undefined; this.stop(); return this; }
  // its nose turns to a place
  look(p, k = 1) { if (!p) { this.a.set({ yaw: 0, pit: 0 }); return 0; } const h = this.at('head'), d = W.copy(p).sub(h), y = turn(Math.atan2(-d.z, d.x) - this.dir), e = Math.atan2(d.y, Math.hypot(d.x, d.z)); this.a.set({ yaw: clamp(y, -1.5, 1.5) * k, pit: clamp(e, -1.05, .95) * k }); return y; }
  get nose() { return this.at('head', V(18, .6, 0)); }
  // between its teeth: a car lies there crosswise
  mouth(q) { const p = this.at('head', V(12.4, -2.5, 0)); if (q) q.setFromAxisAngle(V(0, 1, 0), this.dir).multiply(this.b.head.q).multiply(Q.setFromAxisAngle(V(0, 1, 0), PI / 2)); return p; }
  steer(dt) {
    let g = this.todo[0], v = 0; if (g) { let dx = g.x - this.p.x, dz = g.z - this.p.z, d = Math.hypot(dx, dz); const last = this.todo.length === 1; while (g && d < (last ? 3 : 22)) { this.todo.shift(); g = this.todo[0]; if (!g) break; dx = g.x - this.p.x; dz = g.z - this.p.z; d = Math.hypot(dx, dz); } if (g) { this.want = Math.atan2(-dz, dx); this.turnV = 3 + 260 / (40 + this.v); const off = Math.abs(turn(this.want - this.dir)); v = this.max * (off > 1.1 ? .12 : off > .5 ? .55 : 1); if (last) v = Math.min(v, 9 + d * 2.1); } else { const f = this.then; this.then = null; f && f(this); } }
    this.v += clamp(v - this.v, -230 * dt, 130 * dt); if (this.want !== undefined) { const e = turn(this.want - this.dir), m = (this.turnV || 5) * dt, k = clamp(e * (1 - Math.exp(-dt * 9)), -m, m); this.dir += k; this.w = lerp(this.w, dt ? k / dt : 0, 1 - Math.exp(-dt * 9)); if (Math.abs(e) < .01) { if (!g) this.want = undefined; } } else this.w *= Math.exp(-dt * 9);
    this.p.x += Math.cos(this.dir) * this.v * dt; this.p.z -= Math.sin(this.dir) * this.v * dt; const y = this.G(this.p.x, this.p.z); this.p.y = dt ? lerp(this.p.y, y, 1 - Math.exp(-dt * 14)) : y;
  }
  act(dt) {
    this.t += dt; this.steer(dt); const a = this.a, g = a.tick(dt), b = this.b, B = this.L, v = this.v, on_ = this.is === 'stand' || this.is === 'creep', tw = on_ ? clamp(Math.abs(this.w) / 2.2, 0, 1) * (1 - sm(4, 16, v)) : 0, go = Math.max(sm(1, 16, v), tw * .55), run = sm(46, 78, v), sp = Math.max(v, tw * 17), st = 16 + sp * .29, was = this.ph; this.ph += dt * sp / st; const w = this.ph * TAU, duty = lerp(.6, .40, run), A = st * duty / 2;
    if (go > .3 && Math.floor(this.ph * 2) !== Math.floor(was * 2) && this.tread) this.tread(run, v);
    const c = Math.cos(this.dir), n = Math.sin(this.dir), gy = (x, z) => this.G(this.p.x + x * c + z * n, this.p.z - x * n + z * c) - this.p.y, J = (k, p, yaw, pitch, roll = 0) => { b[k].p.copy(p); rot(b[k], yaw, pitch, roll); return b[k]; }, on = (o, x, y, z) => V(x, y, z).applyQuaternion(o.q).add(o.p);
    // the back: it bends into a turn, and goes up and down with the legs
    const yH = gy(g.hx, 0), yC = gy(g.cx, 0), slope = Math.atan2(yC - yH, 24) * .8, bend = clamp(this.w * .16, -.32, .32), bob = go * lerp(.55 * Math.cos(w * 2), 0, run), rk = Math.sin(w + 1.1) * .13 * run * go, up = run * go * (1.6 + 2.2 * Math.sin(w * 1 - .5)), br = Math.sin(this.t * (2 + g.pant * 20)) * (.25 + g.pant * .15), sq = g.sq;
    const hip = J('hip', V(g.hx + run * Math.sin(w) * 1.3, g.hy + yH + bob + up - rk * 13 - sq + g.lift, -Math.sin(bend) * 7 + Math.sin(w) * .5 * go * (1 - run)), -bend, g.hp + slope + rk, Math.sin(w) * .035 * go * (1 - run)), ch = J('chest', V(g.cx - run * Math.sin(w) * 1.3, g.cy + yC + bob + up + rk * 13 - sq * 1.2 + g.lift, -Math.sin(bend) * 7), bend, g.cp + slope + rk, -Math.sin(w) * .03 * go * (1 - run)); ch.s.set(1, 1 + br * .02, 1 + br * .03); hip.s.set(1, 1, 1);
    // the neck takes a share of every look, the head does the rest
    const hy = clamp(g.yaw + bend, -1.5, 1.5), nod = go * lerp(.05 * Math.sin(w * 2 + .6), .10 * Math.sin(w + 2.4), run), nk = J('neck', on(ch, 5, 5, 0), bend * .6 + hy * .42, g.nk + g.cp * .35 + slope * .5 + g.pit * .4 + nod - run * .22, g.roll * .3), hd = J('head', on(nk, 8, 11, 0), hy, g.pit - nod * .5 + g.nk * .12, g.roll), hang = (k, x, y, z) => { b[k].p.copy(on(hd, x, y, z)); b[k].q.copy(hd.q); return b[k]; };
    const jaw = Math.max(0, g.jaw + g.pant * (.20 + .05 * Math.sin(this.t * 21))); hang('jaw', 3.5, -3.4, 0).q.multiply(Q.setFromAxisAngle(Z, -jaw)); if ((this.blT -= dt) < 0) this.blT = 1.6 + Math.random() * 4; hang('eyes', 7.2, 2.7, 0).s.set(1, this.blT < .13 || this.shut ? .1 : 1, 1); hang('brow', 6.6, 5.2 + g.brow * 1.1, 0).q.multiply(Q.setFromAxisAngle(Z, g.brow * .25));
    const flap = lerp(0, .5, run) * go * (1 + .4 * Math.sin(w - .8)) + clamp(-(this.dh || 0) * .04, -.3, .6); this.dh = dt ? lerp(this.dh || 0, (hd.p.y - (this.hy0 ?? hd.p.y)) / dt, .3) : 0; this.hy0 = hd.p.y; for (const [k, s] of [['R', 1], ['L', -1]]) hang('ear' + k, -1.5, 6, s * 5.6).q.multiply(Q.setFromEuler(new T.Euler(-s * (g.ear * .5 + flap), -s * g.ear * .35, -g.ear * .15 + flap * .5, 'YZX')));
    // four legs
    for (const [k, s] of [['R', 1], ['L', -1]]) {
      const leg = (off, gal, x0, z, base) => { const u = fr(this.ph + lerp(off, gal, run)), sw = u > duty, q = sw ? (u - duty) / (1 - duty) : u / duty, x = (sw ? lerp(-A, A, ease(q)) : lerp(A, -A, q)) * go * (tw > .3 && v < 6 ? .55 : 1), y = sw ? Math.sin(q * PI) * (3.2 + sp * .055) * go : 0, X_ = x0 + x; return { x: X_, y: y + gy(X_, z) + base, bend: sw ? Math.sin(q * PI) * (1 - q * .7) * go : 0 }; };
      const f = leg(s > 0 ? 0 : .5, s > 0 ? .57 : .45, g.fx, s * 6.4, 4.2), sh = on(ch, 1.5, -2, s * 6), pw = V(f.x, f.y + g.lift, s * 6.4), top = (B.a + B.f) * .998; if (sh.distanceTo(pw) > top) pw.sub(sh).setLength(top).add(sh); const e = elbow(sh, pw, B.a, B.f, W.set(-1, -.6, s * .12)); b['arm' + k].p.copy(sh); aim(b['arm' + k], sh, e, this.D['arm' + k]); b['fore' + k].p.copy(e); aim(b['fore' + k], e, pw, this.D['fore' + k]); J('paw' + k, pw, 0, -f.bend * 1.15);
      const h = leg(s > 0 ? .5 : 0, s > 0 ? .1 : 0, g.bx, s * 6.4, 0), ph = g.fo - h.bend * .9 + go * (h.x - g.bx) * -.018, hk = V(-3.4 * Math.cos(ph) - 10.8 * Math.sin(ph) + h.x, h.y - 3.4 * Math.sin(ph) + 10.8 * Math.cos(ph) + g.lift, s * (6.4 + (this.is === 'sit' || this.is === 'lie' ? 1.6 : 0))), th = on(hip, 1, -2, s * 5.4), t2 = (B.t + B.s) * .998; if (th.distanceTo(hk) > t2) hk.sub(th).setLength(t2).add(th); const kn = elbow(th, hk, B.t, B.s, W.set(1, .3, s * .3)); b['thigh' + k].p.copy(th); aim(b['thigh' + k], th, kn, this.D['thigh' + k]); b['shin' + k].p.copy(kn); aim(b['shin' + k], kn, hk, this.D['shin' + k]); J('foot' + k, hk, 0, ph);
    }
    // and the tail has a life of its own
    const wg = i => Math.sin(this.t * this.wf - i * .9) * g.wag * (.5 + i * .12), low = -g.tail * 1.5 + run * .5, t0 = J('t0', on(hip, -7, 4, 0), wg(0) - bend, low + g.hp * .2), t1 = J('t1', on(t0, -6.5, 6, 0), wg(1) * 1.5, low * 1.25), t2 = J('t2', on(t1, -3.5, 8, 0), wg(2) * 1.9, low * 1.4); void t2; if (g.wag > .2) hip.q.multiply(Q.setFromAxisAngle(V(0, 1, 0), Math.sin(this.t * this.wf) * g.wag * .07));
    this.put(this.p.x, this.p.y, this.p.z, this.dir, [25, 12, (g.hx + g.cx) / 2 + 2, 0], g.lift);
  }
}
