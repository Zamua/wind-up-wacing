// What the story sounds like: one music box with two voices, one for each friend, and the small noises of tin, springs and gloves.
import { ctx, tools, A } from '../audio.js'; import { load } from '../load.js';
const R = Math.random, N = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }, hz = n => 440 * 2 ** ((N[n[0]] + (n.includes('#') ? 1 : 0) + 12 * (+n[n.length - 1] + 1) - 69) / 12);
// a recording (only the opening has one). Its own clock tells the picture where it is
export async function clip(u) {
  const C = ctx(); let b = null, s = null, t0 = 0; if (C) try { b = await C.decodeAudioData((await load(u)).slice(0)); } catch (e) { console.warn('silent film', e && e.message); }
  return { play(at = 0) { this.stop(); this.want = at; const K = tools(); if (!b || !K) return; s = K.C.createBufferSource(); s.buffer = b; s.connect(K.fxb); s.start(0, Math.max(0, at)); t0 = K.C.currentTime - at; }, at() { return s && tools() ? ctx().currentTime - t0 : null; }, stop() { if (s) { try { s.stop(); } catch { } s = null; } } };
}
export function tine(K, b, t, f, v = 1, d = 1.8) { for (const [m, a, q] of [[1, .5, d], [2, .15, d * .5], [4.07, .08, d * .2], [6.8, .05, d * .1]]) K.tone(t, f * m, q, a * v, 'sine', b); K.nz(t, .008, 5200, 3, .10 * v, 'bandpass', b); }
const tin = (K, b, t, f, d, g = 1) => { for (const [r, a, q] of [[1, 1, 1], [2.71, .5, .6], [5.2, .32, .45], [8.1, .18, .3]]) K.tone(t, f * r, d * q, .30 * a * g, 'sine', b); };
const coil = (K, b, t, f, f2, d, v) => { const q = K.tone(t, f, d, v, 'triangle', b, f2), l = K.C.createOscillator(), g = K.C.createGain(); l.frequency.setValueAtTime(17, t); l.frequency.linearRampToValueAtTime(8, t + d); g.gain.setValueAtTime(f * .28, t); g.gain.linearRampToValueAtTime(2, t + d); l.connect(g).connect(q.frequency); l.start(t); l.stop(t + d + .1); };
const HORN = { captain: [660, 830], biscuit: [980, 1180], nickel: [740, 588], picnic: [523, 659], dozer: [196, 247], sundae: [784, 1046], midnight: [330, 440], zip: [1245, 1480], gold: [660, 880] };
export function tsfx(n, o = {}) {
  const K = tools(); if (!K) return; const v = o.v ?? 1; if (v < .02) return; const t = K.C.currentTime + .005 + (o.at || 0), b = K.bus(o.pan || 0, v, o.wet ?? .35), k = o.k ?? 1;
  switch (n) {
    case 'click': tin(K, b, t, 620 + 520 * k, .07, .55); K.nz(t, .02, 4200, 1.4, .35, 'bandpass', b); break;
    case 'lamp': tine(K, b, t, hz(['D6', 'F#6', 'A6', 'D7'][k]), .9, 1.4); break;
    case 'lampoff': tine(K, b, t, hz('D5'), .6, .5); break;
    case 'die': for (let j = 0; j < 11; j++) tin(K, b, t + .045 * j * (1 + j * .13), 330 - j * 17, .07, .34 * (1 - j / 12)); break;
    case 'horn': { const [f, g] = HORN[o.kind] || HORN.captain, one = (q, h, d) => { for (const m of [1, 1.26]) K.tone(q, h * m, d, .13, 'square', b, h * m * .97, .006); }; if (o.long) one(t, f, .42); else { one(t, f, .11); one(t + .15, g, .17); } break; }
    case 'hop': K.tone(t, 240, .13, .30 * k, 'sine', b, 470); tin(K, b, t, 420, .1, .3 * k); break;
    case 'bump': tin(K, b, t, 205, .18, .8 * k); tin(K, b, t, 760, .16, .4 * k); break;
    case 'land': tin(K, b, t, 165, .22, k); K.nz(t, .10, 500, 1, .6 * k, 'lowpass', b); break;
    case 'spring': coil(K, b, t, k > 0 ? 260 : 330, k > 0 ? 420 : 190, .7, .20 * Math.abs(k)); break;
    case 'boing': coil(K, b, t, 150, 95, 1.0, .5 * k); K.nz(t, .12, 380, 1, .5 * k, 'lowpass', b); break;
    case 'clap': K.nz(t, .05, 1200, 1, .7 * k, 'bandpass', b); K.tone(t, 190, .05, .3 * k, 'sine', b, 120); break;
    case 'pat': K.tone(t, 150, .11, .6 * k, 'sine', b, 80); K.nz(t, .05, 600, 1, .3 * k, 'lowpass', b); break;
    case 'air': K.nz(t, .3, 900, .8, .20 * k, 'bandpass', b, 1700); break;
    case 'lid': K.tone(t, 300, .4, .06, 'sawtooth', b, 180, .1); tin(K, b, t + .4, 215, .24, .8); K.nz(t + .4, .08, 420, 1, .5, 'lowpass', b); break;
    case 'open': K.tone(t, 160, .35, .05, 'sawtooth', b, 340, .08); break;
    case 'scrape': K.nz(t, .3, 1000, 1, .22 * k, 'bandpass', b, 700); break;
    case 'rev': K.tone(t, 70, .5, .22, 'sawtooth', b, 210, .06); K.nz(t, .5, 1400, 1, .12, 'bandpass', b, 2600); break;
    case 'giggle': [620, 710, 655, 760, 690, 600].forEach((f, i) => { K.tone(t + i * .155, f, .08, .15, 'triangle', b, f * .80, .014); K.tone(t + i * .155, f * 2.03, .06, .05, 'sine', b, f * 1.7, .014); K.nz(t + i * .155, .05, 2600, 1.6, .05, 'bandpass', b); }); break;   // somebody small has a good time
    case 'brrm': for (let i = 0, n = Math.round((o.d || 1.4) * 21); i < n; i++) { const q = i / n, f = 105 + 60 * Math.sin(q * 9) + 40 * q; K.tone(t + i / 21, f, .030, .17, 'sawtooth', b, f * .8, .004); K.nz(t + i / 21, .024, 700 + 300 * Math.sin(q * 9), 1.4, .14, 'bandpass', b); } break;   // a motor made with the lips
    case 'huh': K.tone(t, 420, .10, .16, 'triangle', b, 520); K.tone(t + .12, 520, .16, .16, 'triangle', b, 760); break;   // a question
    case 'hmpf': K.tone(t, 300, .20, .20, 'sawtooth', b, 150, .02); K.nz(t, .16, 700, 1, .16, 'bandpass', b, 400); break;
    case 'glint': tine(K, b, t, hz(['A6', 'B6', 'D7', 'E7'][Math.floor(R() * 4)]), .16, .7); break;
    case 'found': ['A4', 'D5', 'F#5', 'A5'].forEach((m, i) => tine(K, b, t + i * .13, hz(m), .55, 1.6)); break;
    case 'answer': [['F#5', 0], ['E5', .34], ['D5', .52], ['C#5', .70]].forEach(([m, q]) => tine(K, b, t + q * (o.slow || 1), hz(m), .5 * k, 2)); break;   // the other voice
    case 'call': [['A5', 0], ['F#5', .34], ['A5', .52], ['D6', .70]].forEach(([m, q]) => tine(K, b, t + q * (o.slow || 1), hz(m), .5 * k, 2)); break;
    case 'sad': [['D5', 0], ['C#5', .4], ['A4', .8]].forEach(([m, q]) => tine(K, b, t + q, hz(m), .45, 1.8)); break;
    case 'won': ['D5', 'F#5', 'A5', 'D6', 'F#6', 'A6'].forEach((m, i) => tine(K, b, t + i * .10, hz(m), .6, 1.8)); break;
    case 'squash': K.nz(t, .16, 500, 1, .4, 'lowpass', b, 200); break;
  }
}
// ---- the theme, in bars of six. C calls, B answers, L and l are the low comb. While the friend is away its answers are missing
const TH = [], bar = (b, v, s) => { let p = 0; for (const q of s.split(' ')) { const [n, l] = q.split(':'); if (n !== '-') TH.push([b * 6 + p, hz(n), v]); p += +l; } };
bar(0, 'C', 'A5:2 F#5:1 A5:1 D6:2'); bar(1, 'B', 'B4:2 G4:1 B4:1 D5:2'); bar(2, 'C', 'C#6:2 A5:1 B5:1 A5:2'); bar(3, 'B', 'A4:2 F#4:1 G4:1 A4:2'); bar(4, 'C', 'B5:2 G5:1 B5:1 E6:2'); bar(5, 'B', 'G4:2 B4:1 C#5:1 E5:2'); bar(6, 'C', 'D6:2 C#6:1 B5:1 A5:2'); bar(6, 'B', 'F#5:2 E5:1 D5:1 C#5:2'); bar(7, 'C', 'D6:6'); bar(7, 'B', 'F#4:2 A4:2 D5:2');
[['D3', 'A3'], ['G3', 'D4'], ['A3', 'E4'], ['D3', 'A3'], ['E3', 'B3'], ['A3', 'E4'], ['G3', 'A3'], ['D3', 'A3']].forEach(([r, f], b) => TH.push([b * 6, hz(r), 'L'], [b * 6 + 2, hz(f), 'l'], [b * 6 + 4, hz(f), 'l']));
const VG = { C: .17, B: .15, L: .11, l: .055 };
// play: which voices, how fast (eighths a second), how loud, how many bars of silence between two rounds
let S = null, tm = null; export const song = { v: 'CLl', speed: 3.4, g: 1, rest: 4, bend: 0, set(o) { Object.assign(this, o); },
  start(o = {}) { this.stop(); this.set({ v: 'CLl', speed: 3.4, g: 1, rest: 4, bend: 0, ...o }); S = { t: 0, e: 0 }; tm = setInterval(() => this.pump(), 60); },
  pump() { const K = tools(); if (!K || !S) return; const { C } = K; if (S.t < C.currentTime - .5) S.t = C.currentTime + .08; while (S && S.t < C.currentTime + .2) { const len = 48 + this.rest * 6, e = S.e % len; if (e < 48 && this.g > .01) { const b = K.bus(0, this.g * A.mus(), .5); for (const [q, f, v] of TH) if (q === e && this.v.includes(v)) tine(K, b, S.t + R() * .006, f * 2 ** (this.bend / 12), VG[v] * 2, v === 'L' || v === 'l' ? 1.4 : 2.2); } S.e++; S.t += 1 / Math.max(.5, this.speed * (1 + (R() - .5) * .04)); } },
  stop() { clearInterval(tm); tm = null; S = null; }, get on() { return !!S; } };
