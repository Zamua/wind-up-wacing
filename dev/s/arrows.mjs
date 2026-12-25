// up and down on the map of the races go from one photo to the next, with the keys and with a gamepad, and no arrow leads into a dead end on any menu page
// ONLY=map (the photos) or pages (all the rest)
// GRAPH=file writes down where every arrow leads on every page, to compare two builds (DIR=other dist)
import fs from 'fs'; import { TOURS as EVERY } from '../../src/tours.js'; import { ROOMS } from '../../src/rooms.js'; const TOURS = EVERY.filter(t => t.rooms.every(r => ROOMS[r]));
const only = k => !process.env.ONLY || process.env.ONLY === k, PADS = { ArrowUp: 12, ArrowDown: 13 };
export default async ({ open, log }) => {
  let bad = 0; const ok = (n, a, b) => { const same = JSON.stringify(a) === JSON.stringify(b); if (!same) bad++; log(same ? 'ok ' : 'NOT', n, same ? '' : `${JSON.stringify(a)} instead of ${JSON.stringify(b)}`); }, ids = TOURS.map(t => t.id), all = {};
  const p = await open('Keys', { tale: 21, taleAt: 21, races: 9, cars: ['captain', 'biscuit'], tours: { house: 1, around: 1, night: 1, far: 1 }, open: ids, seen: { tours: 1, ...Object.fromEntries(ids.map(i => ['map_' + i, 1])) } }); await p.scr('home'); await p.evaluate(() => {
    __sh.freeze(true); const P = window.PAD = { connected: true, mapping: 'standard', id: 'test', index: 0, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })) }; window.usePad = v => { navigator.getGamepads = () => v ? [P] : []; };
  });
  const at = () => p.evaluate(() => document.activeElement.dataset.r || document.activeElement.id || document.activeElement.textContent);
  const press = async (k, pad) => { if (pad) await p.evaluate(i => { for (const v of [1, 0]) { PAD.buttons[i].value = v; __sh.step(.01, 1); } }, PADS[k]); else { await p.keyboard.press(k); await p.evaluate(() => __sh.step(.01, 1)); } return at(); };
  const graph = async n => { const G = all[n] = await p.evaluate(() => { const nm = b => b.dataset.r || b.id || b.dataset.t || b.dataset.mode || b.dataset.host || b.textContent.trim().slice(0, 24), L = [...document.querySelectorAll('#scr button:not(:disabled)')].filter(b => b.offsetParent && getComputedStyle(b).visibility !== 'hidden'), G = {}; for (const b of L) G[nm(b)] = ['up', 'down', 'left', 'right'].map(d => { b.focus(); __sh.ui.nav(d); return nm(document.activeElement); }); return G; }), K = Object.keys(G), seen = new Set([K[0]]); for (const k of seen) for (const o of G[k] || []) seen.add(o); ok(n + ': every button can be reached', K.filter(k => !seen.has(k)), []); };
  await graph('title');
  for (const [b, name] of [['#mOne', 'single race'], ['#mFree', 'free run']]) {
    await p.click('#mRace'); await p.click(b); await p.waitForTimeout(500);
    if (only('map')) for (const pad of [false, true]) { await p.evaluate(v => usePad(v), pad); for (const [i, t] of TOURS.entries()) { const L = i % 2 ? [...t.rooms].reverse() : t.rooms;   // the second and fourth road are driven upwards
      for (const [k, way] of [['ArrowDown', L], ['ArrowUp', [...L].reverse()]]) { await p.evaluate(r => { document.body.classList.add('keys'); document.querySelector(`[data-r=${r}]`).focus(); }, way[0]); const got = [way[0]]; for (let j = 1; j < 4; j++) got.push(await press(k, pad)); ok(`${name}, ${t.name}, ${pad ? 'gamepad' : 'keys'} ${k.slice(5).toLowerCase()}`, got, way); } } }
    await p.evaluate(() => usePad(false)); await graph(name); if (name === 'single race') await p.shot('one'); await p.click('#bk'); await p.click('#bk');
  }
  if (only('pages')) {
  await p.click('#mRace'); await graph('race'); await p.click('#mCup'); await p.waitForTimeout(500); await graph('tours'); await p.click('#bk'); await p.click('#bk');
  await p.click('#mNet'); await graph('friends'); await p.click('[data-mode=party]'); await graph('party games'); await p.click('#bk'); await p.click('#bk'); await p.click('#mSet'); await graph('settings'); await p.click('#bk'); await p.click('#mGar'); await graph('garage'); await p.click('#bk');
  await p.click('#mNet'); await p.click('#mk'); await p.scr('lob'); await p.waitForTimeout(500); await graph('lobby'); await p.click('#wh'); await p.waitForTimeout(500); await graph('lobby map');
  }
  if (process.env.GRAPH) fs.writeFileSync(process.env.GRAPH, JSON.stringify(all, null, 1)); log(bad ? bad + ' NOT RIGHT' : 'all right'); if (bad) process.exitCode = 1;
};
