// are the files of the place next door fetched before one gets there, also when its opening opens only later? Street, step 4, then step 6
export default async ({ open, log }) => {
  const p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); await p.scr('home');
  await p.evaluate(() => { __sh.freeze(true); __sh.app.open('button', 4); });
  await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.sess);
  await p.evaluate(() => { window.FF = []; const f = window.fetch; window.fetch = (u, ...a) => { FF.push(String(u.url || u).split('/').pop()); return f(u, ...a); }; });
  const go = n => p.evaluate(n => { const M = __sh.app.match, S = M.sess, f = S.draw; S.draw = () => { M.trip.watch(M.trip.cur, 1 / 30); }; for (let i = 0; i < n; i++) __sh.step(1 / 30, 1); S.draw = f; }, n);
  const see = () => p.evaluate(() => ({ t: +__sh.app.match.trip.t.toFixed(1), ahead: [...__sh.app.match.trip.far], files: FF }));
  await go(150); const a = await see(); log('closed', JSON.stringify(a)); await p.evaluate(() => __sh.app.match.to(6)); await go(60); const b = await see(); log('open', JSON.stringify(b)); if (!b.ahead.includes('park') || !b.files.length) throw new Error('the park was not fetched ahead'); log('all right');
};
