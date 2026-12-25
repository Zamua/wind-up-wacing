// a scene begins while the car goes at full speed, on the ground and in the air: how far does it still go? AT=button,park
export default async ({ open, log }) => {
  const E = process.env, p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); let bad = 0; await p.scr('home'); await p.evaluate(() => __sh.freeze(true));
  for (const id of (E.AT || 'button,park,square,farm,town,site,under').split(',')) {
    await p.evaluate(id => { delete __sh.save.trip; __sh.app.open(id, 1); }, id); await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.sess);
    // the scene begins in the middle of the drive, wherever the car happens to be: the same shared code as for all of them
    const r = await p.evaluate(() => { const M = __sh.app.match, S = M.sess, me = S.me, f = S.draw, out = []; S.draw = () => { }; for (const v of [20, 44, 58]) for (const up of [0, 6]) { M.play.stop(); M.tws = []; M.fade = M.fadeTo = 0; if (M.mode !== 'roam') M.roam(); const at = M.D.start(M); M.put(me, { x: at.x, y: at.y, z: at.z, yaw: at.yaw }); __sh.step(1 / 60, 20); if (M.mode !== 'roam') { M.play.stop(); M.roam(); } const c = me.c; if (up) { const q = c.body.translation(); c.body.setTranslation({ x: q.x, y: q.y + up, z: q.z }, true); } c.body.setLinvel({ x: c.f.x * v, y: 0, z: c.f.z * v }, true); const a = { ...c.body.translation() }; M.scene((function* () { yield 2; })(), 'test'); __sh.step(1 / 60, 110); const b = c.body.translation(), l = c.body.linvel(); out.push([v, up, +Math.hypot(b.x - a.x, b.z - a.z).toFixed(1), +Math.hypot(l.x, l.z).toFixed(2), +(a.y - b.y).toFixed(1)]); } S.draw = f; return out; });
    for (const [v, up, far, left, fell] of r) { const ok = far < 4.5 && left < .4; if (!ok) bad++; log(ok ? 'ok  ' : 'BAD ', `${id} at ${v}${up ? ', in the air' : ''}: goes on for ${far}, then ${left}, ${fell} down`); }
  }
  log(bad ? 'BAD ' + bad : 'all right');
};
