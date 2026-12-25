// does anybody turn on the spot before the start? How far each car's nose is off the road during the countdown and just after it: ROOMS=ship,train node dev/play.mjs dev/s/startgrid.mjs 480x300 /tmp/x_
export default async ({ open, log }) => {
  const p = await open('Robin', { races: 2, seen: {}, tours: {} }); let bad = 0; await p.scr('home'); await p.evaluate(() => __sh.freeze(true));
  for (const r of process.env.ROOMS.split(',')) {
    await p.evaluate(r => { __sh.app.home && __sh.app.home(); __sh.app.start({ cup: false, rooms: [r], skill: 1, cars: 8 }).start(); }, r);
    for (let i = 0; i < 200 && await p.evaluate(() => { const M = __sh.app.match, S = M && M.sess; if (S && !S.qd) { S.qd = 1; S.draw = () => { }; } if (S) __sh.step(.001); return !S || M.phase !== 'count' && S.phase !== 'count'; }); i++) await p.waitForTimeout(150);
    const [top, end, n] = await p.evaluate(() => { const S = __sh.sess, T = S.track, off = c => { const t = T.at(c.s).t; return Math.abs(Math.atan2(t.x * c.f.z - t.z * c.f.x, t.x * c.f.x + t.z * c.f.z)) * 57.3; }; let top = 0, n = 0; while (S.phase !== 'race' && n < 400) { __sh.step(1 / 30, 1); n++; if (n > 5) for (const o of S.cars) top = Math.max(top, off(o.c)); } for (let i = 0; i < 6; i++) __sh.step(1 / 30, 1); return [top, Math.max(...S.cars.map(o => off(o.c))), n]; });
    const ok = top < 12; if (!ok) bad++; log(ok ? 'ok  ' : 'BAD ', `${r}: at most ${top.toFixed(1)} degrees off before the start (${n} steps), ${end.toFixed(1)} just after`);
  }
  log(bad ? `${bad} BAD` : 'all right');
};
