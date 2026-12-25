// The sounds of the four places in town. t: when, b: where it goes, k: how hard; audio.js hands over its tools
const R = Math.random;
export const TOWN = {
  puff: (t, b, k, { nz }) => { nz(t, .20, 900, .7, .8, 'lowpass', b, 300); nz(t + .02, .3, 3800, .8, .12, 'bandpass', b, 2200); },
  page: (t, b, k, { nz }) => { nz(t, .55, 1500, .8, .5, 'bandpass', b, 4200); nz(t + .35, .4, 5200, .7, .3, 'bandpass', b, 1800); },
  slap: (t, b, k, { tone, nz }) => { nz(t, .06, 1300, .8, 1, 'lowpass', b, 500); nz(t, .02, 3600, 1.5, .5, 'bandpass', b); tone(t, 130, .10, .5, 'sine', b, 70); },
  pin: (t, b, k, { tone, nz }) => { tone(t, 170, .12, .6, 'triangle', b, 90); nz(t, .10, 700, 1, .6, 'lowpass', b, 300); },
  dough: (t, b, k, { tone, nz }) => { tone(t, 90, .22, .6, 'sine', b, 190); nz(t, .12, 420, .8, .4, 'lowpass', b, 900); },
  plunge: (t, b, k, { tone, nz }) => { nz(t, .7, 1900, .7, .7, 'lowpass', b, 260); nz(t + .02, .25, 3000, .8, .4, 'bandpass', b, 900); tone(t + .08, 210, .5, .35, 'sine', b, 60); },
  jet: (t, b, k, { nz }) => { nz(t, 1.5, 520, .8, .6, 'lowpass', b, 260); },
  bubbles: (t, b, k, { tone }) => { for (let i = 0; i < 7; i++) tone(t + i * .055 + R() * .03, 320 + R() * 500, .06, .16, 'sine', b, 900 + R() * 500); },
  board: (t, b, k, { tone, nz }) => { nz(t, .05, 900, 1, .7, 'lowpass', b); for (let i = 0; i < 6; i++) tone(t + i * .075, 118 - i * 3, .06, .5 * .72 ** i, 'triangle', b, 80); },
};
export const TOWNHUM = { pool: { f: 420, q: .6, type: 'bandpass', g: .7, wet: .6 }, oven: { f: 120, q: .8, type: 'lowpass', g: 1.3, wet: .2 }, pin: { f: 260, q: 1.6, type: 'bandpass', g: .9, wet: .2 }, shelf: { f: 190, q: 2.2, type: 'bandpass', g: 1.5, wet: .3 } };
