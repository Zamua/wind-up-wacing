// Keeps the game moving on whatever it runs on: first with fewer pixels, then with less light.
// All it can see is how long the pictures take to come, and a phone's screen shows one every 16.7 ms or every 33.3 and nothing in between, so a single small step often changes nothing. That is no reason to take it back.
// Only at the very bottom it asks whether all the steps together helped. If they didn't, something else holds the game back (a phone that saves power shows 30 a second, whatever is drawn), and the good picture comes back.
const LADDER = [['high', 1], ['high', .86], ['high', .74], ['mid', 1], ['mid', .87], ['mid', .75], ['mid', .65], ['low', 1], ['low', .8]], SLOW = 19.5, SPAN = 800;
export class Pace {
  constructor(core, touch) { Object.assign(this, { core, touch, raw: 16, then: 0, mean: 0, vain: 0 }); }
  // the picture to start from. One chosen by hand may lose sharpness, never what is in it
  from(q, auto) { this.L = LADDER.slice(LADDER.findIndex(l => l[0] === q)).filter(l => auto || l[0] === q); this.need = 3e4; this.rest = this.good = this.bad = this.best = 0; this.go(0); this.wait = 1500; }
  go(k) { const c = this.core, [q, s] = this.L[this.at = k]; if (c.qn !== q) c.quality(q, s); else if (c.scale !== s) c.resize(c.w, c.h, s); this.wait = 350; this.clear(); }
  clear() { this.n = this.sum = this.top = 0; }
  // a phone's screen that asks 120 times a second gets every second picture: steadier, and the phone stays cool
  skip(now, last) { const d = now - this.then; this.then = now; this.raw += (Math.min(d, 50) - this.raw) * .05; return this.touch && this.raw < 9.5 && now - last < 12.5; }
  // before every picture. ms: since the last one, busy: something is being loaded, so time says nothing
  tick(ms, busy) {
    if (busy) { this.wait = 1200; this.fresh = true; return this.clear(); } if (ms <= 250) this.gap = false; else if (!this.gap) { this.gap = true; this.wait = 500; return this.clear(); } if (this.wait > 0) { this.wait -= ms; return; }
    // a new place is the moment to try one step up again, if the last one went well for long enough
    if (this.fresh) { this.fresh = false; if (this.at && this.good > this.need) return this.up(); }
    this.n++; this.sum += ms; this.top = Math.max(this.top, ms); if (this.sum < SPAN || this.n < 5) return; const m = this.mean = (this.sum - this.top) / (this.n - 1); this.clear(); this.judge(m);   // without its worst picture: one hitch is no lack of speed
  }
  up() { this.good = 0; this.tried = true; this.go(this.at - 1); }
  judge(m) {
    if (this.rest > 0) { this.rest -= SPAN; return; } if (m < SLOW) { this.bad = 0; this.good += SPAN; if (this.good > 2e4) this.tried = false; if (this.at && m < 10.5 && this.good > 12e3) this.up(); return; }   // m < 10.5: a fast screen shows that there is room
    if (++this.bad < 2 && m < 26) return; this.bad = this.good = 0; if (!this.at) this.best = m; if (this.tried) { this.tried = false; this.need *= 3; return this.go(this.at + 1); } const end = this.L.length - 1;
    if (this.at < end) this.go(Math.min(end, this.at + (m > 27 ? 2 : 1))); else if (this.at && m > this.best * .9) { this.rest = 24e4 * 2 ** Math.min(3, this.vain++); this.go(0); }
  }
}
