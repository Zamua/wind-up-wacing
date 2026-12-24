// Mockups in the real rooms (node build.mjs --dev --mock first): SHOT=clown,band… node dev/play.mjs dev/s/mock.mjs 1600x900 /tmp/mk_
// Each shot: which room, where, a function in the page that puts things there and points the camera. Q=high for the final ones.
import fs from 'fs';
const SH = fs.readFileSync(new URL('./mock_shots.js', import.meta.url), 'utf8');
export default async ({ open, log }) => {
  const want = (process.env.SHOT || 'studio').split(','), p = await open('Robin', { races: 2, seen: { start: 1, gas: 1, self: 1 }, ...(process.env.Q ? { q: process.env.Q } : {}) }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(SH); const rooms = await p.evaluate(L => Object.fromEntries(L.map(k => [k, SHOTS[k].room || 'living'])), want); let cur = '';
  for (const k of (process.env.FILM ? [] : want).sort((a, b) => rooms[a] < rooms[b] ? -1 : 1)) {
    if (rooms[k] !== cur) { cur = rooms[k]; await p.evaluate(r => __sh.app.single(r), cur); for (let i = 0; i < 400; i++) { if (await p.evaluate(() => { const M = __sh.app.match, S = M.sess; if (S && !S.qd) { S.qd = 1; S.dr = S.draw; S.draw = () => { }; } __sh.step(1 / 60, 12); return M.phase === 'race' && S && S.phase === 'race' && S.clock > .5; })) break; await p.waitForTimeout(30); } }
    const t = Date.now(), r = await p.evaluate(async k => { const s = SHOTS[k]; STAGE.begin(s); const r = await s.go(STAGE); STAGE.draw(s); return r || ''; }, k); await p.shot(k); log(k, r, ((Date.now() - t) / 1000).toFixed(1) + ' s'); await p.evaluate(() => STAGE.end());
  }
};
