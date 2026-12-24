// The sounds that only the party games have.
import { tools } from './audio.js'; const R = Math.random;
export function vsfx(k, o = {}) {
  const X = tools(); if (!X) return; const { C, bus, tone, nz } = X, t = C.currentTime + .005, b = bus(o.pan || 0, o.v ?? 1, o.wet);
  if (k === 'ring') { for (let i = 0; i < 26; i++) { const q = t + i * .045, g = .30 * (1 - i / 34); tone(q, 2093 * (1 + (i % 2) * .012), .09, g, 'triangle', b); tone(q, 3520, .06, g * .5, 'sine', b); nz(q, .012, 5200, 3, g * .9, 'bandpass', b); } tone(t, 1046, 1.5, .16, 'sine', b); }
  if (k === 'splat') { nz(t, .16, 700, 1, .9, 'lowpass', b, 180); for (let i = 0; i < 7; i++) nz(t + .03 + R() * .16, .03, 900 + R() * 1400, 5, .35, 'bandpass', b); tone(t, 190, .12, .35, 'sine', b, 70); }
  if (k === 'light') { nz(t, .28, 3400, 1.2, .5, 'bandpass', b, 1600); nz(t + .05, .5, 1200, 1, .16, 'bandpass', b); [784, 1175, 1568].forEach((f, i) => tone(t + .22 + i * .09, f, .9, .16, 'sine', b)); }
}
