// The sounds of the toy store, the museum and the airport. t: when, b: where it goes, k: how hard; audio.js hands over its tools
const R = Math.random;
export const FAR = {
  zip: (t, b, k, { tone, nz }) => { tone(t, 150, .34, .22, 'sawtooth', b, 620); nz(t, .3, 1200, 1.2, .5, 'bandpass', b, 5200); nz(t, .03, 700, 2, .6, 'bandpass', b); },
  drumhit: (t, b, k, { tone, nz }) => { tone(t, 118, .55, 1, 'sine', b, 58); tone(t, 236, .2, .3, 'triangle', b, 150); nz(t, .10, 500, .8, .7, 'lowpass', b); for (let i = 0; i < 9; i++) nz(t + .02 + i * .028, .02, 3300, 2, .22 * (1 - i / 10), 'bandpass', b); },
  clack: (t, b, k, { tone, nz }) => { nz(t, .018, 2300, 5, .55, 'bandpass', b); tone(t, 900 + R() * 120, .03, .12, 'square', b, 700); nz(t + .10, .014, 1700, 5, .3, 'bandpass', b); },
  alarm: (t, b, k, { tone, nz }) => { for (let i = 0; i < 6; i++) { const q = t + i * .13; tone(q, i % 2 ? 1180 : 940, .10, .16, 'square', b); } nz(t, .05, 2600, 3, .5, 'bandpass', b); },
  huh: (t, b, k, { tone, nz }) => { tone(t, 128, .30, .34, 'sawtooth', b, 176, .04); tone(t, 256, .26, .10, 'triangle', b, 350, .04); nz(t, .26, 700, 3, .12, 'bandpass', b, 1100); },
  grind: (t, b, k, { tone, nz }) => { nz(t, .5, 210, 2, .9, 'bandpass', b, 150); nz(t, .5, 1400, 1.5, .10, 'bandpass', b, 900); tone(t + .44, 62, .22, .8, 'sine', b, 38); },
};
export const FARHUM = { hum: { f: 330, q: 14, type: 'bandpass', g: 1.6, wet: .3 }, wheel: { f: 210, q: 5, type: 'bandpass', g: .8, wet: .12 } };
