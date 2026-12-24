// node dev/through.mjs <room> [...]: does anything that moves let a car drive through it? Cars that look at nothing are sent round on seven lines; counts how long the middle of a car is inside something the room moves
import R from '@dimforge/rapier3d-compat'; import fs from 'fs'; import { World, DT } from '../src/sim/world.js'; import { Bot } from '../src/sim/bot.js';
await R.init(); const D = JSON.parse(fs.readFileSync('public/data/cars.json')), secs = +(process.env.SECS || 50);
for (const room of process.argv.slice(2)) {
  const J = JSON.parse(fs.readFileSync(`public/data/${room}.json`)), b = fs.readFileSync(`public/data/${room}.bin`), w = new World(R, J, b.buffer.slice(b.byteOffset, b.byteOffset + b.length)), T = w.track, n = 7, mach = w.mach || w.machine, H = {};
  if (!mach) { console.log(room, 'has no moving parts'); continue; } if (mach.mind) mach.mind = () => null;
  const C = Array.from({ length: n }, (_, i) => { const c = w.add('captain', D.captain, i); w.put(c, i); c.bot = new Bot(c, w, .9 + i * .012, i + 1); return c; }); let resc = 0;
  for (let t = 0; t < secs; t += DT) {
    for (const c of C) { c.bot.think(DT, t > .3); for (const e of c.events) if (e[0] === 'rescue') resc++; c.events.length = 0; } if (w.hits) w.hits.length = 0; w.step(); if (mach.snd) mach.snd.length = 0;
    mach.kin.forEach((k, i) => { if (!k.on) return; for (const c of C) if (c.p && !c.ride && Math.hypot(c.p.x - k.p.x, c.p.y - k.p.y, c.p.z - k.p.z) < 14) for (let j = 0; j < k.b.numColliders(); j++) if (k.b.collider(j).containsPoint(c.p)) { const h = H[i] || (H[i] = { n: 0, at: Math.round(c.s) }); h.n++; } });
  }
  const L = Object.entries(H); console.log(room.padEnd(10), mach.kin.length, 'moving bodies,', L.length ? 'DRIVEN THROUGH: ' + L.map(([i, h]) => `no ${i} ${(h.n * DT).toFixed(2)} s near ${h.at}`).join(', ') : 'none driven through', '| rescues', resc);
}
process.exit(0);
