// What one hears here: a big dog, an old bus, a gate that gives way. Made on the spot, like every sound of the story.
import { tools } from '../../audio.js';
const R = Math.random;
export function nsfx(n, o = {}) {
  const K = tools(), v = o.v ?? 1; if (!K || v < .02) return; const { tone, nz } = K, t = K.C.currentTime + .005 + (o.at || 0), b = K.bus(o.pan || 0, v, o.wet ?? .3), k = o.k ?? 1;
  const bark = (q, p) => { tone(q, 205 * p, .15, .42, 'sawtooth', b, 92 * p, .014); tone(q, 410 * p, .10, .14, 'square', b, 210 * p, .01); nz(q, .13, 640 * p, 1.1, 1, 'bandpass', b, 330, .012); nz(q + .02, .16, 260, .8, .8, 'lowpass', b, 120); };
  switch (n) {
    case 'woof': bark(t, k); break; case 'woofs': bark(t, k); bark(t + .24, k * 1.05); break;
    case 'whine': tone(t, 640 * k, .62, .10, 'triangle', b, 1040 * k, .12); tone(t + .5, 1040 * k, .5, .08, 'triangle', b, 560 * k, .02); break;
    case 'sniff': for (let i = 0; i < 3; i++) nz(t + i * .13, .06, 2300 + R() * 700, 1.5, .5, 'bandpass', b, 3400, .02); break;
    case 'huff': nz(t, .32, 900, .7, .9, 'bandpass', b, 380, .03); nz(t, .3, 240, .8, .7, 'lowpass', b, 110, .03); break;
    case 'pant': nz(t, .12, 1500, 1.1, .30, 'bandpass', b, 1150, .03); nz(t + .17, .10, 1050, 1.1, .20, 'bandpass', b, 900, .03); break;
    case 'paw': tone(t, 74, .09, .7 * k, 'sine', b, 44); nz(t, .06, 420, 1, .35 * k, 'lowpass', b); break;
    case 'chomp': nz(t, .04, 1100, 1.4, .7, 'bandpass', b); tone(t, 230, .06, .4, 'triangle', b, 130); break;
    case 'boing': tone(t, 300 * k, .10, .34 * v, 'triangle', b, 190 * k); nz(t, .05, 900, 1.2, .45, 'lowpass', b); break;   // felt on earth
    case 'crash': { tone(t, 86, .4, 1, 'sine', b, 36); nz(t, .30, 520, .7, 1.3, 'lowpass', b, 160); for (let i = 0; i < 9; i++) { const q = t + .01 + R() * .16; nz(q, .05, 900 + R() * 1500, 2, .8, 'bandpass', b); tone(q, 240 + R() * 260, .07, .3, 'triangle', b, 150); } for (let i = 0; i < 12; i++) tone(t + .06 + i * .045 + R() * .03, 1500 + R() * 2400, .07, .10 * (1 - i / 14), 'square', b); break; }
    case 'gate': for (let i = 0; i < 7; i++) tone(t + i * .05 * (1 + i * .1), 380 - i * 18 + R() * 30, .06, .05, 'sawtooth', b, 300); break;   // hinges
    case 'hiss': nz(t, .55 * k, 3600, .6, .42, 'bandpass', b, 1500, .02); break;
    case 'door': nz(t, .5, 3300, .6, .34, 'bandpass', b, 1300, .02); tone(t + .42, 120, .12, .5, 'sine', b, 70); nz(t + .42, .08, 700, 1, .5, 'lowpass', b); break;
    case 'out': nz(t, .7, 5200, .7, .34, 'highpass', b, 2600, .01); nz(t, .12, 1700, 1, .3, 'bandpass', b); break;   // a flame meets water
    case 'owl': for (const [q, d, f] of [[0, .22, 392], [.42, .14, 392], [.60, .55, 370]]) { tone(t + q, f * 1.03, d, .16, 'sine', b, f * .97, .05); tone(t + q, f * 2, d, .02, 'sine', b, f * 1.9, .05); } break;
    case 'honk': for (const [f, g] of [[233, .30], [294, .24]]) { tone(t, f, .42, g, 'sawtooth', b, f * .985, .03); tone(t, f * 2, .40, g * .25, 'triangle', b, f * 1.97, .03); } break;
    case 'bell': for (const [q, f] of [[0, 659], [.52, 523]]) for (const [m, g, d] of [[1, .5, 1.6], [2.0, .16, 1.0], [3.01, .10, .6], [5.4, .04, .25]]) tone(t + q, f * m, d, g, 'sine', b, f * m, .003); nz(t, .02, 3200, 3, .3, 'bandpass', b); nz(t + .52, .02, 2600, 3, .3, 'bandpass', b); break;
    case 'caw': tone(t, 760 * k, .20, .16, 'sawtooth', b, 540 * k, .02); tone(t, 1130 * k, .18, .08, 'square', b, 820 * k, .02); nz(t, .22, 1500 * k, 1.6, .7, 'bandpass', b, 950, .02); break;
    case 'quack': tone(t, 430 * k, .16, .26, 'sawtooth', b, 260 * k, .012); tone(t, 860 * k, .13, .12, 'square', b, 540 * k, .012); nz(t, .14, 1100 * k, 2, .4, 'bandpass', b, 700, .012); break;
    case 'squeak': tone(t, 880 * k, .20, .14, 'triangle', b, 1500 * k, .03); tone(t + .16, 1480 * k, .16, .10, 'triangle', b, 980 * k, .02); nz(t, .3, 2600, 3, .12, 'bandpass', b, 1900, .04); break;
    case 'birds': for (let i = 0; i < 14; i++) { const q = t + i * .19 + R() * .12, f = 2300 + R() * 1700; tone(q, f, .07, .09, 'sine', b, f * (1.12 + R() * .2), .01); if (R() < .6) tone(q + .09, f * 1.15, .06, .07, 'sine', b, f * .92, .01); } break;
    case 'knock': for (const q of [0, .17]) { tone(t + q, 170, .07, .7, 'triangle', b, 110); nz(t + q, .04, 700, 1.4, .5, 'bandpass', b); } break;
    case 'flush': nz(t, 2.2, 700, .7, .8, 'bandpass', b, 240, .25); nz(t + .1, 1.7, 2600, .7, .25, 'bandpass', b, 900, .2); tone(t + 1.9, 180, .4, .18, 'sine', b, 420, .1); break;
  }
}
