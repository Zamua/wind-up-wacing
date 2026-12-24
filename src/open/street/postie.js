// Somebody comes down the street with the letters, reading a postcard that is not theirs. Toys play dead when people are about. A car that moves gets picked up, looked at, and put where cars that lie about surely belong: on the nearest letterbox.
import { Body, V, lerp, clamp, PI, turn, sm, elbow, aim, rot, T } from '../beast.js'; import { Thing } from '../../tale/props.js'; import { Act } from '../../tale/act.js'; import { sfx } from '../../audio.js'; import { tsfx } from '../../tale/sound.js'; import { P } from './day.js';
const SP = { hy: [1.5, .8], cp: [1.6, .8], hp: [2.2, .7], hd: [2.2, .7], go: [1.3, .9], card: [1.8, .8], rx: [2, .75], ry: [2, .75], rz: [2, .75], reach: [2.4, .8], hx: [1.5, .8] }, BASE = { hy: 0, cp: .05, hp: -.42, hd: -.10, go: 1, card: 1, rx: 6, ry: 44, rz: 11, reach: 0, hx: 0 };
export const LANE = 160, BOX = [P(38, 199), P(382, 199), P(-458, 200)], TOP = 77;   // the pavement in front of your house, and three letterboxes along it
const STEP = 60, SPEED = 43, UP = V(0, 1, 0), AX = V(1, 0, 0);
export class Postie {
  constructor(S, shape) { this.S = S; const core = S.core, rv = S.sess.rv; this.b = new Body(core, rv, shape, { lift: 46, dark: .5 }); this.b.on = false; this.on = false; this.a = new Act(SP, BASE); this.p = V(); this.yaw = PI; this.ph = 0; this.to = -1; const r = n => this.b.b[n].r; this.L = { a: r('armR').distanceTo(r('foreR')), f: r('foreR').distanceTo(r('handR')), t: r('thighR').distanceTo(r('shinR')), s: r('shinR').distanceTo(r('footR')) }; this.D = Object.fromEntries([['armR', 'foreR'], ['foreR', 'handR'], ['armL', 'foreL'], ['foreL', 'handL'], ['thighR', 'shinR'], ['shinR', 'footR'], ['thighL', 'shinL'], ['shinL', 'footL']].map(([a, b]) => [a, r(b).clone().sub(r(a)).normalize()]));
    this.card = new Thing(core, rv, [[new T.BoxGeometry(.16, 4.4, 6.4), '#f3ead6', .6], [new T.BoxGeometry(.18, 3.6, 5.6).translate(.03, 0, 0), '#5aa7c4', .5], [new T.BoxGeometry(.2, 1.2, 5.6).translate(.05, -1.2, 0), '#e3c27c', .5], [new T.SphereGeometry(.7, 12, 8).scale(.3, 1, 1).translate(.1, .8, 1.4), '#f3b63a', .5]], 0, -50, 0, 0, { lift: 0 }); this.card.m.visible = false; }
  get hand() { return this.b.at('handR', V(.6, -3.4, -.4)); }
  get face() { return this.b.at('head', V(4, 2, 0)); }
  // it comes round from behind, never out of nothing in front of your eyes
  start(x, to) { this.on = this.b.on = this.card.m.visible = true; this.p.set(x, 6, -LANE); this.to = Math.sign(to - x); this.end = to; this.yaw = this.to > 0 ? 0 : PI; this.a.snap({ ...BASE }); this.a.v.go = 1; this.stop = 0; this.saw = 0; this.act(0); return this; }
  leave() { this.on = this.b.on = this.card.m.visible = false; }
  dist() { const q = this.S.sess.me.v.mid; return Math.hypot(q.x - this.p.x, q.z - this.p.z); }
  // down the street, step by step
  tick(dt) { if (!this.on) return; const go = this.a.v.go, q = this.S.sess.me.v.mid; if (go > .5 && this.S.mode === 'roam' && Math.abs(q.x - this.p.x) < 50 && Math.abs(q.z - this.p.z) < 11.5) this.p.z += (Math.sign(this.p.z - q.z) || 1) * dt * 13; this.p.x += this.to * SPEED * go * dt; const k = Math.floor(this.ph * 2); this.ph += SPEED * go * dt / STEP; if (Math.floor(this.ph * 2) !== k) this.tread(); if ((this.end - this.p.x) * this.to < 0) this.leave(); }
  tread() { const S = this.S, d = this.dist(), k = clamp(1.25 - d / 210, 0, 1); if (!k) return; const n = S.near(this.p); sfx('thud', { ...n, v: .10 + .55 * k * k }); S.sess.shake = Math.max(S.sess.shake || 0, k * k * .55); if (d < 60) S.puff(this.p.clone(), 4, .6); for (const o of S.sess.cars) if (Math.hypot(o.v.mid.x - this.p.x, o.v.mid.z - this.p.z) < 90) o.a.hit({ bob: 1.1 * k }); }
  act(dt) {
    if (!this.on) return; const b = this.b, B = b.b, a = this.a, g = a.v, L = this.L; a.tick(dt); const go = clamp(g.go, 0, 1), w = this.ph * 2 * PI, hy = 47 - 2.9 * go + 1.1 * go * Math.cos(w * 2) + g.hy, hx = g.hx, sw = Math.sin(w) * 1.2 * go;
    const J = (n, p, yaw, pitch, roll = 0) => { B[n].p.copy(p); rot(B[n], yaw, pitch, roll); return B[n]; }, on = (o, x, y, z) => V(x, y, z).applyQuaternion(o.q).add(o.p);
    const hip = J('hip', V(hx, hy, sw), Math.sin(w) * .10 * go, -g.cp * .35), ch = J('chest', on(hip, 0, 19, 0), -Math.sin(w) * .12 * go, -g.cp), hd = J('head', on(ch, 1, 17, 0), g.hd, g.hp - .05 * go * Math.cos(w * 2) + g.cp * .2); if ((this.blT = (this.blT ?? 2) - dt) < 0) this.blT = 2 + Math.random() * 3; for (const [e, z] of [['eyeR', 2.5], ['eyeL', -2.5]]) { J(e, on(hd, 5.6, 3, z), g.hd, g.hp); B[e].s.set(1, this.blT < .14 ? .12 : 1, 1); }
    J('bag', on(hip, 0, -1, -10), 0, Math.sin(w) * .09 * go, .05);
    for (const [s, n, k] of [[1, 'R', 0], [-1, 'L', .5]]) {
      const f = (this.ph + k) % 1, st = f < .6, u = st ? f / .6 : (f - .6) / .4, x = (st ? lerp(18, -18, u) : lerp(-18, 18, sm(0, 1, u))) * go, lift = st ? sm(.72, 1, u) * 5.5 : 5.5 * (1 - u) + 6.5 * Math.sin(u * PI), pit = st ? (u > .72 ? -sm(.72, 1, u) * .62 : (1 - sm(0, .16, u)) * .28) : lerp(-.62, .28, sm(0, .9, u)), kn = 1 - go, fx = lerp(g.hy < -10 ? (s > 0 ? -9 : 12) * clamp(-g.hy / 22, 0, 1) : 0, x, go), an = V(fx, 3.6 + lift * go + (g.hy < -10 && s > 0 ? 3.5 * clamp(-g.hy / 22, 0, 1) : 0), s * 4.8), h = on(hip, 0, -1, s * 4.6), m = elbow(h, an, L.t, L.s, AX);
      B['thigh' + n].p.copy(h); aim(B['thigh' + n], h, m, this.D['thigh' + n]); B['shin' + n].p.copy(m); aim(B['shin' + n], m, an, this.D['shin' + n]); J('foot' + n, an, 0, pit * go + (kn && g.hy < -10 && s > 0 ? -.7 * clamp(-g.hy / 22, 0, 1) : 0));
      const sh = on(ch, -.5, 7, s * 10.2); let t; if (s > 0) { t = V(lerp(-1 + Math.sin(w + PI) * 8 * go, g.rx, g.reach), lerp(hy - 4 + Math.abs(Math.sin(w)) * 1.4 * go, g.ry, g.reach), lerp(12.6, g.rz, g.reach)); } else t = V(lerp(-1, 12.5, g.card), lerp(hy - 4, hy + 24.5 + Math.sin(w * 2) * .3 * go, g.card), lerp(-12.6, -3.4, g.card));
      const e = elbow(sh, t, L.a, L.f, V(-.6, -.5, s * .75)), far = sh.distanceTo(t), top = (L.a + L.f) * .999; if (far > top) t.sub(sh).multiplyScalar(top / far).add(sh); B['arm' + n].p.copy(sh); aim(B['arm' + n], sh, e, this.D['arm' + n]); B['fore' + n].p.copy(e); aim(B['fore' + n], e, t, this.D['fore' + n]); B['hand' + n].p.copy(t); B['hand' + n].q.copy(B['fore' + n].q);
    }
    b.put(this.p.x, this.p.y, this.p.z, this.yaw, [15, 13, 0, 0]); const c = this.card.m; c.position.copy(b.at('handL', V(1.6, -2.4, 1.0))); c.rotation.set(0, this.yaw, .55, 'YZX'); this.card.light();
  }
  // where its hand has to go for something out in the world
  grab(p) { const q = this.b.into(p); this.a.set({ rx: q.x, ry: q.y, rz: q.z, reach: 1 }); }
  dispose() { this.b.dispose(); this.card.dispose(); }
}
