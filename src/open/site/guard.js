// What goes on in the head under all that hair. Whatever rolls fast is a ball, whoever creeps is only interesting, and somebody who has a real ball is a friend for life.
import { V, clamp } from '../../tale/stage.js'; import { turn } from '../beast.js'; import { sfx } from '../../audio.js'; import { G, way, free, P, KH } from './ground.js'; import { nsfx } from './sound.js'; import { POSE } from './dog.js';
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
export const FOOT = P(-668, 14), OUT = P(-818, 431), LIES = P(-862, 206, KH, -.35);
export class Guard {
  constructor(S, dog) { this.S = S; this.d = dog; this.m = 'nap'; this.t = 0; this.n = 0; this.calm = 0; this.slowT = 0; this.barkT = 3; dog.tread = (run, v) => this.tread(run, v); }
  // nap: at its basket. watch: awake, lets you be. notice, chase, pounce, skid, tired: the game. sniff: you creep. up: you are where it can't go. ball: you have it. after: it runs for the ball. bring: it brings it back. road: outside. out: with its ball
  mode(m, o = {}) { this.m = m; this.t = 0; Object.assign(this, o); const d = this.d, a = d.a; d.shut = m === 'nap'; a.set({ pant: m === 'tired' ? 1 : ['ball', 'bring', 'out', 'road'].includes(m) ? .5 : 0, jaw: 0, brow: 0, roll: 0, ear: 0, wag: ['ball', 'after', 'bring', 'notice', 'chase', 'out', 'tired'].includes(m) ? .5 : m === 'nap' ? 0 : .15, tail: m === 'nap' ? 1 : m === 'up' ? .5 : 0 }); if (m === 'nap') { d.stop(); d.pose('lie'); d.look(null); a.set({ pit: -.35 }); } if (m === 'tired') { d.stop(); d.pose('lie'); nsfx('huff', this.near()); } if (m === 'chase') { this.pathT = 0; d.pose('stand'); } }
  near() { return this.S.near(this.d.nose); }
  tread(run, v) { const S = this.S, n = S.near(this.d.p), k = clamp(v / 70, .15, 1); nsfx('paw', { ...n, k: .5 + k * .6, v: (n.v ?? 0) * (1 + k * 1.6) }); const l = flat(this.d.p, S.sess.me.v.mid); if (l < 90 && v > 30) S.sess.shake = Math.max(S.sess.shake || 0, .16 * (1 - l / 90)); if (v > 40) S.puff(this.d.p.clone().setY(this.d.p.y + 1), 2, 2.4); }
  bark(two) { if (this.bT > this.S.sess.t) return; this.bT = this.S.sess.t + .5; nsfx(two ? 'woofs' : 'woof', { ...this.near(), v: Math.min(1, (this.near().v ?? 0) * 2.6) }); const a = this.d.a; a.hit({ jaw: 9, pit: 3, cp: 1.2 }); if (two) a.in(.24, b => b.hit({ jaw: 9, pit: 3, cp: 1.2 })); }
  home(then) { const d = this.d; d.pose('stand'); d.go([...way(d.p, LIES)], 30, () => { d.face({ x: LIES.x + 40 * Math.cos(LIES.yaw), z: LIES.z - 40 * Math.sin(LIES.yaw) }); d.a.in(.6, () => { if (this.m === 'watch') d.pose('lie'); }); then && then(); }); }
  // at its basket, at once
  lie() { const d = this.d; d.put_(LIES.x, LIES.z, LIES.yaw); d.pose('lie', true); d.look(null); d.a.set({ jaw: 0, nk: POSE.lie.nk, cp: POSE.lie.cp }); this.mode('watch'); }
  // where you will be in a moment
  ahead(o, s) { const c = o.c, p = o.v.mid; return { x: p.x + c.v.x * s, z: p.z + c.v.z * s }; }
  toot() { const S = this.S, l = flat(this.d.p, S.sess.me.v.mid); if (this.m === 'nap' && l < 420) this.wake(); else if ((this.m === 'watch' || this.m === 'sniff' || this.m === 'tired' && this.t > 4) && l < 260) { this.calm = 0; this.mode('notice'); } else if (this.m === 'chase') this.d.a.hit({ ear: -6 }); }
  wake() { this.d.shut = false; this.mode('notice', { slow: 1.3 }); }
  tick(dt) {
    const S = this.S, d = this.d, a = d.a, me = S.sess.me, c = me.c, p = me.v.mid, l = flat(d.p, p), v = Math.abs(c.speed), g = G(p.x, p.z), up = p.y - g > 16 && !(c.v.y < -20), out = -p.z > 412 || p.x > -330; this.t += dt; this.calm -= dt; const t = this.t; if (a.v.pant > .4 && (this.pT = (this.pT || 0) - dt) < 0) { this.pT = .36; const n = this.near(); nsfx('pant', { ...n, v: (n.v ?? 0) * 1.5 }); }
    this.slowT = v < 9 ? this.slowT + dt : 0; const has = S.have('ball');
    switch (this.m) {
      case 'still': case 'idle': break;   // a scene tells it what to do
      case 'nap': if (l < 300 && v > 16 && !up && !out && S.k > 0) this.wake(); if ((this.zT = (this.zT ?? 2) - dt) < 0) { this.zT = 3.4; const n = this.near(); nsfx('huff', { ...n, v: (n.v ?? 0) * .5 }); a.hit({ sq: -3 }); } break;
      case 'watch': d.look(l < 340 ? p : null, .8); if (has) return this.mode('ball'); if (up && S.k >= 3 && t > 2) return this.mode('up'); if (this.calm < 0 && v > 14 && l < 330 && !up && !out && !S.safe()) this.mode('notice'); if (S.k === 3 && t > 5 && !d.busy && d.is === 'lie') this.sigh(dt); break;
      case 'notice': d.stop(); d.pose('stand'); d.face(p, 6); d.look(p); a.set({ ear: -.4 }); if (t > (this.slow || .55)) { this.slow = 0; this.bark(); a.hit({ hp: -1 }); this.mode(has ? 'ball' : v < 9 ? 'sniff' : 'chase'); } break;
      case 'chase': {
        if (has) return this.mode('ball'); if (up) return this.mode(S.k >= 3 || S.k === 2 ? 'up' : 'watch'); if (out || S.safe()) return this.lose(); if (this.slowT > .7) return this.mode('sniff');
        if ((this.pathT -= dt) < 0) { const q = this.ahead(me, clamp(l / 90, .1, .8)); this.pathT = l > 120 ? .5 : .16; d.go(free(q.x, -q.z) ? way(d.p, q) : way(d.p, { x: p.x, z: p.z }), 60 + Math.min(8, S.k)); } d.look(p, .7); if ((this.barkT -= dt) < 0) { this.barkT = 2.4 + Math.random() * 2.4; this.bark(Math.random() < .5); }
        const f = turn(Math.atan2(-(p.z - d.p.z), p.x - d.p.x) - d.dir); if (l < 40 && Math.abs(f) < .5 && d.v > 24 && t > .5) { const q = this.ahead(me, .30), w = Math.atan2(-(q.z - d.p.z), q.x - d.p.x); this.mode('pounce', { w, from: d.p.clone(), len: Math.hypot(q.x - d.p.x, q.z - d.p.z) }); d.stop(); d.pose('bow'); d.v = 88; d.want = w; d.turnV = 3; a.set({ jaw: .6, lift: 0 }).hit({ lift: 34 }); nsfx('huff', { ...this.near(), v: .6 }); } if (t > 26) this.mode('tired'); break;
      }
      // a leap. It decided where to before it jumped: whoever turns now is somewhere else
      case 'pounce': d.v = 88; if (this.touch(p) && !(S.t0 > S.sess.t)) return S.caught(); if (t > .46) { this.n++; S.dodged(this.n); a.set({ jaw: 0 }); this.mode(this.n > 2 ? 'tumble' : 'skid'); } break;
      case 'skid': d.pose('stand'); if (t > .25) { d.face(p, 4); d.look(p); } if (t < .5) S.puff(d.p.clone().setY(d.p.y + 1), 1, 3); if (t > 1.15) this.mode('chase'); break;
      case 'tumble': d.pose('bow'); if (t > .7) { this.n = 0; S.tired(); this.mode('tired'); } break;
      case 'tired': d.look(p, .6); if (S.k === 3 && t > 6) this.sigh(dt); if (t > 15) { this.calm = 5; this.mode('watch'); this.home(); } else if (has) this.mode('ball'); break;
      case 'sniff': {
        if (up || out) return this.mode('watch'); if (v > 13 && t > .5) return this.mode('notice', { slow: .35 }); const far = l > 40; if (far) { if ((this.pathT = (this.pathT || 0) - dt) < 0) { this.pathT = .5; d.pose('creep'); d.go(way(d.p, { x: p.x - (p.x - d.p.x) / l * 29, z: p.z - (p.z - d.p.z) / l * 29 }), 22); } } else { d.stop(); if (d.is !== 'stand') d.pose('stand'); d.face(p, 3); } d.look(p); a.set({ brow: .5, roll: Math.sin(t * .9) > .3 ? .3 : 0, cp: far ? 0 : -.12, wag: .3 });
        if (l < 42 && (this.sT = (this.sT || 0) - dt) < 0) { this.sT = 1.5; nsfx('sniff', { ...this.near(), v: .5 }); a.hit({ pit: -1.2 }); if (l < 32) { me.a.hit({ roll: 1.4 }); S.sniffed(); } } if (v < 3 && t > 5 && l < 42) { this.t = 1.5; this.shove(me); } break;
      }
      // it can't come up there: it waits and is sorry about it
      case 'up': if (has) return this.mode('ball'); if (!up && p.y - g < 6 && t > 1) { this.calm = Math.max(this.calm, .4); return this.mode('watch'); } if (flat(d.p, FOOT) > 24) { if (!d.busy) d.go(way(d.p, FOOT), 44); } else { if (d.is !== 'sit') d.pose('sit'); d.face(p, 3); d.look(p); if ((this.wT = (this.wT ?? 2) - dt) < 0) { this.wT = 6 + Math.random() * 4; nsfx('whine', { ...this.near(), v: .5 }); a.hit({ pit: 1.6 }); a.set({ brow: 1 }); } } break;
      // you have IT. It dances round you and waits for you to throw
      case 'ball': {
        if (!has) return; a.set({ wag: 1, brow: .6 }); d.look(p); if (up) { if (flat(d.p, FOOT) > 26) { if (!d.busy) d.go(way(d.p, FOOT), 60); } else { d.pose('bow'); d.face(p, 5); if ((this.barkT -= dt) < 0) { this.barkT = 1.6 + Math.random() * 1.6; this.bark(true); } } break; }
        if (out) { d.stop(); if (d.is !== 'sit') d.pose('sit'); break; } if (l > 74) { if ((this.pathT = (this.pathT || 0) - dt) < 0) { this.pathT = .4; const q = this.ahead(me, .7); d.go(free(q.x, -q.z) ? way(d.p, q) : way(d.p, p), Math.min(66, 24 + v)); } } else { d.stop(); d.face(p, 6); d.pose(v < 6 ? 'bow' : 'stand'); if ((this.barkT -= dt) < 0) { this.barkT = 2.2 + Math.random() * 2; this.bark(Math.random() < .4); } } if (l < 24) { const k = dt * 60; d.p.x -= (p.x - d.p.x) / l * k; d.p.z -= (p.z - d.p.z) / l * k; } break;
      }
      case 'after': { const b = S.ball, q = b.p, r = flat(d.p, q); d.look(q); a.set({ wag: .9 }); if ((this.pathT = (this.pathT || 0) - dt) < 0) { this.pathT = .22; const w = { x: q.x + b.v.x * .25, z: q.z + b.v.z * .25 }; d.go(free(w.x, -w.z) ? way(d.p, w) : way(d.p, q), 74); } const n = d.nose; if (r < 24 && q.y < n.y + 12 && b.is === 'fly' && t > .5 && (b.n > 1 || q.y - G(q.x, q.z) < 8)) { a.hit({ pit: -4 }); a.set({ jaw: .5 }); if (r < 21 || b.slow) { nsfx('chomp', { ...this.near(), v: .8 }); b.held(() => { const w = d.at('head', V(19.2, -3.4, 0)); return [w, d.b.head.q]; }); a.set({ jaw: .32 }); this.mode('bring'); a.set({ jaw: .32 }); } } break; }
      case 'bring': { a.set({ wag: 1, jaw: .32, pant: 0 }); d.look(p, .7); if (up || out) { if (flat(d.p, FOOT) > 26 && !d.busy) d.go(way(d.p, FOOT), 40); break; } if (l > 34) { if ((this.pathT = (this.pathT || 0) - dt) < 0) { this.pathT = .3; d.go(way(d.p, { x: p.x - (p.x - d.p.x) / l * 27, z: p.z - (p.z - d.p.z) / l * 27 }), 52); } this.near_ = 0; } else { d.stop(); d.face(p, 7); d.look(p); if ((this.near_ = (this.near_ || 0) + dt) > .45) { a.set({ jaw: 0 }).hit({ pit: 5 }); S.given(); this.mode('idle'); a.in(.7, () => this.m === 'idle' && this.mode('ball')); } } break; }
      // behind the bus, as every dog would
      case 'road': { const q = { x: p.x - 66, z: -522 }; a.set({ wag: .6, ear: -.2 }); d.look(p, .5); if ((this.pathT = (this.pathT || 0) - dt) < 0) { this.pathT = .25; if (d.p.z > -430) d.go([P(-700, 392), P(-694, 470), q], 66); else if (d.p.x < q.x - 12) d.go([{ x: q.x + 20, z: q.z }], clamp((q.x - d.p.x) * .9 + Math.max(0, c.speed), 14, 78)); else { d.stop(); d.face({ x: d.p.x + 60, z: d.p.z }); } } if ((this.barkT -= dt) < 0) { this.barkT = 2.6 + Math.random() * 3; this.bark(true); } break; }
      case 'out': d.look(l < 200 ? p : null, .7); if ((this.nT = (this.nT ?? 1) - dt) < 0) { this.nT = .5 + Math.random() * 1.8; a.hit({ jaw: 2.4, pit: -1 }); } break;
    }
  }
  sigh(dt) { const S = this.S, d = this.d; if ((this.gT = (this.gT ?? 1) - dt) > 0) return; this.gT = 9; const b = S.ball.p; d.face(b, 2); d.a.set({ pit: .8, brow: 1 }); nsfx('whine', { ...this.near(), v: .5 }); if (flat(d.p, S.sess.me.v.mid) < 260) S.wish(); }
  shove(me) { const d = this.d, p = me.v.mid, l = flat(p, d.p) || 1, k = 13; d.a.hit({ pit: -2.4, cx: 18 }); sfx('tin', { v: .25 }); me.c.push({ x: (p.x - d.p.x) / l * k, y: 3, z: (p.z - d.p.z) / l * k }); me.a.hit({ roll: 2 }); this.S.puff(p.clone(), 4, 1); }
  // does its muzzle reach you
  touch(p) { const n = this.d.nose; return Math.hypot(n.x - p.x, n.z - p.z) < 10.5 && Math.abs(p.y - this.d.p.y) < 14 || flat(this.d.at('chest'), p) < 11; }
  lose() { this.d.stop(); this.calm = 3; this.mode('watch'); if (!(this.d.p.z < -400)) this.home(); }
}

