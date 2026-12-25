// does anything solid stand on the tracks one follows? Goes along every trail and every way with little lights, in the middle and at both wheels, low and at bonnet height, and says where it runs into something. AT=park,square
export default async ({ open, log }) => {
  const E = process.env, p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); let bad = 0; await p.scr('home'); await p.evaluate(() => __sh.freeze(true));
  for (const id of (E.AT || 'button,park,square,site,night,farm,town').split(',')) {
    await p.evaluate(id => { delete __sh.save.trip; __sh.app.open(id, 0); }, id); await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.sess);
    const r = await p.evaluate(() => { const M = __sh.app.match, S = M.sess, W = S.w.w, me = S.me, out = []; __sh.step(1 / 60, 10); const ray = (o, d, l) => W.castRay(new S.w.R.Ray(o, d), l, true, undefined, undefined, undefined, me.c.body);
      M.ways.forEach((L, i) => { let y = null, last = -99; for (let j = 0; j < L.length - 2; j += 2) { const a = L[j], b = L[Math.min(L.length - 1, j + 3)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, d = { x: (b[0] - a[0]) / l, y: 0, z: (b[1] - a[1]) / l }; if (y === null) y = (M.ground(a[0], a[1], 40) ?? 0); const h = ray({ x: a[0], y: y + 3.2, z: a[1] }, { x: 0, y: -1, z: 0 }, 12); if (h) y = y + 3.2 - h.timeOfImpact;
          for (const s of [-2.2, 0, 2.2]) for (const u of [2.4, 5]) { const o = { x: a[0] - d.z * s, y: y + u, z: a[1] + d.x * s }, q = ray(o, d, 4); if (q && j - last > 8) { last = j; const t = q.collider.translation(), b = q.collider.parent(); out.push(`way ${i}: ${a[0].toFixed(0)},${(-a[1]).toFixed(0)}, height ${y.toFixed(1)}, side ${s} at ${u}: ${b && b.isDynamic() ? 'loose' : 'fixed'} thing at ${t.x.toFixed(0)},${(-t.z).toFixed(0)}`); } } } }); return { n: M.ways.length, out }; });
    log(r.out.length ? 'BAD ' : 'ok  ', `${id}: ${r.n} ways`); for (const q of r.out) { bad++; log('     ', q); }
  }
  log(bad ? 'BAD ' + bad : 'all right');
};
