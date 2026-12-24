// Driving about without a course: nothing counts, and whoever tips over or gets stuck is put back where it last stood well.
import { add } from '../sim/math.js';
export class Wander {
  constructor(w) { this.w = w; }
  tick() { }
  locate(c, dt) {
    c.idx = -1; c.lat = c.w_ = c.lost = c.out = c.offK = 0; c.cut = null; const L = c.spots || (c.spots = []), q = L[L.length - 1]; if (c.ground > 3 && c.u.y > .93 && (!q || this.far(c, q.p) > 30)) { L.push({ p: add(c.p, c.u, -.62), f: { ...c.f }, u: { ...c.u } }); if (L.length > 14) L.shift(); }
    return c.wantBack || c.flip >= 1.1 || c.p.y <= this.w.base - 4 || this.w.unstick(c, dt) ? this.rescue(c) : false;
  }
  far(c, p) { return (p.x - c.p.x) ** 2 + (p.y - c.p.y) ** 2 + (p.z - c.p.z) ** 2; }
  rescue(c) { const L = c.spots || []; c.wantBack = null; let s = L.pop(); while (L.length && this.far(c, s.p) < 16) s = L.pop(); s = s || c.base_; if (!s) return false; c.place(s.p, s.f, s.u); c.at = null; c.stuck = 0; c.ghost = 1.2; c.events.push(['rescue']); return true; }
}
