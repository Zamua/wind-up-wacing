// the squirrel in the front yard against drivers of different kinds: how often does it get them? RUNS seconds each
export default async ({ open, log }) => {
  const p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(() => { __sh.app.open(1); }); await p.till(() => __sh.app.match && !__sh.app.match.busy);
  const len = +(process.env.LEN || 120);
  for (const kind of process.env.KIND ? process.env.KIND.split(',') : ['through', 'wander', 'aware', 'still', 'honk']) {
    const r = await p.evaluate(([kind, len]) => {
      const M = __sh.app.match, S = M.sess, me = S.me, c = me.c, f = S.draw; S.draw = () => { }; let seed = 5; const R = () => (seed = seed * 16807 % 2147483647) / 2147483647, out = { caught: 0, dodged: 0, dull: 0, trips: 0, stuck: 0, out: 0 }, C0 = M.caught, D0 = M.dodged, U0 = M.dull, SN = M.think;
      M.free(); M.stuck = null; me.c.ride = null; M.k = 1; M.stage = 0; const reset = () => { M.put(me, { x: 0, y: 7, z: -300, yaw: -1.57 }); M.sq.stop(); M.sq.hop = null; M.sq.p.set(112, M.turf.y(112, -232), -232); M.nosy.mode('nosy'); M.nosy.go_('sit'); M.nosy.calm = 0; M.nosy.miss = 0; tgt = null; }; let tgt = null, hk = 0, wait = 0;
      M.caught = () => { out.caught++; reset(); }; M.dodged = n => { out.dodged++; }; M.dull = () => { out.dull++; }; M.k = 9; reset(); me.auto = true; me.pi.done = true; me.pi.think = () => {
        const I = c.input, N = M.nosy, p = c.p; I.brake = 0; I.drift = false; I.gas = 1; if (!tgt || Math.hypot(tgt[0] - p.x, tgt[1] - p.z) < 14) { if (kind === 'through') { if (tgt) { out.trips++; reset(); } tgt = [166, -148]; } else tgt = [20 + R() * 190, -(150 + R() * 200)]; }
        let dx = tgt[0] - p.x, dz = tgt[1] - p.z; if (kind === 'aware' && ['crouch', 'leap'].includes(N.st) && N.t > .25) { const q = M.sq.p, ax = p.x - q.x, az = p.z - q.z, s = Math.sign(c.r.x * ax + c.r.z * az) || 1; dx = c.r.x * s + c.f.x * .2; dz = c.r.z * s + c.f.z * .2; } if (kind === 'still' && (N.st === 'chase' || N.st === 'sniff') && Math.hypot(M.sq.p.x - p.x, M.sq.p.z - p.z) < 60) { I.gas = 0; I.brake = c.speed > 6 ? 1 : 0; I.steer = 0; return; } if (kind === 'honk' && N.st === 'crouch' && N.t > .3) M.nosy.fright();
        const a = Math.atan2(dx * c.r.x + dz * c.r.z, dx * c.f.x + dz * c.f.z); I.steer = Math.max(-1, Math.min(1, a * 1.8)); if (Math.abs(a) > 1.4 && c.speed > 24) I.gas = 0;
      };
      let sp = 0, n = 0; const st = {}; for (let i = 0; i < len * 30; i++) { me.auto = true; me.pi.done = true; __sh.step(1 / 30, 1); st[M.nosy.st] = (st[M.nosy.st] || 0) + 1; sp += Math.abs(c.speed); n++; if (M.mode !== 'roam') { M.free(); } }
      S.draw = f; M.caught = C0; M.dodged = D0; M.dull = U0; for (const k in st) st[k] = Math.round(st[k] / n * 100); return JSON.stringify({ ...out, mode: M.mode, nm: M.name, nosy: M.nosy.m, hold: S.hold, stuck2: !!M.stuck, y: +c.p.y.toFixed(1), at: [c.p.x | 0, -c.p.z | 0], inp: [c.input.gas, c.input.steer], speed: Math.round(sp / n), pct: st });
    }, [kind, len]); log(kind, r);
  }
};
