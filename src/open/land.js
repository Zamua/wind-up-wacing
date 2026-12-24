// The lie of the land of a place that is one piece of country, with hills, paths and water (meta.land, see bake/park.py). Heights every 12 units, straight between them as in the shapes, so that everybody stands on what one sees.
const bytes = s => { const b = atob(s), a = new Uint8Array(b.length); for (let i = 0; i < a.length; i++) a[i] = b.charCodeAt(i); return a; };
export class Land {
  constructor(M) { const L = M.land; Object.assign(this, { X: L.x, Y: L.y, d: L.d, nx: L.nx, ny: L.ny, wl: L.water, sand: M.sand, pits: M.pits || [], e: bytes(L.edge.z), ed: L.edge.d, en: L.edge.n }); const q = new Uint16Array(bytes(L.z).buffer); this.h = Float32Array.from(q, v => v / L.k + L.base); }
  // a table with a row for every step to the east: what it says at x, y
  at(A, d, nx, ny, x, y) { const u = Math.min(nx - 1.001, Math.max(0, (x - this.X) / d)), v = Math.min(ny - 1.001, Math.max(0, (this.Y - y) / d)), i = u | 0, j = v | 0, a = u - i, b = v - j, k = i * ny + j; return (A[k] * (1 - a) + A[k + ny] * a) * (1 - b) + (A[k + 1] * (1 - a) + A[k + ny + 1] * a) * b; }
  // the ground itself, also under water. pits: what is dug into it, [west, east, south, north, how high it begins in the south, how high it ends]
  y(x, z) { const y = -z; for (const p of this.pits) if (x > p[0] && x < p[1] && y > p[2] && y < p[3]) { const k = (y - p[2]) / (p[3] - p[2]); return p[4] + (p[5] - p[4]) * k * k * (3 - 2 * k); } return y > this.Y ? y > -108 ? 0 : 6 : this.at(this.h, this.d, this.nx, this.ny, x, y); }
  // what one stands on there: the ground, or the sand in the sandbox, which lies higher. sand: [west, east, south, north, how many across, how many along, 20 times how high]
  top(x, z) { const g = this.y(x, z), q = this.sand; if (!q || x < q[0] || x > q[1] || -z < q[2] || -z > q[3]) return g; const [a, b, c, d, n, m, H] = q, u = Math.min(n - 1.001, (x - a) / (b - a) * (n - 1)), v = Math.min(m - 1.001, (-z - c) / (d - c) * (m - 1)), i = u | 0, j = v | 0, e = u - i, f = v - j, k = i * m + j; return Math.max(g, ((H[k] * (1 - e) + H[k + m] * e) * (1 - f) + (H[k + 1] * (1 - e) + H[k + m + 1] * e) * f) / 20); }
  // how deep the water is there, 0 on land
  deep(x, z) { return -z > this.Y ? 0 : Math.max(0, this.wl - this.y(x, z)); }
  // how far to where no grass grows
  free(x, y) { return y > this.Y ? -1 : this.at(this.e, this.ed, this.en[0], this.en[1], x, y) / 8 - 2; }
  on(x, z) { return this.free(x, -z) > 0; }
  edge(x0, x1, y0, y1) { let n = -9; for (let x = x0; x <= x1; x += 5.5) for (let y = y0; y <= y1; y += 5.5) n = Math.max(n, this.free(x, y)); return n > -1 ? (x, y) => this.free(x, y) : null; }
}
