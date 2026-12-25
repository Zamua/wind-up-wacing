// A small child plays between the path and the picnic. Toys lie still when somebody looks. Whoever keeps driving while it is looking is picked up, driven through the air, and put down where a car like that surely wants to be: at the bread, at the landing, in the sandbox. Being caught is a lift, never a loss.
import { Kid } from './kid.js'; import { V, clamp, facing, turn } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { flat } from '../place.js';
const at = (x, y) => V(x, 0, -y), PI = Math.PI;
// where it walks, and what it does there. hop: into the puddle with both feet, look: what is that over there, dig: something in the grass
const ROUTE = [[1500, -345, 'look', 1640, -640], [1484, -276, 'hop'], [1400, -286], [1244, -300, 'look', 1310, -430], [1168, -386, 'hop'], [1236, -306], [1400, -290, 'look', 1150, -200], [1545, -300], [1700, -318], [1712, -396, 'dig'], [1640, -448, 'look', 1700, -690], [1545, -446, 'dig'], [1490, -404]];
const X0 = 930, X1 = 2060, Y0 = 566, Y1 = 226;   // it stays on this side of the water
export class Child {
  constructor(S, shape) {
    this.S = S; const k = this.kid = new Kid(S.core, S.sess.rv, shape, { x: 1590, y: 0, z: 330, yaw: PI }); this.i = 1; this.m = 'go'; this.t = 0; this.seen = 0; this.no = 0; this.p.y = S.ground(this.p.x, this.p.z); this.trees = (S.sess.J.meta.bare || []).filter(b => b[2] > 9).map(b => [b[0], -b[1], b[2] * .7 + 9]);
    k.told = (w, v = 1) => { const n = S.near(k.p), d = flat(S.sess.me.v.mid, k.p); if (w === 'laugh') tsfx('giggle', { ...n, v: n.v * .8 }); else if (w === 'land') { const q = this.puddle(); if (q) this.splash(q, v); else sfx('thud', { ...n, v: n.v * .3 }); } else if (w === 'step') { sfx('thud', { ...n, v: n.v * .20 * v }); if (d < 90 && S.mode !== 'race') S.sess.shake = Math.max(S.sess.shake || 0, .16 * (1 - d / 90)); } };
  }
  get p() { return this.kid.p; }
  puddle() { return (this.S.sess.J.meta.puddles || []).find(q => Math.hypot(q[0] - this.p.x, -q[1] - this.p.z) < Math.max(q[2], q[3]) + 6); }
  splash(q, k) { const S = this.S, D = S.sess.dust, p = this.p; for (let i = 0; i < 26 * k; i++) { const a = Math.random() * 6.28, v = 8 + Math.random() * 16; D.add(p.x + Math.cos(a) * 5, p.y + .5, p.z + Math.sin(a) * 5, Math.cos(a) * v, 14 + Math.random() * 16 * k, Math.sin(a) * v, .16 + Math.random() * .24, .8, [.62, .74, .72], .7, 40, .3); } sfx('splash', { ...S.near(p), v: .6 }); const c = S.sess.me; if (flat(c.v.mid, p) < 30 && S.mode === 'roam') { for (let i = 0; i < 10; i++) S.later(i * .12, () => S.drip(c.v.mid)); S.mood(c, 'startled'); S.later(1.2, () => S.mode === 'roam' && S.mood(c, 'awake')); } }
  mode(m) { this.m = m; this.t = 0; }
  // it goes there on its own feet, round the trees. true: there
  to(x, z, v, dt, near = 5) {
    const k = this.kid, p = k.p, d = Math.hypot(x - p.x, z - p.z); if (d < near) return true; let y = facing(p, { x, z }); const w = turn(y - k.dir); k.dir += clamp(w, -(v > 60 ? 5 : 2.6) * dt, (v > 60 ? 5 : 2.6) * dt); const g = Math.max(.12, 1 - Math.abs(w) * .7) * v; k.walk(g); p.x += Math.cos(k.dir) * g * dt; p.z -= Math.sin(k.dir) * g * dt;
    for (const [tx, tz, r] of this.trees) { const e = Math.hypot(p.x - tx, p.z - tz); if (e < r && e > .1) { p.x = tx + (p.x - tx) / e * r; p.z = tz + (p.z - tz) / e * r; k.dir += dt * 2; } } return false;
  }
  reach(q) { return q.x > X0 && q.x < X1 && q.z > Y1 && q.z < Y0 && Math.abs(q.y - this.S.ground(q.x, q.z)) < 6; }   // who is up on something is out of its sight
  // you, if it could have you
  spot(dt) {
    const S = this.S, me = S.sess.me, c = me.c, q = me.v.mid, d = flat(q, this.p); if ((this.no -= dt) > 0 || S.mode !== 'roam' || S.rides || d > 200 || !this.reach(q)) { this.seen = 0; return false; }
    const s = this.kid.sees(q) * clamp(1.6 - d / 170, .35, 1), v = Math.abs(c.speed); this.seen = clamp(this.seen + (v > 3 && s > .2 ? s * (.6 + v / 40) : -1) * dt, 0, 1); return this.seen > .45;
  }
  tick(dt) {
    const S = this.S, k = this.kid, me = S.sess.me, q = me.v.mid, p = k.p; if (dt && this.m !== 'scene') {
      this.t += dt; const r = ROUTE[this.i], T_ = this.t; if (this.m !== 'stare' && this.m !== 'run' && S.mode === 'roam') { if (this.spot(dt)) { this.mode('stare'); k.stand(); k.gasp(.7); k.look(q); tsfx('huh', { ...S.near(p), slow: 1.4, v: S.near(p).v }); this.moved = 0; } }
      if (this.m === 'go') { k.look(null); if (this.to(r[0], -r[1], 34, dt)) { k.stand(); this.mode(r[2] || 'next'); this.n = 0; } }
      else if (this.m === 'next') { this.i = (this.i + 1) % ROUTE.length; this.mode('go'); }
      else if (this.m === 'look') { k.look(V(r[3], 20 + 14 * Math.sin(T_), -r[4]), .8); if (T_ > .8 && !this.n) { this.n = 1; k.dir += clamp(turn(facing(p, at(r[3], r[4])) - k.dir), -.9, .9) * .6; } if (T_ > 2.6) { k.look(null); this.mode('next'); } }
      else if (this.m === 'hop') { if (!k.up && T_ > .5 + this.n * .75) { if (this.n++ < 3) k.hop(6 + this.n); else { k.laugh(1.5); this.mode('wait'); } } }
      else if (this.m === 'dig') { if (!this.n) { this.n = 1; k.set({ crouch: .9, hp: -.6 }); } if (T_ > 2.8) { k.set({ crouch: 0, hp: 0 }); this.mode('wait'); } }
      else if (this.m === 'wait') { if (T_ > 1.7) this.mode('next'); }
      // it looks at you. Lie still, and it finds something better to do
      else if (this.m === 'stare') {
        const w = turn(facing(p, q) - k.dir); k.dir += clamp(w, -2.4 * dt, 2.4 * dt); k.look(q); const still = Math.abs(me.c.speed) < 2.2; if (T_ > .9 && !still) this.moved += dt; S.hud.bubble('kid', 'eye', () => k.face.add(V(0, 15, 0))); if (still && !this.dead) { this.dead = 1; S.mood(me, 'asleep'); }
        if (S.mode !== 'roam' || !this.reach(q) || flat(p, q) > 230) this.calm(); else if (this.moved > .30) { this.mode('run'); k.laugh(1); if (this.dead) S.mood(me, 'startled'); this.dead = 0; } else if (T_ > 3.4 && still) { k.set({ hr: .3 }); if (T_ > 4.3) { k.set({ hr: 0 }); this.calm(5); k.smile(0); } }
      }
      else if (this.m === 'run') { S.hud.bubble('kid', 'eye', () => k.face.add(V(0, 15, 0))); k.look(q); this.to(q.x, q.z, 88, dt, 13); if (S.mode !== 'roam' || !this.reach(q)) this.calm(3); else if (flat(p, q) < 17) { S.hud.bubble('kid', null); S.scene(S.constructor.ACT.picked(S), 'picked'); } else if (T_ > 7) this.calm(8); }
      p.y = S.ground(p.x, p.z);
    }
    const far = S.far && S.far(p) === 2 && this.m !== 'scene'; if (!far) k.act(dt);
  }
  calm(no = 2) { const S = this.S; S.hud.bubble('kid', null); if (this.dead && S.mode === 'roam') { S.mood(S.sess.me, 'awake'); S.hop(S.sess.me, .4); } this.dead = 0; this.no = no; this.seen = 0; this.kid.look(null); this.kid.stand(); this.mode('go'); }
  // after the lift it plays on, a good way off
  back() { const S = this.S, q = S.sess.me.v.mid, k = this.kid; let b = 0, bd = 0; ROUTE.forEach((r, i) => { const d = Math.hypot(r[0] - q.x, -r[1] - q.z); if (d > bd) { bd = d; b = i; } }); k.p.set(ROUTE[b][0], 0, -ROUTE[b][1]); k.p.y = S.ground(k.p.x, k.p.z); k.reach(null).fly(0).look(null); k.set({ crouch: 0, hp: 0, hr: 0, jaw: 0, joy: 0 }).stand(); this.i = b; this.dead = 0; this.no = 14 + 22 * Math.min(4, this.had = (this.had || 0) + 1); this.mode('next'); k.act(0); }
  dispose() { this.kid.dispose(); }
}
