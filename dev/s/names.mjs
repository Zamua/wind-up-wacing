// every tour's name can be read whole, whatever place its rosette shows, the rosette lies on no photo, and a tour that is done starts with the same word as a new one
import { TOURS as EVERY } from '../../src/tours.js'; import { ROOMS } from '../../src/rooms.js'; const TOURS = EVERY.filter(t => t.rooms.every(r => ROOMS[r]));
export default async ({ open, log }) => {
  let bad = 0; const ids = TOURS.map(t => t.id), save = pl => ({ races: 9, tours: pl ? Object.fromEntries(ids.map(i => [i, pl])) : {}, open: ids, seen: { tours: 1, ...Object.fromEntries(ids.map(i => ['map_' + i, 1])) } });
  for (const pl of [0, 1, 2, 3, 5, 8]) {
    const p = await open('Names', save(pl)); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.click('#mRace'); await p.click('#mCup'); await p.waitForFunction(() => [...document.images].every(i => i.complete)); await p.waitForTimeout(400);
    const r = await p.evaluate(() => [...document.querySelectorAll('.pan')].map(p => {
      const box = e => { const g = document.createRange(); g.selectNodeContents(e); return g.getBoundingClientRect(); }, hit = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 0 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 0, P = p.getBoundingClientRect(), t = box(p.querySelector('.ttl')), o = p.querySelector('.rose'), R = o && o.getBoundingClientRect();
      return { name: p.querySelector('.ttl').textContent, go: p.querySelector('.go').textContent, rose: !!o, covered: !!o && hit(t, R), photo: !!o && [...p.querySelectorAll('.ph')].some(f => hit(f.getBoundingClientRect(), R)), inside: t.left >= P.left && t.right <= P.right };
    }));
    for (const q of r) { const ok = !q.covered && !q.photo && q.inside && q.go === 'Start' && q.rose === !!pl; if (!ok) bad++; log(ok ? 'ok ' : 'NOT', 'place', pl, JSON.stringify(q)); }
    await p.shot('p' + pl); await p.context().close();
  }
  log(bad ? bad + ' WRONG' : 'all fine');
};
