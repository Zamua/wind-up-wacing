// The street at night, and how the trip ends. Everything here is a secret from the user: no word of it in chat or commits. Places are written as in bake/button.py: x along the street, y to the north.
import { trail, WET } from '../../tale/clue.js';
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw }), KH = 6, PORCH = 26;
// where the bus stops and lets you off, where your friend stands, how far the two of you get, the foot of the steps, the window sill upstairs, the button of the bell, the big pumpkin on the lawn
export const BUSX = 722, BUSY = 240, OFF = P(662, 384, KH, PI), START = P(652, 344, KH, -H), FRIEND = P(312, 149, KH, PI), STOP = 96, HOME = P(0, 288, KH, -H), SILL = P(101, 394, 164, -H), BELL = P(46, 397.6, PORCH + 58), PUMP = P(64, 264, 0), DOOR = P(0, 386, PORCH);
const W = L => L.map(([x, y]) => [x, -y]);
// 0: its tracks, from the corner to the lamp. 1: home
export const WAYS = [W([[654, 330], [646, 262], [638, 196], [614, 158], [560, 150], [480, 152], [400, 150], [330, 150]]), W([[312, 149], [240, 156], [170, 154], [100, 152], [40, 156], [8, 184], [0, 230], [0, 280]])];
// the last bit its spring was good for: every rest is a little longer than the one before
const RESTS = [[652, 348, 640, 214], [636, 196, 566, 151], [556, 150, 496, 152], [488, 152, 440, 151], [433, 151, 396, 150], [390, 150, 362, 149], [357, 149, 337, 149], [333, 149, 322, 149]];
export const NIGHT = {
  room: 'night', look: 'home', dark: true, full: 2, near: 0, host: { ghost: true, fill: .12 }, look_: { mirror: 0, ex: 2.2 }, crew: [], start: () => START, clown: () => SILL, ways: () => WAYS, way: S => S.k === 1 ? 0 : S.k === 2 ? 1 : -1, spark: [2.6, 2.0, .9],
  trails: S => [trail(S, RESTS.map(([a, b, c, d]) => ({ p: W([[a, b], [(a + c) / 2 + 1, (b + d) / 2 + 1], [c, d]]), y: KH, a: [.95, .55] })), WET)],
};
