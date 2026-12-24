// the whole story plays by itself, from AT on, without loading in between: it follows the lights, honks, races and leaves. TO_ = where it may stop (chapter * 10 + how far). Fails when nothing moves on, or when the picture stays black
export default async ({ open, log }) => {
  const to = +(process.env.TO_ || 999), p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(at => { __sh.app.tale(at); }, +(process.env.AT || 10));
  let last = '', same = 0, k = 0, t = 0, dark = 0;
  for (let i = 0; i < 4000; i++) {
    const r = await p.evaluate(() => {
      const app = __sh.app, M = app.match; if (!M || !M.D) return { m: 'none' }; if (M.busy) return { m: 'busy' }; const S0 = M.sess, f = S0.draw; S0.draw = () => { };
      const go = (P, v, max = 60) => { const o = M.sess.me; o.auto = true; o.pi.go(P, v); o.pi.max = max; o.to_ = 1; }, me = S0.me, q = me.v.mid;
      if (S0.way && !S0.way.ready) { S0.draw = f; __sh.step(.001, 1); return { m: 'load' }; }
      if (M.mode === 'race' && !me.bot) { me.auto = true; me.bot = new __sh.Bot(me.c, S0.w, 1.1, 9); for (const o of S0.cars) if (o !== me) o.bot = new __sh.Bot(o.c, S0.w, .45, 3); S0.laps = 1; }
      if (M.mode === 'roam') { const course = !S0.w.roam;
        if (course) { if (!me.own_) { me.own_ = 1; const b = new __sh.Bot(me.c, S0.w, .9, 9), was = me.pi.think; me.auto = true; me.pi.think = function (dt) { if (M.mode !== 'roam' || M.sess.w.roam) { delete me.pi.think; me.own_ = 0; me.auto = M.mode !== 'roam'; return was.call(me.pi, dt); } b.think(dt, true, 0); }; } }
        else if (M.can && M.can[0] === 'race' && M.stage < 2) __sh.input.press.add('horn');
        else if ((me.wait_ = (me.wait_ || 0) + 1) % 16 === 0 && [me.was_, me.was_ = { x: q.x, z: q.z }].reduce((a, b) => a && Math.hypot(a.x - b.x, a.z - b.z) < 14)) { me.to_ = 0; __sh.input.press.add('reset'); }   // stands about: what a person would press
        else if (me.pi.done || !me.to_ || (me.age_ = (me.age_ || 0) + 1) > 24) { me.age_ = 0; const n = M.D.way ? M.D.way(M) : M.stage === 2 ? 1 : M.stage ? -1 : 0, P = n >= 0 && M.ways[Math.min(n, M.ways.length - 1)], h = M.host, d = h && Math.hypot(q.x - h.at.x, q.z - h.at.z);
          if (M.can_ && !M.can_.off && M.seen.can) { if (d < 7) M.put(me, M.host.spot(15, 0, Math.PI)); go([[h.at.x, h.at.z]], 22); }
          else if (P) { let b = 1e9, j = 0; P.forEach((a, i) => { const e = Math.hypot(a[0] - q.x, a[1] - q.z); if (e < b) { b = e; j = i; } }); const R = P.slice(j + 3).filter((_, i) => i % 5 === 4); R.push(P[P.length - 1]); if (M.stage === 2 && M.D.exit) R.push([M.D.exit.x, M.D.exit.z]); if (!M.stage && h) R.push([h.at.x, h.at.z]); if (M.D.room === 'street' && P !== M.ways[1]) { const e = P[P.length - 1], a = P[P.length - 4]; R.push([e[0] + (e[0] - a[0]) * 8, e[1] + (e[1] - a[1]) * 8]); } go(R, 24); }
          else if (M.D.room === 'bowling' && M.stage === 1) go([[60, q.z], [120, q.z], [172, q.z]], 40); else if (M.lead) go([[M.lead.v.mid.x, M.lead.v.mid.z]], 20); } }
      const S = S0; let n = 0; for (; n < 24 && M.sess === S && !M.busy; n++) __sh.step(1 / 30, 1); S.draw = f; const T = M.sess; if (!T || M.busy || app.match !== M) return { m: 'busy', n };
      if (n) T.draw && __sh.step(1 / 60, 1); const c = T.me.c; return { m: M.mode, dark: M.fade > .9, ch: M.n, st: M.stage, sc: M.name, W: +M.W.toFixed(2), p: [c.p.x, c.p.y, c.p.z].map(v => Math.round(v)), v: Math.round(c.speed), n, at: +(T.w.track && !T.w.roam ? c.s : 0).toFixed(0), scr: app.ui.cur || '' };
    });
    if (r.m === 'busy' || r.m === 'load') { await p.waitForTimeout(80); if (r.m === 'busy') await p.evaluate(() => __sh.step(.03, 1)); continue; } if (r.m === 'none') { if (last && ++same > 3) { log('the end: back on', await p.evaluate(() => __sh.app.ui.cur), 'saved', await p.evaluate(() => JSON.parse(localStorage.getItem('smallhours.v1')).taleAt), 'game time', t.toFixed(0)); await p.shot('zz_title'); return; } await p.evaluate(() => __sh.step(.03, 1)); await p.waitForTimeout(80); continue; }
    t += r.n / 30; dark = r.dark ? dark + r.n / 30 : 0; if (dark > 4) throw new Error('BLACK for ' + dark.toFixed(1) + 's ' + JSON.stringify(r)); const key = `${r.ch}.${r.st} ${r.m} ${r.m === 'scene' ? r.sc : ''}`; if (key !== last) { log(t.toFixed(0) + 's', key, JSON.stringify(r)); last = key; same = 0; await p.shot(String(k++).padStart(3, '0')); } else if (++same % 60 === 0) log('  still', JSON.stringify(r)); if (same > 420) { await p.shot('stuck'); throw new Error('STUCK ' + JSON.stringify(r)); } if (r.ch * 10 + r.st >= to && r.m === 'roam') { log('stop', t.toFixed(0)); return; }
  }
};
