// behind the squirrel at different speeds, on its way home and when it shows the way: how often does it stop or turn round while somebody follows, how far ahead is it, does it get there? V=12,25,99   M=flee,lead   PIC=1: a picture every three seconds   BREAK=8: whoever follows stops for so many seconds in the middle
export default async ({ open, log }) => {
  const E = process.env, p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); let bad = 0; await p.scr('home'); await p.evaluate(() => __sh.freeze(true));
  for (const m of (E.M || 'flee,lead').split(',')) for (const V of (E.V || '12,25,99').split(',').map(Number)) {
    await p.evaluate(m => { delete __sh.save.trip; __sh.app.open('button', m === 'flee' ? 2 : 5); }, m); await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.sess);
    await p.evaluate(m => { const M = __sh.app.match, me = M.sess.me; if (m === 'flee') { M.put(me, { x: 160, y: 6, z: -148, yaw: 0 }); M.after_snatch(); } else { M.put(me, { x: -420, y: 6, z: 246, yaw: 0 }); M.nosy.mode('lead', { route: M.nosy.R }); M.sq.p.set(-438, 6, 262); } window.R_ = { stops: 0, back: 0, far: 0, near: 1e9, rest: 0, t: 0, end: 0 }; }, m);
    let r, n = 0; for (let t = 0; t < 150; t += 3) {
      r = await p.evaluate(([V, B]) => { const M = __sh.app.match, S = M.sess, me = S.me, f = S.draw, r = R_, q = M.sq; S.draw = () => { }; for (let i = 0; i < 90 && !r.end; i++) { r.t += 1 / 30; const stop = B && r.t > 9 && r.t < 9 + B, c = me.c; M.W = 3; const dx = q.p.x - c.p.x, dz = q.p.z - c.p.z, d = Math.hypot(dx, dz), a = Math.atan2(dx * c.r.x + dz * c.r.z, dx * c.f.x + dz * c.f.z); me.auto = true; me.pi.done = true; me.pi.think = () => { const I = c.input; I.steer = Math.max(-1, Math.min(1, a * 2)); I.gas = !stop && c.speed < V && (Math.abs(a) < 1 || c.speed < 14) ? 1 : 0; I.brake = stop ? 1 : 0; I.drift = false; };
          __sh.step(1 / 30, 1); if (M.mode !== 'roam' || Math.hypot(M.nosy.R.at(-1)[0] - q.p.x, M.nosy.R.at(-1)[1] - q.p.z) < 9) { r.end = 1; break; }
          if (!stop && r.t > 2 && !(B && r.t > 9 && r.t < 12 + B)) { r.far = Math.max(r.far, d); r.near = Math.min(r.near, d); r.rest = q.hop ? 0 : r.rest + 1 / 30; if (Math.abs(r.rest - .2) < .017) r.stops++; const w = Math.cos(q.dir) * -dx - Math.sin(q.dir) * -dz; const b = w / d > .5; if (b && !r.b) r.back++; r.b = b; } }
        S.draw = f; __sh.step(1 / 60, 1); return { ...r, mode: M.mode + (M.name || ''), at: [q.p.x | 0, -q.p.z | 0], v: me.c.speed | 0 }; }, [V, +(E.BREAK || 0)]);
      if (E.PIC) await p.shot(`${m}${V}_${String(n++).padStart(2, '0')}`); if (r.end) break; }
    const ok = r.end && !r.stops && !r.back; if (!ok) bad++; log(ok ? 'ok  ' : 'BAD ', `${m} at ${V}: ${r.stops} stops, ${r.back} times round, ${r.near.toFixed(0)} to ${r.far.toFixed(0)} away, ${r.end ? 'there' : 'NOT there'} after ${r.t.toFixed(0)} s ${r.at} ${r.mode}`);
  }
  log(bad ? 'BAD ' + bad : 'all right');
};
