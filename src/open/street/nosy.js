// What goes on in the squirrel's head. A car that moves is a nut that rolls away; one that stands still is a dull thing after a while; and a honk is a fright.
import { V, clamp, lerp, turn } from '../../tale/stage.js'; import { PAWS } from './squirrel.js'; import { tsfx } from '../../tale/sound.js'; import { sfx } from '../../audio.js'; import { P } from './day.js';
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), PI = Math.PI;
export class Nosy {
  constructor(S, sq, home) { this.S = S; this.q = sq; this.home = home; this.m = 'sit'; this.t = 0; this.miss = 0; this.still = 0; this.calm = 0; this.sn = 0; sq.onland = () => { const n = S.near(sq.p); if (n.v > .05) tsfx('pat', { ...n, k: .15, v: n.v * .5 }); }; }
  get me() { return this.S.sess.me; }
  mode(m, o = {}) { const q = this.q; this.m = m; this.t = 0; this.o = o; q.nib = q.dig = q.pat = 0; q.set({ up: 1, lean: 0, crou: 0, curl: 0, tw: 0, hr: 0, ear: 0, tb: 0, ...PAWS.rest }); if (o.route) { this.R = o.route; this.len = o.route.slice(1).map((g, i) => Math.hypot(g[0] - o.route[i][0], g[1] - o.route[i][1])); this.i = 0; this.done = false; this.waits = undefined; } return this; }
  // a honk nearby
  fright(k = 1) { const q = this.q; if (flat(q.p, this.me.v.mid) > 40) return false; if (this.m === 'nosy' && this.st !== 'leap') { q.jump(12, 15); this.go_('shy', 2.4); this.calm = this.S.sess.t + 3; } else if (['sit', 'lead', 'eat'].includes(this.m) && !q.hop) q.jump(6, 0); else return false; tsfx('huh', { ...this.S.near(q.p), v: .5 }); this.S.puff(q.p.clone(), 6, .6); return true; }
  go_(st, t = 0) { this.st = st; this.t = 0; this.left = t; const q = this.q; q.nib = 0; q.set({ lean: 0, crou: 0, tb: 0, hr: 0, tw: 0, up: 1, ...PAWS.rest }); }
  tick(dt) { this.t += dt; const f = this['on_' + this.m]; f && f.call(this, dt); }
  on_sit(dt) { const q = this.q, me = this.me, d = flat(q.p, me.v.mid); if (q.busy) return; if (d < 110) { const y = q.look(me.v.mid); if (Math.abs(y) > 1.1) q.face(me.v.mid); q.set({ lean: clamp((60 - d) / 60, 0, .5), hr: Math.sin(this.t * .8) * .25 }); q.nib = 0; } else { q.nib = 1; q.set({ hy: 0, hp: -.2, lean: 0 }); } if (this.t % 4.2 < dt) q.hit({ flick: 5 }); }
  on_eat() { const q = this.q, d = flat(q.p, this.me.v.mid); if (q.busy) return; q.nib = this.t % 5 < 3.6 ? 1 : 0; if (d < 80 && !q.nib) q.look(this.me.v.mid); else q.set({ hy: 0, hp: -.15 }); }
  // the game of the front yard
  on_nosy(dt) {
    const S = this.S, q = this.q, me = this.me, p = me.v.mid, c = me.c, t = S.sess.t, d = flat(q.p, p), sp = Math.abs(c.speed), H = this.home, away = flat(p, H) > 185 || p.z > -120 || S.stuck; this.still = sp < 1.2 ? this.still + dt : 0; if (!this.st) this.go_('sit'); const st = this.st; if (q.hop && st !== 'leap' && st !== 'chase') return;
    if (away && !['sit', 'home', 'leap', 'bored'].includes(st)) { this.go_('home'); q.go([[H.x, H.z]], 40); return; }
    if (st === 'sit' || st === 'bored') { if (st === 'bored') { q.nib = 1; q.set({ hy: 0, hp: -.2 }); if (this.t < this.left) return; q.nib = 0; } if (d < 130) { if (Math.abs(q.look(p)) > 1) q.face(p); q.set({ lean: .4 }); } if (!away && d < 100 && t > this.calm) { q.hit({ up: 1.4 }).set({ ear: -.2 }); tsfx('huh', { ...S.near(q.p), v: .45 }); this.go_('perk'); } return; }
    if (st === 'home') { if (!q.busy) this.go_('sit'); return; }
    if (st === 'perk') { q.face(p); q.look(p); q.set({ lean: .8, hr: .35 }); if (this.t > 1) this.go_('chase'); return; }
    if (st === 'shy') { q.look(p); if (this.t > this.left) this.go_('chase'); return; }
    if (st === 'chase') {
      if (q.hop) return; if (this.still > 1.1 && d < 60) { this.go_('sniff'); return; } if (d < 23) { this.go_('crouch'); q.face(p); return; } const l = clamp(d / 70, .15, .8), ax = p.x + c.v.x * l * .5, az = p.z + c.v.z * l * .5, k = Math.max(0, d - 17) / Math.max(1, d); q.go([[q.p.x + (ax - q.p.x) * Math.min(k, 24 / d), q.p.z + (az - q.p.z) * Math.min(k, 24 / d)]], d > 60 ? 66 : 50); return;
    }
    // it gets ready: low, its tail trembling. That is the moment to turn away. It aims a little behind whoever is fast, and less so each time
    if (st === 'crouch') { if (this.still > .5) { this.go_('sniff'); return; } q.face(p); q.look(p); q.set({ up: .12, crou: .55, tb: Math.sin(this.t * 34) * .8, ear: .35 }); if (this.t > .85) { const l = [.20, .29, .35][this.miss] ?? .38, R = Math.min(34, flat(q.p, V(p.x + c.v.x * l, 0, p.z + c.v.z * l))), a = Math.atan2(p.z + c.v.z * l - q.p.z, p.x + c.v.x * l - q.p.x), x = q.p.x + Math.cos(a) * R, z = q.p.z + Math.sin(a) * R, y = q.ground(x, z) ?? q.p.y; this.st = 'leap'; this.t = 0; q.set({ crou: 0, tb: 0, up: 0 }); q.want = Math.atan2(-(z - q.p.z), x - q.p.x); q.dir = q.want; q.hop = { a: q.p.clone(), b: V(x, y, z), t: 0, d: .44, h: 6.5 }; tsfx('hop', { ...S.near(q.p), v: .8 }); } else if (d > 40) this.go_('chase'); return; }
    if (st === 'leap') { if (q.hop) return; S.puff(q.p.clone(), 10, .9); const f = V(Math.cos(q.dir), 0, -Math.sin(q.dir)), n = q.p.clone().addScaledVector(f, 2.6), e = Math.min(d, flat(n, p)); if (e < 4.8 && Math.abs(p.y - q.p.y) < 6 && S.mode === 'roam') { this.miss = 0; return S.caught(); } this.miss++; this.go_('puzzled'); S.dodged(this.miss); return; }
    // nothing between its paws. It looks underneath
    if (st === 'puzzled') { q.set({ up: .85, ...PAWS.beg, hp: -.75, hy: Math.sin(this.t * 7) * .3, hr: .2 }); if (this.t > 1.5) { if (this.miss > 2) { this.miss = 0; this.calm = t + 22; this.go_('bored', 9); } else this.go_('chase'); } return; }
    // whoever holds still is smelled at, from quite near
    if (st === 'sniff') {
      if (q.busy) return; if (d > 14.5) { if (sp > 6) return this.go_('chase'); const k = (d - 11.5) / d; q.go([[q.p.x + (p.x - q.p.x) * k, q.p.z + (p.z - q.p.z) * k]], 30); this.t = 0; return; } q.face(p); q.look(p); q.set({ lean: .9 + Math.sin(this.t * 13) * .05, hr: Math.sin(this.t * 2.1) * .35, ...PAWS.reach, px: 5.2, tw: .4 }); if ((this.sn -= dt) < 0) { this.sn = .34; S.sniff(q); } me.eye = () => q.nose;
      if (sp > 3.5) { me.eye = null; this.go_('crouch'); this.t = .3; return; } if (this.t > 3.4) { me.eye = null; q.hit({ flick: 7 }); this.calm = t + 16; this.go_('bored', 8); S.dull(); }
    }
  }
  // away with what it has taken, or a friend that knows the way: it keeps a little ahead and goes as fast as whoever follows. Only when nobody comes after it does it sit down and wait
  on_flee(dt) { this.ahead(dt, 50, PAWS.hold); }
  on_lead(dt) { this.ahead(dt, 44, PAWS.rest); }
  ahead(dt, gap, paws) {
    const q = this.q, me = this.me, p = me.v.mid, R = this.R; if (q.hop) return; const e = R[R.length - 1]; if (this.done ||= Math.hypot(e[0] - q.p.x, e[1] - q.p.z) < 9) { if (this.o.end) { const f = this.o.end; this.o.end = null; f(); } else if (this.m === 'lead') this.on_sit(dt); return; }
    const a = this.on_way(q.p), d = flat(q.p, p), g = this.on_way(p).s > a.s ? -d : d; this.i = a.i; q.v = clamp(Math.abs(me.c.speed) + (gap - g) * 1.2, 0, 118);
    if (q.v < (this.waits ? 10 : 6)) { q.stop(); if (!this.waits) { this.waits = true; this.t = 0; q.set({ up: 1, ...paws, tb: 0 }); } const y = q.look(p); if (this.t > 1 && Math.abs(y) > 1.2) q.face(p); if (this.t > 3) { this.t = 1; q.hit({ up: 2.4, flick: 7 }); } return; }
    if (this.waits !== false) { this.waits = false; q.set({ hy: 0, hp: 0, tb: 0 }); } let s = a.s + 26, k = 0; while (k < R.length - 2 && s > this.len[k]) s -= this.len[k++]; const c = R[k], b = R[k + 1], n = Math.min(1, s / this.len[k]); q.todo = [[lerp(c[0], b[0], n), lerp(c[1], b[1], n)]];
  }
  // the nearest spot of its way: how far along, and on which piece
  on_way(p) { const R = this.R; let best = { d: 1e9 }, s = 0; for (let i = 0; i < R.length - 1; i++) { const [x, z] = R[i], l = this.len[i], u = (R[i + 1][0] - x) / l, w = (R[i + 1][1] - z) / l, k = clamp((p.x - x) * u + (p.z - z) * w, 0, l), d = Math.hypot(x + u * k - p.x, z + w * k - p.z); if (d < best.d) best = { d, s: s + k, i }; s += l; } return best; }
}
