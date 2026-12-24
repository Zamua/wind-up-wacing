// node bake/way.mjs [from]: The Long Way Home is six places, each made by its own script (bake/play.py, drain.py, market.py, bus.py, way_street.py, home.py; OUTD=out/way/). This lays them out side by side as one place with one course from the first start line to the pillow.
// Shapes keep the coordinates of their own place, what the physics and the rules use (course, solid parts, loose toys) is moved to where the place lies.
import fs from 'fs'; const FROM = process.argv[2] || 'out/way', TO = process.argv[3] || 'public/data';
// off: where it lies, x and z. a, b: from where to where the course of the place is used, measured from its own start line. ex: exposure. time: on the clock that hangs over the race
const L = [
  { id: 'play', name: 'Playground', time: '4:10', off: [-440, -230], a: -48, b: 1378, ex: 1.5, meta: { sky: 'park' } },
  { id: 'drain', name: 'Storm drain', time: '4:40', off: [0, -230], a: -24, b: 921, ex: 2.25 },
  { id: 'market', name: 'Supermarket', time: '5:15', off: [440, -230], a: -14, b: 1001, ex: 1.5 },
  { id: 'bus', name: 'Bus roof', time: '5:50', off: [-136, 640], a: -20, b: 940, ex: 1.35, drop: 20, meta: { far: 3400, dome: 8, haze: [.62, .33, .34, .00065] } },
  { id: 'street', name: 'Your street', time: '6:20', off: [-440, 230], a: -20, b: 1172.5, ex: 1.35, meta: { far: 3400, dome: 8, haze: [.72, .52, .46, .0006] } },
  { id: 'home', name: 'Home', time: '6:50', off: [0, 230], a: -20, b: 704, ex: 1.6, goal: 696 }];
const r3 = v => Math.round(v * 1e3) / 1e3, out = []; let at = 0; const put = b => { while (at % 4) { out.push(Buffer.alloc(1)); at++; } const o = at; out.push(b); at += b.length; return o; };
const J = { name: 'longway', bounds: [1e9, -1e9, 1e9, -1e9, 0], meshes: [], cols: [], props: [], glows: [], slots: [], anim: [], parts: [] }, mats = {}, P = [], U = [], W = [], St = [], styles = [], segs = [], cuts = []; let base = 0, start = 0;
L.forEach((q, k) => {
  const j = JSON.parse(fs.readFileSync(`${FROM}/${q.id}.json`)), f = fs.readFileSync(`${FROM}/${q.id}.bin`), mt = JSON.parse(fs.readFileSync(`${FROM}/mats_${q.id}.json`)), [ox, oz] = q.off, cut = (o, n) => Buffer.from(f.subarray(o, o + n)), F = (o, n) => new Float32Array(f.buffer.slice(f.byteOffset + o, f.byteOffset + o + n * 4));
  // the course: a closed line in the file, whose way back runs far below the floor. s is measured along it from the start line
  const t = j.track, n = t.n, p = F(t.p, n * 3), u = F(t.u, n * 3), w = F(t.w, n), st = f.subarray(t.st, t.st + n), s = [0]; for (let i = 0; i < n; i++) { const e = (i + 1) % n; s.push(s[i] + Math.hypot(p[e * 3] - p[i * 3], p[e * 3 + 1] - p[i * 3 + 1], p[e * 3 + 2] - p[i * 3 + 2])); }
  const len = s[n], pick = []; for (let i = 0; i < n; i++) if (s[i] - len >= q.a) pick.push([s[i] - len, i]); for (let i = 0; i < n; i++) if (s[i] <= q.b) pick.push([s[i], i]); const n0 = P.length / 3; pick.forEach(([d, i]) => { if (!k && d === 0) start = P.length / 3; P.push(p[i * 3] + ox, p[i * 3 + 1], p[i * 3 + 2] + oz); U.push(u[i * 3], u[i * 3 + 1], u[i * 3 + 2]); W.push(w[i]); const y = t.styles[st[i]]; if (!styles.includes(y)) styles.push(y); St.push(styles.indexOf(y)); });
  segs.push([n0, P.length / 3]); const a = pick[0][0], b = pick.at(-1)[0], s0 = k ? base : a, g = d => r3(s0 + d - a); for (const c of j.meta.cuts || []) cuts.push({ k, a: g(c.a), b: g(c.b), p: c.p.map(e => [r3(e[0] + ox), r3(e[1]), r3(e[2] + oz), e[3]]) }); if (q.goal) J.goal = g(q.goal); base = g(b);
  // solid parts, loose toys
  for (const c of j.cols) { const v = F(c.p, c.v * 3); for (let i = 0; i < c.v; i++) { v[i * 3] += ox; v[i * 3 + 2] += oz; } J.cols.push({ ...c, k, p: put(Buffer.from(v.buffer)), x: put(cut(c.x, c.i * 4)) }); } for (const e of j.props) J.props.push({ ...e, p: [e.p[0] + ox, e.p[1], e.p[2] + oz] });
  // what is seen
  const M = j.meshes.map(m => { (mats[q.id] = mats[q.id] || {})[m.m] = mt[m.m]; return { ...m, p: put(cut(m.p, m.v * 8)), n: put(cut(m.n, m.v * 4)), u: put(cut(m.u, m.v * 4)), l: put(cut(m.l, m.v * 4)), x: put(cut(m.x, m.i * (m.v > 65535 ? 4 : 2))) }; });
  const G = j.grid, N = G.nx * G.ny * G.zs.length * 18, { cuts: _, end: _e, noend: _n, title: _t, zs: _z, ...meta } = j.meta; Object.assign(meta, q.meta); J.parts.push({ id: q.id, name: q.name, time: q.time, off: q.off, ex: q.ex, drop: q.drop, bounds: j.bounds, lmr: j.lmr, lmp: j.lmp, pano: j.pano, grid: { ...G, o: put(cut(G.o, N)), h: G.h != null ? put(cut(G.h, N)) : null }, meshes: M, track: meta.lawn && { n: segs[k][1] - n0, p: put(Buffer.from(new Float32Array(P.slice(n0 * 3).map((v, i) => i % 3 === 0 ? v - ox : i % 3 === 2 ? v - oz : v)).buffer)), w: put(Buffer.from(new Float32Array(W.slice(n0)).buffer)) }, glows: j.glows.map(e => ({ ...e, p: [r3(e.p[0] + ox), e.p[1], r3(e.p[2] + oz)] })), meta });
  const B = j.bounds, X = J.bounds; X[0] = Math.min(X[0], B[0] + ox); X[1] = Math.max(X[1], B[1] + ox); X[2] = Math.min(X[2], B[2] - oz); X[3] = Math.max(X[3], B[3] - oz); X[4] = Math.max(X[4], B[4]); J.lmr = j.lmr; J.lmp = j.lmp;
  for (const l of ['floor', 'near', 'far', 'env']) if (fs.existsSync(`${FROM}/${q.id}_${l}.webp`)) fs.copyFileSync(`${FROM}/${q.id}_${l}.webp`, `${TO}/longway_${q.id}_${l}.webp`);
  console.log(q.name.padEnd(12), `${Math.round(s0)} to ${Math.round(base)}`, `${M.length} meshes`, `${Math.round(at / 1024)} KB so far`);
});
const n = W.length; J.track = { n, styles, segs, start, goal: J.goal, cuts, p: put(Buffer.from(new Float32Array(P).buffer)), u: put(Buffer.from(new Float32Array(U).buffer)), w: put(Buffer.from(new Float32Array(W).buffer)), st: put(Buffer.from(new Uint8Array(St))) }; delete J.goal; J.pano = J.parts[0].pano; J.meta = {}; const cat = J.parts.find(q => q.meta.cat); if (cat) { const c = cat.meta.cat; J.meta.cat = [c[0] + cat.off[0], c[1], c[2] + cat.off[1]]; }
if (fs.existsSync('bake/way.json')) Object.assign(J.meta, JSON.parse(fs.readFileSync('bake/way.json')));   // what is hidden, and where the cars come to rest
fs.writeFileSync(`${TO}/longway.json`, JSON.stringify(J)); fs.writeFileSync(`${TO}/longway.bin`, Buffer.concat(out)); fs.writeFileSync(`${TO}/mats_longway.json`, JSON.stringify(mats)); console.log('finish at', J.track.goal, 'of', base);
