// Small vector helpers on plain {x,y,z}. The simulation has no three.js in it, so it also runs in node.
export const V = (x = 0, y = 0, z = 0) => ({ x, y, z });
export const add = (a, b, s = 1) => V(a.x + b.x * s, a.y + b.y * s, a.z + b.z * s);
export const sub = (a, b) => V(a.x - b.x, a.y - b.y, a.z - b.z);
export const mul = (a, s) => V(a.x * s, a.y * s, a.z * s);
export const dot = (a, b) => a.x * b.x + a.y * b.y + a.z * b.z;
export const cross = (a, b) => V(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x);
export const len = a => Math.hypot(a.x, a.y, a.z);
export const norm = a => { const l = len(a) || 1; return V(a.x / l, a.y / l, a.z / l); };
export const lerp = (a, b, t) => a + (b - a) * t;
export const mixv = (a, b, t) => V(lerp(a.x, b.x, t), lerp(a.y, b.y, t), lerp(a.z, b.z, t));
export const clamp = (x, a, b) => x < a ? a : x > b ? b : x;
export const sat = x => clamp(x, 0, 1);
export const flat = (v, n) => add(v, n, -dot(v, n));
export function rot(q, v) { const { x, y, z, w } = q, tx = 2 * (y * v.z - z * v.y), ty = 2 * (z * v.x - x * v.z), tz = 2 * (x * v.y - y * v.x); return V(v.x + w * tx + y * tz - z * ty, v.y + w * ty + z * tx - x * tz, v.z + w * tz + x * ty - y * tx); }
export const qmul = (a, b) => ({ x: a.w * b.x + a.x * b.w + a.y * b.z - a.z * b.y, y: a.w * b.y - a.x * b.z + a.y * b.w + a.z * b.x, z: a.w * b.z + a.x * b.y - a.y * b.x + a.z * b.w, w: a.w * b.w - a.x * b.x - a.y * b.y - a.z * b.z });
export const qconj = q => ({ x: -q.x, y: -q.y, z: -q.z, w: q.w });
// rotation whose +x is f and whose +y is as close to u as possible
export function basis(f, u) {
  f = norm(f); const r = norm(cross(f, u)); u = cross(r, f); const m00 = f.x, m10 = f.y, m20 = f.z, m01 = u.x, m11 = u.y, m21 = u.z, m02 = r.x, m12 = r.y, m22 = r.z, t = m00 + m11 + m22; let s;
  if (t > 0) { s = .5 / Math.sqrt(t + 1); return { w: .25 / s, x: (m21 - m12) * s, y: (m02 - m20) * s, z: (m10 - m01) * s }; }
  if (m00 > m11 && m00 > m22) { s = 2 * Math.sqrt(1 + m00 - m11 - m22); return { w: (m21 - m12) / s, x: .25 * s, y: (m01 + m10) / s, z: (m02 + m20) / s }; }
  if (m11 > m22) { s = 2 * Math.sqrt(1 + m11 - m00 - m22); return { w: (m02 - m20) / s, x: (m01 + m10) / s, y: .25 * s, z: (m12 + m21) / s }; }
  s = 2 * Math.sqrt(1 + m22 - m00 - m11); return { w: (m10 - m01) / s, x: (m02 + m20) / s, y: (m12 + m21) / s, z: .25 * s };
}
export function rng(seed) { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
