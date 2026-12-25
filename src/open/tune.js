// Your car gets better on the trip. Brass cogs pay for it: loose ones that lie about (cogs.js), a handful for every race won and some for every lost toy that is home again. Only what was picked up and what was bought is written down (log.js), the rest is counted from what has happened, so nothing can be given twice, and a trip from before there were cogs has what it earned.
// It holds in the open world only. In races with friends and on the tours every car stays as it was made.
import { log, note } from './log.js'; import { ICON } from '../tale/hud.js'; import { sfx } from '../audio.js';
export const COST = [3, 5, 8, 11, 15], RACE = 5, TOY = 4, WON = ['button', 'park', 'square', 'farm', 'town'];
// h: how much of what each step gives (HANDLING in sim/car.js). grip: how much of what smooth, wet and soft ground takes away from the tires they hold after all, 0 to 1. More than on a dry road they never have, or the car would roll over. off: how much of what tall grass and sand take away is left
const P = d => `<svg viewBox="0 0 48 48" aria-hidden="true"><g stroke="#241a14" stroke-width="2.600" stroke-linejoin="round" stroke-linecap="round">${d}</g></svg>`;
export const KINDS = [
  { k: 'speed', n: 'Speed', h: { top: .055 }, i: P('<path d="M5 37a19 19 0 1 1 38 0z" fill="#fff6dc"/><path d="M11 27l3 2M18 19l2 3M37 27l-3 2" fill="none"/><path d="M22 35L33 18l-6 19z" fill="#c22f22"/>') },
  { k: 'pull', n: 'Pickup', h: { acc: .11 }, i: P('<path d="M7 24L20 9v9h9L16 39v-9H7z" fill="#e8a92c" transform="rotate(38 20 24)"/><path d="M4 41h13M9 34h6" fill="none"/>') },
  { k: 'tires', n: 'Tires', h: { grip: .16, turn: .02, off: -.15 }, i: P('<circle cx="24" cy="24" r="19" fill="#3a3f46"/><circle cx="24" cy="24" r="10" fill="#e9ecec"/><circle cx="24" cy="24" r="3" fill="#c22f22"/><path d="M24 5v5M24 38v5M5 24h5M38 24h5M10.500 10.500l3.600 3.600M33.900 33.900l3.600 3.600M37.500 10.500l-3.600 3.600M14.100 33.900l-3.600 3.600" stroke="#cfd4d6" fill="none"/>') },
  { k: 'boost', n: 'Boost', h: { wind: .11 }, i: P('<path d="M24 3c3 9 13 13 13 25 0 10-6 16-13 16S11 38 11 28c0-6 4-9 6-14 2 3 4 4 4 7 3-5 4-10 3-18z" fill="#ee6a1f"/><path d="M24 25c2 4 6 6 6 11 0 4-3 7-6 7s-6-3-6-7c0-5 4-7 6-11z" fill="#ffd86a"/>') },
];
export const level = k => Math.min(COST.length, log().up[k] || 0);
export const earned = (L = log()) => L.cogs.length + RACE * WON.filter(p => L.f['won_' + p]).length + TOY * L.found.length;
export const spent = () => KINDS.reduce((n, q) => n + COST.slice(0, level(q.k)).reduce((a, b) => a + b, 0), 0);
export const left = () => Math.max(0, earned() - spent()), price = k => COST[level(k)], able = k => price(k) <= left(), any = () => KINDS.some(q => able(q.k));
export const buy = k => { if (!able(k)) return false; log().up[k] = level(k) + 1; note(); return true; };
// your car, as good as it is by now, and one sees it: the key grows with the speed, the wheels get wider with the tires
export function tune(o) {
  const c = o.c, b = c.h0 ||= { ...c.h }; for (const q of KINDS) for (const k in q.h) c.h[k] = b[k] + (b[k] || 1) * q.h[k] * level(q.k);
  const v = o.v; v.key.scale.setScalar(1.15 * (1 + .09 * level('speed'))); for (const w of v.wheels) w.scale.z = 1 + .11 * level('tires');
}
const CSS = `#tune .card{display:grid;grid-template-columns:44px auto auto auto;align-items:center;gap:clamp(6px,1.8vh,12px) 16px;padding:18px 24px}#tune svg{display:block;width:100%;height:auto}#tune h3{font-size:27px;margin:0 6px 0 0}#tune .cogN{display:flex;align-items:center;gap:8px;font:900 34px/1 LS,Impact,sans-serif}#tune .cogN i{width:36px}#tune .top{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;gap:24px;margin-bottom:2px}
#tune .pips{display:flex;gap:6px}#tune .pips i{width:26px;height:15px;border-radius:4px;border:2.4px solid var(--ink);background:rgba(60,40,20,.14)}#tune .pips i.on{background:linear-gradient(#f6cf6a,#d9952a)}#tune .pips i.fresh{animation:pipIn .45s cubic-bezier(.3,1.9,.5,1)}@keyframes pipIn{from{transform:scale(2.1);background:#fff}}#tune .buy{min-width:96px;min-height:46px;gap:7px}#tune .buy i{width:23px}#tune .full{text-align:center;color:#a8741c;font-size:23px}#tune .btn:disabled{filter:grayscale(.55);opacity:.5}@media(max-height:420px){#tune .card{padding:10px 18px}#tune .buy{min-height:44px}}`;
export function page(S, fresh) {
  if (!document.getElementById('tuneCss')) { const s = document.createElement('style'); s.id = 'tuneCss'; s.textContent = CSS; document.head.append(s); }
  if (!fresh) S.bigT = performance.now(); const el = S.ui.screen('tune', `<div class="card"><div class="top"><span class="cogN"><i>${ICON('cog')}</i>${left()}</span><button class="btn red sm" id="shut">Keep driving</button></div>${KINDS.map(({ k, n, i }) => { const l = level(k), c = price(k); return `<i>${i}</i><h3>${n}</h3><span class="pips" role="img" aria-label="${l} of ${COST.length}">${COST.map((_, j) => `<i class="${j < l ? 'on' : ''}${k === fresh && j === l - 1 ? ' fresh' : ''}"></i>`).join('')}</span>${c ? `<button class="btn must sm buy" data-k="${k}" aria-label="${n}, ${c}"${able(k) ? '' : ' disabled'}><i>${ICON('cog')}</i>${c}</button>` : '<h3 class="full">Max</h3>'}`; }).join('')}</div>`, 'dim mid');
  el.addEventListener('click', e => { const b = e.target.closest('button'); if (b && b.id === 'shut' || e.target === el && performance.now() - S.bigT > 350) return S.resume();   // the tap that opened it ends here as well
    if (!b || !b.dataset.k || !buy(b.dataset.k)) return; tune(S.sess.me); sfx('ding', { v: .7 }); page(S, b.dataset.k); if (document.body.classList.contains('keys')) { const f = document.querySelector(`#tune [data-k=${b.dataset.k}]:not(:disabled)`); f && f.focus(); } });
}
