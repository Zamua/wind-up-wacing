// The Long Way Home as you see it: six rooms, of which only the one you are in is drawn. The shapes of the first two are there from the start, those of the others come on the way and stay; the baked light and the materials come and go with you. To the rest of the game this looks like one RoomView.
import * as T from 'three'; import { RoomView } from './room.js'; import { Glows } from './fx.js'; import { loadPart, dropParts } from '../load.js';
export class WayView {
  constructor(core, A) {   // A: what loadRoom brought
    const { J, buf, mats, parts } = A; Object.assign(this, { core, J, mats }); this.tex = parts; this.at = -1; this.jobs = []; this.V = J.parts.map((p, k) => { const v = new RoomView(core, p, buf, parts[k] || { t: {} }, mats[p.id]); v.gl = p.glows.length ? new Glows(core, p.glows) : null; return v; }); this.go(0);
  }
  get ex() { return this.J.parts[this.at].ex; } get low() { return this.J.parts[this.at].meta.base || 0; }
  get ready() { return !!this.tex[this.at]?.up; }
  // into a place: it is shown and lit, the one after it goes to the graphics card now (this is when the picture is dark), and the one after that is fetched
  // from: the first place that may still be needed (in front of the start the toy box looks around)
  go(k, from = k) {
    if (k === this.at) return; this.at = k; const n = this.V.length, keep = [0, 1, 2].map(i => Math.min(from, k) + i).concat(k).filter((i, j, L) => i < n && L.indexOf(i) === j); for (let i = 0; i < n; i++) { const v = this.V[i]; v.lit = false; if (!keep.includes(i) && this.tex[i]) { this.tex[i] = null; v.dress({ t: {} }); } } this.show(); this.V[k].on(); this.sets?.forEach((p, i) => { if (p.g.visible = i === k) p.tick(0, 0, true); }); dropParts(this.J, this.mats, keep); for (const i of keep) this.want(i, i > k + 1);
  }
  show(all) { this.V.forEach((v, i) => { const on = all || i === this.at; v.g.visible = on; if (v.mv) v.mv.g.visible = on; if (v.gl) v.gl.m.visible = on; }); }
  // everything at once, for the one picture behind the loading screen that makes it all ready
  all(on) { this.show(on); this.sets?.forEach((p, i) => { p.g.visible = on || i === this.at; }); }
  want(k, later) { const t = this.tex[k]; if (t && !t.then) { if (!later) this.up(k); return; } if (!t) { const p = this.tex[k] = loadPart(this.core, this.J, this.mats, k, undefined, true); p.then(x => { if (this.dead || this.tex[k] !== p) return; this.tex[k] = x; if (k <= this.at + 1) this.up(k); }).catch(() => { if (this.tex[k] === p) { this.tex[k] = null; setTimeout(() => { if (!this.dead && Math.abs(k - this.at - 1) <= 1) this.want(k, later); }, 1200); } }); } }
  // one picture or shape each frame, so that nothing stutters; the place you stand in at once
  up(k) { const x = this.tex[k]; if (!x || x.then || x.up) return; x.q ||= [...Object.values(x.t), ...Object.values(x)].filter(t => t && t.isTexture); if (k === this.at) while (!this.one(k)); else if (!this.jobs.includes(k)) this.jobs.push(k); }
  one(k) { const x = this.tex[k]; if (!x || !x.q) return true; const t = x.q.shift(); if (t) { this.core.r.initTexture(t); return false; } if (x.shapes && !this.V[k].feed(x.shapes)) return false; x.q = null; x.up = true; this.V[k].dress(x); return true; }
  // which place a point belongs to
  part(p) { const L = this.J.parts; for (let i = 0; i < L.length; i++) { const { bounds: b, off: [x, z] } = L[i]; if (p.x > x + b[0] - 15 && p.x < x + b[1] + 15 && p.z > z - b[3] - 15 && p.z < z - b[2] + 15) return i; } return this.at; }
  here(p) { return this.part(p) === this.at; }
  light(p, hall, out) { return this.V[this.part(p)].light(p, hall, out); }
  movers(buf, tex, world, kit) { this.V.forEach((v, k) => v.movers(buf, this.tex[k] || { t: {} }, null, kit)); this.show(); }
  tick(t, dt, hall, lead) { if (this.jobs.length && this.one(this.jobs[0])) this.jobs.shift(); this.V[this.at].tick(t, dt, hall, lead); }
  // the loose things, one set for each place
  props(make) { this.sets = this.V.map((_, k) => make(k)); this.sets.forEach((p, k) => { p.g.visible = k === this.at; }); return { sets: this.sets, tick: (dt, hall, all) => this.sets[this.at].tick(dt, hall, all), dispose: () => this.sets.forEach(p => p.dispose()) }; }
  dispose() { this.dead = true; for (const v of this.V) { v.gl?.dispose(); v.dispose(); } dropParts(this.J, this.mats, [0, 1]); }
}
