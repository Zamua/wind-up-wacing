// Looking about: a thumb on free space on the right side, a mouse drag on free space, or the right stick. Letting go looks ahead again.
// Whoever draws the picture sets `open`, calls tick() and turns its camera by x (round to the right) and y (up), both in radians: Session.camera does it with session.gaze.
import { input } from './input.js';
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), SLACK = 7;
export class Look {
  constructor(el) {   // el: what is there when nothing else is, the canvas
    this.el = el; this.x = this.y = 0; this.f = null; this.open_ = false; const S = new AbortController(), on = (t, k, f, o) => t.addEventListener(k, f, { signal: S.signal, ...o }), touch = 'ontouchstart' in window; this.dispose = () => { this.open = false; S.abort(); };
    // as with the thumbs (input.js) nobody waits for a finger to say goodbye: each touch event brings the list of all that are there
    if (touch) for (const k of ['touchstart', 'touchmove', 'touchend', 'touchcancel']) on(window, k, e => {
      const f = this.f; if (f && f.id !== 'm') { const t = [...e.touches].find(t => t.identifier === f.id); t ? this.move(t.clientX, t.clientY) : this.let(); }
      if (k === 'touchstart' && !this.f) for (const t of e.changedTouches) if (t.target === el && t.clientX > innerWidth / 2) { this.take(t.identifier, t.clientX, t.clientY); break; }
    }, { capture: true, passive: true });
    const own = e => e.pointerType !== 'touch' || !touch; on(el, 'pointerdown', e => { if (!own(e) || e.button || this.f || e.pointerType === 'touch' && e.clientX < innerWidth / 2) return; try { el.setPointerCapture(e.pointerId); } catch { } this.take('m', e.clientX, e.clientY); });
    on(window, 'pointermove', e => { if (own(e) && this.f && this.f.id === 'm') e.buttons ? this.move(e.clientX, e.clientY) : this.let(); }); for (const k of ['pointerup', 'pointercancel']) on(window, k, e => { if (own(e) && this.f && this.f.id === 'm') this.let(); });
    for (const k of ['blur', 'pagehide', 'orientationchange']) on(window, k, () => this.let()); on(document, 'visibilitychange', () => this.let());
  }
  get open() { return this.open_; } set open(v) { if (v === this.open_) return; this.open_ = v; input.free = v; if (!v) this.let(); }   // input.free: the right stick is for looking, all of it
  take(id, x, y) { if (this.open_) this.f = { id, x0: x, y0: y, x, y, far: false }; }
  move(x, y) { const f = this.f, d = Math.hypot(x - f.x0, y - f.y0); f.x = x; f.y = y; if (!f.far && d > SLACK) { f.far = true; f.x0 += (x - f.x0) * SLACK / d; f.y0 += (y - f.y0) * SLACK / d; this.el.style.cursor = 'grabbing'; } }
  let() { this.f = null; this.el.style.cursor = ''; }
  // where it should look. A quarter of the picture's width is half a turn, so one stroke of a thumb gets everywhere
  aim() { const f = this.f; if (f && f.far) return [(f.x - f.x0) / innerWidth * 12, (f.y0 - f.y) / innerHeight * 3.2]; const s = this.open_ && input.pad && input.look; if (s) { const d = Math.hypot(s[0], s[1]), k = d < .16 ? 0 : (d - .16) / .84 / d; if (k) return [s[0] * k * 2.9, -s[1] * k * .9]; } return null; }
  tick(dt) { const a = this.aim(), k = 1 - Math.exp(-dt * (a ? 18 : 6.5)); this.held = !!a; const [x, y] = a || [0, 0]; this.x += (clamp(x, -3.1, 3.1) - this.x) * k; this.y += (clamp(y, -1, .75) - this.y) * k; if (!a && Math.abs(this.x) + Math.abs(this.y) < .003) this.x = this.y = 0; }
}
