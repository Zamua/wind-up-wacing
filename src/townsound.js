// The sounds of the four places in town. t: when, b: where it goes, k: how hard; audio.js hands over its tools
const R = Math.random;
export const TOWN = {
  puff: (t, b, k, { nz }) => { nz(t, .20, 900, .7, .8, 'lowpass', b, 300); nz(t + .02, .3, 3800, .8, .12, 'bandpass', b, 2200); },
};
export const TOWNHUM = {};
