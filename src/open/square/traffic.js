// The cars of the big ones. They come along Button Street and turn off at the corner, or go straight on down Chestnut Road, and they stop for nobody who isn't at least as high as their headlamps.
import { CarView } from '../../gfx/cars.js'; import { V, clamp, turn } from '../../tale/stage.js'; import { sfx } from '../../audio.js';
const K = 58, LONG = 2.12 * K, KINDS = [['picnic', ['#3f6f8f', '#e6e8e4', '#cfd3d6', 8, '']], ['sundae', ['#d8c9a4', '#7a5a3a', '#cfd3d6', 8, '']], ['dozer', ['#7a2a24', '#d9b98a', '#cfd3d6', 8, '']], ['nickel', ['#e4e0d4', '#3f6f56', '#cfd3d6', 8, '']], ['midnight', ['#3f4a56', '#c9c2b2', '#cfd3d6', 8, '']]];
// ways, in x to the east and y to the north. The first two are Button Street: one lane each
const bend = (P, r = 60) => { const L = []; for (let i = 0; i < P.length; i++) { const p = P[i], a = P[i - 1], b = P[i + 1]; if (!a || !b) { L.push(p); continue; } const la = Math.hypot(a[0] - p[0], a[1] - p[1]), lb = Math.hypot(b[0] - p[0], b[1] - p[1]), q = [p[0] + (a[0] - p[0]) / la * r, p[1] + (a[1] - p[1]) / la * r], s = [p[0] + (b[0] - p[0]) / lb * r, p[1] + (b[1] - p[1]) / lb * r]; for (let k = 0; k <= 8; k++) { const t = k / 8, u = 1 - t; L.push([u * u * q[0] + 2 * u * t * p[0] + t * t * s[0], u * u * q[1] + 2 * u * t * p[1] + t * t * s[1]]); } } return L; };
const WAYS = [bend([[2900, 50], [831, 50], [831, 1700]], 90), bend([[831, -1700], [831, -50], [2900, -50]], 90), [[731, 1700], [731, -1700]], [[829, -1700], [829, 1700]]].map(P => { let s = 0; return P.map((p, i) => [...p, s += i ? Math.hypot(p[0] - P[i - 1][0], p[1] - P[i - 1][1]) : 0]); });
export const ZEBRA = 1150; const on = (W, s) => { let i = 1; while (i < W.length - 1 && W[i][2] < s) i++; const a = W[i - 1], b = W[i], k = (s - a[2]) / (b[2] - a[2]); return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, Math.atan2(b[1] - a[1], b[0] - a[0])]; };
export class Traffic {
  constructor(S) { this.S = S; this.stop = null; this.night = 0; this.cars = KINDS.map(([k, p], i) => { const v = new CarView(S.core, S.kit, k, p); v.obj.scale.setScalar(K); v.set({ lamps: 0 }); v.key.visible = false; v.obj.traverse(o => { o.userData.nosh = 1; }); const w = [0, 1, 2, 3, 0][i], W = WAYS[w]; return { v, w, W, len: W[W.length - 1][2], d: [700, 900, 1200, 300, 2300][i], s: 200, top: w < 2 ? 150 + i * 9 : 235 + i * 12, roll: 0, yaw: 0, x: 0, y: 0, c: V() }; }); }
  // nobody but the machine with the brushes is out any more
  shut(v = 1) { this.closed = v; if (v > 1) for (const o of this.cars) if (o.w < 2) { o.off = true; o.d = -300; } }
  get clear() { return this.cars.every(o => o.w > 1 || o.s < 6 || Math.abs(o.x - ZEBRA) > 330); }   // may one go across
  tick(dt) {
    const S = this.S, me = S.sess.me, p = me.v.mid; for (const o of this.cars) {
      const was = o.x; let top = o.top; if (o.w < 2) { for (const W of [o.W]) for (let i = 1; i < W.length; i++) if (Math.abs(W[i][2] - o.d - 60) < 70 && Math.abs(turn(on(W, o.d + 90)[2] - o.yaw)) > .3) top = 92; }
      if (this.stop && o.w < 2) { const at = o.w === 0 ? 2900 - (ZEBRA + 64 + LONG) : o.W.find(q => q[1] === -50)[2] + (ZEBRA - 64 - LONG) - o.W.find(q => q[1] === -50)[0], g = at - o.d; if (g > -30) top = Math.min(top, Math.sqrt(Math.max(0, g - 6) * 2 * 110)); } if (S.halts) for (const q of S.halts(o)) top = Math.min(top, q);
      for (const q of this.cars) if (q !== o && q.w === o.w) { const g = q.d - o.d; if (g > 0 && g < 2 * LONG + 150) top = Math.min(top, q.s, Math.max(0, g - 2 * LONG - 18) * 2); }
      o.s += clamp(top - o.s, -260 * dt, 80 * dt); o.d += o.s * dt; o.roll += o.s * dt / (.42 * K); if (o.d > o.len) { o.d = -200 - Math.random() * 900; o.s = o.top; } if (this.closed && o.w < 2 && (o.d < 60 || o.off)) { o.off = true; o.d = -300; }
      const [x, y, yaw] = on(o.W, Math.max(0, o.d)); o.x = x; o.y = y; o.yaw = yaw; const v = o.v; v.obj.visible = o.d > 0 && !o.off; if (!v.obj.visible) continue; v.obj.position.set(x, 0, -y); v.obj.rotation.y = yaw; v.wheels.forEach(w => { w.m.rotation.z = w.dir * o.roll; }); v.mat.uniforms.uGlow.value.set(.2 + .8 * this.night, 0, o.s < o.top * .7 ? 1 : 0, 0); S.sess.rv.light(o.c.set(clamp(x, 890, 2060), 60, clamp(-y, -680, 200)), 0, v.amb); this.meets(o, p, me, dt);
    } if (this.hit > 0) this.hit -= dt;
  }
  meets(o, p, me, dt) {
    const S = this.S, C = me.c, cx = Math.cos(o.yaw), sy = Math.sin(o.yaw), dx = p.x - o.x, dy = -p.z - o.y, a = dx * cx + dy * sy, r = dx * sy - dy * cx, l = Math.abs(r); if (o.s < 30 || S.mode === 'scene' || p.y > 60) return; if (Math.abs(a) < LONG && l < 130 && !(o.wT > S.sess.t)) { o.wT = S.sess.t + 1.6; sfx('gust', { ...S.near(V(o.x, 20, -o.y)), v: .8 * clamp(1.5 - l / 130, .3, 1) }); }
    if (Math.abs(a) < LONG && l < 112) { const f = dt * 40 * clamp(1.2 - l / 112, 0, 1), s = Math.sign(r) || 1; C.push({ x: (sy * s * .8 + cx) * f, y: 0, z: -(-cx * s * .8 + sy) * f }); if (Math.random() < dt * 24) S.puff(p.clone().setY(p.y - .5), 2, .8); }
    if (!(this.hit > 0) && l > .58 * K && l < .97 * K && p.y < 16 && o.v.d.hubs.some(h => Math.abs(a - h[0] * K) < .46 * K)) { this.hit = 2.2; const s = Math.sign(r) || 1; C.body.setLinvel({ x: (sy * s + cx * .8) * 32, y: 19, z: -(-cx * s + sy * .8) * 32 }, true); C.body.setAngvel({ x: 5, y: 7 * s, z: 6 }, true); sfx('thud', { v: 1 }); sfx('tin', { v: .9 }); S.knocked(-p.z > 0 ? 1 : -1); }
  }
  dispose() { for (const o of this.cars) o.v.dispose(); }
}
