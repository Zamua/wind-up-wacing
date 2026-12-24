// the street at night, up to the end. PART=stops,scenes,all, and FILM=name (dev/scenes.mjs). ALL=1: everybody comes
import { kit } from '../scenes.mjs';
export default async t => {
  const { log } = t, { E, p, ok, go, run, film, scenes, end } = await kit(t, 'night', 'folk'), parts = (E.PART || 'stops').split(','); if (E.FILM) return film();
  if (parts.includes('stops')) for (const at of [0, 1, 2, 3, 4, 5, 6]) { await go(at); const s = await run(60); ok([0, 3, 4, 5].includes(at) ? s.mode === 'scene' : s.mode === 'roam' && s.k === at, `start at ${at}: ${JSON.stringify(s)}`); }
  if (parts.includes('scenes')) await scenes([[0, 'off', '', 1], [1, 'met', 'M.put(me,P(334,150,6,3.1))', 2], [2, 'late', "M.scene(A.late(M),'late')", 3, 'scene'], [3, 'both', '', 4, 'scene'], [4, 'all', '', 5, 'scene']]);
  // somebody drives it: home along the lights, then pushes, then watches until the map says that it is over
  if (parts.includes('all')) {
    await go(+(E.AT || 0)); await p.evaluate(() => {
      window.NOTE = []; window.TT = 0; let was = ''; window.DRV = dt => {
        TT += dt; const M = __sh.app.match, me = M.sess.me, c = me.c, now = `${M.id} ${M.mode === 'scene' ? M.name : M.mode} k${M.k}`; if (now !== was) { NOTE.push(`${now} ${TT.toFixed(0)}`); was = now; } if (M.mode !== 'roam' || M.id !== 'night' || M.k > 2) { delete me.pi.think; return; }
        const W = M.D.ways()[M.k - 1].filter(q => M.k === 1 || q[0] < c.p.x - 5), t = M.k === 1 ? W[Math.min(W.length - 1, W.reduce((b, q, i) => Math.hypot(q[0] - c.p.x, q[1] - c.p.z) < Math.hypot(W[b][0] - c.p.x, W[b][1] - c.p.z) ? i : b, 0) + 1)] : W[0] || [0, -160]; me.auto = true; me.pi.done = true; me.pi.think = () => { const I = c.input, dx = t[0] - c.p.x, dz = t[1] - c.p.z, a = Math.atan2(dx * c.r.x + dz * c.r.z, dx * c.f.x + dz * c.f.z); I.brake = 0; I.drift = false; I.steer = Math.max(-1, Math.min(1, a * 1.8)); I.gas = Math.abs(a) > 1.2 && c.speed > 12 ? 0 : 1; };
      };
    });
    let s = ''; for (let i = 0; i < +(E.MAX || 130); i++) { s = await p.evaluate(() => { const S = __sh.app.match.sess, f = S.draw; S.draw = () => { const M = __sh.app.match; M && M.trip && M.trip.work(M); }; for (let i = 0; i < 90; i++) { DRV(1 / 30); __sh.step(1 / 30, 1); } S.draw = f; const M = __sh.app.match, c = M.sess.me.c; return `${TT.toFixed(0)} ${M.id} ${M.mode} ${M.name} k${M.k} ${c.p.x | 0},${-c.p.z | 0},${c.p.y | 0} v${c.speed.toFixed(0)} W${M.W.toFixed(1)}${document.querySelector('#hood') ? ' map' : ''}`; }); if (E.TALK) log(s); if (/ map/.test(s)) break; }
    const N = await p.evaluate(() => NOTE.join(', ')), q = await p.evaluate(() => { const M = __sh.app.match, h = document.querySelector('#hood h2'); document.querySelector('#shut') && document.querySelector('#shut').click(); return { id: M.id, h: h && h.textContent, home: M.flag('home'), spring: M.flag('spring'), k: M.trip && __sh.save.trip.k }; }); ok(q.id === 'button' && q.h === 'The end' && q.home && q.spring, `played through: ${N}; ${JSON.stringify(q)}`); const e = await run(60); ok(e.mode === 'roam', 'and on the road again: ' + JSON.stringify(e)); const w = await p.evaluate(() => { const M = __sh.app.match; M.W = 1; return M.W; }); await run(10); ok(w === 1 && await p.evaluate(() => __sh.app.match.W === 3 && document.querySelectorAll('#tale .lamps i.on').length === 4), 'four lamps, and they stay on');
  }
  end();
};
