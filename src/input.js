// Keys, gamepad and thumbs, all turned into the same wheel.
export const input = { steer: 0, gas: 0, brake: 0, drift: false, back: false, touch: false, on: false, press: new Set(), pad: false, auto: false, byPad: false, look: [0, 0, 0], v: 0, count: false };
const K = {}, hit = k => input.press.add(k); let ts = 0;
const MAP = { KeyW: 'up', ArrowUp: 'up', KeyS: 'down', ArrowDown: 'down', KeyA: 'left', ArrowLeft: 'left', KeyD: 'right', ArrowRight: 'right', Space: 'drift', ShiftLeft: 'drift', ShiftRight: 'drift', KeyQ: 'back' };
addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return; if (e.metaKey || e.ctrlKey || e.altKey) return; const m = MAP[e.code]; input.touch = false; if (m) { if (input.on) e.preventDefault(); K[m] = 1; } if (e.repeat) return; const N = { ArrowUp: 'up', KeyW: 'up', ArrowDown: 'down', KeyS: 'down', ArrowLeft: 'left', KeyA: 'left', ArrowRight: 'right', KeyD: 'right', Enter: 'ok', Digit1: '1', Digit2: '2', Digit3: '3', Digit4: '4', Digit5: '5', Digit6: '6' }[e.code]; if (N) { hit(N); if (!input.on) e.preventDefault(); } if (e.code === 'Space' && !input.on) { hit('ok'); e.preventDefault(); } if (e.code === 'KeyC') hit('cam'); if (e.code === 'KeyR') hit('reset'); if (e.code === 'Escape' || e.code === 'KeyP') hit('pause'); if (e.code === 'KeyH') hit('horn'); if (e.code === 'KeyE') hit('use'); if (e.code === 'KeyM') hit('map'); if (e.code === 'KeyI') hit('pock'); if (e.code === 'KeyU') hit('tune'); input.byPad = false; });
addEventListener('keyup', e => { const m = MAP[e.code]; if (m) K[m] = 0; }); addEventListener('blur', () => { for (const k in K) K[k] = 0; }); let gp = {};
export const T = { steer: 0, gas: 0, slide: 0, held: false, clear() { } };
// Left half: slide to steer. Right: the gas, and one button that drifts in a turn and brakes on a straight.
// A finger can leave without a word (a screenshot, a banner, the pause menu), so nothing here waits for it to say goodbye: every touch event brings the list of all fingers on the glass, and whoever is not on it has let go. A new finger on a button also takes the place of the old one.
export function thumbs(root) {
  const pad = root.querySelector('.tsteer'), nub = root.querySelector('.nub'), ring = root.querySelector('.ring'), gas = root.querySelector('.tgas'), sl = root.querySelector('.tslide'), RANGE = 78, F = new Map();
  const dist = (b, x, y) => { const r = b.getBoundingClientRect(); return r.width ? Math.hypot(x - r.left - r.width / 2, y - r.top - r.height / 2) / (r.width / 2) : 9; }, part = e => e && e.closest ? e.closest('.tsteer,.tgas,.tslide') : null, on = b => { for (const f of F.values()) if (f.b === b) return f; };
  const down = (id, b, x, y) => { for (const [i, f] of F) if (f.b === b) F.delete(i); const f = { b, x, y, x0: x, g: b === gas ? 1 : 0, s: b === sl ? 1 : 0 }; F.set(id, f); if (b === pad) ring.style.transform = `translate(${x}px,${y}px)`; else over(f); };
  // a thumb may lie on both buttons, or roll from one to the other: one that came from the gas keeps it down while it drifts
  const over = f => { const g = dist(gas, f.x, f.y) < 1.3, s = dist(sl, f.x, f.y) < 1.3; if (g || s) { f.s = s ? 1 : 0; f.g = g || f.b === gas ? 1 : 0; } };
  const move = (f, x, y) => { f.x = x; f.y = y; if (f.b !== pad) return over(f); const d = x - f.x0; if (Math.abs(d) > RANGE * 1.25) f.x0 = x - Math.sign(d) * RANGE * 1.25; };
  const tell = () => {
    const p = on(pad), k = p ? Math.max(-1, Math.min(1, (p.x - p.x0) / RANGE)) : 0; T.steer = Math.sign(k) * Math.pow(Math.max(0, Math.abs(k) - .04) / .96, 1.1); ring.classList.toggle('on', !!p); T.pad = !!p; nub.style.transform = p ? `translateX(${k * 46}px)` : '';
    const a = on(gas), b = on(sl); T.gas = a && a.g || b && b.g ? 1 : 0; T.slide = a && a.s || b && b.s ? 1 : 0; gas.classList.toggle('on', !!T.gas); sl.classList.toggle('on', !!T.slide);
  };
  T.clear = () => { F.clear(); T.held = false; tell(); };   // a finger that is still there comes back with its next move
  if ('ontouchstart' in window) {
    root.addEventListener('touchstart', e => { if (e.cancelable) e.preventDefault(); }, { passive: false });
    const look = e => {
      const here = new Set(); for (const t of e.touches) { here.add(t.identifier); const f = F.get(t.identifier); if (f) move(f, t.clientX, t.clientY); } for (const id of F.keys()) if (!here.has(id)) F.delete(id);
      if ((e.type === 'touchstart' || e.type === 'touchmove') && root.getClientRects().length) for (const t of e.changedTouches) { const b = F.has(t.identifier) ? null : part(t.target); if (b) down(t.identifier, b, t.clientX, t.clientY); } tell();
    };
    for (const k of ['touchstart', 'touchmove', 'touchend', 'touchcancel']) addEventListener(k, look, { capture: true, passive: true });
  } else {   // a pen, or a browser without touch events
    root.addEventListener('pointerdown', e => { const b = part(e.target); if (!b) return; try { b.setPointerCapture(e.pointerId); } catch { } down(e.pointerId, b, e.clientX, e.clientY); tell(); e.preventDefault(); });
    addEventListener('pointermove', e => { const f = F.get(e.pointerId); if (!f) return; if (e.buttons) move(f, e.clientX, e.clientY); else F.delete(e.pointerId); tell(); }, true); for (const k of ['pointerup', 'pointercancel']) addEventListener(k, e => { if (F.delete(e.pointerId)) tell(); }, true);
  }
  for (const k of ['blur', 'pagehide', 'orientationchange']) addEventListener(k, T.clear); document.addEventListener('visibilitychange', T.clear); new MutationObserver(() => { if (!root.classList.contains('on')) T.clear(); }).observe(root, { attributes: true, attributeFilter: ['class'] });
}
export function poll(dt, racing) {
  let s = (K.right ? 1 : 0) - (K.left ? 1 : 0), g = K.up ? 1 : 0, b = K.down ? 1 : 0, d = !!K.drift, back = !!K.back; const r = 1 - Math.exp(-dt * (s ? 6.5 : 14)); ts += (s - ts) * r; let st = ts;
  if (input.touch) {
    st = T.steer; g = T.gas; b = 0; d = false; back = false; if (!T.slide) T.held = false; else if (input.count) b = 1;   // on the start line it winds the spring
    else { if (!T.held && input.v > 11 && (T.gas || Math.abs(st) > .3)) T.held = true; if (T.held && input.v < 7 && !T.gas) T.held = false; if (T.held) d = true; else { b = 1; g = 0; } }   // the brake beats the gas, and backs up once the car stands
    if (input.auto) g = b ? 0 : 1;
  }
  const p = [...(navigator.getGamepads ? navigator.getGamepads() : [])].find(p => p && p.connected && p.axes.length > 1); input.pad = !!p; if (p) { const ax = p.axes[0], q = Math.abs(ax) < .10 ? 0 : (ax - Math.sign(ax) * .10) / .9, B = i => p.buttons[i] ? p.buttons[i].value : 0; if (Math.abs(q) > .01 || B(7) || B(6) || B(0) || B(5) || B(1) || B(4)) { input.touch = false; } if (Math.abs(q) > .01) st = Math.sign(q) * Math.pow(Math.abs(q), 1.1); if (B(7) > .05) g = Math.max(g, B(7)); if (B(6) > .05) b = Math.max(b, B(6)); if (B(5) || B(0) || B(1)) d = true; if (B(7) > .05 || B(5) || B(4) || B(0) || Math.abs(q) > .3) input.byPad = true; if (B(10) || !input.free && p.axes[3] > .7) back = true; input.look = [p.axes[2] || 0, p.axes[3] || 0, B(7) - B(6)]; const E = (i, k) => { const v = B(i) > .5; if (v && !gp[i]) hit(k); gp[i] = v; }; E(3, 'cam'); E(8, 'reset'); E(9, 'pause'); E(2, 'horn'); E(4, 'use'); E(0, 'ok'); E(12, 'up'); E(13, 'down'); E(14, 'left'); E(15, 'right'); { const s = Math.abs(p.axes[0]) > .6 ? (p.axes[0] > 0 ? 'right' : 'left') : Math.abs(p.axes[1]) > .6 ? (p.axes[1] > 0 ? 'down' : 'up') : ''; if (s && s !== gp.st) hit(s); gp.st = s; } input.vib = p.vibrationActuator; } else input.vib = null;
  input.steer = st; input.gas = g; input.brake = b; input.drift = d; input.back = back; input.slide = input.touch && !!T.slide; return input;
}
export const rumble = (a, ms = 80) => { try { input.vib && input.vib.playEffect('dual-rumble', { duration: ms, strongMagnitude: Math.min(1, a), weakMagnitude: Math.min(1, a * .7) }); if (input.touch && navigator.vibrate) navigator.vibrate(Math.min(30, ms * .4)); } catch { } };
