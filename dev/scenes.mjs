// What the tests of a place of the open story have in common: start it at a step, let time pass, a sheet of pictures of a scene, pause and skip of every scene.
import fs from 'fs';
export const START = s => { const M = window.M = __sh.app.match, S = M.sess, me = window.me = S.me, A = M.constructor.ACT, P = (x, y, z = 6, yaw = 0) => ({ x, y: z, z: -y, yaw }); if (s) { M.free(); eval(s); } return M.mode; };
export const kit = async ({ open, log }, id, there) => {
  const E = process.env, p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }), bad = [], ok = (v, m) => { log(v ? 'ok  ' : 'BAD ', m); if (!v) bad.push(m); }; await p.scr('home'); await p.evaluate(() => { __sh.freeze(true); });
  const go = async (at, flags = {}) => { await p.evaluate(([id, at, f]) => { delete __sh.save.trip; __sh.app.open(id, at); const { found, ...F } = f; window.F_ = F; if (__sh.save.trip) { Object.assign(__sh.save.trip.f, F); if (found) __sh.save.trip.found = found; } }, [id, at, flags]); await p.till(k => __sh.app.match && !__sh.app.match.busy && __sh.app.match[k], there); await p.evaluate(() => { for (const k in F_) __sh.app.match.flag(k, F_[k]); }); };
  const run = (n, dt = 1 / 30) => p.evaluate(([n, dt]) => { const S = __sh.app.match.sess, f = S && S.draw; if (S) S.draw = () => { }; for (let i = 0; i < n && __sh.app.match; i++) __sh.step(dt, 1); if (S) S.draw = f; const M = __sh.app.match; return M ? { mode: M.mode, name: M.name, k: M.k, g: M.guard && M.guard.m } : { mode: 'gone' }; }, [n, dt]);
  // FILM=name AT=k START='js' EACH=.4 N=40 COLS=5: pictures of one scene or a drive, FROM: seconds before the first one, DRIVE: a function that steers, FLAGS: json
  const film = async (name = E.FILM) => {
    await go(+(E.AT || 0), JSON.parse(E.FLAGS || '{}')); await run(+(E.FIRST || 10)); await p.evaluate(START, E.START || ''); if (E.FROM) log(JSON.stringify(await run(Math.round(E.FROM * 30))));
    const each = +(E.EACH || .4), n = +(E.N || 40), cols = +(E.COLS || 5), W = +(E.PW || 384), u = await p.evaluate(async ([each, n, cols, W, drive]) => { const c = document.getElementById('c'), H = Math.round(W * c.height / c.width), o = document.createElement('canvas'), g = o.getContext('2d'); o.width = W * cols; o.height = H * Math.ceil(n / cols); g.font = '15px sans-serif'; const D = drive && eval(drive); for (let i = 0; i < n; i++) { const M = __sh.app.match, S = M && M.sess; if (!S) break; const f = S.draw, m = Math.max(1, Math.round(each * 30)); S.draw = () => { }; for (let k = 0; k < m; k++) { if (k === m - 1) S.draw = f; if (D) D(M, 1 / 30); __sh.step(1 / 30, 1); } const x = (i % cols) * W, y = Math.floor(i / cols) * H; g.drawImage(c, x, y, W, H); const q = S.me.v.mid; g.fillStyle = '#ff0'; g.fillText(`${(i * each).toFixed(1)} ${M.mode === 'scene' ? M.name : M.mode} k${M.k} ${M.guard ? M.guard.m : ''} ${q.x | 0},${-q.z | 0},${q.y | 0} W${M.W.toFixed(1)}`, x + 5, y + 16); if (i % 6 === 5) await new Promise(r => setTimeout(r, 0)); } return o.toDataURL('image/jpeg', .86); }, [each, n, cols, W, E.DRIVE || '']);
    fs.writeFileSync(`${E.OUT || '/tmp/'}${id}_${name}.jpg`, Buffer.from(u.split(',')[1], 'base64')); log(name, JSON.stringify(await run(1)));
  };
  // L: [step, name, what to do so that it begins, step afterwards, mode afterwards]
  const scenes = async L => {
    for (const [at, name, start, k, mode = 'roam'] of L.filter(q => !E.ONLY || E.ONLY.split(',').includes(q[1]))) {
      await go(at); await run(at || start ? 10 : 1); await p.evaluate(START, start); let s = await run(40); const vis = await p.evaluate(() => { const b = document.querySelector('#pauseB'); return !!b && b.getClientRects().length > 0 && getComputedStyle(b).visibility !== 'hidden'; }); ok(s.mode === 'scene' && s.name === name, `${name} begins: ${JSON.stringify(s)}`); ok(vis, `${name}: pause button to be seen`);
      await p.evaluate(() => document.querySelector('#pauseB').click()); const T = await p.evaluate(() => [...document.querySelectorAll('#scr button')].map(b => b.textContent.trim())); ok(T.some(t => /skip this scene/i.test(t)) && T.some(t => /back to the menu/i.test(t)), `${name}: paused, ${T.join(' | ')}`);
      await p.evaluate(() => document.querySelector('#sk').click()); s = await run(90); const q = await p.evaluate(() => { const c = __sh.app.match.sess.me.c; return [c.p.x | 0, -c.p.z | 0, c.p.y | 0, !!c.ride]; }); ok(s.mode === mode && s.k === k && !q[3], `${name} skipped: ${JSON.stringify(s)} at ${q}`);
    }
  };
  return { E, p, ok, go, run, film, scenes, bad, end: () => log(bad.length ? `${bad.length} BAD` : 'all right') };
};
