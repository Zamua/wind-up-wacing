// Driving wherever you like: no course to keep to, no lines, no places. What stays of the track is the hold its moulded pieces have on a car.
import { V, add, sub, mul, dot, len, norm } from './math.js'; import { Ground } from './ground.js';
export class Roam {
  constructor(w, { from, tick, off = [] }) {   // off: [x, z, radius], things a car could climb but has no business on
    this.w = w; this.ticks = tick ? [tick] : []; const T = w.track, loop = [...T.St.keys()].filter(i => T.St[i] === 'loop').map(i => T.P[i]);
    this.ground = new Ground(w, { from, skip: (x, y, z) => off.some(o => (o[0] - x) ** 2 + (o[1] - z) ** 2 < o[2] ** 2 && y > 5) || loop.some(p => (p.x - x) ** 2 + (p.z - z) ** 2 < 49 && y < 26), rail: p => { const f = T.find(p, -1); return f.d < f.w / 2 + 6 && ['card', 'plastic', 'soft', 'loop'].includes(f.st); } }); w.roam = this; if (w.span) w.span.shut(this.ground);
  }
  // is there ground next to the track on this side? Then nothing has to keep a car on it
  beside(c, r, sg) { return this.ground.near(add(c.p, r, sg * 4.5), 2, 1) >= 0; }
  tick(dt) { for (const f of this.ticks) f(dt); }
  locate(c, dt) {
    const w = this.w, T = w.track; c.look_ = (c.look_ || 0) - dt; const far = !(c.on_ < 14); if (!far || c.look_ <= 0) { c.look_ = .12 + (c.id % 5) * .01; const f = T.find(c.p, far ? -1 : c.idx); c.on_ = f.d; c.lat = f.lat; c.s = f.s; c.w_ = f.w; c.idx = f.i; if (dt > 0 && f.d < 9 && (f.st !== 'air' || c.air > .05)) w.hold(c, f, dt); }
    c.offK = c.out = 0; if (dt <= 0) return false; if (c.wantBack) { c.wantBack = null; return this.rescue(c, 'reset'); }
    const G = this.ground; c.sure_ = (c.sure_ || 0) - dt; if (c.sure_ <= 0) { c.sure_ = .25; const a = c.ground >= 2 ? G.near(c.p, 2.4, 1) : -2; if (a >= 0) { c.lost = 0; if (c.ground >= 3 && c.u.y > .85 && G.room[a] >= 4) { c.home2 = c.home1; c.home1 = { p: G.pos(a), f: norm(V(c.f.x, 0, c.f.z)) }; } } else if (a === -1 && !(w.span && w.span.mind(c.p) && c.p.y > -1)) c.lost += .25; }
    const why = c.lost > 3.5 ? 'lost' : c.flip > 1.1 ? 'over' : c.p.y < w.base - 4 ? 'deep' : w.unstick(c, dt) ? 'stuck' : null; return why ? this.rescue(c, why) : false;
  }
  rescue(c, why) {
    const h = c.home2 || c.home1; if (!h) return false; const G = this.ground, again = this.w.t - (c.saved_ ?? -99) < 12; c.saved_ = this.w.t; let q = h.p, best = G.near(h.p, 3, 3); if (best >= 0) { let r = -1; for (const o of G.around(best, again ? 11 : 4)) if (G.room[o] > r && !this.w.cars.some(k => k !== c && k.p && len(sub(k.p, G.pos(o))) < 5)) { r = G.room[o]; q = G.pos(o); } }
    c.place(q, h.f, V(0, 1, 0)); c.body.setLinvel(mul(h.f, 6), true); c.lost = 0; c.stuck = 0; c.at = null; c.ghost = 1.6; c.on_ = 99; c.home2 = c.home1 = h; c.events.push(['rescue', why]); return true;
  }
}
