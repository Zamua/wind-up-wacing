// the whole storm drain in one go, driven by itself, without pictures: BIG=0 node dev/play.mjs dev/s/drain_all.mjs 480x296 /tmp/x_     AT=2 from there on, TO=5 as far as that, SKIP=1 every scene is skipped after SKIP seconds, SHOTS=1 a picture whenever something begins or ends, MAX=240 seconds of playing, HAVE=bread,umbrella what is on the roof besides
export default async ({ open, log }) => {
  const E = process.env, p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(k => { __sh.app.open('under', k); }, +(E.AT || 0)); await p.till(() => __sh.app.match && !__sh.app.match.busy); await p.st(1 / 60, 8);
  if (process.env.HAVE) await p.evaluate(L => { for (const q of L) __sh.app.match.gain(q); }, process.env.HAVE.split(','));
  await p.evaluate(skip => {
    const M = window.M = __sh.app.match, S = M.sess, me = S.me, track = S.w.track; window.D_ = S.draw; window.L_ = []; window.t_ = 0; let was = '', k0 = -1, stuck = 0, since = 0, back = 0, i = 0, plan = null, at = -9;
    const PIT = [[418, 0], [418, 60], [418, 110], [400, 122]], tun = () => { const g = track.at(Math.max(0, M.along()) + 11).p; return [g.x, -g.z]; };
    const PLAN = { 0: PIT, 1: [[418, 112], [392, 124], [366, 125], [350, 125]], 2: 'camp', 3: 'leak', 4: 'wheel', 5: 'pipe', 6: 'out' };
    window.GO = () => {
      if (M.mode !== 'roam') { if (me.mine) { me.mine = 0; delete me.pi.think; } return; } me.mine = 1; me.auto = true; me.pi.done = true;
      me.pi.think = () => {
        const I = me.c.input, m = me.v.mid, x = m.x, y = -m.z, k = M.k; if (k !== k0) { k0 = k; i = 0; } let q = PLAN[k], v = 24; const walk = (L, near = 6) => { while (i < L.length && Math.hypot(L[i][0] - x, L[i][1] - y) < near) i++; return L[Math.min(i, L.length - 1)]; };
        if (Array.isArray(q)) { v = k ? 13 : 24; q = walk(q); } else if (q === 'camp') { if (x > 236) { q = x > 392 ? [386, 124] : tun(); v = 17; } else q = walk([[204, -122], [200, -40], [196, 30], [100, 28], [24, 46], [-110, 44], [-122, 84], [-140, 113], [-172, 113], [-190, 118]], 9); }
        else if (q === 'leak') { const c = M.cast.croc.p; q = M.flame.lit ? [c.x + 16, -c.z - 2] : [-222, 97]; v = 9; if (y > 86 && M.flame.lit) q = walk([[-196, 94], [-196, 60], [c.x + 16, -c.z - 2]], 5); if (M.can && M.can[0] === 'wax') { M.press('horn'); return; } }
        else if (q === 'wheel') { const a = Math.atan2(y + 28, x + 200), r = Math.hypot(x + 200, y + 28), n = a + .55; q = r > 34 ? [-172, -10] : [-200 + 15 * Math.cos(n), -28 + 15 * Math.sin(n)]; v = r > 34 ? 14 : 8; }
        else if (q === 'pipe') { if (x > -236) q = [-250, -112]; else q = tun(); v = 48; } else { q = tun(); v = 20; if (track.len - M.along() < 75) q = null; }
        // like somebody who has understood: back to a light when it is dark, and through the drops only while they are not falling
        if (k === 2 && !M.flame.lit) { const l = M.teas.near(me.v.mid)[0]; if (l && Math.hypot(l.x - x, -l.z - y) < 90) { q = [l.x, -l.z]; v = 9; } }
        let wait = false; if (k === 2 && M.flame.lit) { v = Math.max(v, 22); for (const d of M.drips.L) { const dx = d.x - x, dy = -d.z - y, e = Math.hypot(dx, dy), f = me.v.f, T = d.on + d.off, c = (M.drips.t + d.at) % T; if (e < d.r + 12 && e > d.r + 1.5 && dx * f.x - dy * f.z > 0 && d.off < 9 && !(c > d.on + .7 && c < T + .4 - (2 * d.r + 8) / 24)) wait = true; } }
        if (wait) { I.gas = 0; I.steer = 0; I.brake = me.c.speed > 1 ? 1 : 0; stuck = 0; return; }
        I.drift = false; I.brake = 0; if (!q) { I.gas = 0; I.steer = 0; I.brake = me.c.speed > 1 ? .6 : 0; return; } let a = Math.atan2(q[1] - y, q[0] - x) - Math.atan2(-me.v.f.z, me.v.f.x); a = Math.atan2(Math.sin(a), Math.cos(a));
        if (back > 0) { back -= 1 / 30; I.gas = 0; I.brake = 1; I.steer = Math.max(-1, Math.min(1, a * 2)); return; } if (Math.abs(me.c.speed) < 1.2) { if ((stuck += 1 / 30) > 1.6) { stuck = 0; back = .9; } } else stuck = Math.max(0, stuck - 1 / 60);
        I.steer = Math.max(-1, Math.min(1, -a * 2.2)); if (Math.abs(a) > .8) v = Math.min(v, 9); I.gas = me.c.speed < v ? 1 : 0; I.brake = me.c.speed > v + 6 ? .5 : 0;
      };
    };
    window.NOTE = () => { const n = M.mode === 'scene' ? M.name : M.mode, s = n + M.k; if (n !== 'roam') since += 1 / 30; else since = 0; if (skip && M.mode === 'scene' && since > skip && !M.skipping) M.skip(); if (s === was) return false; was = s; since = 0; const m = me.v.mid; L_.push([t_.toFixed(1), n, 'k' + M.k, [m.x, -m.z, m.y].map(v => v.toFixed(0)).join(' '), M.flame.lit ? 'lit' : 'dark']); return true; };
  }, +(E.SKIP || 0));
  const max = +(E.MAX || 300), to = +(E.TO || 6); let k = 0, t = 0, n = 0;
  while (t < max) {
    const r = await p.evaluate(async shots => { const S = M.sess; let hit = false; S.draw = () => { }; for (let i = 0; i < 90 && !hit; i++) { GO(); __sh.step(1 / 30, 1); t_ += 1 / 30; hit = NOTE() && shots; } S.draw = D_; if (hit) __sh.step(1 / 60, 1); const L = L_.splice(0), m = S.me.v.mid; return { L, k: M.k, mode: M.mode, t: t_, at: [m.x, -m.z, m.y].map(v => +v.toFixed(0)).join(' '), s: M.along(), len: S.w.track.len, lit: M.flame.lit }; }, E.SHOTS === '1');
    for (const l of r.L) log(...l); if (E.SHOTS === '1' && r.L.length) await p.shot(k++); if (++n % 5 === 0) log('   ', r.t.toFixed(0), r.mode, r.at, r.lit ? 'lit' : ''); t = r.t; if (r.mode === 'roam' && r.k >= to && (to < 6 || +r.at.split(' ')[0] < -950)) { log(`all right: k ${r.k} after ${t.toFixed(0)} s`); return; }
  }
  log('BAD  not there after', max, 's');
};
