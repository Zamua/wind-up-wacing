// drives all eight cars round a room with a camera behind each, and lists where a camera gets into its car or loses sight of it. ROOM=living, MODE=0|1
export default async ({ open, log }) => {
  const p = await open('Robin', { races: 2 }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true));
  for (const room of (process.env.ROOM || 'living,kitchen,bedroom,bathroom').split(',')) {
    await p.evaluate(r => __sh.app.single(r), room); for (let i = 0; i < 300; i++) { if (await p.evaluate(() => { const M = __sh.app.match, S = M.sess; if (S && !S.qd) { S.qd = 1; S.draw = () => { }; } __sh.step(1 / 60, 12); return M.phase === 'race' && S && S.phase === 'race'; })) break; await p.waitForTimeout(30); }
    const out = await p.evaluate(([modes, secs]) => {
      const S = __sh.sess, me = S.me; me.bot = new __sh.Bot(me.c, S.w, 1, 9); me.auto = true; S.laps = 99; const res = {}, C = S.core.cam, cams = S.cars.map(() => modes.map(() => ({ p: S.cam.p.clone(), a: S.cam.a.clone(), f: 60, init: false, dir: S.cam.dir.clone(), up: S.cam.up.clone() }))), keep = S.cam, H = {}, prev = {}, J = []; let n = 0, hid = 0; const R = S.R3 || null;
      const real = S.camera; S.camera = () => { };
      for (let t = 0; t < secs; t += 1 / 60) { __sh.step(1 / 60); S.shot = null; S.cars.forEach((o, i) => modes.forEach((m, k) => {
        S.cam = cams[i][k]; S.camMode = m; S.follow = o; real.call(S, 1 / 60, { back: false }); const c = o.c; if (c.ghost > 0 || c.limp > 0) return; n++; const d = C.position.clone().sub(o.v.mid), x = d.dot(o.v.f), y = d.dot(o.v.u), r = Math.sqrt(Math.max(0, d.lengthSq() - x * x - y * y)), q = Math.max(Math.abs(x) - 2.05, r - .95, Math.max(-.7 - y, y - .85)); { const pk = i * 2 + k, e = [x, d.dot(o.v.u), 0], P0 = prev[pk]; if (P0 && P0.s === c.s - 0) { } const jump = P0 && P0.t > t - .03 ? d.distanceTo(P0.d) : 0; if (jump > .55) J.push([m, Math.round(c.s), i, +jump.toFixed(2), +t.toFixed(1), Math.round(c.v?.length?.() ?? c.speed ?? 0)]); prev[pk] = { t, d: d.clone(), s: c.s }; }
        const key = m + ' ' + Math.floor(c.s / 20) * 20, h = H[key] || (H[key] = { in: 0, near: 0, min: 9, n: 0, cars: new Set() }); h.n++; h.min = Math.min(h.min, q); { const D = d.length(); h.dist = Math.min(h.dist ?? 99, D); if (D < 4.4 && m === 0) h.short = (h.short || 0) + 1; } if (q < .15) { h.in++; h.cars.add(i); } else if (q < .7) { h.near++; h.cars.add(i); }
      })); }
      S.cam = keep; S.camera = real; S.camMode = 0; S.follow = me; return { n, J, bad: Object.entries(H).filter(([, h]) => h.in + h.near > 2).map(([k, h]) => `${k}: in ${h.in} near ${h.near} of ${h.n}, ${h.cars.size} cars, min ${h.min.toFixed(2)}`), short: Object.entries(H).filter(([, h]) => h.short > 2).map(([k, h]) => k.slice(2) + ':' + h.short + '/' + h.n + ' ' + h.dist.toFixed(1)).join('  ') };
    }, [[0, 1], +(process.env.SECS || 40)]); log(room, 'frames', out.n); for (const l of out.bad) console.log('    view', l); console.log('    closer than 4.4:', out.short); console.log('    jumps over .55 in a frame:', out.J.length, JSON.stringify(out.J.slice(0, 12)));
  }
};
