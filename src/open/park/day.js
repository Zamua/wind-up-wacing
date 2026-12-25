// What there is in the park and where. Places are written as in bake/park.py: x to the east, y to the north.
import { trail, WET } from '../../tale/clue.js';
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw });
export const JETTY = [P(1524, -590), P(1592, -622)], DOCK = P(1602.5, -627, 0, -2.0), SHORE = P(1602, -806, 0, -H - .1), STONES = P(1598, -866, 0, -H - .1), BREAD = P(1571, -385), BLANKET = P(1600, -372), GATE = P(1150, -196), BRIDGE = [P(1192, -722), P(1192, -620)], SAND = P(1130, -985), PERCH = P(1266, -596, 0, 0);
// the way your friend took to the end of the landing, and yours from there on: over the bridge and out by the gate
export const TRACKS = [[[953, 300], [964, 332], [1004, 352], [1080, 354], [1140, 338], [1185, 304], [1240, 270], [1300, 260], [1356, 276], [1388, 318], [1424, 360], [1462, 396], [1508, 450], [1517, 503], [1501, 545], [1504, 574], [1524, 590], [1556, 605], [1586, 619]], [[1116, 800], [1150, 780], [1180, 748], [1192, 716], [1192, 620], [1166, 560], [1166, 510], [1164, 420], [1154, 330], [1150, 250], [1150, 190]]];
// round the island, where she swims when nobody wants anything
export const ROUND = [[1610, -664], [1664, -760], [1744, -806], [1850, -806], [1936, -738], [1930, -650], [1846, -604], [1716, -604]].map(q => ({ x: q[0], z: -q[1] }));
// the first flight: over the creek, round the pond under the open sky, past the slide and the castle, and home
export const LOOP = [[1342, -627, 64], [1451, -690, 82], [1652, -751, 115], [1802, -855, 104], [1729, -991, 145], [1434, -954, 160], [1237, -859, 118], [1131, -749, 94], [1130, -643, 66]];
// where boards meet a slanting lawn: apron.js
export const APRONS = [[1400, -747.6, Math.PI / 2, 12.4, 15, { cheeks: 13.8, side: 5 }]];
export const DAY = {
  room: 'park', look: 'dozer', no: 'fold', rise: 1.1, wind: 3, quiet: false, look_: { mirror: 0, ex: 1.42 }, crew: [['dozer', ['#5d7f4a', '#efe3c4', '#2b2a2c', 0, '1'], .89], ['dozer', ['#7a8a4a', '#2b2a2c', '#e6b21c', 0, '7'], .86], ['dozer', ['#4a5f3a', '#c2502a', '#efe3c4', 0, '12'], .84]],
  start: () => P(950, -314, 6, -H - .4), clown: S => P(1136, -964, S.ground(1136, 964), H), dress: () => { }, ways: () => TRACKS, way: S => S.k < 1 ? 0 : S.k > 4 && !S.done_ ? 1 : -1, tick: (S, dt) => S.turf && S.live(dt), opened: S => S.freed(),
  seats: S => [[9.4, 5.6, .5], [7.0, -6.4, -.6], [12.6, -8.4, -.4]].map(q => { const p = S.host.spot(...q); p.y = S.ground(p.x, p.z) + .6; return p; }),
};
// ways off for the pigeon, see street/day.js
export const OFF = { button: [[1289, -597, 21], [1359, -602, 64], [1436, -559, 121], [1534, -491, 199]], site: [[1289, -597, 21], [1359, -602, 64], [1436, -559, 121], [1534, -491, 199]], square: [[1287, -593, 31], [1358, -547, 118], [1471, -588, 167], [1569, -505, 202]], farm: [[1289, -597, 21], [1359, -602, 64], [1436, -559, 121], [1534, -491, 199]], town: [[1289, -597, 21], [1359, -602, 64], [1436, -559, 121], [1534, -491, 199]] }, INTO = [[-188, 126, 21], [-120, 62, 14], [-46, 22, 2]];
