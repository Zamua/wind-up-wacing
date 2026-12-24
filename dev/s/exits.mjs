// the way out of every chapter, from several places at the edge of its circle: nothing may stop the car before the picture is black. CH=1,2 ANG=0,60,-60, SHOT=1 for pictures
export default async ({ open, log }) => {
  let bad = 0; const p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true));
  for (const ch of (process.env.CH || '1,2,3,4,5,6,7').split(',')) for (const a of (process.env.ANG || '0,60,-60').split(',').map(Number)) {
    await p.evaluate(at => { __sh.app.home(); __sh.app.tale(at); }, +ch * 10 + 2); await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.mode === 'roam');
    await p.evaluate(a => { const M = __sh.app.match, me = M.sess.me, X = M.D.exit, O = M.D.out(M), q = O.p[O.p.length - 1], w = Math.atan2(X.z - q[1], X.x - q[0]) + a * Math.PI / 180, r = (X.r || 9) - .8, x = X.x + Math.cos(w) * r, z = X.z + Math.sin(w) * r; M.put(me, { x, y: (X.y || 0) + .1, z, yaw: Math.atan2(z - X.z, X.x - x) }); }, a);
    let R = [], end = false; for (let k = 0; k < 14 && !end; k++) {
      const q = await p.evaluate(() => { const M = __sh.app.match, S = M.sess, out = [], f = S.draw; S.draw = () => { }; for (let i = 0; i < 20; i++) { if (__sh.app.match !== M || M.sess !== S || M.busy) break; __sh.step(1 / 60, 1); if (i % 10 === 9) out.push({ x: +S.me.c.p.x.toFixed(1), y: +S.me.c.p.y.toFixed(2), z: +S.me.c.p.z.toFixed(1), v: +S.me.c.speed.toFixed(1), m: M.mode, dark: +M.fade.toFixed(1) }); } S.draw = f; return { out, end: M.sess !== S || M.busy }; });
      R.push(...q.out); end = q.end; if (process.env.SHOT && !end) { await p.evaluate(() => __sh.step(.001, 1)); await p.shot(`${ch}_${String(a + 100).padStart(3, '0')}_${String(k).padStart(2, '0')}`); }
    }
    const on = R.slice(5).filter(q => q.m === 'scene' && q.dark < .8), v = Math.max(...on.map(q => q.v)), slow = on.slice(3).filter(q => q.v < v * .5); if (slow.length || !on.length) bad++;
    log(slow.length || !on.length ? 'BAD ' : 'ok  ', 'chapter', ch, 'from', a, slow.length ? 'stands at ' + JSON.stringify(slow[0]) : `${on.length} looks, up to ${v}, last ${JSON.stringify(R[R.length - 1])}`);
  }
  if (bad) throw new Error(bad + ' ways out are blocked'); log('all free');
};
