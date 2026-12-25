// The cat of the street. It sleeps where the sun is, and what rolls past it is a mouse until it turns out to be a car. It never gets in the way: it steps aside, or over you. Shape: bake/cat.py, how it moves: site/dog.js.
// new Cat(S, { beds: [[x, y, yaw], ...], run: [[x, y], ...] the way it takes when it is frightened }), places as in bake/
import { V, clamp, lerp, turn, PI, T } from '../beast.js'; import { Dog, POSE } from '../site/dog.js'; import { lsfx } from './sound.js';
const R = Math.random, K = .40, E = new T.Euler(), O = V();
Object.assign(POSE, { nap: { hx: -11, hy: 9.6, hp: .05, cx: 7, cy: 11.4, cp: .02, fx: 17, bx: -1, fo: .2, nk: -.62 }, stalk: { hx: -15, hy: 21, hp: .08, cx: 8, cy: 14.5, cp: -.06, fx: 15, bx: -13, fo: .1, nk: -.5 }, arch: { hx: -11, hy: 35, hp: -.42, cx: 5, cy: 33, cp: .40, fx: 5, bx: -13, fo: 0, nk: -.2 } });
export class Cat extends Dog {
  static bodies = ['button_cat'];
  constructor(S, o) {
    const g = (X, Z) => S.ground(X * K, Z * K, 6) / K, b = o.beds[0]; super(S.core, S.sess.rv, S.shapes.cat, g, { x: b[0] / K, z: -b[1] / K, yaw: b[2] || 0 }); this.S = S; this.g.scale.setScalar(K); this.beds = o.beds.map(([x, y, yaw = 0]) => ({ x: x / K, z: -y / K, yaw })); this.run = (o.run || []).map(([x, y]) => ({ x: x / K, z: -y / K })); this.lift = 8; this.bed = 0; this.wf = 3.2; this.p.y = g(this.p.x, this.p.z); this.sleep(); this.a.snap(); this.fun = 0; this.said = 0; this.rest = 0; this.off = 0;
  }
  at(n, off) { const b = this.b[n], o = (off ? off.clone().applyQuaternion(b.q) : V()).add(b.p).multiplyScalar(this.S ? K : 1); return o.applyEuler(E.set(0, this.yaw, 0)).add(this.g.position); }
  put(x, y, z, yaw, shade, up) { super.put(x * K, y * K + (this.air ? this.air.y : 0), z * K, yaw, [shade[0] * .8, shade[1] * .7, shade[2], shade[3]], (this.air ? this.air.y / K : 0)); }
  get loc() { return O.set(this.p.x * K, this.p.y * K, this.p.z * K); }   // where it is, in the world
  to(p) { return { x: p.x / K, z: p.z / K }; }
  sleep() { this.st = 'nap'; this.pose('nap'); this.shut = true; this.a.set({ yaw: .5, pit: -.2, tail: .55, wag: .10, ear: .1, roll: .1 }); this.stop(); return this; }
  wakes() { this.shut = false; this.a.set({ yaw: 0, pit: 0, roll: 0, tail: -.2, wag: .15, ear: -.2 }); }
  say(n, o = {}) { const q = this.S.near(this.loc); lsfx(n, { ...q, v: q.v * (o.v || .8), ...(o.k ? { k: o.k } : {}) }); }
  // straight up into the air, back arched, and away
  fright() { if (this.st === 'flee') return; this.wakes(); this.st = 'flee'; this.stop(); this.pose('arch'); this.a.set({ tail: -.9, wag: 0, ear: .9, brow: 1 }); this.air = { v: 30, y: .01 }; this.say('yowl', { v: .55 }); this.a.in(.62, () => { const L = this.beds, i = L.reduce((a, b, j) => { const d = q => Math.hypot(q.x * K - this.S.sess.me.v.mid.x, q.z * K - this.S.sess.me.v.mid.z); return d(b) > d(L[a]) ? j : a; }, 0); this.bed = i; const b = L[i]; this.a.set({ tail: -.5, ear: .5, brow: 0 }); this.go(this.way(b), 260, () => this.settle()); }); this.fun = 0; this.rest = 40; }
  way(b) { const f = Math.sign(this.p.z) === Math.sign(b.z) ? [] : this.run; return [...f, b]; }
  settle() { const b = this.beds[this.bed]; this.st = 'wash'; this.face({ x: this.p.x + Math.cos(b.yaw) * 9, z: this.p.z - Math.sin(b.yaw) * 9 }); this.pose('sit'); this.a.set({ tail: .4, wag: .12, ear: 0, yaw: -.7, pit: -.8 }); this.t0 = 5 + R() * 5; }
  face(p, k) { const L = this.loc; return super.face({ x: p.x, z: p.z }, k); }
  honk(p) { const d = p.distanceTo(this.loc); if (d > 110) return; if (d < 42) return this.fright(); if (this.st === 'nap') { this.a.set({ ear: -.6 }).in(.9, { ear: .1 }); this.one = 1.2; } else this.look(p); }
  // ---- what it has in mind
  tick(dt) {
    if (!dt) return; const S = this.S, me = S.sess.me, m = me.v.mid, w = this.loc.clone(), d = Math.hypot(m.x - w.x, m.z - w.z), v = Math.abs(me.c.speed), roam = S.mode === 'roam', st = this.st; const see = S.far(w); this.on = see < 2; if (S.mode === 'away' || see === 2 && d > 160 && !this.busy) return; this.rest -= dt; this.off = Math.max(0, this.off - dt);
    if (this.air) { this.air.y += this.air.v * dt; this.air.v -= 105 * dt; if (this.air.y <= 0 && this.air.v < 0) { this.air = null; this.a.hit({ sq: 14 }); this.say('pat', { v: .7 }); } }
    if (this.said > 0) this.said -= dt; const low = Math.abs(m.y - w.y) < 9;
    if (st === 'nap') {
      if (this.one > 0) { this.one -= dt; this.shut = this.one < .1; } if (!roam || !low) return this.act(dt); if (d < 60 && d > 24 && v > 6 && !(this.one > 0) && R() < dt * .8) { this.a.set({ ear: -.5, wag: .5 }).in(.8, { ear: .1, wag: .1 }); this.one = .7; }
      if (d < 21) { this.near = (this.near || 0) + dt; if (v > 13) this.fright(); else if (d < 14 || this.near > 1.2) { this.wakes(); this.st = 'up'; this.t0 = 1.6; this.pose('bow'); this.a.set({ jaw: .5, tail: -.6 }).in(.9, { jaw: 0 }).in(1.1, () => this.pose('stand')); this.say('mew', { v: .5, k: .9 }); } } else { this.near = 0; if (d < 75 && v > 12 && v < 45 && this.rest < 0 && this.half(m)) { this.wakes(); this.hunt(); } }
    } else if (st === 'up') { this.look(m); if ((this.t0 -= dt) < 0) { this.st = 'nosey'; this.t0 = 9 + R() * 5; } }
    else if (st === 'nosey') {   // it comes to have a look, rubs its head on your roof and sits down beside you
      this.t0 -= dt; this.look(m, .9); this.a.set({ tail: -.75, wag: .22, ear: 0 }); if (v > 16 && d < 70) { if (this.rest < 30) this.hunt(); else this.sit(); } else if (d > 16.5 && !this.busy && d < 90) this.go([this.beside(m, w, 15)], 42); else if (d < 17 && v < 3) { if (this.busy) this.stop(); if (this.is !== 'sit') { this.pose('sit'); this.face(this.to(m)); this.a.set({ tail: .3 }); this.say('purr', { v: .8 }); if (S.mode === 'roam') S.mood(me, 'warm'); } else if (!(this.said > 0)) { this.said = 2.4 + R() * 2; R() < .75 ? this.say('purr', { v: .7 }) : this.say('mew', { v: .45, k: 1.1 }); this.a.hit({ roll: (R() - .5) * 5 }); } } if (this.t0 < 0 || d > 100) this.home();
    } else if (st === 'hunt') {
      const h = this.h; h.t += dt; this.look(m); if (!roam || d > 130) this.home(); else if (h.k === 0) { this.face(this.to(m), 6); this.a.hit({ bob: 0 }); this.sway = 1; this.a.set({ wag: .9 }); if (h.t > .5) this.b.hip.q.identity(); if (h.t > 1.15) { h.k = 1; h.t = 0; this.pose('stand'); this.a.set({ wag: 0, tail: -.2, ear: .2 }); } }
      else if (h.k === 1) { h.go = (h.go || 0) - dt; if (h.go <= 0) { h.go = .16; const f = me.c.v, a = V(m.x + f.x * .30, 0, m.z + f.z * .30); this.go([this.beside(a, w, 9)], Math.min(330, 150 + v * 5)); } if (d < 25 && h.t > .25) { h.k = 2; h.t = 0; this.stop(); this.face(this.to(m), 14); this.air = { v: 24, y: .01 }; this.pose('bow'); this.a.set({ ear: -.3 }); } else if (h.t > 5) { this.sit(); } }
      else if (h.k === 2 && h.t > .24) { h.k = 3; h.t = 0; const s = Math.sign((m.x - w.x) * me.v.r.x + (m.z - w.z) * me.v.r.z) || 1; if (d < 34 && low) { me.c.push({ x: me.v.r.x * s * 6, y: 2.2, z: me.v.r.z * s * 6 }); me.a.hit({ roll: -s * 2.2, bob: 1.2 }); lsfx('pat', { v: .9 }); S.mood(me, 'startled'); S.later(.9, () => S.mode === 'roam' && S.mood(me, 'happy')); } } else if (h.k === 3 && h.t > .8) { if (--this.fun > 0 && v > 5) { h.k = 0; h.t = .2; this.pose('stalk'); } else this.sit(); }
    } else if (st === 'sit') { this.look(d < 90 ? m : null); if ((this.t0 -= dt) < 0) this.home(); else if (d < 16 && v > 8) this.home(); }
    else if (st === 'wash') { this.a.set({ pit: -.85 + .16 * Math.sin(this.t * 7), yaw: -.55 }); if ((this.t0 -= dt) < 0) this.sleep(); if (d < 14 && v > 4) { this.st = 'up'; this.t0 = .4; this.pose('stand'); } }
    // it never stands where a car is: it steps aside, and what is too quick for that goes below it
    if (this.st !== 'nap' && !this.air && low && d < 11.5) { const k = (11.5 - d) / (d || 1); this.p.x += (w.x - m.x) * k / K * Math.min(1, dt * 14); this.p.z += (w.z - m.z) * k / K * Math.min(1, dt * 14); if (v > 14 && d < 9.5) this.air = { v: 27, y: .01 }; } if (this.sway && this.st === 'hunt' && this.h.k === 0) { this.dir += Math.sin(this.t * 15) * .012; }
    this.act(dt);
  }
  half(m) { return Math.sign(m.z) === Math.sign(this.p.z); }
  beside(m, w, r) { const x = w.x - m.x, z = w.z - m.z, l = Math.hypot(x, z) || 1; return { x: (m.x + x / l * r) / K, z: (m.z + z / l * r) / K }; }
  hunt() { this.st = 'hunt'; this.h = { k: 0, t: 0 }; this.fun ||= 2 + (R() * 2 | 0); this.stop(); this.pose('stalk'); this.a.set({ tail: .5, wag: .8, ear: -.4 }); }
  sit() { this.st = 'sit'; this.t0 = 3; this.fun = 0; this.rest = 35 + R() * 30; this.stop(); this.pose('sit'); this.a.set({ tail: .35, wag: .2, ear: 0 }); }
  home() { this.st = 'walk'; this.bed = (this.bed + 1 + (R() * (this.beds.length - 1) | 0)) % this.beds.length; this.pose('stand'); this.a.set({ tail: -.7, wag: .15, ear: 0, yaw: 0, pit: 0 }); this.go(this.way(this.beds[this.bed]), 46, () => this.settle()); }
}
