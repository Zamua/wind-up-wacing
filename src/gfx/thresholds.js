// What stands around the openings of the long way (gfx/way.js) and belongs to neither place: the rim of the pipe in the wall of the shop, the front of the shop behind the bus, the wall below your street, and your front door from inside. Plain boxes in the materials of the place they are seen from.
// The bus is the one place that moves, or rather the town does. It stands at the shop until you are on the roof, and it has to stand below your street when you get to the end. So there is only one number, rem: how much road is left. It follows from how far along the roofs you are, softly, and the shop, the town and the wall all go by it.
import * as T from 'three';
const SHOP = -318, WALL = 590, S = 3150, DOCK = 170, sat = x => x < 0 ? 0 : x > 1 ? 1 : x;
class Bits {
  constructor(W, k) { this.W = W; this.k = k; this.K = W.mats[W.J.parts[k].id]; this.B = new Map(); this.g = new T.Group(); W.V[k].g.add(this.g); this.ms = []; this.amb = Array.from({ length: 6 }, () => new T.Vector3()); }
  put(m, G, o = {}) { const k = m + (o.tint || '') + (o.emit || ''); let b = this.B.get(k); if (!b) this.B.set(k, b = { m, o, P: [], N: [], U: [] }); G = G.index ? G.toNonIndexed() : G; const p = G.attributes.position, n = G.attributes.normal, u = G.attributes.uv, s = this.K[m].scale; for (let i = 0; i < p.count; i++) { const x = [p.getX(i), p.getY(i), p.getZ(i)], v = [n.getX(i), n.getY(i), n.getZ(i)], a = v.map(Math.abs); b.P.push(...x); b.N.push(...v); if (o.uv) b.U.push(o.uv[0] + u.getX(i) * o.uv[2], o.uv[1] + u.getY(i) * o.uv[3]); else b.U.push(...(a[0] >= a[1] && a[0] >= a[2] ? [x[2], x[1]] : a[1] >= a[2] ? [x[0], x[2]] : [x[0], x[1]]).map(q => q / s)); } }
  // from corner to corner
  box(m, x0, x1, y0, y1, z0, z1, o) { this.put(m, new T.BoxGeometry(x1 - x0, y1 - y0, z1 - z0).translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), o); }
  // a sheet that looks along x: f 1 forwards, -1 back
  sheet(m, x, y0, y1, z0, z1, f, o) { this.put(m, new T.PlaneGeometry(z1 - z0, y1 - y0).rotateY(f * Math.PI / 2).translate(x, (y0 + y1) / 2, (z0 + z1) / 2), o); }
  done(at) {
    const { core } = this.W; for (const { m, o, P, N, U } of this.B.values()) { const K = this.K[m], mt = core.mat({}, {}), u = mt.uniforms, G = new T.BufferGeometry(); for (const [k, a, n] of [['position', P, 3], ['normal', N, 3], ['uv', U, 2]]) G.setAttribute(k, new T.BufferAttribute(new Float32Array(a), n)); u.uAmb = { value: this.amb }; u.uTint.value.set(o.tint || K.tint); u.uPbr.value.set(K.rough, K.metal, 0); u.uEmit.value = o.emit ?? K.emit ?? 0; u.uNs.value = K.ns || 1; if (this.haze) u.uHaze = this.haze; const q = new T.Mesh(G, mt); q.userData.nosh = 1; q.tex = K.tex; this.g.add(q); this.ms.push(q); } this.B = null;
    const [x, z] = this.W.J.parts[this.k].off; this.W.V[this.k].light(new T.Vector3(at[0] + x, at[1], at[2] + z), 0, this.amb); return this;
  }
  dress() { const t = this.W.tex[this.k]?.t; if (t === this.t) return; this.t = t; const { core } = this.W; for (const q of this.ms) { const u = q.material.uniforms; u.tA.value = q.tex !== 'plain' && t?.[q.tex + '_a'] || core.white; u.tN.value = t?.[q.tex + '_n'] || core.flat; } }
}
const ART = { market: [0, .317, .536, .1], street: [.63, .157, .219, .055], open: [.244, .146, .102, .066] }, rnd = i => { const s = Math.sin(i * 127.1 + 3.7) * 43758.5; return s - Math.floor(s); };
export class Thresholds {
  constructor(W) {
    this.W = W; this.rem = S; this.v = 0; this.sun = 0; const L = this.L = [this.rim(new Bits(W, 2)), this.shop = this.front(new Bits(W, 3)), this.wall = this.edge(new Bits(W, 3)), this.door(new Bits(W, 5))]; for (const b of L) b.dress();
    const V = W.V[3], s = V.J.meta.scroll; for (const o of V.roll) { const b = o.geometry.boundingBox; o.userData.lo = b.min.x * o.scale.x; o.userData.hi = b.max.x * o.scale.x; } this.scroll = s; this.set();
  }
  // where the drain comes out: a ring of concrete on the wall
  rim(b) { const D = this.W.J.track.doors[1], [ox, oz] = this.W.J.parts[2].off, R = D.r, p = [[R - .3, -.4], [R - .3, 1.5], [R + .3, 2.1], [R + 3.6, 2.1], [R + 4.2, 1.5], [R + 4.2, -.4]].map(v => new T.Vector2(...v)); b.put('wallm', new T.LatheGeometry(p, 56).rotateZ(-Math.PI / 2).translate(D.b[0] - ox, D.b[1] + D.c, D.b[2] - oz), { tint: '#8f8d86' }); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.2832 + .31, r = R + 2; b.put('steel', new T.CylinderGeometry(.55, .55, .5, 12).rotateZ(Math.PI / 2).translate(D.b[0] - ox + 2.3, D.b[1] + D.c + Math.cos(a) * r, D.b[2] - oz + Math.sin(a) * r)); } return b.done([-188, 16, D.b[2] - oz]); }
  // the shop as you leave it behind: the doors, windows full of things, its name above, and the wall it all stands on
  front(b) {
    const x = SHOP, lit = { tint: '#f3f1e4', emit: 1.15 }; b.haze = { value: new T.Vector4() }; b.box('mv_redbrick', x - 8, x - .4, -126, -4, -300, 300); b.box('mv_concr', x - 8, x + 1.4, -4, -1, -300, 300); for (const z of [-250, -170, -90, 90, 170, 250]) b.box('mv_redbrick', x - .4, x + 2.6, -126, -4, z - 5, z + 5);
    for (const [z0, z1] of [[-300, -206], [-62, -44], [42, 58], [202, 300]]) b.box('mv_brown', x - 4, x, -1, 104, z0, z1); b.box('mv_brown', x - 4, x, 102, 140, -300, 300); b.box('mv_concr', x - 5, x + 2, 140, 145, -302, 302);
    for (const [z0, z1] of [[-206, -62], [58, 202]]) {
      b.box('mv_brown', x - 4, x, -1, 10, z0, z1); b.box('mv_brown', x - 4, x, 92, 104, z0, z1); b.sheet('mv_winw', x - 12, 10, 92, z0, z1, 1, lit); for (const y of [30, 50, 70]) { b.box('steel', x - 11.5, x - 7, y - .8, y, z0, z1); let z = z0 + 3, i = y * 7 + (z0 > 0 ? 900 : 0); while (z < z1 - 8) { const w = 5 + rnd(i++) * 5, h = 9 + rnd(i++) * 7, m = ['xred', 'mv_xblue', 'mv_xgreen', 'chuteY', 'cream', 'mv_orange'][rnd(i++) * 6 | 0]; if (rnd(i++) > .12) b.box(m, x - 11, x - 8, y, y + h, z, z + w - .5); z += w; } }
      for (let i = 0; i <= 3; i++) { const z = z0 + (z1 - z0) * i / 3; b.box('steel', x - 2, x + .8, 9, 93, z - 1.1, z + 1.1); } for (const y of [9.5, 92.5]) b.box('steel', x - 2, x + 1, y - 1.2, y + 1.2, z0 - 1, z1 + 1);
    }
    for (const z of [-44, 42]) b.box('steel', x - 2, x + 1, -1, 101, z - 1, z + 1); b.box('steel', x - 2, x + 1, 99.5, 101.5, -45, 43); b.box('black', x - .5, x + 1.4, 109, 135, -73, 71); b.sheet('art3l', x + 1.6, 111, 133, -71.5, 69.5, 1, { uv: ART.market }); b.sheet('art3l', x + .6, 58, 69, 46, 56, 1, { uv: ART.open });
    for (let i = 0; i < 24; i++) { const z = -209 + i * 6.2, q = 55 + i * 6.2; for (const s of [z, q]) b.put(i % 2 ? 'xred' : 'cream', new T.BoxGeometry(20, .5, 6.2).rotateZ(-.42).translate(x + 9, 95, s + 3.1)); } return b.done([x + 60, 30, 0]);
  }
  // the wall at the end of the road. On top of it your street goes on; left and right the sides of its houses
  edge(b) {
    const x = WALL, y = -7.9; b.haze = { value: new T.Vector4() }; b.box('mv_redbrick', x + .1, x + 6, -126, y - 3.6, -330, 330); b.box('mv_concr', x - 2, x + 1, y - 3.6, y, -20, 252); b.box('mv_concr', x - 2, x + 1, y - 3.6, y + 6, -148, -20); b.box('mv_concr', x - 1.6, x + 1, -126, -112, -330, 330); for (let z = -290; z < 300; z += 58) { b.box('mv_redbrick', x - 3, x + .1, -126, y - 3.6, z - 4.5, z + 4.5); b.box('mv_concr', x - 4, x + .1, y - 7, y - 3.6, z - 6, z + 6); }
    b.box('mv_iron', x - 4.4, x - 3.4, -41, -21, 72, 146); b.sheet('art3', x - 4.5, -40, -22, 73, 145, -1, { uv: ART.street });
    b.box('cream', x + .1, x + 9, y - 3.6, 234, -330, -145, { tint: '#d8c7a2' }); b.box('mv_concr', x - 2, x + 9, 230, 236, -332, -143); b.box('mv_redbrick', x + .1, x + 9, y - 3.6, 208, 252, 330); b.box('mv_concr', x - 2, x + 9, 204, 210, 250, 332); let i = 0; for (const [z, L] of [[-184, [46, 112, 178]], [-236, [46, 112, 178]], [276, [46, 104, 162]]]) for (const h of L) { const l = [1, 4, 6].includes(i++); b.box('mv_winf', x - 1, x + .6, h - 21, h + 21, z - 14, z + 14); b.sheet(l ? 'mv_winw' : 'mv_glassd', x - 1.1, h - 18, h + 18, z - 11, z + 11, -1); b.box('mv_winf', x - 1.6, x, h - 1, h + 1, z - 12, z + 12); b.box('mv_winf', x - 1.6, x, h - 18, h + 18, z - .8, z + .8); b.box('mv_concr', x - 3, x, h - 24, h - 21, z - 16, z + 16); }
    b.put('mv_iron', new T.CylinderGeometry(2.2, 2.2, 236, 12).translate(x - 2, 112, -152)); return b.done([x - 40, 10, 0]);
  }
  // the inside of your front door, with the slot you came in by
  door(b) {
    const D = this.W.J.track.doors[4], [ox, oz] = this.W.J.parts[5].off, x = D.b[0] - ox, y = D.b[1], z = D.b[2] - oz, [l, r, d, u] = D.box, red = { tint: '#8f3f30' }, H = 100, w = 27; b.box('red', x - .3, x + .04, 0, y + d, z - w, z + w, red); b.box('red', x - .3, x + .04, y + u, H, z - w, z + w, red); b.box('red', x - .3, x + .04, y + d, y + u, z - w, z + l, red); b.box('red', x - .3, x + .04, y + d, y + u, z + r, z + w, red);
    for (const s of [-1, 1]) { b.box('white', x - .3, x + 1.6, 0, H + 5, z + s * (w + 2.6) - 2.6, z + s * (w + 2.6) + 2.6); b.box('brass', x - .3, x + .5, y + d - 1.6, y + u + 1.6, z + (s < 0 ? l - 1.6 : r), z + (s < 0 ? l : r + 1.6)); } b.box('white', x - .3, x + 1.6, H, H + 5.4, z - w - 5.2, z + w + 5.2); b.box('brass', x - .3, x + .5, y + u, y + u + 1.6, z + l, z + r); b.box('brass', x - .3, x + .5, y + d - 1.6, y + d, z + l, z + r);
    const pan = (y0, y1, z0, z1) => { for (const [a, q, c, e] of [[y0, y0 + 1.1, z0, z1], [y1 - 1.1, y1, z0, z1], [y0, y1, z0, z0 + 1.1], [y0, y1, z1 - 1.1, z1]]) b.box('red', x, x + .5, a, q, z + c, z + e, red); }; pan(56, 94, -22, -2); pan(56, 94, 2, 22); pan(26, 50, -23, -10); pan(26, 50, 10, 23); b.put('brass', new T.SphereGeometry(2.3, 20, 14).translate(x + 3, 44, z - w + 3.6)); b.put('brass', new T.CylinderGeometry(1.8, 2.1, 1.2, 18).rotateZ(Math.PI / 2).translate(x + .5, 44, z - w + 3.6)); b.put('brass', new T.CylinderGeometry(.9, .9, .6, 14).rotateZ(Math.PI / 2).translate(x + .2, 74, z)); for (const h of [14, 50, 86]) b.box('brass', x, x + .8, h - 3, h + 3, z + w - .8, z + w + .4);
    return b.done([x + 16, 22, z]);
  }
  // ---- the road under the bus. at: the place, left: how far the car still has to the end of the roofs, sp: how fast it is
  want(left) { return Math.min(S, Math.max(0, left - DOCK) * S / (948 - DOCK)); }
  drive(k, left, sp, dt, cut) {
    if (k < 3) { this.rem = S; this.v = 0; } else if (k > 3) { this.rem = 0; this.v = 0; } else if (cut) { this.rem = this.want(left); this.v = 0; }
    else if (this.rem > 0) { const d = this.rem - this.want(left), go = left > 950 ? 0 : 150 * Math.min(1.9, Math.max(.12, 1 + d / 420)), end = Math.sqrt(2 * 80 * this.rem) + 3; this.v += Math.max(-140 * dt, Math.min(75 * dt, Math.min(go, end) - this.v)); let v = this.v; if (left < 120) v = Math.max(v, this.rem / Math.max(.12, (left - 12) / Math.max(20, sp))); this.rem = Math.max(0, this.rem - v * dt); }
    this.sun = k < 3 ? 0 : k > 3 ? 1 : (t => t * t * (3 - 2 * t))(sat((880 - left) / 600)); this.set();
  }
  set() { const o = S - this.rem, V = this.W.V[3]; V.odo = o - 40; this.shop.g.position.x = -o; this.wall.g.position.x = this.rem; this.shop.g.visible = o < 1700; this.wall.g.visible = this.rem < 2000; }
  // how far away the opening stands from where it is when one drives through
  slide(k, w) { return k === 3 && w > 0 ? this.rem : k === 2 && w < 0 ? S - this.rem : 0; }
  // k: whether it may be looked through
  shut(k, w) { return k === 3 && w > 0 ? this.rem > 1500 : k === 2 && w < 0 ? S - this.rem > 1700 : false; }
  // past which plane nothing of the town is left, and which pieces of it are wholly beyond
  clip(ox) { const o = S - this.rem, near = o < 1700; return near ? new T.Vector4(1, 0, 0, -(ox + SHOP - 14 - o)) : new T.Vector4(-1, 0, 0, ox + WALL + .5 + this.rem); }
  // how much of the haze of the far end still lies on your street
  mist(w) { return w > 0 ? sat((this.rem - 800) / 700) : 0; }
  tick(on) { for (const b of this.L) b.dress(); if (!on) return; const o = S - this.rem; for (const m of this.W.V[3].roll) { const x = m.position.x; m.visible = x + m.userData.lo < WALL + this.rem && x + m.userData.hi > SHOP - o; } }
  // the sun comes up while you ride, so that it stands right when your street comes into sight. The shop goes into the haze behind, the wall comes out of it ahead
  sky(p) { if (p !== 3 && p !== 4) return; const U = this.W.core.U, A = this.W.J.parts, m = A[3].meta, n = A[4].meta, k = this.sun, L = (a, b, i) => a[i] + (b[i] - a[i]) * k; U.uMoon.value.set(L(m.moonDir, n.moonDir, 0), L(m.moonDir, n.moonDir, 1), L(m.moonDir, n.moonDir, 2)).normalize(); U.uHaze.value.set(L(m.haze, n.haze, 0), L(m.haze, n.haze, 1), L(m.haze, n.haze, 2), L(m.haze, n.haze, 3)); for (const [b, f] of [[this.shop, sat((S - this.rem - 1100) / 600)], [this.wall, sat((this.rem - 1300) / 700)]]) { b.haze.value.copy(U.uHaze.value); b.haze.value.w += .012 * f * f; } }
  dispose() { for (const b of this.L) { b.g.removeFromParent(); this.W.core.drop(b.ms.map(q => q.material)); for (const q of b.ms) { q.geometry.dispose(); q.material.dispose(); } } }
}
