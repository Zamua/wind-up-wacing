// node bake/plugs.mjs: pizza arcade, behind the machines. The vents move onto the backs and the cables go into them (both stood in the air 1.5 in front). Once per bake made before bake/arcade.py had it right
import fs from 'fs'; const f = 'public/data/arcade', J = JSON.parse(fs.readFileSync(f + '.json')), b = fs.readFileSync(f + '.bin'), a = b.buffer.slice(b.byteOffset, b.byteOffset + b.length), n = {};
const X = [...Array(12).keys()].filter(i => i !== 7).map(i => -83 + i * 13.4), ease = k => { k = Math.max(0, Math.min(1, k)); return k * k * (3 - 2 * k); };
for (const m of J.meshes) { const P = new Int16Array(a, m.p, m.v * 4), vent = /^neon[cpy]$/.test(m.m), cable = /^(black|cream|orange)$/.test(m.m); if (!vent && !cable) continue;
  for (let i = 0; i < m.v; i++) { const x = P[i * 4] / 100, y = P[i * 4 + 1] / 100, z = P[i * 4 + 2] / 100;
    if (vent && y > 7 && y < 13 && Math.abs(z - 48.9) < .1 && X.some(q => Math.abs(x - q) < 3)) { P[i * 4 + 2] += 158; n[m.m] = (n[m.m] || 0) + 1; }
    if (cable && y > .62 && y < 6 && z > 47.8 && z < 49.3 && X.some(q => { let d = 9; for (let k = 0; k <= 60; k++) { const u = k / 150; d = Math.min(d, Math.hypot(x - (q + 4 + 12 * u ** 1.3), y - (.34 + 5.2 * (1 - Math.min(1, u / .42)) ** 2.2))); } return d < .34; })) { P[i * 4 + 2] += Math.round(290 * ease((y - .6) / 3.6)); n[m.m] = (n[m.m] || 0) + 1; } } }
console.log(n); if (!process.env.DRY) fs.writeFileSync(f + '.bin', Buffer.from(a));
