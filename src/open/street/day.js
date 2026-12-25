// What there is on the first street of the open story: who lives where, where your friend's tracks lead, how far you are.
import { trail, WET } from '../../tale/clue.js';
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw });   // places are written as in bake/button.py: x along the street, y to the north
export const HOLE = P(78, 268), OAK = P(-480, -300), DOOR = P(0, 398, 26), WELL = P(-520, 330), DRIP = P(166, 146);
// a pigeon on the lawn next door, and its first flight: down the street, back over the front yards, round above the crossing
export const PERCH = P(340, 220, 6, PI), LOOP = [[270, 204, 70], [202, 72, 138], [-121, -51, 160], [-225, 29, 250], [-198, 85, 213], [100, 39, 217], [420, 2, 202], [700, -30, 170], [849, 58, 133], [765, 191, 85], [505, 258, 25]];
// who is looked for on the poles and on the fence
export const BILLS = [['owl', P(-305.1, -128, 50), PI, 16], ['hen', P(104.9, -128, 50), PI, 16], ['octopus', P(534.9, -128, 50), PI, 16], ['kite', P(-330, 190.6, 28), -PI / 2, 12]];
export const TRACKS = [[[0, -440], [2, -404], [0, -352], [-1, -320], [0, -270], [2, -214], [-14, -178], [6, -168], [30, -163], [64, -150], [104, -142], [150, -145], [166, -146]], [[262, -97], [300, -86], [340, -72], [400, -62], [470, -48], [540, -20], [600, -6], [650, 0]]];
export const DAY = {
  room: 'button', look: 'nickel', no: 'fold', wind: 3, quiet: false, look_: { mirror: 0, ex: 1.42 }, crew: [['nickel', null, .88], ['nickel', ['#c2502a', '#efe3c4', '#2b2a2c', 0, '6'], .85], ['nickel', ['#3c6b4a', '#f6f0e2', '#1d1b1c', 0, '31'], .83]],
  start: S => P(0, 452, 26, -H), clown: () => P(226, 352, 6, -H - .12), dress: () => { }, ways: () => TRACKS, way: S => S.k < 2 ? 0 : S.k > 4 ? 1 : -1, trails: S => [trail(S, [{ p: TRACKS[0].slice(0, 4), y: 26, a: [.9, .7] }], WET)], tick: (S, dt) => S.turf && S.live(dt),
  seats: S => [[9.4, 5.6, .5], [7.0, -6.4, -.6], [12.6, -8.4, -.4]].map(q => S.host.spot(...q)),
};
// where the squirrel lives, how it runs home, and the way it shows you afterwards
export const DEN = P(-438, -262), FLEE = [[160, 158], [112, 214], [62, 238], [14, 222], [-40, 240], [-96, 222], [-150, 206], [-196, 178], [-210, 134], [-210, 84], [-214, 36], [-206, -20], [-212, -82], [-210, -134], [-216, -184], [-262, -214], [-322, -206], [-374, -228], [-438, -262]].map(q => [q[0], -q[1]]);
export const LEAD = [[-374, -228], [-300, -206], [-240, -196], [-212, -160], [-210, -90], [-170, -44], [-90, -18], [10, -10], [110, -8], [180, 20], [208, 86], [214, 146], [270, 164], [320, 165], [370, 156], [440, 154], [520, 150], [600, 146], [644, 124]].map(q => [q[0], -q[1]]);
// OFF: from the perch to each of the other places, INTO: how one comes in (ahead, up, right of the perch). Found by trying until nothing is in the way; dev/s/flights.mjs flies them all, run it when something in this place gets a new shape
export const OFF = { park: [[317, 220, 22], [272, 193, 67], [216, 90, 112], [220, -62, 198]], site: [[316, 218, 24], [275, 207, 63], [186, 165, 142], [62, 106, 196]], square: [[320, 227, 25], [272, 244, 74], [242, 350, 115], [222, 512, 221]], farm: [[316, 218, 24], [275, 207, 63], [186, 165, 142], [62, 106, 196]], town: [[316, 218, 24], [275, 207, 63], [186, 165, 142], [62, 106, 196]] }, INTO = [[-203, 86, 1], [-119, 63, 22], [-46, 22, 2]];
