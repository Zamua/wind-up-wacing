// Two eyes in the dark. Something long goes round the pillars, always just outside the light of the candle, and comes nearer when the candle is out. It is far more afraid than you are.
import { V, clamp } from '../../tale/stage.js'; import { flat } from '../place.js'; import { usfx, loop } from './sound.js'; import { P } from './day.js';
const GX = [-200, -120, -40, 40, 120, 200], GY = [-127, -42, 42, 127], NX = GX.length, SHUT = new Set([0 + 3 * NX, 0 + 1 * NX]);   // the crossings of the aisles between the pillars. Not where the camp is, and not where the wheel is
const NODE = GY.flatMap(y => GX.map(x => P(x, y))), next = i => { const x = i % NX, y = i / NX | 0, L = []; if (x) L.push(i - 1); if (x < NX - 1) L.push(i + 1); if (y) L.push(i - NX); if (y < GY.length - 1) L.push(i + NX); return L.filter(q => !SHUT.has(q)); };
const nearest = p => { let b = 0, d = 1e9; NODE.forEach((n, i) => { if (SHUT.has(i)) return; const e = flat(n, p); if (e < d) { d = e; b = i; } }); return b; };
export const inHall = p => Math.abs(p.x) < 240 && Math.abs(p.z) < 170 && p.y < 24 && p.y > -4;
export class Stalk {
  constructor(S, croc) { this.S = S; this.c = croc; this.scare = 0; this.dk = 0; this.planT = 0; this.lidT = 3; this.beat = 0; this.moanT = 9; this.shy = 0; this.home(); }
  home(i = 1 + 2 * NX) { this.c.place(NODE[i], 0); this.c.set({ lid: 1, fill: 1, jaw: .15, glow: .5 }); this.hid = true; }
  // from crossing to crossing, and rather not past the light
  way(to, p, dread) { const c = this.c, a = nearest(c.p), D = new Map([[a, 0]]), from = new Map(), Q = [a]; while (Q.length) { Q.sort((x, y) => D.get(x) - D.get(y)); const i = Q.shift(); if (i === to) break; for (const j of next(i)) { const e = D.get(i) + 1 + (dread && flat(NODE[j], p) < 66 ? 9 : 0); if (e < (D.get(j) ?? 1e9)) { D.set(j, e); from.set(j, i); if (!Q.includes(j)) Q.push(j); } } } const L = []; for (let i = to; i !== undefined; i = from.get(i)) L.unshift(NODE[i]); if (L.length > 1 && flat(L[0], c.p) < 48) L.shift(); return L; }
  // somebody made a noise, or a light goes on right in front of it
  boo(k = 1) { const c = this.c; this.scare = 3.2 * k; this.planT = 0; this.shy++; c.hit({ sq: 5, jaw: 3 }); c.set({ lid: 0 }); this.lidT = 2.5; usfx('squeak', { ...this.S.near(c.p), v: .9, k: .8 }); this.S.later(.22, () => usfx('squeak', { ...this.S.near(c.p), v: .7, k: 1.1 })); }
  tick(dt) {
    const S = this.S, c = this.c, me = S.sess.me, p = me.v.mid, F = S.flame, d = flat(c.p, p), here = inHall(p), lit = F.lit && F.k > .3, was = this.dk; this.dk = lit ? 0 : this.dk + dt; if (lit && was > 1 && here && flat(c.snout, p) < 62) this.boo(); if (here && lit && flat(c.snout, p) < 38 && this.scare <= 0) this.boo(.8);
    let v = 15; if ((this.planT -= dt) < 0) {
      let to; if (this.scare > 0) { this.planT = 1.2; let b = -1e9; NODE.forEach((n, i) => { if (SHUT.has(i)) return; const e = Math.min(190, flat(n, p)) - flat(n, c.p) * .35; if (e > b) { b = e; to = i; } }); } else if (!here) { this.planT = 2; to = p.x > 0 ? 3 + NX : 1 + 2 * NX; } else if (lit) { this.planT = 2.6 + Math.random() * 2.4; let b = -1e9; NODE.forEach((n, i) => { if (SHUT.has(i)) return; const e = flat(n, p); if (e < 72) return; const s = -Math.abs(e - 96) - flat(n, c.p) * .16 + Math.random() * 26; if (s > b) { b = s; to = i; } }); } else { this.planT = .8; to = nearest(p); }
      if (to !== undefined) { const L = this.way(to, p, lit); c.go(!lit && here && this.scare <= 0 && (L.length < 2 || d < 58) ? [{ x: p.x, z: p.z }] : L, 15); }
    }
    if (this.scare > 0) { this.scare -= dt; v = 52; } else if (!lit && here) v = 12 + Math.min(15, this.dk * 2.1); c.max = v;
    // it blinks, it shuts its eyes, and then they are somewhere else
    if ((this.lidT -= dt) < 0) { this.hid = !this.hid; this.lidT = this.hid ? .5 + Math.random() * (lit ? 2.2 : .6) : 2.2 + Math.random() * 3.4; c.set({ lid: this.hid && this.scare <= 0 ? 1 : 0 }); }
    c.watch(V(p.x, p.y + 1, p.z)); c.a.g.glow = clamp((lit ? .30 : .20) + 14 / (d + 20), .2, .75); c.a.g.jaw = lit ? .12 : clamp(1.1 - d / 60, .1, .8);
    if (c.v > 6 && Math.random() < dt * c.v * .12) { const a = c.at('head', V(8, 0, (Math.random() - .5) * 12)); S.drips.ring(a.x, a.z, 1.6); if (Math.random() < .12) usfx('squeak', { ...S.near(c.p), v: .28, k: .7 }); }
    if (here && (this.moanT -= dt) < 0) { this.moanT = 13 + Math.random() * 12; usfx(Math.random() < .5 ? 'growl' : 'moan', { ...S.near(c.p), v: .5 }); }
    if (!lit && here && this.scare <= 0) { if ((this.beat -= dt) < 0) { this.beat = clamp(d / 90, .42, 1.3); usfx('heart', { v: clamp(1.1 - d / 130, .1, .8), wet: .1 }); } if (this.dk > 1.4 && flat(c.snout, p) < 11) return true; }
    return false;
  }
}
