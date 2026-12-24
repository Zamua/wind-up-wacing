// pictures of the chase camera where a wall stands behind a car. ROOM=living AT=190,200,210 MODE=0
export default async ({ open, log }) => {
  const p = await open('Robin', { races: 2 }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(r => __sh.app.single(r), process.env.ROOM);
  for (let i = 0; i < 300; i++) { if (await p.evaluate(() => { const M = __sh.app.match, S = M.sess; if (S && !S.qd) { S.qd = 1; S.dr = S.draw; S.draw = () => { }; } __sh.step(1 / 60, 12); return M.phase === 'race' && S && S.phase === 'race'; })) break; await p.waitForTimeout(30); }
  await p.evaluate(m => { const S = __sh.sess; S.me.bot = new __sh.Bot(S.me.c, S.w, 1, 9); S.me.auto = true; S.laps = 99; S.camMode = m; window.CAMS = S.cars.map(() => ({ p: S.cam.p.clone(), a: S.cam.a.clone(), f: 60, init: false, dir: S.cam.dir.clone(), up: S.cam.up.clone() })); S.real = S.camera; S.camera = () => { }; S.shot = null; }, +(process.env.MODE || 0));
  for (const at of process.env.AT.split(',')) {
    const r = await p.evaluate(at => { const S = __sh.sess; for (let k = 0; k < 60 * 45; k++) { __sh.step(1 / 60); let got = -1; S.cars.forEach((o, i) => { S.cam = CAMS[i]; S.follow = o; S.real.call(S, 1 / 60, { back: false }); const ds = o.c.s - at; if (got < 0 && ds >= 0 && ds < 5 && (CAMS[i].pit > .12 || S.core.cam.position.distanceTo(o.v.mid) < 4.4 || k > 60 * 32) && o.c.limp <= 0) got = i; }); if (got >= 0) { const o = S.cars[got]; S.cam = CAMS[got]; S.follow = o; S.real.call(S, 1e-4, { back: false }); S.dr({ fade: 0 }); return `${at} car ${got} pitch ${CAMS[got].pit.toFixed(2)} distance ${S.core.cam.position.distanceTo(o.v.mid).toFixed(1)}`; } } return at + ' nobody'; }, +at); log(r); await p.shot('s' + at);
  }
};
