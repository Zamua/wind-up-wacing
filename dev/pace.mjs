// Does src/pace.js find the right sharpness? Made-up phones and screens: node dev/pace.mjs
import { Pace } from '../src/pace.js'; let bad = 0; const PX = { high: 1.75, mid: 1.5, low: 1 }, FX = { high: 1.7, mid: 1, low: .55 };
// gpu(t): what the picture costs at mid and full sharpness, hz: how often the screen can show one, room: a new place every so many seconds
function phone(name, { gpu, hz = 60, touch = true, q = 'mid', auto = true, secs = 60, room = 1e9, cpu = 2 }, ok) {
  const core = { qn: '', scale: 1, w: 951, h: 669, quality(q, s = 1) { this.qn = q; this.scale = s; this.n++; }, resize(w, h, s) { this.scale = s; this.n++; }, n: 0 }, P = new Pace(core, touch), T = 1000 / hz, log = []; P.from(q, auto); core.n = 0;
  let last = 0, late = 0, drawn = 0, at = -1, next = room * 1000; const marks = [];
  for (let t = T; t < secs * 1000;) {
    let busy = false; if (t > next) { next += room * 1000; busy = true; } let cost = 0; if (!P.skip(t, last)) { const ms = t - last; last = t; P.tick(ms, busy); if (P.at !== at) { at = P.at; log.push(`${(t / 1000).toFixed(1)}s: ${at}`); } cost = Math.max(cpu, gpu(t / 1000) * FX[core.qn] * (PX[core.qn] * core.scale / 1.5) ** 2 + 1); drawn++; if (ms > 25) late++; marks.push([t, ms, P.at]); }
    t += Math.max(1, Math.ceil(cost / T - 1e-9)) * T;
  }
  const tail = marks.filter(m => m[0] > secs * 500), fps = 1000 * tail.length / (secs * 500), r = ok({ at: P.at, fps, n: core.n, first: marks.find((m, i) => i > 30 && m[2] === P.at)?.[0] / 1000, P }); if (!r) bad++; console.log(r ? 'ok  ' : 'BAD ', name.padEnd(46), `second half ${fps.toFixed(0)} a second, ${core.n} changes:`, log.slice(0, 14).join(', '));
}
phone('fast enough', { gpu: () => 9 }, r => r.at === 0 && r.n === 0);
phone('a little too slow', { gpu: () => 18 }, r => r.at >= 1 && r.at <= 2 && r.fps > 58);
phone('much too slow', { gpu: () => 34 }, r => r.fps > 55 && r.at > 2);
phone('saves power: 30 a second whatever is drawn', { gpu: () => 6, hz: 30, secs: 200 }, r => r.at === 0 && r.n < 6);
phone('hopeless: half as fast as needed even at the end', { gpu: () => 160 }, r => r.at === 5);
phone('a screen with 120', { gpu: () => 6, hz: 120 }, r => r.at === 0 && r.fps > 57 && r.fps < 63);
phone('a screen with 90', { gpu: () => 6, hz: 90 }, r => r.at === 0 && r.fps > 85);
phone('gets hot after a minute', { gpu: t => t < 60 ? 12 : 20, secs: 240, room: 40 }, r => r.at >= 1 && r.fps > 57);
phone('one heavy place, then light ones', { gpu: t => t < 40 ? 22 : 9, secs: 240, room: 40 }, r => r.at === 0 && r.fps > 57);
phone('just at the edge, a new place every 40 s', { gpu: () => 16.8, secs: 900, room: 40 }, r => r.at === 1 && r.n < 12 && r.fps > 58);
phone('a computer at 120, too slow for its best', { gpu: () => 14, hz: 120, touch: false, q: 'high' }, r => r.fps > 55);
phone('"Best" chosen by hand on a phone', { gpu: () => 14, q: 'high', auto: false }, r => r.at === 2 && r.P.L.length === 3);
process.exit(bad ? 1 : 0);
