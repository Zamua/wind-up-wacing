// What you own, in pockets beside the pause button. While you drive there is only one, with what lies on your roof. A tap (or I, or a number) unfolds the row: tap a thing and it goes on the roof. The row opens by itself when something comes, is used in a scene, or leaves for good, and folds up again.
import { log, note } from './log.js'; import { pict } from './things.js'; import { ICON } from '../tale/hud.js'; import { sfx } from '../audio.js';
const NAME = { cap: 'Badge', lid: 'Bottle cap', padkey: 'Key' }, LONG = 4000, SHORT = 1100;
const CSS = `#pock{position:fixed;z-index:7;display:none;left:calc(var(--l) + 54px);top:calc(var(--t) - 11px);pointer-events:none;transition:opacity .15s;--w:38px;--W:46px}body:not(.touch) #pock{--w:44px;--W:54px;top:calc(var(--t) - 6px)}#tale.roam~#pock.any,#tale.film~#pock.any.open{display:flex}.bigMap #pock{opacity:0;visibility:hidden}
#pock button{position:relative;flex:none;width:0;height:calc(var(--w)*1.304);padding:0;margin:0;opacity:0;visibility:hidden;touch-action:none;-webkit-tap-highlight-color:transparent;filter:drop-shadow(0 2px 3px rgba(0,0,0,.45));transition:width .2s ease-out,margin .2s ease-out,opacity .16s,visibility .2s}#pock button.on{width:var(--w);opacity:1;visibility:visible;pointer-events:auto}#pock.open button{width:var(--W);height:calc(var(--W)*1.304);margin-right:2px;opacity:1;visibility:visible;pointer-events:auto}#pock.open button.no{opacity:.62;pointer-events:none}#pock.open button.on{filter:drop-shadow(0 0 1.5px #ffd86a) drop-shadow(0 0 5px #ffc53a)}#pock:not(.open) button.on::after{content:'';position:absolute;inset:-4px -14px -8px -6px}
#pock svg{display:block;width:100%;height:auto;overflow:visible}#pock .it{transform:translateY(11px);transition:transform .28s cubic-bezier(.3,1.9,.5,1)}#pock .on .it{transform:translateY(1px)}#pock .new .it{animation:pockIn .42s cubic-bezier(.3,1.7,.5,1)}#pock .out .it{animation:pockOut .5s ease-in forwards}#pock .nib svg{animation:pockNib .26s ease-in-out 5}#pock .n{display:none}#pock .cog .n{display:block}#pock .cog .n text{font-size:11.5px}#pock.open .cog.on{filter:drop-shadow(0 2px 3px rgba(0,0,0,.45))}#pock .cog.rich{animation:pockUp 1.5s ease-in-out infinite}body:not(.touch) #pock.open .n{display:block}
@keyframes pockUp{50%{filter:drop-shadow(0 0 2px #ffd86a) drop-shadow(0 0 7px #ffc53a)}}@keyframes pockIn{from{transform:translateY(-26px) scale(1.15)}}@keyframes pockOut{40%{transform:translateY(-7px);opacity:1}to{transform:translateY(-26px);opacity:0}}@keyframes pockNib{50%{transform:rotate(-5deg) scale(1.05)}}`;
const draw = (k, n) => `<svg viewBox="0 0 46 60" aria-hidden="true"><path d="M4 34q19-7 38 0v6H4z" fill="#1f2f45"/>${k ? `<g class="it"><svg x="5.500" y="0" width="35" height="35" viewBox="0 0 48 48">${ICON(pict(k)).replace(/^<svg[^>]*>|<\/svg>$/g, '')}</svg></g>` : ''}<path d="M3 34q20 ${k ? 5 : 9} 40 0v15q0 4-4 5l-14 4q-2 .6-4 0l-14-4q-4-1-4-5z" fill="#4d709c" stroke="#241a14" stroke-width="2.4" stroke-linejoin="round"/><path d="M7 42q16 4 32 0v7q0 2.500-2.500 3.200l-12 3.400q-1.500 .4-3 0l-12-3.400q-2.500-.7-2.500-3.200z" fill="none" stroke="#f0cf7c" stroke-width="1.500" stroke-dasharray="3 2.200"/>${k ? `<g class="n"><circle cx="38" cy="54" r="${k === 'cog' ? 8.5 : 7}" fill="#fbeecf" stroke="#241a14" stroke-width="1.600"/><text x="38" y="57.600" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="900" font-size="10" fill="#241a14">${n}</text></g>` : ''}</svg>`;
export class Pockets {
  // pick(k): somebody wants that on the roof. False: not here
  // tune(): the page on which cogs make the car better (tune.js)
  constructor(after, pick, tune) {
    this.tune = tune;
    if (!document.getElementById('pockCss')) { const s = document.createElement('style'); s.id = 'pockCss'; s.textContent = CSS; document.head.append(s); } this.pick = pick; this.has = null; this.b = new Map(); this.leaving = new Map(); const e = this.e = document.createElement('div'); e.id = 'pock'; after.after(e);
    this.none = document.createElement('button'); this.none.className = 'no'; this.none.disabled = true; this.none.setAttribute('aria-label', 'Empty pocket'); this.none.innerHTML = draw(null); const c = this.cog = document.createElement('button'); c.className = 'cog'; c.dataset.k = 'cog'; c.innerHTML = draw('cog', 0); c.setAttribute('aria-label', 'Upgrades'); e.append(this.none, c);
    e.addEventListener('pointerdown', q => { const b = q.target.closest('button'); if (!b || b.disabled) return; q.preventDefault(); q.stopPropagation(); this.tap(b.dataset.k); });
  }
  get isOpen() { return this.e.classList.contains('open'); }
  // the order in which things came, so that everything keeps its pocket. have (log.js) is the order in which they lay on the roof
  get row() { const L = log(), P = L.pock || [], H = L.have; if (P.length !== H.length || P.some(k => !H.includes(k))) { L.pock = [...P.filter(k => H.includes(k)), ...H.filter(k => !P.includes(k))]; note(); } return L.pock ||= []; }
  show(ms = LONG) { this.e.classList.add('open'); clearTimeout(this.t); this.t = setTimeout(() => this.has === null && this.b.size && document.body.classList.contains('film_') ? this.show(500) : this.fold(), ms); }   // while somebody has it in their beak the row stays
  fold() { clearTimeout(this.t); this.e.classList.remove('open'); for (const k of [...this.leaving.keys()]) { this.leaving.get(k).remove(); this.leaving.delete(k); } this.draw(); }
  tap(k) { if (k === 'cog') { sfx('tick', { v: .4 }); return this.tune(); } if (!this.isOpen) { sfx('tick', { v: .4 }); return this.show(); } if (this.leaving.has(k)) return; if (k === this.has) return this.fold(); this.take(k); }
  num(n) { const k = this.row[n - 1]; if (!k) return; this.take(k); }
  take(k) { if (k !== this.has && this.pick(k) === false) { this.nib(k); sfx('tick', { v: .25 }); return this.show(SHORT); } sfx('tick', { v: .5 }); this.show(SHORT); }
  // the cogs you have: how many, and whether they are enough for something. Seen while driving when they are, when there are more than before, or when there is nothing else in here
  cogs(n, up) { const more = n > this.n_, c = this.cog; if (n === this.n_ && up === this.up_) return; this.n_ = n; this.up_ = up; c.querySelector('text').textContent = n; c.classList.toggle('rich', up); if (more) { c.classList.remove('new'); void c.offsetWidth; c.classList.add('new'); this.lately = true; clearTimeout(this.ct); this.ct = setTimeout(() => { this.lately = false; this.draw(); }, 2600); } this.draw(); }
  // what lies on the roof now
  carry(k) { this.has = k; this.draw(); }
  // seen: the player is there to see it
  came(k, seen) { this.draw(); if (!seen) return; const b = this.b.get(k); if (b) { b.classList.remove('new'); void b.offsetWidth; b.classList.add('new'); } this.show(2600); }
  gone(k, seen) { const b = this.b.get(k); if (b && seen) { this.leaving.set(k, b); this.b.delete(k); b.classList.remove('on', 'new'); b.classList.add('out'); b.disabled = true; this.show(2600); } this.draw(); }
  // somebody has a bite of it. It stays whole
  nib(k) { const b = this.b.get(k); if (!b) return; b.classList.remove('nib'); void b.offsetWidth; b.classList.add('nib'); this.show(3200); }
  draw() {
    const R = this.row; for (const [k, b] of this.b) if (!R.includes(k)) { b.remove(); this.b.delete(k); }
    R.forEach((k, i) => { let b = this.b.get(k); if (!b) { b = document.createElement('button'); b.dataset.k = k; b.innerHTML = draw(k, i + 1); const n = NAME[pict(k)] || pict(k); b.setAttribute('aria-label', n[0].toUpperCase() + n.slice(1)); this.b.set(k, b); this.e.insertBefore(b, this.none); } b.querySelector('text').textContent = i + 1; b.classList.toggle('on', k === this.has); b.setAttribute('aria-pressed', k === this.has); });
    this.none.style.display = this.b.size + this.leaving.size > 5 ? 'none' : ''; const any = R.length > 0 || this.leaving.size > 0, cog = this.n_ !== undefined && (this.up_ || this.lately || !any && this.n_ > 0); this.cog.classList.toggle('on', !!cog); this.e.classList.toggle('any', any || !!cog);
  }
  dispose() { clearTimeout(this.t); clearTimeout(this.ct); this.e.remove(); }
}
