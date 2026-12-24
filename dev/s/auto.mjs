// the gas by itself is the default on a touch screen, also for saves from before; whoever picks "My thumb" keeps it: node dev/play.mjs dev/s/auto.mjs 951x669t /tmp/au_
export default async ({ open, log }) => {
  let bad = 0; const say = (n, ok, x = '') => { if (!ok) bad++; log(ok ? 'ok  ' : 'FAIL', n.padEnd(46), x); };
  for (const [who, s, want] of [['new player', {}, true], ['save from before', { autoGas: false, seen: { gas: 1, start: 1 } }, true], ['chose the thumb', { gas: 'thumb' }, false]]) {
    const p = await open('Tia', { races: 2, ...s }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.click('#mSet'); const lit = await p.evaluate(() => document.querySelector('#ga .on').textContent); await p.evaluate(() => __sh.ui.home()); await p.evaluate(() => __sh.app.single('living'));
    for (let i = 0; i < 300; i++) { await p.evaluate(() => { const S = __sh.sess; if (S && !S.qd) { S.qd = 1; S.dr = S.draw; S.draw = () => { }; } __sh.step(1 / 60, 6); }); if (await p.evaluate(() => { const M = __sh.app.match; return M.phase === 'race' && M.sess.phase === 'race'; })) break; await p.waitForTimeout(40); }
    const q = await p.evaluate(() => { __sh.step(1 / 60, 90); const b = document.querySelector('.tgas'), r = b.getBoundingClientRect(); __sh.sess.dr({ fade: 0 }); return { v: __sh.sess.me.c.speed, gas: __sh.input.gas, shown: r.width > 0, hint: document.querySelector('#subT').textContent }; });
    say(who, (q.gas === 1) === want && (q.v > 10) === want && q.shown === !want && lit === (want ? 'By itself' : 'My thumb'), JSON.stringify(q) + ' ' + lit); await p.shot(want ? 'auto' : 'thumb');
    if (who === 'new player') { const D = await p.evaluate(() => { const r = document.querySelector('.tslide').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }), c = await p.context().newCDPSession(p); await p.evaluate(() => { const c = __sh.sess.me.c; c.body.setLinvel({ x: 0, y: 0, z: 0 }, true); }); await c.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: D[0], y: D[1], id: 1 }] }); const v = await p.evaluate(() => { __sh.step(1 / 60, 40); return __sh.sess.me.c.speed; }); say('  Drift held while standing backs up', v < -2, v.toFixed(1)); await c.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); }
    await p.context().close();
  }
  log(bad ? bad + ' failed' : 'all good');
};
