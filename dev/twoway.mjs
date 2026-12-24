// node dev/twoway.mjs <room> [bots|calm|mid|quick] [seed]: whole races of eight in a room with two ways. How long each way takes from the fork to the line, who is put back and where, and how often each is taken
import R from '@dimforge/rapier3d-compat'; import fs from 'fs'; import { World, DT } from '../src/sim/world.js'; import { Bot } from '../src/sim/bot.js'; import { Gifts } from '../src/sim/gifts.js'; import { hand } from '../src/sim/feel.js';
await R.init(); const [, , room = 'laundromat', feel = 'bots', seed = '1'] = process.argv, DD = process.env.DD || 'public/data', D = JSON.parse(fs.readFileSync('public/data/cars.json')), J = JSON.parse(fs.readFileSync(`${DD}/${room}.json`)), b = fs.readFileSync(`${DD}/${room}.bin`), buf = b.buffer.slice(b.byteOffset, b.byteOffset + b.length);
const w = new World(R, J, buf), T = w.track, LAPS = 4, K = ['captain', 'biscuit', 'midnight', 'picnic', 'dozer', 'sundae', 'zip', 'nickel'], rows = {}, X = {}, laps = []; if (process.env.GIFTS) w.gifts = new Gifts(w, { seed: +seed, spots: JSON.parse(fs.readFileSync('src/spots.json'))[room] });
const cars = K.map((k, i) => { const c = w.add(k, D[k], i); w.put(c, (i * 3 + +seed) % 8); c.bot = new Bot(c, w, .96, i + seed * 10); c.n0 = 0; return c; }); let t = 0, back = 0;
for (; t < 130 && cars.some(c => !c.fin); t += DT) {
  for (const c of cars) { c.bot.think(DT, t > .3); if (feel !== 'bots') c.input.steer = hand(c.input.steer, c, c.input.drift, feel); } w.step();
  for (const c of cars) {
    const h = w.here(c); for (const e of c.events) if (e[0] === 'rescue') { back++; const q = (c.was || '') + (e[1] ? ' ' + e[1] : ''); X[q] = (X[q] || 0) + 1; } c.events.length = 0; c.was = (c.alt ? 'second ' : 'main ') + Math.round(h.s / 20) * 20;
    if (!c.t0 && h.s > w.fork && h.s < w.fork + 40) { c.t0 = t; c.how = 'main'; } if (c.t0 && c.rib !== undefined && c.how === 'main') c.how = c.spun ? 'with the drum' : 'against it';
    const n = Math.floor(c.prog / T.len); if (n > c.n0) { if (c.n0) laps.push(t - c.lt); c.lt = t; c.n0 = n; if (c.t0) { (rows[c.how] ||= []).push(t - c.t0); c.t0 = 0; } if (n >= LAPS && !c.fin) { c.fin = t; c.done = 1; } }
  } w.hits.length = 0;
}
const med = L => L.sort((a, b) => a - b)[L.length >> 1]; console.log(room, feel, 'seed', seed, 'laps', laps.length, 'median', med(laps)?.toFixed(1), '| put back', back, JSON.stringify(X)); for (const k in rows) console.log('  ', k.padEnd(14), rows[k].length, 'times, median', med(rows[k]).toFixed(1), 'from', rows[k][0].toFixed(1), 'to', rows[k].at(-1).toFixed(1)); console.log('  ', 'home:', [...cars].sort((a, b) => (a.fin || 999) - (b.fin || 999)).map(c => c.kind + ' ' + (c.fin ? c.fin.toFixed(1) : '-')).join(', '));
