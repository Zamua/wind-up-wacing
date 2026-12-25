// The sounds of "At the Fair". t: when, b: where it goes, k: how hard; audio.js hands over its tools
import { FAR } from './farsound.js'; const R = Math.random, hz = n => 440 * 2 ** ((n - 69) / 12);
FAR.clop = (t, b, k, { tone, nz }) => { tone(t, 620 + R() * 80, .05, .5 * k, 'triangle', b, 380); nz(t, .02, 1300, 3, .5 * k, 'bandpass', b); };
// the organ: a row of small pipes a hair out of tune, with a puff of air in front
for (let n = 60; n < 86; n++) FAR['pipe' + n] = (t, b, k, { tone, nz }) => { for (const [f, g, y] of [[1, .13, 'square'], [2.006, .09, 'triangle'], [1.004, .16, 'sine']]) tone(t, hz(n) * f, .30, g * k, y, b, 0, .02); nz(t, .05, hz(n) * 3, 2, .10 * k, 'bandpass', b); };
for (let n = 40; n < 60; n++) FAR['bass' + n] = (t, b, k, { tone, nz }) => { tone(t, hz(n), .22, .26 * k, 'triangle', b, 0, .015); tone(t, hz(n) * 2, .16, .08 * k, 'square', b, 0, .015); nz(t, .03, n < 50 ? 220 : 5200, 1, (n < 50 ? .5 : .10) * k, n < 50 ? 'lowpass' : 'highpass', b); };
FAR.tinduck = (t, b, k, { tone, nz }) => { nz(t, .02, 2600, 3, .6, 'bandpass', b); [[1864, .30, .7], [2794, .14, .5], [4650, .07, .3]].forEach(([f, g, d]) => tone(t, f * (1 + R() * .02), d, g, 'sine', b)); tone(t, 520, .05, .3, 'triangle', b, 260); };
FAR.ratchet = (t, b, k, { tone, nz }) => { nz(t, .012, 1500 + R() * 300, 4, .5 * k, 'bandpass', b); tone(t, 190 + R() * 30, .03, .25 * k, 'square', b, 120); };
