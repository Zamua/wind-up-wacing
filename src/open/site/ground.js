// The ground of the building site, for everybody who walks on it. The same shapes as in bake/site.py: change both. Places are written as there: x to the east, y to the north.
import { clamp } from '../beast.js';
const PI = Math.PI, ss = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
export const KH = 6, BED = -53, P = (x, y, z = KH, yaw = 0) => ({ x, y: z, z: -y, yaw }), XC = y => -50 + 22 * Math.sin(y * .008 + 1), PIPE = P(50, -200, -40, PI);
const HEAPS = [[-905, -255, 120, 58], [-985, -150, 84, 30], [-625, -215, 74, 19]], LEVEL = [[-575, -245, 28, 345], [-1010, -790, 318, 405], [-565, -395, -115, 5], [-770, -630, 330, 405]];
export const FENCE = 405, GATE = [-762, -638], SLAB = [-560, -400, -110, 0], BASKET = P(-905, 232), BARREL = P(-806, 262), TOP = 214, SHELTER = P(-455, 430), KERB = 452, CURB = 620;
function yard(x, y) {
  const e = ss(0, 40, Math.min(x + 1056, 405 - y, y + 345)); let z = KH + e * (1.5 * Math.sin(x * .031 + 1) * Math.cos(y * .027) + .8 * Math.sin(x * .083 + y * .061) + .5 * Math.sin(y * .11 - x * .05)), f = 0; for (const [a, b, r, h] of HEAPS) { const d = Math.hypot(x - a, y - b) / r; if (d < 1) z += h * ss(1, .12, d) * (1 + .05 * Math.sin(x * .19) * Math.sin(y * .23)); }
  for (const [a, b, c, d] of LEVEL) f = Math.max(f, ss(26, 0, Math.max(a - x, x - b, c - y, y - d))); return z + (KH - z) * f;
}
// how high it is at (x, y)
export function hill(x, y) {
  if (y > FENCE + 2) return y > KERB && y < CURB ? 0 : KH; const c = XC(y); if (x > c) { const k = ss(-330, -285, y) * ss(-70, -115, y), fe = c + 62 + (52 - (c + 62)) * k, e = ss(fe, fe + 34, x); return BED + (KH - BED) * e; }
  const wy = ss(-345, -285, y) * ss(-55, -115, y), foot = c - 62, k = ss(foot - 40, foot, x) * (1 - wy) + ss(-385, foot + 18, x) * wy, top = yard(x, y); return top + (BED - top) * k;
}
export const G = (x, z) => hill(x, -z);   // the same as the page counts: z to the south
// ---- what a big animal walks round: [x, y, half length, half width, turned]
const M = 15, BOX = [[-430, 186, 200, 150], [-612, 168, 18, 26], [-590, 372, 25, 25], [-786, 378, 24, 14], [-834, 290, 14, 14], [-778, 238, 14, 14], [-806, 262, 14, 14], [-906, 352, 98, 46], [-987, 120, 58, 62], [-700, -20, 64, 20, .55], [-985, -20, 60, 46, -1.95], [-1040, -156, 40, 30], [-462, -150, 34, 14, 2.5], [-640, 96, 20, 14], [-345, -215, 30, 30], [-822, -158, 14, 14], [-786, -195, 18, 14], [-734, -212, 26, 16], [-690, -215, 24, 16], [-836, -110, 12, 12], [-250, -10, 26, 26], [-1020, -300, 24, 24], [-215, 170, 24, 100]];
const X0 = -1050, Y0 = -335, STEP = 15, NX = 62, NY = 50; let grid = null; const cell = (x, y) => [clamp(Math.round((x - X0) / STEP), 0, NX - 1), clamp(Math.round((y - Y0) / STEP), 0, NY - 1)];
const inside = (x, y, m) => x < X0 + 8 || y > 392 || y < -328 || x > -205 && hill(x, y) < -20 || BOX.some(([a, b, l, w, r = 0]) => { const c = Math.cos(r), s = Math.sin(r), u = (x - a) * c + (y - b) * s, v = -(x - a) * s + (y - b) * c; return Math.abs(u) < l + m && Math.abs(v) < w + m; });
export const free = (x, y, m = M) => !inside(x, y, m), clear = (a, b) => { const n = Math.ceil(Math.hypot(b.x - a.x, b.z - a.z) / 8); for (let i = 1; i < n; i++) if (inside(a.x + (b.x - a.x) * i / n, -(a.z + (b.z - a.z) * i / n), M - 3)) return false; return true; };
// a way from a to b that goes round everything
export function way(a, b) {
  if (clear(a, b)) return [b]; if (!grid) { grid = new Uint8Array(NX * NY); for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) grid[j * NX + i] = inside(X0 + i * STEP, Y0 + j * STEP, M) ? 1 : 0; }
  const near = (x, y) => { const [i, j] = cell(x, y); let q = j * NX + i, d = 1e9; if (!grid[q]) return q; for (let v = -4; v < 5; v++) for (let u = -4; u < 5; u++) { const s = i + u, t = j + v; if (s < 0 || t < 0 || s >= NX || t >= NY || grid[t * NX + s]) continue; const e = Math.hypot(X0 + s * STEP - x, Y0 + t * STEP - y); if (e < d) { d = e; q = t * NX + s; } } return q; };
  const s = near(a.x, -a.z), g = near(b.x, -b.z), from = new Int32Array(NX * NY).fill(-1), cost = new Float32Array(NX * NY).fill(1e9), open = [s], gx = g % NX, gy = g / NX | 0, h = q => Math.hypot(q % NX - gx, (q / NX | 0) - gy); cost[s] = 0; let hit = false;
  while (open.length) { let k = 0, f = 1e9; for (let i = 0; i < open.length; i++) { const e = cost[open[i]] + h(open[i]); if (e < f) { f = e; k = i; } } const q = open[k]; open[k] = open[open.length - 1]; open.pop(); if (q === g) { hit = true; break; } const x = q % NX, y = q / NX | 0; for (let v = -1; v < 2; v++) for (let u = -1; u < 2; u++) { if (!u && !v) continue; const i = x + u, j = y + v; if (i < 0 || j < 0 || i >= NX || j >= NY) continue; const n = j * NX + i; if (grid[n] || u && v && (grid[y * NX + i] || grid[j * NX + x])) continue; const c = cost[q] + (u && v ? 1.414 : 1); if (c < cost[n]) { if (cost[n] > 1e8) open.push(n); cost[n] = c; from[n] = q; } } }
  if (!hit) return [b]; const L = [b]; for (let q = g; q !== s && q >= 0; q = from[q]) L.push({ x: X0 + (q % NX) * STEP, z: -(Y0 + (q / NX | 0) * STEP) }); L.reverse();
  const o = []; let p = a; for (let i = 0; i < L.length;) { let j = L.length - 1; while (j > i && !clear(p, L[j])) j--; o.push(L[j]); p = L[j]; i = j + 1; } return o;   // and without the corners it doesn't need
}
