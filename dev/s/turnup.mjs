// the picture setting changed in the middle of a race, up and down, in one room after another: nothing may turn black. Q=mid,high,low ROOMS=kitchen,theater
export default async ({ open, log }) => {
  const p = await open('Robin', { q: 'mid' }); await p.scr('home');
  for (const room of (process.env.ROOMS || 'kitchen,theater').split(',')) {
    await p.evaluate(r => { const a = __sh.app; __sh.freeze(true); a.start({ cup: false, rooms: [r], skill: 1, cars: 8 }).start(); }, room);
    for (let i = 0; i < 90; i++) { if (await p.evaluate(() => { const M = __sh.app.match; if (M && M.sess) for (let i = 0; i < 12; i++) { const d = M.sess.draw; M.sess.draw = () => { }; __sh.step(1 / 30); M.sess.draw = d; } return !!(M && M.sess && M.phase === 'race' && M.sess.clock > 2); })) break; await p.waitForTimeout(300); }
    for (const q of (process.env.Q || 'mid,high,low,high').split(',')) {
      const v = await p.evaluate(q => { const S = __sh.app.sess, c = __sh.core; c.quality(q); c.resize(c.w, c.h, 1); __sh.step(1 / 60); __sh.step(1 / 60); const w = document.createElement('canvas'); w.width = 64; w.height = 40; const g = w.getContext('2d'); g.drawImage(c.r.domElement, 0, 0, 64, 40); const d = g.getImageData(0, 0, 64, 40).data; let s = 0, dark = 0; for (let i = 0; i < d.length; i += 4) { const l = d[i] + d[i + 1] + d[i + 2]; s += l / 3; if (l < 12) dark++; } return `${S.room} ${q} light ${(s / 2560).toFixed(1)} black ${(dark / 25.6).toFixed(0)}%`; }, q); log(v);
    }
  }
};
