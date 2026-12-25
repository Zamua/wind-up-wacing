// somebody plays the shops from the gate to the gully: along the road, up the fountain, after the lid, the race, the lift, the roofs, the glide and the brushes. node dev/play.mjs dev/s/shops.mjs 951x585 /tmp/x_    AT= the step it begins at, TO_= the step it ends with. A picture at every new thing, FILM=glide,race,chase,lift: one a second of those. Fails when it stands still or nothing moves on
const LEGS = {
  0: [[1150, -120], [1150, 0], [1152, 130], [1175, 190], [1212, 236]], 1: [[1262, 280], [1296, 317], [1351, 378]], '1b': [[1330, 354], [1296, 317], [1290, 420], [1286, 570], [1310, 604], [1470, 604]], 3: [[1500, 604], [1320, 604], [1288, 570], [1288, 480], [1270, 330], [1298, 319], [1351, 378]],
  4: [[1330, 354], [1296, 317], [1290, 460], [1286, 570], [1310, 604], [1470, 604], [1600, 604], [1740, 600], [1850, 606], [1850, 650], [1850, 706], [1800, 712]], 5: [[1850, 712], [1850, 640], [1850, 604], [1880, 640], [1903, 664], [1905, 686]], 6: [[1905, 720], [1900, 770], [1850, 812], [1790, 846], [1660, 850], [1560, 836], [1506, 826]],
  7: [[1440, 806], [1350, 790], [1330, 806], [1322, 856], [1294, 868], [1240, 868], [1160, 868], [1090, 862], [1050, 838], [1058, 806], [1072, 784], [1098, 743], [1124, 703], [1250, 500], [1500, 300], [1760, 120], [1920, -10]], 8: [[1890, 20], [1862, 58], [1820, 84], [1640, 97], [1380, 98], [1130, 98], [1010, 96], [935, 95], [910, 100]],
};
export default async ({ open, log }) => {
  const film = (process.env.FILM || '').split(','), to = +(process.env.TO_ || 9), p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }, '', { before: async c => c.addInitScript(() => { const G = WebGL2RenderingContext.prototype, f = G.linkProgram; window.LATE = 0; G.linkProgram = function (...a) { window.LATE++; return f.apply(this, a); }; }) }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(at => { __sh.app.open('square', at); }, +(process.env.AT || 0)); await p.till(() => __sh.app.match && !__sh.app.match.busy, 60); await p.st(1 / 60, 10); await p.evaluate(() => { LATE = 0; });
  let last = '', same = 0, k = 0, t = 0, pic = 0;
  for (let i = 0; i < 900; i++) {
    const r = await p.evaluate(([LEGS, lazy]) => {
      const M = __sh.app.match, S = M.sess, me = S.me, q = me.v.mid, B = M.bot_ ||= {}, x = q.x, y = -q.z, go = (P, v) => { me.auto = true; me.pi.go(P.map(a => [a[0], -a[1]]), v); me.pi.max = 90; }; let leg = M.k;
      if (M.mode === 'race') { if (!me.bot) { me.auto = true; me.bot = new __sh.Bot(me.c, S.w, 1.0, 9); S.laps = 1; } }
      else if (M.mode === 'roam' && !M.cradle.on) {
        if (M.k === 1 && M.asked) leg = '1b';
        if (M.k === 4 && M.can && M.can[0] === 'race') __sh.input.press.add('horn');
        else if (M.k === 2) { const l = M.lid.t.m.position; go([[l.x, -l.z]], 26); }
        else if (LEGS[leg] && (B.leg !== leg || me.pi.done || (B.t = (B.t || 0) + 1) > 50)) { const P = LEGS[leg]; let j = 0, b = 1e9; P.forEach((a, i) => { const e = Math.hypot(a[0] - x, a[1] - y); if (e < b) { b = e; j = i; } }); B.leg = leg; B.t = 0; go(P.slice(b < 30 && j < P.length - 1 ? j + 1 : j), M.k === 8 ? 60 : M.k === 7 ? 34 : 28); }
      }
      M.paint = () => {}; for (let n = 0; n < 11; n++) __sh.step(1 / 30, 1); delete M.paint; if (!lazy) __sh.step(1 / 30, 1); else { M.paint = () => {}; __sh.step(1 / 30, 1); delete M.paint; }
      const c = me.c; return { k: M.k, m: M.mode, n: M.mode === 'scene' ? M.name : leg, st: M.stage, p: [x, y, q.y].map(Math.round), v: Math.round(c.speed), fly: M.glide.on, lift: M.cradle.on, gap: M.sweep && M.sweep.on ? Math.round(M.sweep.nose - x) : undefined, W: +M.W.toFixed(2), at: M.mode === 'race' ? Math.round(c.prog) + '/' + me.pos : undefined };
    }, [LEGS, true]);
    t += .4; const what = r.m === 'race' ? 'race' : r.fly ? 'glide' : r.lift ? 'lift' : r.gap !== undefined ? 'chase' : r.m === 'scene' ? r.n : 'drive', key = `${r.k} ${r.m} ${r.n} ${what}`; const show = async n => { await p.evaluate(() => __sh.step(1 / 60, 1)); await p.shot(n); };
    if (key !== last) { log(t.toFixed(0) + 's', key, JSON.stringify(r)); last = key; same = 0; await show(String(k++).padStart(2, '0')); } else if (++same % 25 === 0) log('  still', JSON.stringify(r)); if (film.includes(what) && i % 3 === 0) await show(`f_${String(pic++).padStart(3, '0')}`);
    if (r.k >= to && r.m === 'roam') { log('done', t.toFixed(0) + 's', 'shaders made on the way:', await p.evaluate(() => LATE)); await show('zz'); return; } if (same > 220) { await show('stuck'); throw new Error('STUCK ' + JSON.stringify(r)); }
  }
};
