// The loose piece of track on its tower of blocks, and how it comes down. Where it is at any moment is worked out in sim/span.js.
import * as T from 'three'; import { PropsView } from './fx.js'; import { vgeo, box } from './pieces.js'; import { sfx } from '../audio.js'; import { G } from '../sim/car.js'; import { RIM } from '../sim/span.js';
const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), ORANGE = '#f0560f', BLUE = '#1f5fae', DOWN = 3.2;
export class SpanView {
  constructor(view, span) {
    this.v = view; this.s = span; const S = span.S, W = span.W, core = view.core, P = [], X = [], C = [], M = [], c = new T.Color(); this.at = [];
    // its outline from below left round to below right. Every edge has corners of its own, so that edges stay sharp
    const line = o => [[-W - .3 - o, -.34 - o], [-W - .3 - o, RIM + o], [-W + .12 + o, RIM + o], [-W + .3 + o, .02 + o], [W - .3 - o, .02 + o], [W - .12 - o, RIM + o], [W + .3 + o, RIM + o], [W + .3 + o, -.34 - o]];
    const run = (from, to, o, col, ro) => { const L = line(o); c.set(col); for (let e = 0; e < 8; e++) { const a = L[e], b = L[(e + 1) % 8]; let n = -1; for (let i = from; i <= to; i++) { const k = this.at.length; for (const q of [a, b]) { this.at.push([i, q[0], q[1]]); P.push(0, 0, 0); C.push(c.r, c.g, c.b); M.push(ro * 255, 0, 0, 0); } if (n >= 0) X.push(n, n + 1, k, k, n + 1, k + 1); n = k; } } };
    run(0, S.length - 1, 0, ORANGE, .3); for (let i = 0; i < S.length - 1; i += 16) run(i, Math.min(S.length - 1, i + 1), .07, BLUE, .4); run(S.length - 2, S.length - 1, .07, BLUE, .4);
    const g = this.g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(P), 3)); g.setAttribute('normal', new T.BufferAttribute(new Float32Array(P.length), 3)); g.setAttribute('col', new T.BufferAttribute(new Float32Array(C), 3)); g.setAttribute('mr', new T.BufferAttribute(new Uint8Array(M), 4, true)); g.setIndex(X); this.m = view.dyn(); this.o = view.add(new T.Mesh(g, this.m)); this.o.frustumCulled = false;
    // the same tape that marks the course holds it on the table
    { const a = S[0], t = [box(1.7, .05, W * 2 - .7, 1.9, .14, 0)]; for (const s of [-1, 1]) t.push(box(1.7, .05, 3.4, 1.9, .07, s * (W + 1.9)), box(1.7, RIM, .06, 1.9, RIM / 2 + .06, s * (W + .36))); this.tg = vgeo(t.map(q => [q, BLUE, .75])); this.tm = view.dyn(); const o = this.tape = view.add(new T.Mesh(this.tg, this.tm)); o.position.set(a.x - Math.cos(a.a) * 4.2, span.at.y, a.z - Math.sin(a.a) * 4.2); o.rotation.y = -a.a; }
    this.b = new PropsView(core, view.rv, { props: span.blocks.map((q, i) => ({ k: 'block', b: q.b, c: 0, id: i })), w: span.w.w, R: span.w.R }, view.tex); this.shape(0); this.light();
  }
  shape(t) {
    const S = this.s.S, A = this.g.attributes.position, v = V(), end = S[S.length - 1], T1 = Math.sqrt(2 * end.fall / G), k = t > T1 ? t - T1 : -1, sw = k > 0 ? 1.1 * Math.exp(-k * 5) * Math.abs(Math.sin(k * 13)) : 0; for (let i = 0; i < this.at.length; i++) { const [j, l, u] = this.at[i], q = S[j]; this.s.put(v, q, l, u, t); A.setXYZ(i, v.x, v.y + (sw ? sw * (q.s / this.s.run) ** 4 : 0), v.z); } A.needsUpdate = true; this.g.computeVertexNormals();
  }
  light() { const h = this.v.S.hall, S = this.s.S, a = this.s.age(), u = this.m.uniforms.uAmb.value, six = Array.from({ length: 6 }, () => V()), w = [0, .35, .65, .95], sum = Array.from({ length: 6 }, () => V()); for (const k of w) { const q = S[Math.floor(k * (S.length - 1))], p = this.s.put(V(), q, 0, 2.4, a); this.v.rv.light(p, h, six); six.forEach((e, i) => sum[i].addScaledVector(e, 1 / w.length)); } u.forEach((e, i) => e.copy(sum[i])); this.v.rv.light(V(S[0].x - 3, this.s.at.y + 1.5, S[0].z), h, this.tm.uniforms.uAmb.value); }
  frame(dt, blob) {
    const S = this.v.S, s = this.s, t = s.age(), open = s.t0 !== null; if (open && !this.still) { this.shape(t); this.light(); const T1 = Math.sqrt(2 * s.foot.fall / G); if (t > T1 && !this.hit) { this.hit = 1; if (t < T1 + 1) { const p = V(s.foot.x, 1, s.foot.z); this.v.sound('bump', p, 1.7); sfx('thud', { ...S.near(p) }); this.v.smoke(p, 34, { r: 4, v: 9, s: 1.2 }); S.shake = Math.max(S.shake || 0, .25 + .5 * S.near(p).v); } } if (t > DOWN) { this.still = 1; } } else if (this.hall !== S.hall) this.light();
    if (open && !this.clat && t < 1.5) { this.clat = 1; for (let i = 0; i < 9; i++) setTimeout(() => { if (!S.dead && !S.mute) { const n = S.near(V(s.tower.x, 3, s.tower.z)); sfx('wood', { pan: n.pan, v: Math.min(1, n.v * (1.5 - i * .1)) }); } }, i * 95 + Math.random() * 60); }
    this.hall = S.hall; if (open && t > 1) for (let i = s.S.length - 1; i > 0; i -= 3) { const q = s.S[i], h = s.at.y - q.fall; if (h > 9) break; blob(q.x, 0, q.z, 6.2 * (1 - h / 13)); } this.b.tick(dt, S.hall);
  }
  dispose() { this.b.dispose(); this.g.dispose(); this.tg.dispose(); }
}
