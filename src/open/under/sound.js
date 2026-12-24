// What one hears in the storm drain. Everything comes back from the walls, late and from far away, and rubber squeaks.
import { tools } from '../../audio.js'; import { tine } from '../../tale/sound.js';
const R = Math.random; let back = null; const loops = new Map();
// on: whatever makes a noise from now on is in a big brick hall
export function walls(on) {
  const K = tools(); if (!K) return false; const { C, fxb, rev } = K, t = C.currentTime; if (!back && !on) return true; if (!back) {
    const n = C.sampleRate * 2.8 | 0, ir = C.createBuffer(2, n, C.sampleRate); for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); let l = 0; for (let i = 0; i < n; i++) { const k = i / n; l += (R() * 2 - 1 - l) * (.40 - k * .30); d[i] = l * (1 - k) ** 2.6 * (k < .02 ? k / .02 : 1); } for (const [s, g] of [[.11, .9], [.19, -.7], [.31, .55], [.47, .4]]) { const o = (s + c * .013) * C.sampleRate | 0; for (let i = 0; i < 90; i++) d[o + i] += g * (1 - i / 90) * (R() * 1.2 - .1); } }
    const v = C.createConvolver(), g = C.createGain(); v.buffer = ir; g.gain.value = 0; fxb.connect(v); v.connect(g).connect(rev); back = { v, g, C };
  } back.g.gain.setTargetAtTime(on ? .55 : 0, t, .25); if (!on) { const b = back; back = null; setTimeout(() => { try { fxb.disconnect(b.v); b.g.disconnect(); } catch { } }, 1600); } return true;
}
// something that goes on: the leak, the flood. As loud as it is told with every picture, and gone when nobody tells it any more
const KIND = { leak: [5600, 2.2, 'bandpass', .22], flood: [420, .6, 'lowpass', 1.5], foam: [3100, .5, 'bandpass', .5], fall: [1900, .5, 'bandpass', .30], hall: [170, .8, 'lowpass', .55], creak: [640, 9, 'bandpass', .5] };
export function loop(k, v, pan = 0, rate = 1) {
  const K = tools(); if (!K) return; const { C } = K, t = C.currentTime; let l = loops.get(k); const [f, q, type, g0] = KIND[k]; if (!l) { if (v < .01) return; const s = C.createBufferSource(), b = C.createBiquadFilter(), g = C.createGain(), p = C.createStereoPanner(); s.buffer = K.noise; s.loop = true; b.type = type; b.Q.value = q; g.gain.value = 0; s.connect(b).connect(g).connect(p).connect(K.fxb); s.start(0, R()); loops.set(k, l = { s, b, g, p }); }
  l.b.frequency.setTargetAtTime(f * rate, t, .06); l.g.gain.setTargetAtTime(v * g0, t, .08); l.p.pan.setTargetAtTime(Math.max(-1, Math.min(1, pan)), t, .06); if (v < .001) { loops.delete(k); setTimeout(() => { try { l.s.stop(); l.p.disconnect(); } catch { } }, 500); }
}
export const still = () => { for (const k of [...loops.keys()]) loop(k, 0); };
const wob = (K, b, t, f, f2, d, v, type = 'triangle', hz = 26, deep = .06) => { const o = K.tone(t, f, d, v, type, b, f2, .012), l = K.C.createOscillator(), g = K.C.createGain(); l.frequency.value = hz; g.gain.value = f * deep; l.connect(g).connect(o.frequency); l.start(t); l.stop(t + d + .1); };
const TUNE = [[0, 392, .75], [.72, 392, .25], [1, 440, 1], [2, 392, 1], [3, 523.25, 1], [4, 493.88, 2]];
export function usfx(n, o = {}) {
  const K = tools(); if (!K) return; const v = o.v ?? 1; if (v < .02) return; const t = K.C.currentTime + .005 + (o.at || 0), b = K.bus(o.pan || 0, v, o.wet ?? .5), k = o.k ?? 1, { tone, nz } = K; switch (n) {
    case 'squeak': { const f = (620 + R() * 260) * k, d = .16 + R() * .14; wob(K, b, t, f, f * (1.25 + R() * .5), d, .20, 'sawtooth', 48, .05); nz(t, d, f * 3.1, 7, .16, 'bandpass', b, f * 4); break; }   // rubber on brick
    case 'boing': wob(K, b, t, 210 * k, 420 * k, .34, .40, 'triangle', 13, .22); nz(t, .10, 900, 2, .2, 'bandpass', b); break;
    case 'growl': wob(K, b, t, 58 * k, 41 * k, 2.6, .55, 'sawtooth', 7.3, .10); wob(K, b, t + .05, 87 * k, 60 * k, 2.2, .22, 'triangle', 5.1, .12); nz(t, 2.4, 240, 1.2, .35, 'lowpass', b, 120, .5); break;   // big, dark, and quite likely a stomach
    case 'glug': for (let i = 0; i < (o.n || 4); i++) { const a = t + i * .17 + R() * .04, f = 150 + R() * 120; tone(a, f, .12, .55, 'sine', b, f * 2.3); nz(a, .05, 700, 2, .12, 'bandpass', b); } break;
    case 'snuff': nz(t, .30, 2600, .8, .34, 'bandpass', b, 700); tone(t, 300, .12, .14, 'sine', b, 120); break;                 // a flame goes out
    case 'fizz': nz(t, .5, 6400, 1, .30, 'highpass', b, 3800); nz(t, .05, 1500, 2, .3, 'bandpass', b); break;                   // a drop did it
    case 'light': nz(t, .06, 5200, 1.5, .3, 'bandpass', b); nz(t + .03, .42, 700, .7, .42, 'bandpass', b, 1900, .08); break;
    case 'inhale': nz(t, o.d || 1.0, 500, .9, .40, 'bandpass', b, 2600, (o.d || 1) * .7); break;
    case 'blow': nz(t, o.d || 1.3, 1700, .5, .75, 'bandpass', b, 380, .06); nz(t, (o.d || 1.3) * .8, 300, .6, .5, 'lowpass', b, 160, .05); break;
    case 'gulp': tone(t, 190, .22, .8, 'sine', b, 70); tone(t + .20, 90, .20, .7, 'sine', b, 240); nz(t, .12, 500, 1.4, .5, 'lowpass', b); break;
    case 'snap': nz(t, .06, 900, 1, .9, 'lowpass', b); tone(t, 130, .14, .8, 'triangle', b, 62); wob(K, b, t + .04, 760, 1150, .20, .22, 'sawtooth', 50, .05); break;
    case 'ring': for (const [r, a, d] of [[1, 1, 1.5], [2.32, .5, 1.0], [3.9, .35, .7], [5.6, .2, .4]]) tone(t, 640 * k * r, d, .16 * a, 'sine', b); break;                      // a hubcap on stone
    case 'spinout': { let a = t, d = .30; for (let i = 0; i < 16; i++) { tone(a, 640 + i * 14, .09, .15, 'sine', b); nz(a, .02, 3000, 3, .14, 'bandpass', b); a += d; d *= .82; } break; }   // and how it comes to rest
    case 'ratchet': nz(t, .02, 2100 + R() * 500, 5, .5, 'bandpass', b); tone(t, 190 + R() * 20, .07, .35, 'triangle', b, 120); break;
    case 'iron': tone(t, 74 * k, .9, .5, 'triangle', b, 60); for (const r of [3.1, 5.3, 8.7]) tone(t, 74 * k * r, .5, .10, 'sine', b); nz(t, .30, 500, 1.5, .5, 'bandpass', b, 240); break;
    case 'cork': tone(t, 380, .07, .8, 'sine', b, 1200); nz(t, .03, 1800, 1.5, .5, 'bandpass', b); break;
    case 'wax': tone(t, 700, .05, .22, 'sine', b, 420); break;
    case 'big': nz(t, .9, 900, .6, .9, 'lowpass', b, 300, .01); nz(t + .05, 1.2, 2600, .6, .4, 'bandpass', b, 900, .03); tone(t, 120, .3, .7, 'sine', b, 50); break;   // something falls into the water
    case 'plop': tone(t, 240, .10, .5, 'sine', b, 620); nz(t, .10, 1400, 1, .2, 'bandpass', b); break;
    case 'moan': wob(K, b, t, 104, 92, 3.4, .16, 'sine', 3.1, .03); nz(t, 3.2, 210, 3, .30, 'bandpass', b, 170, 1.2); break;       // the wind in a pipe far away
    case 'heart': tone(t, 62, .16, .8, 'sine', b, 44); tone(t + .24, 56, .18, .6, 'sine', b, 40); break;
    case 'peep': wob(K, b, t, 900 * k, 1250 * k, .13, .22, 'triangle', 30, .04); break;                                           // small ones, among themselves
    case 'tune': for (const [at, f, d] of TUNE) tine(K, b, t + at * .42, f * 2 * k, .55, .5 + d * .7); break;
    case 'foam': nz(t, .4, 5200, .7, .16, 'bandpass', b, 3000); break;
    default: console.warn('usfx', n);
  }
}
