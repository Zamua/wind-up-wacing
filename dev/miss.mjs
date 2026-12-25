// node dev/miss.mjs <angle,...|hand>: the carousel's way out. Drivers who stay in their ring until <angle> (degrees round the platform, the road leaves at about 90) and only then steer for the exit: how many get off, how many are carried round once more. Whoever is still on at 142 stays in the ring and tries again
import R from '@dimforge/rapier3d-compat'; import fs from 'fs'; import { World, DT } from '../src/sim/world.js'; import { Bot } from '../src/sim/bot.js'; import { hand } from '../src/sim/feel.js';
await R.init(); const DD = process.env.DD || 'public/data', J = JSON.parse(fs.readFileSync(`${DD}/carousel.json`)), b = fs.readFileSync(`${DD}/carousel.bin`), buf = b.buffer.slice(b.byteOffset, b.byteOffset + b.length), D = JSON.parse(fs.readFileSync('public/data/cars.json')), wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
for (const late of process.argv[2].split(',')) {
  let miss = 0, off = 0, resc = 0, laps = 0; const at = {}, dr = [], gone = {};
  for (const seed of [1, 2, 3]) {
    const w = new World(R, J, buf), T = w.track, cars = ['captain', 'biscuit', 'midnight', 'picnic', 'dozer', 'sundae', 'zip', 'nickel'].map((k, i) => { const c = w.add(k, D[k], i); w.put(c, (i * 3 + seed) % 8); c.bot = new Bot(c, w, .96, i + seed * 10); c.R0 = 46; return c; });
    for (let t = 0; t < 75; t += DT) {
      for (const c of cars) {
        c.bot.think(DT, t > .3); const x = c.p.x - 16, y = -c.p.z - 4, r = Math.hypot(x, y), a = (Math.atan2(y, x) * 180 / Math.PI + 360) % 360, u = (a + 160) % 360;   // u: how far round since the way in
        if (r > 64.6) c.u = null; else if (c.p.y > 6) { if (c.u == null) c.u = u < 200 ? u : 0; if (u > 220 && u < 260) c.far = 1; if (c.far && u < 60) { miss++; c.far = 0; } c.u0 = u; }
        if (r > 66 && c.u0 != null) { if (u > 160 && u < 340) { off++; const k = Math.round(a / 10) * 10; gone[k] = (gone[k] || 0) + 1; } c.u0 = null; c.far = 0; }
        if (late !== 'hand' && r < 64.4 && c.p.y > 6 && (u > 30 && u < +late + 160 || u > 302)) { const want = Math.atan2(y, x) + Math.PI / 2 - (c.R0 - r) * .05, h = Math.atan2(-c.f.z, c.f.x); c.input.steer = Math.max(-1, Math.min(1, wrap(h - want) * 2.4)); dr.push(Math.abs(r - c.R0)); }
        c.input.steer = hand(c.input.steer, c, c.input.drift, 'mid');
      }
      w.step(); for (const c of cars) { for (const e of c.events) if (e[0] === 'rescue') { resc++; const x = c.last.x - 16, y = -c.last.z - 4, k = Math.round(((Math.atan2(y, x) * 180 / Math.PI + 360) % 360) / 20) * 20 + 'r' + Math.round(Math.hypot(x, y) / 10) * 10; at[k] = (at[k] || 0) + 1; } c.events.length = 0; c.last = { x: c.p.x, z: c.p.z }; } w.hits.length = 0;
    }
    for (const c of cars) laps += Math.floor(c.prog / T.len);
  }
  console.log(late, 'off', off, 'carried round again', miss, 'rescues', resc, 'laps', laps, 'ring kept to', (dr.reduce((a, b) => a + b, 0) / Math.max(1, dr.length)).toFixed(1), JSON.stringify(at), 'left at', JSON.stringify(gone));
}
