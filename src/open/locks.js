// Locked spots: seen on the way, plainly shut, and plainly showing what they want. Behind each sits a lost toy, whose poster hangs somewhere else. None of them is needed to get on.
// this.lock({ id, at, item, toy, home, near, open, shut }) in live_(). at: what is locked, home: [[x, z], ...] the way the toy hops off, open: a generator (S, L), what happens before it comes out, was: called at the start when it is open already, tall: how far above you it may be and still be seen
// last: a generator (S, L, t) for how it leaves, instead of hopping off along home
// this.poster(toy, at, yaw, w): its poster
import { log, note } from './log.js'; import { Toy, Poster } from './toys.js'; import { V, facing, rel } from '../tale/stage.js'; import { tsfx } from '../tale/sound.js'; import { sfx } from '../audio.js'; import { pict } from './things.js';
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
export const found = toy => log().found.includes(toy);
export class Locks {
  constructor(S) { this.S = S; this.L = []; this.P = []; }
  add(o) { const L = { near: 15, up: 5, see: 46, tall: 26, ...o }; L.free = log().open.includes(L.id); if (L.free) L.was && L.was(this.S, L); this.L.push(L); return L; }
  poster(toy, at, yaw, w) { const p = new Poster(this.S, toy, at, yaw, w, found(toy)); this.P.push(p); return p; }
  // what the horn would do here, and what one sees that is shut
  think(can) {
    const S = this.S, p = S.sess.me.v.mid; for (const L of this.L) {
      if (L.free) continue; const h = Math.abs(p.y - L.at.y), d0 = flat(p, L.at), d = d0 + (h < 26 ? 0 : 1e3), on = d0 < L.see && h < L.tall && (!L.seen_ || L.seen_()), has = S.have(L.item), at = () => V(L.at.x, L.at.y + L.up, L.at.z); S.hud.bubble('k' + L.id, on && !(has && d < L.near) ? pict(L.item) : null, at); if (!on) continue;
      if (!log().seen.includes(L.id)) { log().seen.push(L.id); note(); } if (has && d < Math.min(L.see, L.near + 16)) S.wants(L.item); if (has && d < L.near) can.push(['lock', pict(L.item), at, 1, () => S.scene(this.play(L), 'lock')]);
    }
  }
  *play(L) {
    const S = this.S, me = S.sess.me; this.now = L; S.map.carry(L.item); S.mood(me, 'firm'); me.eye = () => V(L.at.x, L.at.y + 2, L.at.z); yield .3; if (L.open) yield* L.open(S, L); const c = L.from || L.at, t = this.toy(L, c), b = { x: c.x, y: c.y, z: c.z, yaw: facing(c, me.v.mid) }; t.yaw = b.yaw; t.p.set(c.x, c.y, c.z);
    // two eyes in the light, and it does not quite believe it
    S.cam(b, [17, 3.4, -8], [1, 2, 0], 38, { e2: [14, 3, -6], d: 4 }); sfx('tick', { v: .5 }); yield .5; const f = rel(b, 6, 0, 0); yield t.hop({ x: f.x, y: S.ground(f.x, f.z, c.y), z: f.z }, 2.6, .42); tsfx('pat', { v: .6 }); me.eye = () => t.p.clone().setY(t.p.y + 2); S.mood(me, 'curious'); yield .5; for (const s of [.7, -1.4, .7]) { t.yaw += s; t.sv = 3; sfx('tick', { v: .4 }); yield .32; }
    S.mood(me, 'happy'); S.honk(me, .7); for (let i = 0; i < 3; i++) { yield t.hop(t.p, 2.8 + i * .6, .32); tsfx('pat', { v: .5 }); yield .05; } S.hud.bubble('t', 'heart', () => t.p.clone().setY(t.p.y + 5.4), { t: 2 }); tsfx('found', { v: .8 }); yield 1.3; if (L.last) return yield* L.last(S, L, t); t.go(((typeof L.home === 'function' ? L.home() : L.home) || [[f.x + 40, f.z + 20]]).map(q => ({ x: q[0], z: q[1] })), (x, z) => S.ground(x, z, t.p.y), 5); yield 1.3;
  }
  toy(L, c) { return L.t ||= (() => { const t = new Toy(this.S, L.toy, V(c.x, c.y, c.z), 0); this.S.extra.push(t); return t; })(); }
  done(snap) { const L = this.now, S = this.S; if (!L) return; this.now = null; L.free = true; const g = log(); if (!g.open.includes(L.id)) g.open.push(L.id); if (!g.found.includes(L.toy)) g.found.push(L.toy); note(); S.hud.bubble('k' + L.id, null); if (snap) { L.was && L.was(S, L); if (L.t) L.t.show(false); } for (const p of this.P) p.is(found(p.toy)); S.roam(); S.mood(S.sess.me, 'warm'); S.later(1.4, () => S.mood(S.sess.me, 'awake')); }
  marks() { return this.L.filter(L => !L.free && log().seen.includes(L.id)).map(L => [pict(L.item), L.at.x, L.at.z, 1]); }
  tick(dt) { for (const L of this.L) { const t = L.t; if (!t) continue; t.tick(dt); if (L.free && t.on && !t.path.length && !t.q) t.show(false); } }
  dispose() { for (const p of this.P) p.dispose(); this.P = []; }
}
