// what the presents cost: the time of their own code in each frame, and what they add to the drawing. ROOM=, Q=high
import { boot } from './gifts.mjs';
export default async ({ open, log }) => {
  const p = await boot({ open, room: process.env.ROOM || 'living' }); await p.evaluate(() => { go(); auto(true); });
  const r = await p.evaluate(() => {
    const S = __sh.sess, G = S.gifts, V = S.gv, t = { view: 0, late: 0, rules: 0, n: 0, max: 0 }, wrap = (o, k, n) => { const f = o[k]; o[k] = function (...a) { const t0 = performance.now(), r = f.apply(this, a), d = performance.now() - t0; t[n] += d; if (n === 'view') t.max = Math.max(t.max, d); return r; }; }; const D = S.draw; S.draw = () => { }; __sh.step(1 / 60, 60); wrap(V, 'frame', 'view'); if (V.late) wrap(V, 'late', 'late'); wrap(G, 'tick', 'rules');
    const t0 = performance.now(); for (let i = 0; i < 60 * 24; i++) { __sh.step(1 / 60, 1); t.n++; } const all = performance.now() - t0; S.draw = D; const C = [], q = __sh.core, look = () => { D.call(S, { fade: 0 }); return [q.calls, q.tris]; };
    for (const s of [30, ...G.boxes.map(b => b.s - 24)]) { me(s, 0, 20); S.draw = () => { }; __sh.step(1 / 60, 2); S.draw = D; const a = look(); for (const c of V.clowns) c.g.visible = false; const b = look(); for (const c of V.clowns) c.g.visible = true; C.push(`${a[0]} (+${a[0] - b[0]}) ${Math.round(a[1] / 1000)}k (+${Math.round((a[1] - b[1]) / 1000)}k)`); }
    return { frame: (all / t.n).toFixed(2), view: (t.view / t.n).toFixed(3), late: (t.late / t.n).toFixed(3), rules: (t.rules / t.n).toFixed(3), worst: t.max.toFixed(1), C };
  }); log(process.env.Q || 'low', process.env.ROOM, JSON.stringify(r));
};
