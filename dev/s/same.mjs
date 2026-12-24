// The same moment of the same race, for comparing two builds pixel by pixel: ROOMS=, AT= seconds, DIR= which build. Chance and clock are the same every time (three.js draws names for its things from the same chance, those are left out).
export default async ({ open, log, W, H }) => {
  const p = await open('You', { races: 9, seen: { start: 1, gas: 1, self: 1, wind: 1 }, tours: {} }, '', { before: async c => c.addInitScript(() => { let a = 7; const real = Math.random; Math.random = () => { if (new Error().stack.includes('generateUUID')) return real(); a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.reseed = v => a = v; const now = performance.now.bind(performance); window.hold = null; performance.now = () => hold ?? now(); }) });
  await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); const fs = await import('fs');
  for (const r of process.env.ROOMS.split(',')) {
    await p.evaluate(r => { reseed(5); __sh.app.start({ cup: false, rooms: [r], skill: 1, cars: 8 }).start(); }, r); await p.till(() => { const M = __sh.app.match, S = M && M.sess; if (!S) return false; if (M.phase === 'load') { const D = S.draw; S.draw = () => { }; __sh.step(.001); S.draw = D; } return M.phase !== 'load'; });
    for (const at of (process.env.AT || '4,14').split(',')) {
      const u = await p.evaluate(at => { const S = __sh.sess, D = S.draw; reseed(9); S.draw = () => { }; let g = 0; hold = 1e5 + S.clock * 1000; while (!(S.phase === 'race' && S.clock > at) && g++ < 6000) { if (S.phase === 'race' && !S.me.bot) { S.me.bot = new __sh.Bot(S.me.c, S.w, 1, 9); S.me.auto = true; } __sh.step(1 / 60); hold += 1000 / 60; } S.draw = D; hold = 5e5; S.frame(1e-6, __sh.input, true); S.draw({ fade: 0 }); hold = null; const L = __sh.core; return [document.querySelector('#c').toDataURL('image/png'), S.clock.toFixed(2), L.calls, L.tris]; }, +at);
      fs.writeFileSync(`${process.env.OUT}/${r}_${at}.png`, Buffer.from(u[0].split(',')[1], 'base64')); log(r, at, ...u.slice(1));
    }
  }
};
