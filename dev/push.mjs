// node dev/push.mjs <room> [laps]: where the course itself makes a car faster than its motor and the slope would. One car, alone, without the spring of a drift
import R from '@dimforge/rapier3d-compat'; import fs from 'fs'; import { World, DT } from '../src/sim/world.js'; import { G } from '../src/sim/car.js'; import { Bot } from '../src/sim/bot.js';
await R.init(); const [, , room, laps = 1] = process.argv, D = JSON.parse(fs.readFileSync('public/data/cars.json')), J = JSON.parse(fs.readFileSync(`public/data/${room}.json`)), b = fs.readFileSync(`public/data/${room}.bin`), buf = b.buffer.slice(b.byteOffset, b.byteOffset + b.length);
const w = new World(R, J, buf), T = w.track, c = w.add('captain', D.captain, 0), H = {}; w.put(c, 0); c.bot = new Bot(c, w, .96, 1); let v = 0, e = [], top = T.open ? T.len : T.len * laps;
for (let t = 0; t < (T.open ? 260 : 60 * laps) && c.prog < top - 20; t += DT) {
  c.bot.think(DT, t > .3); c.wind = c.level = 0; w.step(); const s = c.s, st = T.at(s).st, sp = c.v ? Math.hypot(c.v.x, c.v.y, c.v.z) : 0, up = c.v && sp > 1 ? c.v.y / sp : 0, gain = (sp - v) / DT + G * up; v = sp;
  for (const q of c.events) if (q[0] === 'boost' || q[0] === 'rescue' || q[0] === 'boing') e.push(q[0] + ' at ' + s.toFixed(0)); c.events.length = 0; if (c.belt) { const k = Math.floor(s / 20) * 20, h = H[k] || (H[k] = { g: 0, n: 0, st, v: 0 }); h.belt = Math.max(h.belt || 0, Math.hypot(c.belt.x, c.belt.y, c.belt.z)); }
  if (c.ground < 3) continue; const k = Math.floor(s / 20) * 20, h = H[k] || (H[k] = { g: 0, n: 0, st, v: 0 }); h.g += gain; h.n++; h.v = Math.max(h.v, sp);
}
console.log(room, 'driven to', c.prog.toFixed(0), 'of', T.len.toFixed(0), '|', e.join(', ')); for (const k of Object.keys(H).sort((a, b) => a - b)) { const h = H[k], g = h.g / Math.max(1, h.n); if (g > 24 || h.belt) console.log(String(k).padStart(6), h.st.padEnd(8), 'gain', g.toFixed(0), 'top speed', h.v.toFixed(0), h.belt ? 'the ground moves ' + h.belt.toFixed(0) : ''); }
