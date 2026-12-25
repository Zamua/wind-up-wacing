// What only the fields sound like: a tin whistle, steam, sheep, hens, a cow, bells at the crossing, and what is too big for it.
import { tools } from '../../audio.js';
const R = Math.random;
export function fsfx(n, o = {}) {
  const K = tools(); if (!K) return; const v = o.v ?? 1; if (v < .03) return; const { C, tone, nz } = K, t = C.currentTime + .005, b = K.bus(o.pan || 0, v, o.wet ?? .3), k = o.k ?? 1;
  switch (n) {
    case 'toot': for (let i = 0; i < (o.n || 1); i++) { const q = t + i * .26, l = i === (o.n || 1) - 1 ? .34 : .16; for (const [f, a] of [[830, .26], [1046, .20], [1244, .14]]) tone(q, f * k * .94, l, a, 'triangle', b, f * k, .02); nz(q, l, 3600, .8, .16, 'bandpass', b, 2800, .01); } break;
    case 'chuff': nz(t, .11, 900, .8, .8, 'bandpass', b, 380, .01); tone(t, 95, .07, .3, 'sine', b, 60); break;
    case 'steam': nz(t, .9, 4200, .5, .5, 'bandpass', b, 1700, .02); break;
    case 'baa': { const f = (300 + R() * 90) * k, l = .55 + R() * .35, q = tone(t, f, l, .26, 'sawtooth', b, f * .84, .04), m = C.createOscillator(), g = C.createGain(); m.frequency.value = 11 + R() * 4; g.gain.value = f * .09; if (q && q.frequency) m.connect(g).connect(q.frequency); m.start(t); m.stop(t + l + .1); nz(t, l, f * 3.6, 3, .12, 'bandpass', b, null, .05); break; }
    case 'cluck': for (let i = 0; i < (o.n || 3); i++) { const q = t + i * .13 + R() * .03, f = (620 + R() * 160) * k; tone(q, f, .06, .22, 'triangle', b, f * .7, .005); nz(q, .03, 1800, 2, .2, 'bandpass', b); } if (o.long) tone(t + (o.n || 3) * .13, 760 * k, .32, .24, 'sawtooth', b, 1080 * k, .03); break;
    case 'moo': { const f = 118 * k, l = 1.25, q = tone(t, f * .86, l, .34, 'sawtooth', b, f * 1.1, .12); tone(t, f * 1.72, l, .10, 'triangle', b, f * 2.2, .12); nz(t, l, 420, 2, .14, 'bandpass', b, 620, .1); break; }
    case 'bell': tone(t, 1480, .30, .20, 'triangle', b); tone(t, 2960, .16, .09, 'sine', b); tone(t, 4020, .07, .06, 'sine', b); break;
    case 'horn': for (const f of [311, 370, 466]) tone(t, f, 1.1, .17, 'sawtooth', b, f * .99, .03); break;
    case 'slurp': nz(t, .42, 700, 2.4, .9, 'bandpass', b, 2600, .04); tone(t + .30, 300, .14, .4, 'sine', b, 760); break;
    case 'rustle': nz(t, .16 + R() * .08, 3400 + R() * 1200, .7, .4, 'bandpass', b, 2200, .03); break;
    case 'pop': tone(t, 180, .12, .6, 'sine', b, 520); nz(t, .09, 1400, 1, .6, 'bandpass', b); break;
    case 'hook': tone(t, 1900, .04, .3, 'triangle', b); tone(t + .05, 1300, .07, .3, 'triangle', b); break;
  }
}
const LOOPS = { train: (L) => { L.air(120, .7, 1.4); L.air(700, .7, .5); L.osc('sawtooth', 41, .26, 200); L.wob = 4.6; }, mow: (L) => { L.osc('sawtooth', 63, .30, 340); L.osc('square', 126, .08, 700); L.air(2300, .8, .35); L.wob = 9; }, wheat: (L) => { L.air(2600, .5, .55); L.air(5200, .7, .30); L.air(620, .8, .30); L.wob = 13; } }, on = {};
class Loop {
  constructor(K, n) { const { C } = K, g = this.g = C.createGain(), p = this.p = C.createStereoPanner(), m = C.createGain(); this.K = K; this.all = []; g.gain.value = 0; m.gain.value = .8; m.connect(g).connect(p); p.connect(K.fxb || C.destination); const S = this; LOOPS[n]({ osc(ty, f, a, lp) { const o = C.createOscillator(), q = C.createGain(), l = C.createBiquadFilter(); o.type = ty; o.frequency.value = f; l.type = 'lowpass'; l.frequency.value = lp; q.gain.value = a; o.connect(l).connect(q).connect(m); o.start(); S.all.push(o); }, air(f, q, a) { const s = C.createBufferSource(), B = C.createBuffer(1, C.sampleRate * 2, C.sampleRate), d = B.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = R() * 2 - 1; s.buffer = B; s.loop = true; const l = C.createBiquadFilter(), h = C.createGain(); l.type = 'bandpass'; l.frequency.value = f; l.Q.value = q; h.gain.value = a; s.connect(l).connect(h).connect(m); s.start(); S.all.push(s); }, set wob(v) { const o = C.createOscillator(), q = C.createGain(); o.frequency.value = v; q.gain.value = .3; o.connect(q).connect(m.gain); o.start(); S.all.push(o); } }); }
  set(v, pan) { const t = this.K.C.currentTime; this.g.gain.setTargetAtTime(v, t, .1); this.p.pan.setTargetAtTime(Math.max(-1, Math.min(1, pan)), t, .08); }
  stop() { this.g.gain.setTargetAtTime(0, this.K.C.currentTime, .1); setTimeout(() => { for (const o of this.all) try { o.stop(); } catch { } this.p.disconnect(); }, 800); }
}
export function floop(n, v = 0, pan = 0) { const K = tools(); if (!K || v < .012) { if (on[n]) { on[n].stop(); delete on[n]; } return; } (on[n] ||= new Loop(K, n)).set(v, pan); }
