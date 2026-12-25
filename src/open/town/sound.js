// What only this town sounds like: somebody very big who sleeps, purrs, wakes and wants to play; marbles, falling dominoes, a little tram, and a dynamo that gets going.
import { tools } from '../../audio.js';
const R = Math.random;
export function wsfx(n, o = {}) {
  const K = tools(); if (!K) return; const v = o.v ?? 1; if (v < .03) return; const { C, tone, nz } = K, t = C.currentTime + .005, b = K.bus(o.pan || 0, v, o.wet ?? .35), k = o.k ?? 1;
  switch (n) {
    // a voice: up and down again, with a throat
    case 'meow': { const l = .55 * k, f = 430 / k ** .5 + R() * 40; for (const [m, a, ty] of [[1, .26, 'sawtooth'], [2, .12, 'triangle'], [3.02, .06, 'sine']]) { const q = tone(t, f * m, l, a, ty, b, f * m * .78, .05); q.frequency.cancelScheduledValues(t); q.frequency.setValueAtTime(f * m * .8, t); q.frequency.linearRampToValueAtTime(f * m * 1.45, t + l * .35); q.frequency.linearRampToValueAtTime(f * m * .82, t + l); } nz(t, l, 1500, 2.2, .07, 'bandpass', b, 900, .05); break; }
    case 'mrrp': { const q = tone(t, 300, .26, .24, 'sawtooth', b, 620, .02), m = C.createOscillator(), g = C.createGain(); m.frequency.value = 27; g.gain.value = 60; m.connect(g).connect(q.frequency); m.start(t); m.stop(t + .4); break; }
    case 'hah': nz(t, .5, 900, .8, .5, 'bandpass', b, 420, .12); break;
    case 'pad': nz(t, .05, 210, .8, .8, 'lowpass', b); tone(t, 64, .08, .3, 'sine', b, 44); break;
    case 'swat': nz(t, .12, 1100, .7, .6, 'bandpass', b, 380, .02); tone(t + .08, 92, .1, .4, 'sine', b, 60); break;
    case 'claws': for (let i = 0; i < 4; i++) nz(t + i * .035, .04, 3200 + R() * 900, 3, .35, 'bandpass', b); break;
    case 'glass': { const f = 2300 + R() * 900; tone(t, f, .16, .18, 'sine', b); tone(t, f * 1.63, .10, .10, 'sine', b); nz(t, .01, 5200, 3, .4, 'bandpass', b); break; }
    case 'tile': { const f = 760 + 90 * (k % 5) + R() * 30; nz(t, .02, f * 2, 3, .7, 'bandpass', b); tone(t, f, .06, .3, 'triangle', b, f * .8); break; }
    case 'bell': for (let i = 0; i < (o.n || 2); i++) for (const [m, a] of [[1, .3], [2.7, .16], [5.1, .07]]) tone(t + i * .19, 1180 * m, .5 / m, a * .6, 'sine', b); break;
    case 'crackle': for (let i = 0; i < 7; i++) nz(t + R() * .5, .015, 3600 + R() * 2600, 4, .6, 'bandpass', b); tone(t, 100, .5, .10, 'sawtooth', b); break;
    case 'lamp': nz(t, .012, 4200, 3, .4, 'bandpass', b); tone(t + .01, 118, .5, .05, 'sawtooth', b); break;
    case 'peep': { const f = 1150 + R() * 700; tone(t, f, .07, .18, 'triangle', b, f * 1.4); tone(t + .10, f * 1.2, .09, .18, 'triangle', b, f * 1.7); break; }
    case 'cheer': for (let i = 0; i < 16; i++) { const f = 700 + R() * 1100, q = t + R() * .7; tone(q, f, .10 + R() * .1, .07, 'triangle', b, f * (1.1 + R() * .5)); } nz(t, .9, 1900, .6, .12, 'bandpass', b, 2400, .1); break;
    case 'board': nz(t, .08, 330, .9, .7, 'lowpass', b); tone(t, 140, .1, .3, 'triangle', b, 90); break;
  }
}
// what goes on for as long as it is near
const LOOPS = { purr: L => { L.osc('sawtooth', 25, .55, 210); L.osc('sawtooth', 50, .2, 420); L.air(320, .8, .4); L.wob = 24; }, hum: L => { L.osc('sawtooth', 100, .12, 700); L.osc('triangle', 200, .10); L.osc('sine', 401, .05); }, roll: L => { L.air(900, 1.2, .4); L.air(2600, 2, .12); L.wob = 9; }, wheel: L => { L.osc('triangle', 82, .16, 500); L.air(700, 1.6, .10); L.wob = 3; } }, on = {};
class Loop {
  constructor(K, n) {
    const { C } = K; this.K = K; this.all = []; this.f = []; const g = this.g = C.createGain(), m = C.createGain(), p = this.p = C.createStereoPanner(), w = C.createGain(); g.gain.value = 0; w.gain.value = .3; m.gain.value = .7; m.connect(g).connect(p); p.connect(K.fxb); p.connect(w).connect(K.rev);
    this.osc = (ty, h, v, lp) => { const o = C.createOscillator(), a = C.createGain(); o.type = ty; o.frequency.value = h; a.gain.value = v; if (lp) { const l = C.createBiquadFilter(); l.type = 'lowpass'; l.frequency.value = lp; o.connect(l).connect(a); } else o.connect(a); a.connect(m); o.start(); this.all.push(o); this.f.push([o.frequency, h]); };
    const buf = Loop.buf ||= (() => { const b = C.createBuffer(1, C.sampleRate * 2, C.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = R() * 2 - 1; return b; })(); this.air = (h, q, v) => { const s = C.createBufferSource(), f = C.createBiquadFilter(), a = C.createGain(); s.buffer = buf; s.loop = true; f.type = 'bandpass'; f.frequency.value = h; f.Q.value = q; a.gain.value = v; s.connect(f).connect(a).connect(m); s.start(); this.all.push(s); };
    LOOPS[n](this); if (this.wob) { const o = C.createOscillator(), a = C.createGain(); o.frequency.value = this.wob; a.gain.value = .3; o.connect(a).connect(m.gain); o.start(); this.all.push(o); }
  }
  set(v, pan, k) { const t = this.K.C.currentTime; this.g.gain.setTargetAtTime(v, t, .08); this.p.pan.setTargetAtTime(Math.max(-1, Math.min(1, pan)), t, .06); for (const [p, h] of this.f) p.setTargetAtTime(h * k, t, .09); }
  stop() { this.g.gain.setTargetAtTime(0, this.K.C.currentTime, .1); setTimeout(() => { for (const o of this.all) try { o.stop(); } catch { } this.p.disconnect(); }, 800); }
}
let still = false; export function wloop(n, v = 0, pan = 0, k = 1) { const K = tools(); if (!K || still || v < .01) { if (on[n]) { on[n].stop(); delete on[n]; } return; } (on[n] ||= new Loop(K, n)).set(v, pan || 0, k); }
export const wstill = v => { if (still !== v) { still = v; if (v) for (const n in on) wloop(n); } };
