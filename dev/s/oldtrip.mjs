// trips saved before the fields and the town were there: they go on where they were, and the way to the new places is open to them.   ONLY=mid,end
const T0 = { v: 1, by: null, have: [], open: [], seen: [], found: [], birds: [], fog: {} }, A = {
  mid: { ...T0, at: 'park', by: 'toad', k: { button: 6, park: 3 }, f: { won_button: 1, post: 1 }, have: ['cap'], fog: { park: btoa('\x05'.repeat(500)) } },
  gate: { ...T0, at: 'park', by: 'toad', k: { button: 6, park: 5 }, f: { won_button: 1, won_park: 1, post: 1 }, have: ['cap'], birds: [['park', 'park', 1200, 0, -400, 0]], fog: { park: btoa('\xff'.repeat(500)) } },
  end: { ...T0, at: 'button', by: null, k: { button: 6, park: 5, square: 7, under: 6, site: 6, night: 6 }, f: { won_button: 1, won_park: 1, post: 1, home: 1 }, have: ['cap'], birds: [['park', 'park', 1200, 0, -400, 0], ['button', 'button', 300, 0, -100, 0]], fog: {} } };
export default async ({ open, log }) => {
  let bad = 0; const ok = (v, m) => { log(v ? 'ok  ' : 'BAD ', m); if (!v) bad++; };
  for (const n of (process.env.ONLY || Object.keys(A).join()).split(',')) {
    const p = await open(n, { races: 9, seen: {}, tale: 99, vol: 0, trip: A[n] }); await p.scr('home'); await p.evaluate(() => { __sh.freeze(true); __sh.app.open(); });
    await p.waitForFunction(() => { const M = __sh.app.match; return M && M.sess && M.sess.me && M.mode; }, null, { timeout: 60000 });
    const run = s => p.evaluate(s => { const M0 = __sh.app.match, S = M0.sess, f = S.draw; S.draw = () => { }; try { for (let i = 0; i < s * 30; i++) __sh.step(1 / 30, 1); } catch (e) { return { err: e.stack.slice(0, 400) }; } finally { S.draw = f; } __sh.step(1 / 30, 1); const M = __sh.app.match, c = M.sess.me.c.p; return { at: __sh.save.trip.at, mode: M.mode, k: { ...__sh.save.trip.k }, x: Math.round(c.x), y: Math.round(-c.z), h: +c.y.toFixed(1) }; }, s);
    const r = await run(5); ok(!r.err && r.at === A[n].at && Object.entries(A[n].k).every(([q, v]) => r.k[q] >= v), `${n} goes on: ${JSON.stringify(r)}`); await p.shot(n); await p.context().close();
  }
  log(bad ? 'BAD ' + bad : 'all right');
};
