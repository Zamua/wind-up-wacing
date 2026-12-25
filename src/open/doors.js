// The openings between the places of the open story (README.md has the list and why). Places are written as in the bake: x to the east, y to the north, z up; a heading is a quarter turn: 0 east, 1 north, 2 west, 3 south.
// a: where one leaves the first place and which way, b: where that is in the next one. The point is on the ground in the middle of the opening. box: [left, right, bottom, top] as one drives from a to b, or r and c: round, how wide and how high its middle is. open(L): whether one gets through yet, L is what is remembered (log.js). drop: b lies high over the ground, so nobody gets back in on wheels
import { Door } from '../sim/door.js';
const H = Math.PI / 2; export const gate = ({ id, a, b, box, r, c, open, drop }) => { const n = h => [Math.round(Math.cos(h * H)), -Math.round(Math.sin(h * H))]; return Object.assign(new Door({ a: [a[1], a[3], -a[2]], n: n(a[4]), b: [b[1], b[3], -b[2]], m: n(b[4]), d: 0, box, r, c }), { id, from: a[0], to: b[0], open: open || (() => true), drop }); };
export const DOORS = [
  { id: 'toad', a: ['button', 950, 0, -16, 3], b: ['park', 950, 0, -16, 3], box: [-9, 9, 0, 14], open: L => L.k.button > 5 },
  { id: 'gate', a: ['park', 1150, -196, 6, 1], b: ['square', 1150, -196, 6, 1], box: [-30, 30, 0, 100], open: L => L.k.park > 4 },
  { id: 'gully', a: ['square', 930, 112.7, -8, 1], b: ['under', 418, -70, 84, 1], box: [-13, 13, 0, 14], open: L => L.k.square > 8 },
  { id: 'pipe', a: ['under', -1000, -22, -59.5, 2], b: ['site', 50, -200, -40, 2], r: 16, c: 16, drop: true },
].map(gate);
