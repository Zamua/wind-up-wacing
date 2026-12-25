// Sparrows, always a few together. They hop about, peck and chatter, all rush off at once when something loud or fast comes, and sit on the nearest fence until they dare come down again. Whoever stands still is soon one of them, and a warm tin roof is a good place for a bird.
// new Flock(S, { at: [x, y], n, r: how far around, perch: [[x, y, z], ...], houses: true if there are any close by, far: how far off they are still drawn }), places as in bake/. The shape is bake/sparrow.py, how it moves is pigeon.js.
import { V, clamp, lerp, turn, PI, T } from '../beast.js'; import { Pigeon } from '../pigeon.js'; import { lsfx, far } from './sound.js'; import { dye } from '../square/folk.js';
const R = Math.random, K = .42, W = V(), W2 = V(), E = new T.Euler(), hen = new WeakMap();
const ladies = s => { if (!hen.has(s)) hen.set(s, dye(s, { '#1f1a18': '#9c8a74', '#7e3f1c': '#8a6f52', '#6f6a66': '#7d6b56', '#e6ded0': '#c4b59e' })); return hen.get(s); };
class Sparrow extends Pigeon {
  constructor(S, shape, at) { super(S.core, S.sess.rv, shape, at); this.K = K * (at.k || 1); this.g.scale.setScalar(this.K); this.lift = 3; this.a.set({ up: .3 }); this.st = 'ground'; this.wait = R() * 2; }
  at(n, off) { const b = this.b[n], o = (off ? off.clone().applyQuaternion(b.q) : V()).add(b.p).multiplyScalar(this.K || 1); return o.applyEuler(E.set(0, this.yaw, 0)).add(this.g.position); }
  put(x, y, z, yaw, shade, up) { super.put(x, y, z, yaw, shade, up / (this.K || 1)); }
}
export class Flock {
  static bodies = ['bird_sparrow'];
  constructor(S, o) {
    this.S = S; this.o = o; this.home = V(o.at[0], 0, -o.at[1]); this.home.y = S.ground(this.home.x, this.home.z, o.at[2]); this.r = o.r || 16; this.perch = o.perch.map(([x, y, z]) => ({ p: V(x, z ?? S.ground(x, -y, (o.at[2] ?? 0) + 62), -y), by: null })); this.calm = 0; this.fear = 0; this.say = 1; const s = S.shapes.sparrow;
    this.L = Array.from({ length: o.n || 5 }, (_, i) => { let a, d, x, z, n = 0; do { a = i * 2.4 + R() * (1 + n * .5); d = 4 + R() * this.r * .8; x = this.home.x + Math.cos(a) * d; z = this.home.z + Math.sin(a) * d; } while (!this.free(x, z) && ++n < 30); const b = new Sparrow(S, i % 2 ? ladies(s) : s, { x, y: this.G(x, z), z, yaw: R() * 6, k: .94 + R() * .14 }); b.ground = (x, z) => b.st === 'ground' || b.st === 'fly' ? this.G(x, z) : b.p.y; b.i = i; return b; }); this.slow = 0;
  }
  G(x, z) { const h = this.S.ground(x, z, this.home.y); return Math.abs(h - this.home.y) < 9 ? h : this.home.y; }
  free(x, z) { const S = this.S, y = this.home.y; return !this.o.houses || [[0, 0], [2.6, 0], [-2.6, 0], [0, 2.6], [0, -2.6]].every(([a, b]) => S.ground(x + a, z + b, y + 30) < y + 2.5); }   // with houses: true nobody walks into one, and they fly higher
  // ---- what one of them does
  hop(b, x, z, h = 1.1) { const d = Math.hypot(x - b.p.x, z - b.p.z); b.hp = { a: b.p.clone(), b: V(x, this.G(x, z), z), t: 0, d: .15 + d * .012, h: h + d * .10 }; if (d > .4) b.want = Math.atan2(-(z - b.p.z), x - b.p.x); }
  fly(b, to, then, top) { b.st = 'fly'; b.hp = null; if (b.perch) { b.perch.by = null; b.perch = null; } const a = b.p.clone(), t = () => typeof to === 'function' ? to() : to, d = a.distanceTo(t()); b.a.q = []; b.a.set({ peck: 0, low: 0, up: .3, hy: 0, hp: 0, hr: 0, wr: 0, wl: 0 }); b.takeoff(1); b.fl = { a, to: t, t: -.12, d: .45 + d / 62, top: (top ?? 3 + d * .16) + (this.o.houses && (d > 14 || a.y > this.home.y + 5) ? 11 : 0), then, side: this.o.houses ? 0 : (R() - .5) * d * .3 }; if (R() < .6) lsfx('wing', { ...this.S.near(b.p), v: .35 }); }
  air(b, dt) {
    const f = b.fl; f.t += dt; const u = clamp(f.t / f.d, 0, 1), k = u * u * (3 - 2 * u), e = f.to(), x0 = b.p.x, y0 = b.p.y, z0 = b.p.z, l = Math.sin(k * PI), n = W2.set(-(e.z - f.a.z), 0, e.x - f.a.x); if (n.lengthSq() > .1) n.normalize(); b.p.lerpVectors(f.a, e, k); b.p.y += l * f.top; b.p.addScaledVector(n, l * f.side); const vx = b.p.x - x0, vz = b.p.z - z0; if (dt && vx * vx + vz * vz > (dt * 3) ** 2) { const w = Math.atan2(-vz, vx), t = turn(w - b.dir); b.dir += t * (1 - Math.exp(-dt * 12)); b.a.set({ bank: clamp(-t * 1.2, -.7, .7), tilt: clamp((b.p.y - y0) / Math.max(.01, Math.hypot(vx, vz)) * .5, -.4, .7) }); }
    if (u > .72 && !f.br) { f.br = 1; b.brake(); } if (u >= 1) { b.fl = null; b.land(); b.p.copy(e); f.then(b); }
  }
  up(b) {   // off to a free place above
    const L = this.perch.filter(q => !q.by); if (!L.length) return this.down(b, 40); const q = L[R() * L.length | 0]; this.fly(b, q.p, () => { b.st = 'perch'; b.wait = 5 + R() * 5; b.want = R() * 6.28; }, 4 + R() * 6); b.perch = q; q.by = b;
  }
  spot(b, far = 1) { const S = this.S, me = S.sess.me.v.mid, shy = this.calm > 1.5 ? 5.6 : 17; for (let i = 0; i < 9; i++) { const near = this.calm > 2.5 && R() < .75, a = R() * 6.28, d = near ? 6 + R() * 5 : 3 + R() * this.r * far, c = near ? me : this.home, x = c.x + Math.cos(a) * d, z = c.z + Math.sin(a) * d; if (Math.hypot(x - me.x, z - me.z) < shy || this.L.some(q => q !== b && Math.hypot(q.p.x - x, q.p.z - z) < 3.6) || Math.abs(S.ground(x, z, this.home.y) - this.home.y) > 5 || !this.free(x, z)) continue; return V(x, this.G(x, z), z); } return null; }
  down(b, far) { const q = this.spot(b, far ? 2.4 : 1); if (!q) { b.wait = 1 + R() * 2; return; } this.fly(b, q, () => { b.st = 'ground'; b.wait = .3 + R(); }, 2 + R() * 3); }
  get roof() { const v = this.S.sess.me.v; return v.mid.clone().addScaledVector(v.u, .74).addScaledVector(v.f, .1); }
  // ---- somebody honks
  honk(p) { let n = 0; for (const b of this.L) { const d = b.p.distanceTo(p); if (d > 150) continue; if (b.st === 'ride' || b.st === 'ground' && d < 85) { b.a.in(R() * .16, () => { if (b.st === 'ground' || b.st === 'ride') this.up(b); }); n++; } else if (b.st !== 'fly') b.startle(.7); } this.calm = 0; this.fear = 3; if (n) lsfx('fright', far(this.S, this.home, 220, .55)); }
  tick(dt) {
    if (!dt) return; const S = this.S, me = S.sess.me, p = me.v.mid, v = Math.abs(me.c.speed), dh = Math.hypot(p.x - this.home.x, p.z - this.home.z), roam = S.mode === 'roam'; if (dh > (this.o.far || 420) && !this.L.some(b => b.st === 'ride')) { if (this.L[0].on) for (const b of this.L) b.on = false; return; }
    this.fear = Math.max(0, this.fear - dt); this.calm = roam && v < 2.5 && dh < this.r + 34 && !this.fear ? this.calm + dt : v > 5 ? 0 : this.calm; if ((this.say -= dt) < 0) { const b = this.L[R() * this.L.length | 0]; this.say = .5 + R() * R() * 5; if (dh < 190) { const n = 1 + (R() * 3 | 0); for (let i = 0; i < n; i++) lsfx('chirp', { ...far(S, b.p, 210, .42), k: .9 + (b.i % 3) * .1, in: i * .13 }); b.a.hit({ beak: 9 }); } }
    const on = this.L.some(b => b.st === 'ride'); if (on !== this.up_) { this.up_ = on; S.sess.tall = on ? 2.6 : 0; } this.odd = !this.odd; for (const b of this.L) {
      const see = b.st === 'ride' ? 0 : S.far(b.p); b.on = see < 2 || b.st === 'fly'; if (b.fl) this.air(b, dt); if (b.hp) { const h = b.hp; h.t += dt; const u = clamp(h.t / h.d, 0, 1); b.p.lerpVectors(h.a, h.b, u); b.p.y += 4 * h.h * u * (1 - u) * .5; if (u >= 1) { b.hp = null; b.hit({ sq: 3, bob: -2 }); } }
      if (b.want !== undefined && !b.fl) { const e = turn(b.want - b.dir); b.dir += clamp(e, -14 * dt, 14 * dt); if (Math.abs(e) < .02) b.want = undefined; } this.mind(b, dt, p, v, me, roam); if (!b.on) continue; if (see === 1 && b.st !== 'fly') { b.late = (b.late || 0) + dt; if (this.odd === !(b.i % 2)) continue; b.act(b.late); b.late = 0; } else b.act(dt);
    }
    if (roam && this.calm > 5.5 && !S.map.has && !S.unrolled() && !this.L.some(b => b.st === 'ride' || b.aim)) { const b = this.L.find(b => b.st === 'ground' && !b.hp && b.p.distanceTo(p) < 40); if (b) { b.aim = true; this.fly(b, () => this.roof, () => { b.aim = false; b.st = 'ride'; b.rt = 0; b.turned_ = R() < .5 ? .4 : -2.4; me.a.hit({ sq: 1.1, bob: -.8 }); S.mood(me, 'startled'); S.later(.7, () => S.mode === 'roam' && S.mood(me, 'happy')); lsfx('tap', { v: .5 }); }, 5); } }
  }
  mind(b, dt, p, v, me, roam) {
    const S = this.S, d = Math.hypot(b.p.x - p.x, b.p.z - p.z); if ((b.wait -= dt) > 0 && b.st !== 'ride' && b.st !== 'ground') return;
    if (b.st === 'ground') {
      if (b.hp) return; if (d < 10 + v * .55 && v > 7 && Math.abs(b.p.y - p.y) < 14) { this.calm = 0; this.up(b); if (!(this.fT > S.sess.t)) { this.fT = S.sess.t + 1.5; lsfx('fright', far(S, b.p, 220, .5)); } for (const q of this.L) if (q !== b && q.st === 'ground' && R() < .8) q.a.in(.05 + R() * .3, () => q.st === 'ground' && this.up(q)); return; }
      if (d < 5.2) { const a = Math.atan2(b.p.z - p.z, b.p.x - p.x) + (R() - .5) * .8; const x = p.x + Math.cos(a) * 7.4, z = p.z + Math.sin(a) * 7.4; return this.free(x, z) ? this.hop(b, x, z, 1.6) : this.up(b); } if (b.wait > 0) return;
      if (R() < .42) { b.a.set({ up: .1 }); const a = b.a, n = 1 + (R() * 4 | 0); for (let i = 0; i < n; i++) a.in(i * .24, { peck: .82 }).in(i * .24 + .11, { peck: .2 }); a.in(n * .24, { peck: 0, up: .3 }); b.wait = n * .24 + .2 + R() * .8; return; }
      if (R() < .22) { const q = this.calm > 1 && R() < .7 ? p : null; if (q) b.look(q); else b.a.set({ hy: (R() - .5) * 1.8, hr: (R() - .5) * .5 }); b.a.set({ up: .55 }).in(.8, { hy: 0, hr: 0, up: .3 }); b.wait = .9 + R(); return; }
      if (!b.goal || Math.hypot(b.goal.x - b.p.x, b.goal.z - b.p.z) < 2.6 || R() < .1) b.goal = this.spot(b); const g = b.goal; if (!g) { b.wait = .6; return; } const e = Math.hypot(g.x - b.p.x, g.z - b.p.z); if (e > 46) return this.down(b); const s = Math.min(e, 2.4 + R() * 1.6), w = Math.atan2(g.z - b.p.z, g.x - b.p.x) + (R() - .5) * .5; const x = b.p.x + Math.cos(w) * s, z = b.p.z + Math.sin(w) * s; if (this.free(x, z)) this.hop(b, x, z); else b.goal = null; b.wait = R() < .7 ? .20 : .5 + R() * .7;
    } else if (b.st === 'perch') { if (!this.fear && (d > 34 || v < 6) && R() < .6) return this.down(b); b.wait = 1 + R() * 3; b.want = b.dir + (R() - .5) * 1.6; b.a.set({ hy: (R() - .5) * 1.6 }); if (R() < .2) b.shake(.6); }
    else if (b.st === 'ride') {   // it keeps its balance, and enjoys the ride as long as it isn't too fast
      b.rt += dt; const q = this.roof; b.p.copy(q); const w = Math.atan2(-me.v.f.z, me.v.f.x); b.dir = w + b.turned_; b.want = undefined; const k = clamp(v / 24, 0, 1); b.a.set({ wr: k * .55 + Math.max(0, me.v.r.y) * 1.5, wl: k * .55 + Math.max(0, -me.v.r.y) * 1.5, low: .25 + k * .4, up: .12, tail: -k }); if (!b.on) b.on = true;
      if (b.wait <= 0) { b.wait = 1.4 + R() * 3; if (R() < .45 && v < 8) { b.a.in(0, { peck: .8 }).in(.12, () => { lsfx('tap', { v: .6 }); me.a.hit({ sq: .35 }); }).in(.14, { peck: .3 }).in(.26, { peck: .8 }).in(.38, () => lsfx('tap', { v: .5 })).in(.42, { peck: 0 }); S.mood(me, 'startled'); S.later(.5, () => S.mode === 'roam' && S.mood(me, 'awake')); } else { b.a.set({ hy: (R() - .5) * 2 }); lsfx('chirp', { v: .35 }); } } if (v > 29 || !me.c.ground || me.v.u.y < .72 || !roam || S.map.has || b.rt > 40 || S.held) { S.mood(me, 'awake'); this.up(b); }
    }
  }
  dispose() { if (this.up_) this.S.sess.tall = 0; for (const b of this.L) b.dispose(); }
}
