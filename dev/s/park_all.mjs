// somebody plays the park from the tunnel to the gate with wheel and pedals: over the lawn to the landing, bread from the picnic, over the pond on the duck, up into the sandbox, the race, out through the gate. AT= the step it begins at, TO_= the step it ends with, FILM=1: a picture every 2 s. Fails when nothing moves on
const LEGS = { 0: [[953, -300], [964, -332], [1004, -352], [1080, -354], [1140, -344], [1200, -322], [1290, -306], [1380, -330], [1462, -396], [1508, -450], [1517, -503], [1501, -545], [1504, -574], [1524, -590], [1586, -619]], 1: [[1540, -598], [1524, -590], [1504, -574], [1501, -545], [1517, -503], [1556, -450], [1586, -436], [1583, -402], [1571, -386]], 2: [[1590, -396], [1588, -436], [1556, -450], [1517, -503], [1501, -545], [1504, -574], [1524, -590], [1586, -619]], 3: [[1504, -574], [1524, -590], [1586, -619]],
  4: [[1600, -900], [1572, -935], [1500, -880], [1380, -850], [1320, -880], [1308, -960], [1306, -1005], [1250, -1005], [1200, -1005]], 5: [[1138, -950], [1117, -958], [1116, -930], [1116, -890], [1116, -836], [1140, -806], [1148, -750], [1160, -760], [1190, -745], [1192, -715], [1192, -670], [1192, -600], [1180, -500], [1150, -400], [1150, -300], [1150, -230], [1150, -120], [1150, -40]] };
export default async ({ open, log }) => {
  const E = process.env, p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }), to = +(E.TO_ || 6); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(at => { __sh.app.open('park', at); }, +(E.AT || 0)); await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.sess, 60); await p.st(1 / 60, 10);
  let last = '', same = 0, k = 0, t = 0; const began = {};
  for (let i = 0; i < 1100; i++) {
    const r = await p.evaluate(LEGS => {
      const M = __sh.app.match, S = M.sess, me = S.me, q = me.v.mid, B = window.B_ ||= {}, x = q.x, y = -q.z, I = __sh.input, go = (P, v) => { me.auto = true; me.pi.go(P.map(a => [a[0], -a[1]]), v); me.pi.max = 90; };
      if (M.id !== 'park') return { k: 6, m: M.mode, n: M.id, p: [x, y, q.y].map(Math.round), v: 0 };
      if (M.mode === 'race') { if (!me.bot) { me.auto = true; me.e.bot = 1; me.bot = new __sh.Bot(me.c, S.w, 1.0, 9); } me.auto = true; }
      else if (M.rides) { const d = M.duck.p, a = Math.atan2(-(806 - d.z), 1602 - d.x); let e = a - M.duck.dir; e = Math.atan2(Math.sin(e), Math.cos(e)); B.st = Math.max(-1, Math.min(1, -e * 1.6)); me.auto = true; me.pi.done = true; }
      else if (M.mode === 'roam') {
        if (me.bot) { me.bot = null; me.e.bot = 0; }
        if (M.can && (M.can[0] === 'duck' ? M.k === 3 : M.k < 5)) I.press.add('horn');
        else { let P = LEGS[M.k]; if (M.k === 4 && Math.hypot(x - 1200, y + 1005) < 40) P = [[M.clown.at.x, -M.clown.at.z]]; if (P && (B.leg !== M.k + P.length * 100 || me.pi.done || (B.t = (B.t || 0) + 1) > 40)) { let j = 0, b = 1e9; P.forEach((a, i) => { const e = Math.hypot(a[0] - x, a[1] - y); if (e < b) { b = e; j = i; } }); B.leg = M.k + P.length * 100; B.t = 0; go(P.slice(b < (M.k === 2 ? 7 : 30) && j < P.length - 1 ? j + 1 : j), 30); } }
      }
      B.still = M.mode === 'roam' && !M.rides && Math.abs(me.c.speed) < 1 ? (B.still || 0) + 1 : 0; if (B.still > 2) { B.still = 0; B.n = (B.n || 0) + 1; B.back = 30 + 14 * Math.min(4, B.n); B.t = 99; } // nose against something: back up a little, as anybody would
      const f = S.draw; S.draw = () => { M.trip && M.trip.work(M); }; for (let n = 0; n < 14; n++) { if (M.rides) { me.pi.think = () => { me.c.input.steer = B.st; me.c.input.gas = 1; me.c.input.brake = 0; }; } else if (B.back > 0) { B.back--; me.pi.think = () => { me.c.input.steer = B.n % 2 ? .7 : -.7; me.c.input.gas = 0; me.c.input.brake = 1; }; } else delete me.pi.think; if (n > 12 && M.k > 4 && y > -300) S.draw = f; __sh.step(1 / 30, 1); } S.draw = f; M.id === 'park' && M.turf.tick(true);
      return { k: M.k, m: M.mode, n: M.mode === 'scene' ? M.name : M.rides ? 'ride' : 'drive', st: M.stage, p: [x, y, q.y].map(Math.round), v: Math.round(me.c.speed), W: +M.W.toFixed(2), can: M.can && M.can[0], at: M.mode === 'race' ? me.lap + '/' + me.pos : undefined };
    }, LEGS);
    t += 14 / 30; const key = `${r.k} ${r.m} ${r.n}`; const show = async n => { await p.evaluate(() => __sh.step(1 / 60, 1)); await p.shot(n); };
    if (key !== last) { log(t.toFixed(0) + 's', key, JSON.stringify(r)); last = key; same = 0; await show(String(k++).padStart(2, '0')); } else if (++same % 30 === 0) log('  still', JSON.stringify(r)); if (E.FILM && i % 4 === 0) await show(`f_${String(i).padStart(4, '0')}`);
    if (r.k >= to) { log('done', t.toFixed(0) + 's'); await show('zz'); return; } if (same > (r.m === 'race' ? 420 : 150)) { await show('stuck'); throw new Error('STUCK ' + JSON.stringify(r)); }
  }
};
