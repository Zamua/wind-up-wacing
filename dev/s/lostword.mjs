// the word to start never reaches the guest
export default async ({ open, log }) => {
  const A = await open('Ada', {}); await A.scr('home'); await A.click('#mNet'); await A.click('#mk'); await A.scr('lob'); const url = await A.evaluate(() => __sh.net.link()), B = await open('Bo', {}, url.slice(url.indexOf('#'))); await B.scr('lob');
  for (const p of [A, B]) await p.evaluate(() => { __sh.freeze(true); window.T0 = performance.now(); setInterval(() => { const t = performance.now(), d = Math.min(.1, (t - T0) / 1000); T0 = t; const S = __sh.sess; if (S && !S.qd) { S.qd = 1; S.draw = () => { }; } __sh.step(d); }, 30); });
  await A.evaluate(() => { const M = __sh.app.match; M.cast(['set', { ...M.set, laps: 1, rooms: ['living', 'kitchen'] }]); const n = __sh.net, f = n.all; n.all = function (m) { if (m[0] === 'count' && !window.K) { window.K = 1; return; } f.call(n, m); }; });
  await A.evaluate(() => __sh.app.match.start());
  for (let i = 0; i < 40; i++) { await A.waitForTimeout(1000); const f = () => { const M = __sh.app.match, S = M && M.sess; return `${M && M.phase} ${S ? S.phase + ' ' + S.clock.toFixed(1) : ''}`; }, a = await A.evaluate(f), b = await B.evaluate(f); log(a, '|', b); if (/race race/.test(b)) break; }
};
