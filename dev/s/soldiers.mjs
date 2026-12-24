// The green plastic soldiers on the pavement in front of your house: all seven kinds, everything they can do, in pictures, and whether they stay on the ground and get where they are sent. node build.mjs --mock; node dev/play.mjs dev/s/soldiers.mjs 951x585t /tmp/soldiers_    PART=still,move,check
import { street, look, strip } from '../cast.mjs';
export default async ({ open, log }) => {
  const bad = [], ok = (v, m) => { log(v ? 'ok  ' : 'BAD ', m); if (!v) bad.push(m); }, part = (process.env.PART || 'still,move,check').split(','), p = await street({ open }, ['park/soldiers.js']);
  // list: [kind, ahead, right, yaw]
  const squad = list => p.evaluate(async list => { if (W.k) { W.k.dispose(); W.L.length = 0; } W.sh ||= await CAST_.beast('park_soldiers'); W.k = new CAST_.Squad(W.S.core, W.S.rv, W.sh, list.map(([k, x, z, w]) => [k, W.at.x + x, 6, W.at.z + z, w]), { ground: () => 6 }); W.heard = {}; W.k.told = (s, what) => { W.heard[what] = (W.heard[what] || 0) + 1; }; W.L.push(dt => W.k.act(dt)); W.go(.3); }, list), run = (f, t = 0) => p.evaluate(([f, t]) => { const k = W.k, L = k.L, PI = Math.PI; eval(f); W.go(t); }, [f, t]);
  const ALL = ['aim', 'kneel', 'lie', 'officer', 'look', 'radio', 'mine'], face = -Math.PI / 2 + .35, a = [12, 3.6, 8], b = [12, 2.4, -6];
  if (part.includes('still')) {
    await squad(ALL.map((k, i) => [k, 5 + i % 4 * 4.6 + (i > 3 ? 2.3 : 0), i > 3 ? -11 : -6, face + (i % 3 - 1) * .4])); await look(p, 'all', [12, 5, 7], [12, 2, -8], 48); await look(p, 'car', [-7, 2.4, -1], [8, 2.6, -7], 60); await look(p, 'back', [14, 6, -24], [12, 2, -8], 45);
    await squad(ALL.map((k, i) => [k, 4 + i * 4, -6, face + (i < 2 ? .6 : 0)])); await look(p, 'face1', [16.6, 5, -2.4], [16, 4, -6], 45); await look(p, 'face2', [28, 4.4, -2.4], [28, 3.9, -6], 45);
  }
  if (part.includes('move')) {
    await squad([['aim', 6, -6, .4], ['officer', 11, -6, -.6], ['mine', 16, -6, -1.2], ['lie', 9, -2, -.4]]); await run('L.forEach(s => s.march([[s.p.x + 6, s.p.z + 1]], 7))'); await strip(p, 'march', 12, .1, a, b, 48); await run('L.forEach(s => s.face({ x: W.at.x + 12, z: W.at.z + 8 }))', 3); await run('k.all(s => s.hop(null, 1.8), .05)'); await strip(p, 'hop', 12, .05, a, b, 48); await run('', 2); await run('k.all(s => s.nod(), 0)'); await strip(p, 'nod', 8, .08, a, b, 48); await run('', 2); await run('k.all(s => s.shake(), 0)'); await strip(p, 'shake', 8, .08, a, b, 48); await run('', 2);
    await run('k.all((s, i) => s.fall(i * 1.6), .12)'); await strip(p, 'fall', 12, .08, a, b, 48); await run('', 2); await look(p, 'lies', a, b, 48); await run('k.all(s => s.up(), .06)'); await strip(p, 'up', 12, .07, a, b, 48);
  }
  if (part.includes('check')) {
    await squad(Array.from({ length: 20 }, (_, i) => [ALL[i % 7], 4 + i % 5 * 5, -6 - Math.floor(i / 5) * 5, i])); const n = await p.evaluate(() => { let n = 0; W.k.g.traverse(o => { n += !!o.isMesh; }); return { n, t: W.sh.G.index.count / 3, kb: 0 }; }); ok(n.n <= 8, `${n.n} draw calls for twenty`); ok(n.t <= 14000, `${n.t} triangles for all seven kinds`);
    // the lowest point of every one while something goes on, at every moment: never below the ground, and not in the air unless it hops
    const low = (f, t) => p.evaluate(([f, t]) => { const k = W.k, L = k.L, V = __sh.toys.T.Vector3, v = new V(), r = { lo: 9, hi: -9 }; eval(f); for (let i = 0; i < t * 60; i++) { W.go(1 / 60); if (i % 3) continue; for (const s of L) { const P = k.pts[s.kind], m = s.matrix(); let y = 99; for (let j = 0; j < P.length; j += 9) y = Math.min(y, v.set(P[j], P[j + 1], P[j + 2]).applyMatrix4(m).y); r.lo = Math.min(r.lo, y - 6); r.hi = Math.max(r.hi, y - 6); } } r.th = L.map(s => s.th); r.busy = k.busy; r.d = L.map(s => s.goal ? Math.hypot(s.p.x - s.goal[0], s.p.z - s.goal[1]) : 0); r.w = L.map(s => s.to ? Math.abs(Math.atan2(Math.sin(Math.atan2(-(s.to.z - s.p.z), s.to.x - s.p.x) - s.dir), Math.cos(Math.atan2(-(s.to.z - s.p.z), s.to.x - s.p.x) - s.dir))) : 0); return r; }, [f, t]);
    const is = (r, m, up, down = -.3) => ok(r.lo > down && r.hi < up && !r.busy, `${m}: lowest point between ${r.lo.toFixed(2)} and ${r.hi.toFixed(2)}${r.busy ? ', still busy' : ''}`);
    is(await low('L.forEach(s => s.nod(2))', 2.5), 'they nod', .3); is(await low('L.forEach(s => s.shake())', 2.5), 'they shake', .3); is(await low('k.all(s => s.hop(null, 2), .05)', 3), 'they hop', 2.4);
    let r = await low('L.forEach(s => s.march([s.goal = [s.p.x + 14, s.p.z - 6]], 8))', 5); is(r, 'they march', .6); ok(Math.max(...r.d) < .5, `they arrive, at most ${Math.max(...r.d).toFixed(2)} beside it`);
    r = await low('L.forEach(s => { s.to = { x: W.at.x + 40, z: W.at.z + 20 }; s.face(s.to); })', 3); is(r, 'they turn', .6); ok(Math.max(...r.w) < .05, `they face it, at most ${(Math.max(...r.w) * 57.3).toFixed(1)} degrees off`);
    r = await low('L.forEach((s, i) => s.fall(i * .9))', 3); is(r, 'they fall', .3, -.35); ok(r.th.every((v, i) => v > (ALL[i % 7] === 'lie' ? .2 : 1)), `they lie, tipped by ${Math.min(...r.th).toFixed(2)} to ${Math.max(...r.th).toFixed(2)}`);
    r = await low('k.all(s => s.up(), .05)', 4); is(r, 'they get up', 4.5, -.6); ok(r.th.every(v => !v), 'all stand again'); const h = await p.evaluate(() => W.heard); ok(h.land && h.fall && h.step, `told: ${JSON.stringify(h)}`);
  }
  log(bad.length ? `${bad.length} BAD` : 'all right');
};
