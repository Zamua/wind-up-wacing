// The line: somebody small with three wagons who comes in by the arch, stops at the station, and runs on the rollers in the power house for a while, so that the lamps stay on. Then out again, with whoever wants to go home.
import { Engine, Wagon, Row } from '../farm/engine.js'; import { V, clamp, facing, lerp } from '../../tale/stage.js'; import { wsfx, wloop } from './sound.js'; import { sfx } from '../../audio.js';
export const IN = 4, STOP = 220;   // how far along: outside, at the platform
export class Line {
  constructor(S, there) {
    const R = [[0, -60], [0, -30], ...S.sess.J.meta.rail]; let s = 0; this.L = R.map((p, i) => [...p, s += i ? Math.hypot(p[0] - R[i - 1][0], p[1] - R[i - 1][1]) : 0]); this.len = s; this.S = S; this.e = new Engine(S); const f = S.flag('wagons'); this.W = [0, 1, 2].filter(i => !f || f & 1 << i).map(i => new Wagon(S, i)); this.s = 0; this.v = 0; this.dir = 1; this.on = false; this.st = 'out'; this.t = 0; this.on_ = [];
    this.end = s - 18; this.goal = null; this.show(false); if (there) { this.show(true); this.s = this.end; this.st = 'run'; } this.lay();
  }
  show(v) { this.on = v; this.e.show(v); this.W.forEach(w => w.show(v)); }
  at(s) { const L = this.L; let i = 1; while (i < L.length - 1 && L[i][2] < s) i++; const a = L[i - 1], b = L[i], k = (s - a[2]) / Math.max(1e-6, b[2] - a[2]); return [lerp(a[0], b[0], k), lerp(a[1], b[1], k)]; }
  // of anything that is l long and whose middle is at s: where, and which way it looks
  put(o, s, l) { const a = this.at(s + l / 2), b = this.at(s - l / 2), x = (a[0] + b[0]) / 2, z = (a[1] + b[1]) / 2; o.p.y = .05; o.set(x, z, Math.atan2(-(a[1] - b[1]), a[0] - b[0]), 1); }
  lay() { this.put(this.e, this.s, 7); this.e.want = undefined; this.e.todo = []; this.e.v = 0; this.W.forEach((w, i) => { this.put(w, this.s - 11.9 - i * 10.6, 6.4); }); }
  parts() { return this.on ? [this.e, ...this.W].map(o => ({ x: o.p.x, y: -o.p.z })) : []; }
  seat(i, x = 0) { const w = this.W[Math.min(i, this.W.length - 1)]; return () => [w.at(x, [2.2, 6.95, 6.6][w.i], 0), w.yaw]; }
  // somebody is on the rails in front of it
  blocked() { const S = this.S, p = S.sess.me.v.mid, f = this.dir > 0 ? this.s + 7 : this.s - 38; for (let d = 1; d < 17; d += 2.5) { const q = this.at(f + this.dir * d); if (Math.hypot(q[0] - p.x, q[1] - p.z) < 4.6 && p.y < 9) return d; } return 0; }
  drive(to, top, dt, free) { const g = to - this.s; this.dir = Math.sign(g) || 1; let v = Math.min(top, .6 + Math.sqrt(Math.abs(g) * 9)); const b = free ? 0 : this.blocked(); if (b) { v = Math.min(v, Math.max(0, b - 6)); if (!(this.hT > this.S.sess.t)) { this.hT = this.S.sess.t + 2.8; this.e.toot(1, 2); } } this.v += clamp(v - this.v, -30 * dt, 6 * dt); const d = Math.min(Math.abs(g), this.v * dt); this.s += this.dir * d; this.e.d += this.dir * d; this.W.forEach(w => { w.d += this.dir * d; }); return Math.abs(this.to_(to)) < .05; }
  to_(to) { return to - this.s; }
  tick(dt) {
    const S = this.S, st = this.st; if (!dt) return; this.t += dt; if (this.goal !== null) this.drive(this.goal, this.top || 16, dt, true); else if (S.alive && S.mode !== 'race') {   // at work
      if (st === 'run' && this.t > 26 && S.mode === 'roam') this.next('back'); else if (st === 'back' && this.drive(STOP, 15, dt)) this.next('board'); else if (st === 'board') { if (this.t > 1 && !this.bd) { this.bd = 1; S.board(); } if (this.t > 7) { this.bd = 0; this.next('leave'); this.e.toot(1, 1); } } else if (st === 'leave' && this.drive(IN, 18, dt)) { this.show(false); S.gone(); this.next('out'); } else if (st === 'out' && this.t > 38 && S.mode === 'roam' && S.sess.me.v.mid.z > 50) { this.show(true); this.s = IN; this.next('come'); this.e.toot(1, 2); } else if (st === 'come' && this.drive(STOP, 16, dt)) this.next('stop'); else if (st === 'stop' && this.t > 5) { this.next('work'); this.e.toot(1, 1); } else if (st === 'work' && this.drive(this.end, 13, dt)) this.next('run');
    } if (!this.on) { wloop('hum'); return; } if (this.st === 'run' && S.power.on) { this.e.d += dt * 17; this.W[0].d += 0; const n = S.near(V(-66, 6, 264)); wloop('hum', S.mode === 'away' ? 0 : n.v * .5, n.pan); if ((this.cT = (this.cT || 0) - dt) < 0) { this.cT = 5 + Math.random() * 8; wsfx('crackle', { ...n, v: n.v * .4 }); } } else wloop('hum');
    this.lay(); const e = this.e, p = S.sess.me.v.mid; if (S.mode !== 'scene') e.look(e.p.distanceTo(p) < 46 ? p : null); const s = [e.p.x, e.p.z, e.yaw]; e.smoke = this.st === 'run' ? 1.2 : .5; e.v = 0; e.tick(dt); e.p.x = s[0]; e.p.z = s[1]; e.yaw = s[2]; e.pose(); e.faces(); if ((this.lT = (this.lT || 0) - dt) < 0) { this.lT = .12; e.light(); this.W.forEach(w => w.light()); for (const q of [e.eye, e.pup, e.lid]) q.light(); }
    if (this.v > 1 && this.st !== 'run' && this.st !== 'stop' && this.st !== 'board' && (this.pT = (this.pT || 0) - dt * this.v) < 0) { this.pT = 5; e.puffs(1, .9); const n = S.near(e.p); sfx('tick', { ...n, v: n.v * .2 }); } if (S.mode === 'roam') for (const o of [e, ...this.W]) S.traffic.push(S.sess.me, o.p.x, -o.p.z, o.yaw, o === e ? 6 : 5, 2.7, this.v * this.dir, dt);
  }
  // in a scene: from there to there
  from(s, to, top) { this.show(true); this.s = s; this.goal = to; this.top = top; this.v = top * .7; this.lay(); return () => Math.abs(this.goal - this.s) < .4; }
  next(st) { this.st = st; this.t = 0; this.v = 0; }
  dispose() { wloop('hum'); this.e.dispose(); for (const w of this.W) w.dispose(); }
}
