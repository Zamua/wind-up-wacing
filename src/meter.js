// How fast is it, and what takes the time? For looking into it on a phone, where no tool can: five quick taps on the word Settings bring it up, five more take it away. Only this device remembers that.
import { weight } from './load.js';
const K = 'ww.meter'; let el = null, on = false; try { on = localStorage.getItem(K) === '1'; } catch { }
export const meter = {
  get on() { return on; },
  flip() { on = !on; try { on ? localStorage.setItem(K, '1') : localStorage.removeItem(K); } catch { } if (!on && el) { el.remove(); el = null; } this.place = null; return on; },
  // the word that takes the taps
  taps(e) { let n = 0, t = 0; e.addEventListener('pointerdown', () => { const now = performance.now(); n = now - t < 600 ? n + 1 : 1; t = now; if (n === 5) { n = 0; this.flip(); } }); },
  past: [], place: null, last: 40, zero() { return { n: 0, ms: 0, js: 0, gpu: 0, g: 0, top: 0, late: 0 }; },
  // after every picture. ms: since the last one, js: what it took to work out and to order
  tick(core, pace, name, ms, js) {
    if (!on) return; if (this.place !== name) { if (this.all?.n > 60) this.past.unshift(this.line()); this.past.length = Math.min(4, this.past.length); this.place = name; this.all = this.zero(); this.now = this.zero(); this.skip = 1500; } if ((this.skip -= ms) > 0 || ms > 1000) return;
    let gpu = 0; if (this.now.n === Math.min(20, this.last >> 1)) { const gl = core.r.getContext(), t = performance.now(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, this.px ||= new Uint8Array(4)); gpu = performance.now() - t; this.after = true; }   // now and then it waits until the graphics card is through, the picture after that one doesn't count
    else if (this.after) { this.after = false; return; }
    for (const q of [this.now, this.all]) { q.n++; q.ms += ms; q.js += js; if (gpu) { q.gpu += gpu; q.g++; } q.top = Math.max(q.top, ms); if (ms > 25) q.late++; }
    const q = this.now; if (q.ms < 1000) return; this.last = q.n; const c = core.r.domElement; if (!el) { el = document.createElement('pre'); el.id = 'meter'; document.body.append(el); }
    el.textContent = `${Math.round(1000 * q.n / q.ms)} a second, slowest ${Math.round(q.top)} ms\ncode ${(q.js / q.n).toFixed(1)}, card ${q.g ? Math.round(q.gpu / q.g) : '-'} ms\n${core.qn} ${core.W}x${core.H}, step ${pace.at}${pace.rest > 0 ? ' at rest' : ''}\n${core.calls} parts, ${Math.round(core.tris / 1000)}k, ${Math.round(weight())} MB\n${[this.line(), ...this.past].join('\n')}\n${__V.slice(0, 10)} ${c.width}x${c.height}`; this.now = this.zero();
  },
  line() { const q = this.all; return `${this.place}: ${Math.round(1000 * q.n / q.ms)}, late ${(100 * q.late / q.n).toFixed(1)}%, ${(q.js / q.n).toFixed(1)}+${q.g ? Math.round(q.gpu / q.g) : '-'}`; },
};
